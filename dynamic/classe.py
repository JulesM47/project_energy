import pandas as pd
import pyomo.environ as pyo
import ast
import numpy as np

class techno():
    """
    A class storing all data related to a technology. It could represent a PV, a WT, an HP but also a car, a battery etc...
    """
    def __init__(self, df, name, model) -> None: 

        ### Setting the parameters
        self.set_params(df, model)

        ### Creating the variables
        setattr(model, f"var_{name}", pyo.Var(within=pyo.NonNegativeReals))
        self.var = getattr(model, f"var_{name}")

        setattr(model, f"var_{name}_utilization", pyo.Var(range(model.T), domain=pyo.NonNegativeReals))
        self.utilization = getattr(model, f"var_{name}_utilization")

        self.set_balance()
        self.annualized_cost    = self.get_annualized_cost()
        self.set_utilization_constraints()
       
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
        self.capacity   = ast.literal_eval(df["capacity_out"].values[0])
        self.display_name       = df["display_name"].values[0]
        self.renewable          = df["renewable"].values[0]
        self.storage            = df["storage"].values[0]
        self.CAD_in             = df["CAD_in"].values[0]
        self.CAD_out            = df["CAD_out"].values[0]
        self.factor_out_in      = df["factor_out_in"].values[0]
    
    def set_balance(self):
        """
        Create the balance dictionnary with the keys being the CADs and the values being the balance of the techno
        """
        self.balance = {}

        ### CAD_out
        self.balance[self.CAD_out] = [self.capacity[self.CAD_out] * self.utilization[t] for t in range(self.model.T)]

    def set_utilization_constraints(self):
        factor = self.load_factor if self.renewable else np.ones(self.model.T)

        setattr(self.model, f"constraint_{self.name}_{self.CAD_out}", pyo.ConstraintList())
        constraint = getattr(self.model, f"constraint_{self.name}_{self.CAD_out}")

        if self.storage:
            for t in range(self.model.T):
                constraint.add(self.utilization_out[t] <= self.var * factor[t])
                constraint.add(self.utilization_in[t] <= self.var * factor[t])
    
        else:
            for t in range(self.model.T):
                constraint.add(self.utilization[t] <= self.var * factor[t])

    def get_annualized_cost(self):
        """
        return the annualized cost of the techno computed from the Stockholm Environmental Institue definition : (https://leap.sei.org/help/Expressions/AnnualizedCost.htm)
        """
        rate    = self.model.global_params["rate"]
        CRF     = rate/(1-(1+rate)**(-self.lifetime))
        if self.VOM == 0:
            return self.var * (self.CAPEX*CRF + self.FOM) 

        else:
            return self.var * (self.CAPEX*CRF + self.FOM) + self.VOM*sum(self.balance[self.CAD_out])

    def __str__(self) -> str:
        out  = "Techno: "       + self.name             + "\n"
        out += "CAPEX: "        + str(self.CAPEX)       + "\n"
        out += "FOM: "          + str(self.FOM)         + "\n"
        out += "VOM: "          + str(self.VOM)         + "\n"
        out += "lifetime: "     + str(self.lifetime)    + "\n"
        out += "capacity: "     + str(self.capacity)    + "\n"
        out += "annualized_cost: " + str(self.annualized_cost) + "\n"
        return out
    



class renewable(techno):

    def __init__(self, df, name, model):
        self.load_factor = np.ones(model.T) * 0.1
        super().__init__(df, name, model)
        
    def set_balance(self):
        """
        Create the balance dictionnary with the keys being the CADs and the values being the balance of the techno
        """
        self.balance = {}

        ### CAD_out
        self.balance[self.CAD_out] = [self.capacity[self.CAD_out] * self.utilization[t] for t in range(self.model.T)]


class storage(techno):

    def __init__(self, df, name, model) -> None:
        ### Setting the parameters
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
        self.annualized_cost    = self.get_annualized_cost()
        self.set_utilization_constraints()
        self.set_SOC_constraints()



    def set_SOC_constraints(self):
        
        def SOC_constraint(model, t):
            return (self.SOC[t+1]*self.capacity["STORAGE"] == self.SOC[t]*self.capacity["STORAGE"] - self.utilization_out[t] + self.utilization_in[t])


        setattr(self.model, f"constraint_{self.name}_SOC", pyo.Constraint(range(self.model.T), rule=SOC_constraint))
        constraint = getattr(self.model, f"constraint_{self.name}_SOC")
        constraint.add(self.SOC[0] == self.SOC[self.model.T-1])

        for t in range(self.model.T-1):
            constraint.add(self.SOC[t+1]*self.capacity["STORAGE"] == self.SOC[t]*self.capacity["STORAGE"] - self.utilization_out[t] + self.utilization_in[t])
            constraint.add(self.SOC[t] <= self.var)

        
    def set_balance(self):
        """
        Create the balance dictionnary with the keys being the CADs and the values being the balance of the techno
        """
        self.balance = {}
        self.balance[self.CAD_out] = [self.capacity[self.CAD_out] * (self.utilization_out[t] - self.utilization_in[t]) for t in range(self.model.T)]


class general(techno):
    
    def __init__(self, df, name, model) -> None:
        super().__init__(df, name, model)