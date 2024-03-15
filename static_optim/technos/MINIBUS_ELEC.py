def MINIBUS_ELEC(techno) :
    # Shift Project

    # voir shift project --> Bus urbain élec

    params = {"CAPEX": 0.043,        # M€/bus
              "FOM": 0.04 * 0.043,          # M€/year*bus       4% du CAPEX
              "VOM": 0,
              "lifetime": 15,           # default
              "capacity": 28.032,       # Mpassenger * km/h * h = Mpassenger * mean speed * hour in 1 year = 80 * 40 * 8760
              "capacity_unit": "Mpassenger . km",
              "land_use" : 10,
              "display_name": "E-minibus"}      # m²

    MINIBUS_ELEC = techno(params, "MINIBUS_ELEC")

    distance_year = 15795
    MINIBUS_ELEC.data_tech.loc["MPL_A", "out"] = 0.170586 # see excel
    MINIBUS_ELEC.data_tech.loc["ELEC", "in"] = distance_year * 0.26 / 1000  # MWh/year     (km / year) * 0.26 kWh/km / 1000 [MWh/year]

    return MINIBUS_ELEC