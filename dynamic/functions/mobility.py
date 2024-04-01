import pandas as pd 
import numpy as np 

def create_mobility_mix(model):
    create_arrival_departure(model)

def create_arrival_departure(model):
    departure = model.global_params["departure_time"]
    arrival   = model.global_params["arrival_time"]
    charge_availability         = np.array([1 if t < departure or t>=arrival else 0 for t in range(24)]) #superior or equal because batt need to be able to discharge at arrival 
    nb_hours_used               = arrival-departure
    unavailable_charge_hours    = np.zeros(nb_hours_used*model.D)
    for d in range(model.D):
        unavailable_charge_hours[d*nb_hours_used:(d+1)*nb_hours_used] = np.arange(d*24+departure, d*24+arrival)
    model.unavailable_charge_hours = unavailable_charge_hours
    model.charge_availability   = np.array([charge_availability for _ in range(365)]).flatten()[0:model.T]
