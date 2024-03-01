import numpy as np
import pandas as pd
def WT(techno):


    params = {"CAPEX": 1.040,       #M€/MW      
              "FOM": 0.0126,        #M€/MW/y    
              "VOM": 0.00000135,    #M€/MWh
              "lifetime": 30,
              "capacity": 3}        #MW     
    WT = techno(params, "WT")
    load_factor = np.full(8760,0.4811)
    
    WT.data_tech.loc["ELEC", "out"] = WT.capacity * load_factor    #i think it's not really logical to apply a load factor on a power

    return WT 

