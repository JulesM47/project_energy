import pandas as pd
import pyomo.environ as pyo
import ast
import numpy as np

class techno():
    """
    A class storing all data related to a technology. It could represent a PV, a WT, an HP but also a car, a battery etc...
    """
    def __init__(self, df, name, model) -> None: 

        self.set_params(df, model)

        ### Creating the variables
        setattr(model, f"var_{self.name}", pyo.Var(within=pyo.NonNegativeReals))
        self.var = getattr(model, f"var_{self.name}")

        setattr(model, f"var_{self.name}_utilization", pyo.Var(range(model.T), domain=pyo.NonNegativeReals))
        self.utilization = getattr(model, f"var_{self.name}_utilization")

        self.set_balance()
        self.annualized_cost    = self.get_annualized_cost()
       
    def set_params(self, df, model):
        """
        reads the column of the dataframe and set the techno parameters accordingly :
            - name is a string
            - display_name is a string
            - CAPEX is a float
            - FOM is a float
            - VOM is a float
            - lifetime is an int
            - capacity is a dictionary
        """
        self.model = model
        self.name       = df["name"].values[0]
        self.CAPEX      = df["CAPEX"].values[0]
        self.FOM        = df["FOM"].values[0]
        self.VOM        = df["VOM"].values[0]
        self.lifetime   = df["lifetime"].values[0]
        self.capacity   = ast.literal_eval(df["capacity"].values[0])
        self.display_name       = df["display_name"].values[0]
        self.type               = df["type"].values[0]
        self.CAD_in             = df["CAD_in"].values[0] if df["CAD_in"].values[0] != "/" else None
        self.CAD_out            = df["CAD_out"].values[0]
        self.factor_out_in      = df["factor_out_in"].values[0]
        self.type               = df["type"].values[0]
    
    def set_balance(self):
        """
        Create the balance dictionnary with the keys being the CADs and the values being the balance of the techno
        """
        self.balance = {}

        ### CAD_out
        self.balance[self.CAD_out] = [self.capacity[self.CAD_out] * self.utilization[t] for t in range(self.model.T)]

        ### CAD_in
        if self.CAD_in != None:
            self.balance[self.CAD_in] = [-1* self.capacity[self.CAD_out] / self.factor_out_in * self.utilization[t] for t in range(self.model.T)]


    def set_utilization_constraints(self):
        setattr(self.model, f"constraint_{self.name}_{self.CAD_out}", pyo.Constraint(range(self.model.T), rule=self.utilization<=self.var * np.ones(self.model.T)))
    
    def get_annualized_cost(self):
        """
        return the annualized cost of the techno computed from the Stockholm Environmental Institue definition : (https://leap.sei.org/help/Expressions/AnnualizedCost.htm)
        """
        rate    = self.model.global_params["rate"]
        CRF     = rate/(1-(1+rate)**(-self.lifetime))
        if True: #self.VOM == 0: NOT TAKING VOM INTO ACCOUNT NOW
            return self.var * (self.CAPEX*CRF + self.FOM) 

        else:
            return self.var * (self.CAPEX*CRF + self.FOM) + self.VOM*sum(self.balance[self.CAD_out])

    def __str__(self) -> str:
        out  = "Techno: "       + self.name             + "\n"
        out += "type: "         + self.type             + "\n"
        out += "CAPEX: "        + str(self.CAPEX)       + "\n"
        out += "FOM: "          + str(self.FOM)         + "\n"
        out += "VOM: "          + str(self.VOM)         + "\n"
        out += "lifetime: "     + str(self.lifetime)    + "\n"
        out += "capacity: "     + str(self.capacity)    + "\n"
        return out
    

class renewable(techno):

    def __init__(self, df, name, model):
        super().__init__(df, name, model)
        load_factor_file = "Data/load_factor_"+self.display_name+".csv"
        self.load_factor = np.loadtxt(load_factor_file)[:self.model.T]
        self.set_utilization_constraints()
        
    def set_utilization_constraints(self):
        setattr(self.model, f"constraint_{self.name}_{self.CAD_out}", pyo.Constraint(range(self.model.T), rule=self.utilization<=self.var*self.load_factor))
    

class storage(techno):

    def __init__(self, df, name, model) -> None:

        self.set_params(df, model)

        ### Creating the variables
        setattr(model, f"var_{name}", pyo.Var(within=pyo.NonNegativeReals))
        self.var = getattr(model, f"var_{name}")

        setattr(model, f"var_{name}_SOC", pyo.Var(range(model.T), domain=pyo.NonNegativeReals))
        self.SOC = getattr(model, f"var_{name}_SOC")

        setattr(model, f"var_{name}_utilization_out", pyo.Var(range(model.T), domain=pyo.NonNegativeReals))
        self.utilization_out = getattr(model, f"var_{name}_utilization_out")

        setattr(model, f"var_{name}_utilization_in", pyo.Var(range(model.T), domain=pyo.NonNegativeReals))
        self.utilization_in = getattr(model, f"var_{name}_utilization_in")

        self.set_balance()
        self.annualized_cost = self.get_annualized_cost()
        self.set_utilization_constraints()


    def set_utilization_constraints(self):
        
        def batt_balance(model, t):
            return (self.SOC[t+1]*self.capacity["STORAGE"] == self.SOC[t]*self.capacity["STORAGE"] - self.utilization_out[t]*self.capacity["ELEC"]/self.factor_out_in + self.utilization_in[t]*self.capacity["ELEC"]*self.factor_out_in)
        def SOC_cycle(model):
            return self.SOC[0] == self.SOC[self.model.T-1]
        def max_SOC(model, t):
            return (self.SOC[t] <= self.var)
        def max_in(model, t):
            return self.utilization_in[t] <= self.var
        def max_out(model, t):
            return self.utilization_out[t] <= self.var
        
        setattr(self.model, f"constraint_{self.name}_balance",  pyo.Constraint(range(self.model.T-1), rule=batt_balance))
        setattr(self.model, f"constraint_{self.name}_SOC_end",  pyo.Constraint(rule=SOC_cycle))
        setattr(self.model, f"constraint_{self.name}_SOC",      pyo.Constraint(range(self.model.T), rule=max_SOC))
        setattr(self.model, f"constraint_{self.name}_in_{self.CAD_out}", pyo.Constraint(range(self.model.T), rule=max_in))
        setattr(self.model, f"constraint_{self.name}_out_{self.CAD_out}", pyo.Constraint(range(self.model.T), rule=max_out))

        
    def set_balance(self):
        """
        Create the balance dictionnary with the keys being the CADs and the values being the balance of the techno
        """
        self.balance = {}
        self.balance[self.CAD_out] = [self.capacity[self.CAD_out] * (self.utilization_out[t] - self.utilization_in[t]) for t in range(self.model.T)]


class general(techno):
    
    def __init__(self, df, name, model) -> None:
        super().__init__(df, name, model)
        self.set_utilization_constraints()

class transport(techno):
    
    def __init__(self, df, name, model) -> None:
        self.set_params(df, model)

        self.var = 0
        self.utilization = 0

        df = {"name": name + "_BATT", "CAPEX": 0, "FOM": 0, "VOM": 0, "lifetime": self.lifetime, "capacity": self.capacity, "display_name": self.display_name+"_BATT", "type": "storage", "CAD_in": self.CAD_in, "CAD_out": self.CAD_out, "factor_out_in": self.df["factor2"].values[0]}
        self.batt = storage(df, name, model)


        self.set_balance()
        self.annualized_cost    = self.get_annualized_cost()
             

    def set_additionnal_storage_constraints(self):
        batt = self.batt

        departure_SOC_hour  = [5 + 24*t  for t in range(365)]
        arrival_SOC_hour    = [20 + 24*t  for t in range(365)]

        # SOC: 
        # -> # units at departure

        # utilization out: 0 all time
        # utilization in: 0 between 5 and 20

