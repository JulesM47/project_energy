import pandas as pd
import pyomo.environ as pyo
import ast
import numpy as np

class techno():
    """
    A class storing all data related to a technology. It could represent a PV, a WT, an HP but also a car, a battery etc...
    """
    def __init__(self, df, model) -> None: 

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
        self.model      = model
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
        self.df                 = df
        # self.capacity   = df["capacity"].values[0] if self.type=="transport" else ast.literal_eval(df["capacity"].values[0]) 

    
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

        if type(self) == storage:
            tot_balance = [self.capacity[self.CAD_out] * (self.utilization_out[t] + self.utilization_in[t]) for t in range(self.model.T)]
            return self.var * (self.CAPEX*CRF + self.FOM) + self.VOM*sum(tot_balance)

        elif True: #self.VOM == 0: NOT TAKING VOM INTO ACCOUNT NOW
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

    def __init__(self, df, model):
        super().__init__(df, model)
        load_factor_file = "Data/load_factor_"+self.display_name+".csv"
        self.load_factor = np.loadtxt(load_factor_file)[:self.model.T]
        self.set_utilization_constraints()
        
    def set_utilization_constraints(self):
        setattr(self.model, f"constraint_{self.name}_{self.CAD_out}", pyo.Constraint(range(self.model.T), rule=self.utilization<=self.var*self.load_factor))
    

class storage(techno):

    def __init__(self, df, model) -> None:

        self.set_params(df, model)

        ### Creating the variables
        setattr(model, f"var_{self.name}", pyo.Var(within=pyo.NonNegativeReals))
        self.var = getattr(model, f"var_{self.name}")

        setattr(model, f"var_{self.name}_SOC", pyo.Var(range(model.T), domain=pyo.NonNegativeReals))
        self.SOC = getattr(model, f"var_{self.name}_SOC")

        setattr(model, f"var_{self.name}_utilization_out", pyo.Var(range(model.T), domain=pyo.NonNegativeReals))
        self.utilization_out = getattr(model, f"var_{self.name}_utilization_out")

        setattr(model, f"var_{self.name}_utilization_in", pyo.Var(range(model.T), domain=pyo.NonNegativeReals))
        self.utilization_in = getattr(model, f"var_{self.name}_utilization_in")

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
        
        if self.name not in self.model.mobility_names:
            setattr(self.model, f"constraint_{self.name}_in_{self.CAD_out}", pyo.Constraint(range(self.model.T), rule=max_in))
            setattr(self.model, f"constraint_{self.name}_out_{self.CAD_out}", pyo.Constraint(range(self.model.T), rule=max_out))

        
    def set_balance(self):
        """
        Create the balance dictionnary with the keys being the CADs and the values being the balance of the techno
        """
        self.balance = {}
        self.balance[self.CAD_out] = [self.capacity[self.CAD_out] * (self.utilization_out[t] - self.utilization_in[t]) for t in range(self.model.T)]


class general(techno):
    
    def __init__(self, df, model) -> None:
        super().__init__(df, model)
        self.set_utilization_constraints()

class transport(techno):
    
    def __init__(self, df, model) -> None:
        self.set_params(df, model)

        self.var = 100 #random for now
        self.set_coupling_constraint()
        self.compute_consumption() #to
        self.set_additionnal_storage_constraints()
        self.annualized_cost = self.get_annualized_cost()
        self.balance = {} #to be set later warning with elec (already in the battery : don't account twice)

    def set_coupling_constraint(self):
        self.batt   = self.model.techno_objects[self.display_name+"_BATT"]
        setattr(self.model, f"constraint_{self.name}_coupling", pyo.Constraint(expr=self.var == self.batt.var))  

    def compute_consumption(self):
        distance = 50
        self.consumption = distance*self.factor_out_in/self.batt.factor_out_in*self.var #MWh
    
    def set_additionnal_storage_constraints(self):
        batt        = self.batt
        arrival     = self.model.global_params["arrival_time"]
        departure   = self.model.global_params["departure_time"]
        discharging_at_arrival = np.ones(self.model.T) + np.array([self.consumption if t%24 == arrival else 0 for t in range(self.model.T)])

        def limit_batt_charging(model, t): #they might be a smarter way to declare this constaint to avoid trivial contraint during the day where the mean is used for transport
            return batt.utilization_in[t] <= self.var*model.charge_availability[t]
        
        def limit_batt_charging_smart(model, t):  #better way ? Not working ..
            return batt.utilization_in[t] == 0 
        
        def limit_batt_discharging(model, t):
            return batt.utilization_out[t] <= self.var*model.charge_availability[t]*discharging_at_arrival[t]
        
        def min_SOC_departure(model,d):
            return batt.SOC[d*24+departure] >= self.var*self.model.global_params["departure_SOC"]
        
        def road_utilization(model,d): #warning --> this constraint could make the model infeasible not respecting contraints of battery
            return  batt.utilization_out[d*24+arrival] == self.consumption*self.var

        setattr(self.model, f"constraint_{self.name}_batt_charging",     pyo.Constraint(range(self.model.T), rule=limit_batt_charging))
        # setattr(self.model, f"constraint_{self.name}_batt_charging",     pyo.Constraint(self.model.unavailable_charge_hours, rule=limit_batt_charging_smart))
        setattr(self.model, f"constraint_{self.name}_batt_discharging", pyo.Constraint(range(self.model.T), rule=limit_batt_discharging))
        
        #departure imposed SOC and return SOC
        setattr(self.model, f"constraint_{self.name}_departure_SOC",    pyo.Constraint(range(self.model.D), rule=min_SOC_departure))
        setattr(self.model, f"constraint_{self.name}_return_SOC",       pyo.Constraint(range(self.model.D), rule=road_utilization))