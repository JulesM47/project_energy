import numpy as np
def PV(techno, model):
    name    = "PV"
    tech_df = model.df[model.df["name"] == name]

    params = {"CAPEX": 0.38,    #M€/MW      - Source : berger et al. 2021 original data from ens.dk
              "FOM": 0.00725,   #M€/MW/y    
              "VOM": 0,         #M€/MWh
              "lifetime": 25,
              "capacity": {"ELEC" :1}, 
              "display_name": "PV"}    
    


    PV = techno(params, name, model, tech_df)
    # load_factor = np.full(8760,0.1118)        # Source : computation from europa.eu PVGIS tmy 
    # PV.data_tech.loc["ELEC", "out"] = np.sum(load_factor)*PV.capacity    #MWh per year

    return PV

