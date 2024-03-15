def CAR_GNV(techno):
    # Shift Project

    #creating a Battery Electric Vehicle
    
    #- small electric car of 5 seats + recharging station
    params = {"CAPEX": 0.023,       # [M€]  
              "FOM": 9.2e-4,        # [M€/y]  
              "VOM": 0,             # no good data finding 
              "lifetime": 15,       # [years] 
              "capacity": 1.752,    # [Mpassenger km] (using 40 km/h as average speed because "A road network exists on each of the islands, and a speed limit of 50 km/h (31 mph) applies" and 8760h in a year)
              "capacity_unit": "Mpassenger . km",
              "land_use": 8,
              "display_name": "GNV car"}        # [m^2]
    
    CAR_GNV = []
    islands = ["A", "B", "C"]
    distance_year = [15795, 4380, 1825] # see excel
    MPL = [0.006132, 0.002555, 0.001533]

    for i in range(len(islands)):
        CAR_GNV.append(techno(params, "CAR_GNV_"+islands[i]))
        set_car(CAR_GNV[i], islands[i], distance_year[i], MPL[i])

    return CAR_GNV

def set_car(car, island, distance_year, MPL):
    car.data_tech.loc["MPL_"+island, "out"] = MPL
    car.data_tech.loc["CH4", "in"] = distance_year * 7.6e-4 # [MWh/year]
    car.diff_islands = True
    car.islands = island
