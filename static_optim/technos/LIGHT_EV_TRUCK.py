
def LIGHT_EV_TRUCK(techno):

    #VUL elec from shift project
    range_truck = 200            
    payload = 3.6-1.49          #max 3.6t total
    battery_capacity = 42       #kWh
    consumption      = 21       #kWh/100km
    average_speed    = 50       #km/h supposed
    MWh_per_km       = (consumption/100) /1000

    params = {"CAPEX": 0.0027,        #M€        
              "VOM": 0,
              "FOM": 0.0027*0.03,     
              "lifetime": 15,       #[4] 
              "capacity": payload*average_speed/1e6*0.5,    
              "capacity_unit": "Mt-km"}        
    

    LIGHT_EV_TRUCK = []
    islands = ["A", "B", "C"]
    distance_year = [11680, 3285, 2190] # see excel
    MGL = [0.009344, 0.002628, 0.001752]

    for i in range(len(islands)):
        LIGHT_EV_TRUCK.append(techno(params, "LIGHT_EV_TRUCK_"+islands[i]))
        set_truck(LIGHT_EV_TRUCK[i], islands[i], distance_year[i], MGL[i], MWh_per_km)

    return LIGHT_EV_TRUCK   


def set_truck(truck, island, distance_year, MGL, MWh_per_km):
    truck.data_tech.loc["MGL_"+island, "out"] = MGL
    truck.data_tech.loc["ELEC", "in"] = distance_year * MWh_per_km 
    truck.diff_islands = True
