import pandas as pd

class techno():
    """
    A class storing all data related to a technology. It could represent a PV, a WT, an HP but also a car, a battery etc...
    """
    def __init__(self, params, name) -> None: 
        self.name = name
        self.data_tech = pd.DataFrame(columns=["index", "in", "out", "unit"])
        self.data_tech["index"]=["ELEC",    "LTH",      "HTH",      "MPL_A", "MPL_B", "MPL_C", "MPS",   "MGL_A", "MGL_B", "MGL_C", "MGS",   "H2", "CH4"    ]
        self.data_tech["unit"]= ["MWh_e",   "MWh_th",   "MWh_th",   "Mp-km", "Mp-km", "Mp-km", "Mp-km", "Mt-km", "Mt-km", "Mt-km", "Mt-km", "kg", "MWh_CH4"]
        self.data_tech.set_index("index", inplace=True)
        self.data_tech.fillna(0.0, inplace=True)  
        
        # self.waste_conso = pd.DataFrame(columns=["index", "in"])
        # self.waste_conso["index"] = ["Food Waste", "Paper/cardboard"]
        # self.waste_conso.set_index("index", inplace=True)
        # self.waste_conso.fillna(0.0, inplace=True)

        self.diff_islands = False
        self.CAPEX      = params["CAPEX"]       #M€/MW      - nominal investement comprising the cost of the equipment, installation/development, grid connection, rent of land, compensation etc...
        self.VOM        = params["VOM"]         #M€/MWh     - variable operation and maintenance costs
        self.FOM        = params["FOM"]         #M€/MW/year - yearly fixed operation and maintenance costs
        self.lifetime   = params["lifetime"]    #years      - lifetime of the technology
        self.capacity   = params["capacity"]    #carrier unit - nominal capacity of the technology
        self.capacity_unit = params["capacity_unit"]
        self.rate       = 0.07                  #default cost of capital or return on investment
        self.annualized_cost = self.get_annualized_cost()    #M€/year/carrier unit - annualized cost of the technology
        self.land_use = params.get("land_use",0)             #m²         - land susrface used by the techno
        self.other_params = {}  #a dictionnary containing all other parameters that could be useful for the techno

    def __str__(self) -> str:
        out  = "Techno: "       + self.name             + "\n"
        out += "CAPEX: "        + str(self.CAPEX)       + "\n"
        out += "FOM: "          + str(self.FOM)         + "\n"
        out += "VOM: "          + str(self.VOM)         + "\n"
        out += "lifetime: "     + str(self.lifetime)    + "\n"
        out += "data_tech: \n"  + str(self.data_tech)   + "\n"
        return out
    
    def get_annualized_cost(self):
        """
        PRE : takes a techno object
        POST: return the annualized cost of the techno computed from the Stockholm Environmental Institue definition : (https://leap.sei.org/help/Expressions/AnnualizedCost.htm)
        """
        CRF = self.rate/(1-(1+self.rate)**(-self.lifetime))
        a =  self.CAPEX*CRF + self.FOM + self.VOM*self.data_tech["out"].sum()
        print("Annualized cost of {} : {}".format(self.name, a))
        return a