import pandas as pd

class techno():
    def __init__(self, params, name) -> None: 
        self.name = name
            
        self.data_tech = pd.DataFrame(columns=["index", "in", "out"])
        self.data_tech["index"]=["elec [MWh_e]", "LTH [MWh_th]", "HTH [MWh_th]", "MP", "MG"]
        self.data_tech.set_index("index", inplace=True)

        self.CAPEX = params["CAPEX"]
        self.OPEX = params["OPEX"]
        self.lifetime = params["lifetime"]

    def __str__(self) -> str:
        out = "Techno: " + self.name + "\n"
        out += "CAPEX: " + str(self.CAPEX) + "\n"
        out += "OPEX: " + str(self.OPEX) + "\n"
        out += "lifetime: " + str(self.lifetime) + "\n"
        out += "data_tech: \n" + str(self.data_tech) + "\n"
        return out