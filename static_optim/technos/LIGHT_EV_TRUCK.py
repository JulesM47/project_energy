
def LIGHT_EV_TRUCK(techno):
    #Ford e-transit midroof
    #[1] https://www.drive.com.au/news/2023-ford-e-transit-price-and-specs/
    #[2] https://www.laneford.com.au/news/all-electric-ford-e-transit-leads-the-charge-providing-more-choice-for-business-owners/
    #[3] https://www.ford.com/commercial-trucks/e-transit/models/cargo-van/
    #[4] energyscope


    range = (230+307)/2         #km mean from[2]
    payload = 1.611             #t  [2]
    battery_capacity = 0.0680   #MWh [3]
    average_speed    = 50       #km/h supposedf

    params = {"CAPEX": 0.07,        #M€        [1]
              "VOM": 0,
              "FOM": 0.07*0.03,     #capex * ratio from energyscope
              "lifetime": 15,       #[4]
              "capacity": payload*8760*average_speed/1e6,    
              "capacity_unit": "Mt-km"}        
    
    LIGHT_EV_TRUCK = techno(params, "LIGHT_EV_TRUCK")
    load_factor = 0.23 # 5/7 days 8h/day   
    LIGHT_EV_TRUCK.other_params["battery_capacity"] = battery_capacity
    LIGHT_EV_TRUCK.other_params["range"] = range
    LIGHT_EV_TRUCK.other_params["payload"] = payload

    LIGHT_EV_TRUCK.data_tech.loc["MGL", "out"]  = load_factor * LIGHT_EV_TRUCK.capacity
    LIGHT_EV_TRUCK.data_tech.loc["ELEC", "in"] = 8760*average_speed/range*load_factor*battery_capacity #h * km/h / km * load_factor * MWh
    return LIGHT_EV_TRUCK   