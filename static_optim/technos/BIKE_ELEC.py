def BIKE_ELEC(techno):
    # Shift Project

    # 250W

    params = {"CAPEX": 0.0006,                      # [M€]              https://www.decathlon.be/fr/p/velo-de-ville-electrique-elops-900-e-cadre-bas/_/R-p-100398?mc=8605297&c=bleu                                              source : https://www.marketsandmarkets.com/Market-Reports/electric-bike-market-110827400.html
              "FOM": 0.0001,                        # [M€/y]                                                        source : https://bikelvr.com/bikes/e-bikes/maintenance-costs-for-an-electric-bike/
              "VOM": 0,                             # [M€]
              "lifetime": 7.5,                       # [years]                                                     source : https://discerningcyclist.com/how-long-do-electric-bikes-last/
              "capacity": 0.219,                    # [Mpassenger km]  passenger * km/h * h = 1 * 25 * 8760       source : https://www.welovecycling.com/wide/2022/01/20/what-you-need-to-know-before-riding-an-e-bike-in-europe/
              "capacity_unit": "Mpassenger . km",
              "land_use": 1.2}                      # [m²]                                                        source : https://www.dimensions.com/collection/bicycles-bikes

    BIKE_ELEC = techno(params, "BIKE_ELEC")
    annual_mobility = 1 * 10 * 7 * 52 #[pkm/year] 6km, 6 times a week
    load_factor = annual_mobility / (BIKE_ELEC.capacity * 1e6)  
    BIKE_ELEC.data_tech.loc["MPL", "out"] = load_factor * BIKE_ELEC.capacity
    BIKE_ELEC.data_tech.loc["ELEC", "in"] = (annual_mobility * 0.67e-3)/100    # [MWh/year] 0.67kWh/100km at 25km/h https://www.tandem.ch/blog/le-velo-electrique-est-il-un-objet-durable-resume

    return BIKE_ELEC