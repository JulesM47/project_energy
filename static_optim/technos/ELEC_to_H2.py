import numpy as np
def ELEC_to_H2(techno):

    params = {"CAPEX": 0.1235,          #M€/MW      # Source: https://www.energypolicy.columbia.edu/demystifying-electrolyzer-production-costs/ and https://www.greensight.no/insights/electrolyser-capex-and-efficiency-how-should-it-be-measured 
              "FOM": 0.02 * 0.1235,     #M€/MW/y    
              "VOM": 0,                 #M€/MWh
              "lifetime": 10,
              "capacity": 100,          #kg_H2/day
              "capacity_unit": "kg_H2/day",
              "display_name": "Electrolyser"}          

    ELEC_to_H2 = techno(params, "ELEC_to_H2")

    efficiency = 50                     # [kWh/kg]
    ELEC_to_H2.data_tech.loc["ELEC", "in"]  = 100 * 365 * 50e-3    # [MWh_e/year]
    ELEC_to_H2.data_tech.loc["H2", "out"]   = 100 * 365         # [kg/year]

    return ELEC_to_H2
