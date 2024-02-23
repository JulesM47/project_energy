import pandas as pd

class techno():
    def __init__(self, params, name) -> None: 
        self.name = name
            
        self.data_tech = pd.DataFrame(columns=["index", "elec [MWh_e]", "LTH [MWh_th]", "HTH [MWh_th]", "MP", "MG"])
        self.data_tech["index"]=["in", "out"]

        self.CAPEX = params["CAPEX"]
        self.OPEX = params["OPEX"]
        self.lifetime = params["lifetime"]
