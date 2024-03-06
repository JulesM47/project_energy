def BIKE_ELEC(techno):

    # 250W

    params = {"CAPEX": 0.002,                       # [M€]                                                        source : https://www.marketsandmarkets.com/Market-Reports/electric-bike-market-110827400.html
              "FOM": 0.00045,                       # [M€]                                                        source : https://bikelvr.com/bikes/e-bikes/maintenance-costs-for-an-electric-bike/
              "VOM": 0,                             # [M€]
              "lifetime": 4,                        # [years]                                                     source : https://bikelvr.com/bikes/e-bikes/maintenance-costs-for-an-electric-bike/#ebike-lifespan-and-replacement-parts
              "capacity": 0.219,                    # [Mpassenger km]  passenger * km/h * h = 1 * 25 * 8760       source : https://www.welovecycling.com/wide/2022/01/20/what-you-need-to-know-before-riding-an-e-bike-in-europe/
              "capacity_unit": "Mpassenger . km",
              "land_use": 0.869188}                 # [m²]                                                        source : https://www.dimensions.com/collection/bicycles-bikes

    BIKE_ELEC = techno(params, "BIKE_ELEC")
    load_factor = 0.1
    BIKE_ELEC.data_tech.loc["MP", "out"] = load_factor * BIKE_ELEC.capacity
    BIKE_ELEC.data_tech.loc["ELEC", "in"] = 0.1095        # [MW/year] (0.25kW/h * 10950 km/year) / 25km/h         6km, 5 times a week

    return BIKE_ELEC