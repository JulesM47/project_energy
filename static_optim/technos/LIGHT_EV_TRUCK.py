
def LIGHT_EV_TRUCK(techno):
    #Ford e-transit midroof
    #[1] https://www.drive.com.au/news/2023-ford-e-transit-price-and-specs/
    #[2] https://www.laneford.com.au/news/all-electric-ford-e-transit-leads-the-charge-providing-more-choice-for-business-owners/
    #[3] https://www.ford.com/commercial-trucks/e-transit/models/cargo-van/
    #[4] energyscope


    range_truck = (230+307)/2         #km mean from[2]
    payload = 1.611             #t  [2]
    battery_capacity = 0.0680   #MWh [3]
    average_speed    = 50       #km/h supposedf

    MWh_per_km = battery_capacity/range_truck # [3]

    params = {"CAPEX": 0.07,        #M€        [1]
              "VOM": 0,
              "FOM": 0.07*0.03,     #capex * ratio from energyscope
              "lifetime": 15,       #[4]
              "capacity": payload*8760*average_speed/1e6,    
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
