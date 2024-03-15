def MOTO_ELEC(techno):
    # Shift Project

    params = {"CAPEX": 0.015,            # M€/MW
              "FOM": 0.0006,               # M€/MW/y     4% du CAPEX
              "VOM": 0,                   # M€/MWh
              "lifetime": 10,            # years            source : https://www.motorbikespace.com/what-is-the-lifespan-of-an-electric-motorcycle/
              "capacity": 0.7008,            # Mpassenger * km            passenger * km/h * h = 2 * 40 * 8760
              "capacity_unit": "Mpassenger . km",
              "land_use": 2,
              "display_name": "E-moto"}            # m²
    MOTO_ELEC = techno(params, "MOTO_ELEC")

    load_factor = 0.2 # au pif

    MOTO_ELEC.data_tech.loc["MPL", "out"] = load_factor * MOTO_ELEC.capacity
    MOTO_ELEC.data_tech.loc["ELEC", "in"] = 0.21216   # MWh/year  = 8.5 kWh/100km * 2496 km/year

    return MOTO_ELEC