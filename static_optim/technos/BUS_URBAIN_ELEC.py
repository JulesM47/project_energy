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

    load_factor = 0.2  # doit être un peu plus petit que BUS_ELEC
    BUS_URBAIN_ELEC.data_tech.loc["MPL", "out"] = load_factor * BUS_URBAIN_ELEC.capacity
    BUS_URBAIN_ELEC.data_tech.loc["ELEC", "in"] = 72   # MWh/year     MW = 120 kWh/100km * 60000 km/year

    return BUS_URBAIN_ELEC