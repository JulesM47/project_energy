import numpy as np
def PV(techno):

    params = {"CAPEX": 0.38,    #M€/MW      - Source : berger et al. 2021 original data from ens.dk
              "FOM": 0.00725,   #M€/MW/y    
              "VOM": 0,         #M€/MWh
              "lifetime": 25,
              "capacity": 1,    #MW_e
              "capacity_unit": "MW_e",
              "display_name": "PV"}    


    PV = techno(params, "PV")
    load_factor = np.full(8760,0.1118)        # Source : computation from europa.eu PVGIS tmy 
    PV.data_tech.loc["ELEC", "out"] = np.sum(load_factor)*PV.capacity    #MWh per year

    return PV

