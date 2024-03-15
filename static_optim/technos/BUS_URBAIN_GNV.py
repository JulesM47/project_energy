def BUS_URBAIN_GNV(techno) :
    # Shift Project

    # voir shift project --> Bus urbain élec

    params = {"CAPEX": 0.3,         # M€/bus
              "FOM": 0.012,         # M€/year*bus       4% du CAPEX
              "VOM": 0,
              "lifetime": 15,       # energyscope.xlsx
              "capacity": 38.544,   # Mpassenger * km/h * h = Mpassenger * mean speed * hour in 1 year = 110 * 40 * 8760
              "capacity_unit": "Mpassenger . km",
              "land_use" : 38,
              "display_name": "GNV bus"}      # m²

    BUS_URBAIN_GNV = techno(params, "BUS_URBAIN_GNV")

    distance_year = 15795
    BUS_URBAIN_GNV.data_tech.loc["MPL_A", "out"] = 0.170586 # see excel
    BUS_URBAIN_GNV.data_tech.loc["CH4", "in"] = distance_year * 4.7e-3  # [MWh_CH4/year]

    return BUS_URBAIN_GNV