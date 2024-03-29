import pandas as pd 
import numpy as np 

def create_mobility_mix(model):
    #generate a dataframe with the mobility mix for cars, buses, trucks, bikes, pedestrians
    mobility_mix = pd.DataFrame()
    for mobility_techno_name in model.mobility_names:
        mobility_mix[mobility_techno_name] = np.random.rand(model.T)
    model.mobility_mix = mobility_mix
    create_arrival_departure(model)

def create_arrival_departure(model):
    departure = model.global_params["departure_time"]
    arrival   = model.global_params["arrival_time"]

    charge_availability         = np.array([1 if t < departure or t>=arrival else 0 for t in range(24)]) #superior or equal because batt need to be able to discharge at arrival 
    model.charge_availability   = np.array([charge_availability for _ in range(365)]).flatten()[0:model.T]
    
    departure_array         = np.array([1 if t == departure else 0 for t in range(24)])
    model.departure_array   = np.array([departure_array for _ in range(365)]).flatten()[0:model.T]

    # #shift departure array by 1 to the right
    # model.departure_array_t_plus_1 = np.roll(model.departure_array,1)
    
    return_array            = np.array([1 if t == arrival else 0 for t in range(24)])
    model.return_array      = np.array([return_array for _ in range(365)]).flatten()[0:model.T]

