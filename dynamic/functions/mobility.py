import pandas as pd 
import numpy as np 

def get_departure_arrivals(model, CAD):
    tot_mobility = pd.read_csv(f"data/Demand_{CAD}.csv")[:][:model.T]
    final_departure_time = 14 # Supposing that no one will leave after 2pm

    # Séparer les colonnes "Tourists" des autres
    tourists_cols = [col for col in tot_mobility.columns if 'Tourists' in col]
    other_cols = [col for col in tot_mobility.columns if col not in tourists_cols]

    # Appliquer la fonction seulement sur les colonnes autres que "Tourists"
    departures = tot_mobility[other_cols].apply(lambda x: x if x.name%24<final_departure_time else 0, axis=1)
    arrivals = tot_mobility[other_cols] - departures

    # Ajouter les colonnes "Tourists" aux départs et arrivées appropriés
    for tourists_col in tourists_cols:
        if 'Arrivance' in tourists_col:
            departures = pd.concat([departures, tot_mobility[tourists_col]], axis=1)
        if 'Departure' in tourists_cols:
            arrivals = pd.concat([arrivals, tot_mobility[tourists_col]], axis=1)


    model.demand[CAD]["departures"] = departures
    model.demand[CAD]["arrivals"] = arrivals

def create_mobility_mix(model):
    compute_number_of_passengers(model, "MPL")
    compute_number_of_kilometers(model, "MPL")
    create_arrival_departure(model)

def compute_number_of_passengers(model, CAD):
    """ Creates a dataframe n_passengers with the number of passengers for each mobility type """   

    ### Finding the day with the most passengers ###
    departures = model.demand[CAD]["departures"]
    # sum each 24 lines of the departures dataframe to get the number of passengers per day
    sum_departures = departures.groupby(departures.index//24).sum()
    # find the idx of the row with the max sum to get the day with the most passengers
    idx_max = sum_departures.sum(axis=1).idxmax()
    departures_max = pd.DataFrame(sum_departures.iloc[idx_max]).transpose()
    departures_max.reset_index(inplace=True, drop=True)
    departures_max.index = ["n_passengers"]

    ### Compute the number of passengers for each mobility type ###
    mobility_on_islands = pd.DataFrame(columns=model.islands, index=list(model.mobility_types.keys()), data=0)
    for column_name in departures_max.columns:
        if "Tourists" not in column_name:
            island, rng_str = column_name.split(";")
            mobility_on_islands.loc[:, island] += departures_max[column_name]["n_passengers"] * model.demand[CAD]["mix"].loc[rng_str, :]
        else: # Tourists
            island = "Mor"   # hypothesis: only tourists on Mor
            mobility_on_islands.loc[:, island] += departures_max[column_name]["n_passengers"] * model.demand[CAD]["mix"].loc["tourists", :]
    
    model.n_passengers = mobility_on_islands.sum(axis=1)
    model.n_passenger_per_type = {"car" : 1.4, "bike": 1, "bus": 15, "foot": 1}

    ### Compute the number of vehicles ###
    model.n_vehicles = model.n_passengers.copy()
    for mobility_type in model.mobility_types.keys():
        model.n_vehicles[mobility_type] = model.n_passengers[mobility_type] / model.n_passenger_per_type[mobility_type]

 
def compute_number_of_kilometers(model, CAD):

    km_per_hour = pd.DataFrame(columns=list(model.mobility_types.keys()), index=list(range(model.T)), data=0)
    mob_mix = model.demand[CAD]["mix"]

    ### Compute the number of kilometers per hour for each mobility type, based on the number of trips (arrivals+departures) ###
    n_trips = pd.DataFrame.add(model.demand[CAD]["departures"],model.demand[CAD]["arrivals"], fill_value=0)
    for column_name in n_trips.columns:
        for mob_type in model.mobility_types.keys():

            if "Tourists" not in column_name:
                island, rng_str = column_name.split(";")
                rng = rng_str.split("-")
                rng = (int(rng[0]) + int(rng[1]) )/2
                km_per_hour[mob_type] += n_trips[column_name] / model.n_passenger_per_type[mob_type] * mob_mix.loc[ rng_str, mob_type] * rng /model.n_vehicles[mob_type]   # n_vehicles * n_kils  
            
            else:
                _, rng_str = column_name.split(";")
                rng = int(rng_str)
                km_per_hour[mob_type] += n_trips[column_name] / model.n_passenger_per_type[mob_type] * rng * mob_mix.loc["tourists", mob_type] /model.n_vehicles[mob_type] 
    
    ### Compute the km per day ###
    model.km_per_day_and_vehicle = km_per_hour.groupby(km_per_hour.index//24).sum()

def create_arrival_departure(model):
    departure = model.departure_time
    arrival   = model.arrival_time
    charge_availability         = np.array([1 if t < departure or t>=arrival else 0 for t in range(24)]) #superior or equal because batt need to be able to discharge at arrival 
    nb_hours_used               = arrival-departure
    unavailable_charge_hours    = np.zeros(nb_hours_used*model.D)
    for d in range(model.D):
        unavailable_charge_hours[d*nb_hours_used:(d+1)*nb_hours_used] = np.arange(d*24+departure, d*24+arrival)
    model.unavailable_charge_hours = unavailable_charge_hours
    model.charge_availability   = np.array([charge_availability for _ in range(365)]).flatten()[0:model.T]
