import pandas as pd
import pyomo.environ as pyo
import ast

class techno():
    """
    A class storing all data related to a technology. It could represent a PV, a WT, an HP but also a car, a battery etc...
    """
    def __init__(self, df, name, model) -> None: 
        self.model = model
        self.set_params(df)
        setattr(model, f"var_{name}", pyo.Var(within=pyo.NonNegativeReals))
        self.var = getattr(model, f"var_{name}")
        setattr(model, f"var_{name}_utilization", pyo.Var(range(model.T), domain=pyo.NonNegativeReals))
        self.utilization = getattr(model, f"var_{name}_utilization")

        self.set_balance()
        self.annualized_cost    = self.get_annualized_cost()
        self.diff_islands       = False

        
    def set_params(self, df):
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
        self.name       = df["name"].values[0]
        self.CAPEX      = df["CAPEX"].values[0]
        self.FOM        = df["FOM"].values[0]
        self.VOM        = df["VOM"].values[0]
        self.lifetime   = df["lifetime"].values[0]
        self.capacity   = ast.literal_eval(df["capacity"].values[0])
        self.display_name       = df["display_name"].values[0]

    def set_balance(self):
        """Create a dictionnary of the demand/production at each time t of T for each CAD of the techno based on its capacity and utilization"""
        self.balance = {}
        for carrier in self.capacity.keys():
            self.balance[carrier] = [self.capacity[carrier]*self.utilization[t] for t in range(self.model.T)]

    def set_constraints(self):
        for t in range(self.model.T):
            setattr(self.model, f"constraint_elec_{t}", pyo.Constraint(rule=self.carrier_balance("ELEC", t)<=self.capacity["ELEC"]))

    def __str__(self) -> str:
        out  = "Techno: "       + self.name             + "\n"
        out += "CAPEX: "        + str(self.CAPEX)       + "\n"
        out += "FOM: "          + str(self.FOM)         + "\n"
        out += "VOM: "          + str(self.VOM)         + "\n"
        out += "lifetime: "     + str(self.lifetime)    + "\n"
        out += "capacity: "     + str(self.capacity)    + "\n"
        out += "annualized_cost: " + str(self.annualized_cost) + "\n"
        return out
    
    def get_annualized_cost(self):
        """
        return the annualized cost of the techno computed from the Stockholm Environmental Institue definition : (https://leap.sei.org/help/Expressions/AnnualizedCost.htm)
        """
        rate    = self.model.global_params["rate"]
        CRF     = rate/(1-(1+rate)**(-self.lifetime))
        if self.VOM == 0:
            return  self.CAPEX*CRF + self.FOM
        else:
            annual_output = sum(self.balance[carrier] for carrier in self.capacity.keys())
            return  self.CAPEX*CRF + self.FOM  + self.VOM*annual_output
