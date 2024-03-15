import numpy as np
def BOAT_H2(techno):

    params = {"CAPEX": 1.72,    # M€/MW      Source:Hydrogen for Maritime Applications (national gov of usa) https://publications.anl.gov/anlpubs/2022/12/177667.pdf
              "FOM": 0.016,     # M€/MW/y     0.04 (€ / passenger) * 410,410 (passenger)
              "VOM": 0,         # M€/MWh         
              "lifetime": 20,   # years
              "capacity": 6.72, # Mpassenger * km        # Passenger mobility between the islands (covered entirely by one boat)
              "capacity_unit": "Mpassenger . km",
              "display_name": "H2 boat"}    

    BOAT_H2 = techno(params, "BOAT_H2")

    # 1102 kg for 2400.192 km (per week) -> 0.45913 kg H2 per km (Source: Hydrogen for Maritime Applications)
    # 104km per day -> 37 960km per year    # Demand
    BOAT_H2.data_tech.loc["H2", "in"] = 0.45913 * 37960 # [kg_H2/year]
    BOAT_H2.data_tech.loc["MPS", "out"] = BOAT_H2.capacity
    BOAT_H2.data_tech.loc["MGS", "out"] = 0.192 #hardcoder, à modif

    return BOAT_H2

