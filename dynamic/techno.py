import pandas as pd
import pyomo.environ as pyo
import ast

class techno():
    """
    A class storing all data related to a technology. It could represent a PV, a WT, an HP but also a car, a battery etc...
    """
    def __init__(self, params, name, model, df) -> None: 
        self.set_params(df)
        setattr(model, f"var_{name}", pyo.Var(within=pyo.NonNegativeReals))
        setattr(model, f"var_{name}_utilization", pyo.Var(range(model.T), domain=pyo.NonNegativeReals))
        self.var             = getattr(model, f"var_{name}")
        self.utilization     = getattr(model, f"var_{name}_utilization")
        self.annualized_cost = self.get_annualized_cost(model)
        


        self.diff_islands = False
        # self.CAPEX      = params["CAPEX"]       #M€/MW      - nominal investement comprising the cost of the equipment, installation/development, grid connection, rent of land, compensation etc...
        # self.VOM        = params["VOM"]         #M€/MWh     - variable operation and maintenance costs
        # self.FOM        = params["FOM"]         #M€/MW/year - yearly fixed operation and maintenance costs
        # self.lifetime   = params["lifetime"]    #years      - lifetime of the technology
        # self.capacity   = params["capacity"]    # CAD : capacity in CAD unit

    
    def set_params(self, df):
        self.name           = df["name"]
        self.display_name   = df["display_name"]
        self.CAPEX          = df["CAPEX"]
        self.FOM            = df["FOM"]
        self.VOM            = df["VOM"]
        self.lifetime       = df["lifetime"]
        self.capacity       = df["capacity"]

    def __str__(self) -> str:
        out  = "Techno: "       + self.name             + "\n"
        out += "CAPEX: "        + str(self.CAPEX)       + "\n"
        out += "FOM: "          + str(self.FOM)         + "\n"
        out += "VOM: "          + str(self.VOM)         + "\n"
        out += "lifetime: "     + str(self.lifetime)    + "\n"
        return out
    
    def get_annualized_cost(self, model):
        """
        return the annualized cost of the techno computed from the Stockholm Environmental Institue definition : (https://leap.sei.org/help/Expressions/AnnualizedCost.htm)
        """
        rate    = model.global_params["rate"]
        CRF     = rate/(1-(1+rate)**(-self.lifetime))
        return  self.CAPEX*CRF + self.FOM  #self.VOM*model.demand["OUT"]   TO BE MODIFIED FOR VOM
