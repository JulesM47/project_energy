import numpy as np
import pandas as pd
def WT(techno):


    params = {"CAPEX": 1.040,       #M€/MW      
              "FOM": 0.0126,        #M€/MW/y    
              "VOM": 0.00000135,    #M€/MWh
              "lifetime": 30,
              "capacity": 1,        #MW_e 
              "capacity_unit": "MW_e",
              "display_name": "WT"}          
    WT = techno(params, "WT")
    load_factor = 0.4811
    
    WT.data_tech.loc["ELEC", "out"] = WT.capacity * load_factor * 8760

    return WT 

