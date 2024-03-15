import numpy as np

def H2_IND_BOILER(techno):

    params = {"CAPEX": 0.12,    #MWth€/MW      - Source : [1] “TECHNOLOGY FACTSHEET.” Available: https://energy.nl/wp-content/uploads/h2industrialboiler_28092020_upd-7.pdf
              "FOM": 0.0043,    #MWth€/MW/y    
              "VOM": 0,         #MWth€/MWh
              "lifetime": 25,
              "capacity": 1,    #MWth
              "capacity_unit": "MW_th",
              "display_name": "H2 boiler"}    

    H2_HHV = 0.0394             #MWh/kg - https://www.engineeringtoolbox.com/fuels-higher-calorific-values-d_169.html
    H2_to_HHT = 0.85            #[1] - efficiency of the boiler
    H2_IND_BOILER = techno(params, "H2_IND_BOILER")   

    H2_IND_BOILER.data_tech.loc["HTH", "out"] = np.sum(365*5*8/7)*H2_IND_BOILER.capacity                    #MWh/year - industry running 365 days * 5/7 days a week * 8 hours a day
    H2_IND_BOILER.data_tech.loc["H2", "in"] = H2_IND_BOILER.data_tech.loc["HTH", "out"]/H2_to_HHT/H2_HHV    #kg/year

    return H2_IND_BOILER

