import numpy as np

def BIKE_ELEC(techno):
    # Shift Project

    # 250W

    params = {"CAPEX": 0.0006,                      # [M€]              https://www.decathlon.be/fr/p/velo-de-ville-electrique-elops-900-e-cadre-bas/_/R-p-100398?mc=8605297&c=bleu                                              source : https://www.marketsandmarkets.com/Market-Reports/electric-bike-market-110827400.html
              "FOM": 0.0001,                        # [M€/y]                                                        source : https://bikelvr.com/bikes/e-bikes/maintenance-costs-for-an-electric-bike/
              "VOM": 0,                             # [M€]
              "lifetime": 7.5,                       # [years]                                                     source : https://discerningcyclist.com/how-long-do-electric-bikes-last/
              "capacity": 0.219,                    # [Mpassenger km]  passenger * km/h * h = 1 * 25 * 8760       source : https://www.welovecycling.com/wide/2022/01/20/what-you-need-to-know-before-riding-an-e-bike-in-europe/
              "capacity_unit": "Mpassenger . km",
              "land_use": 1.2,
              "display_name": "E-bike"}                      # [m²]                                                        source : https://www.dimensions.com/collection/bicycles-bikes

    BIKE_ELEC = []
    islands = ["A", "B", "C"]
    distance_year = [15795, 4380, 1825] 
    MPL = list(np.array(distance_year) * 1e-6)               # Mpassenger * km

    for i in range(len(islands)):
        BIKE_ELEC.append(techno(params, "BIKE_ELEC_"+islands[i]))
        set_bike(islands[i], BIKE_ELEC[i], distance_year[i], MPL[i])
    return BIKE_ELEC

def set_bike(island, bike, distance_year, MPL):
    bike.data_tech.loc["MPL_"+island, "out"] = MPL
    bike.data_tech.loc["ELEC", "in"] = distance_year * 0.67e-3 / 100 # [MWh/year] 0.67kWh/100km
    bike.diff_islands = True
    bike.islands = island
