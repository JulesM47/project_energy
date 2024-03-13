def BUS_URBAIN_ELEC(techno) :
    # Shift Project

    # voir shift project --> Bus urbain élec

    params = {"CAPEX": 0.5,        # M€/bus
              "FOM": 0.02,          # M€/year*bus       4% du CAPEX
              "VOM": 0,
              "lifetime": 15,           # energyscope.xlsx
              "capacity": 28.032,       # Mpassenger * km/h * h = Mpassenger * mean speed * hour in 1 year = 80 * 40 * 8760
              "capacity_unit": "Mpassenger . km",
              "land_use" : 31}      # m²

    BUS_URBAIN_ELEC = techno(params, "BUS_URBAIN_ELEC")

    distance_year = 15795
    BUS_URBAIN_ELEC.data_tech.loc["MPL_A", "out"] = 0.170586 # see excel
    BUS_URBAIN_ELEC.data_tech.loc["ELEC", "in"] = distance_year * 1.2 / 1000  # MWh/year     (km / year) * 1.2 kWh/km / 1000 [MWh/year]

    return BUS_URBAIN_ELEC