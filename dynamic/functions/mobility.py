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
    if 'Tourists Arrivance' in tourists_cols:
        departures = pd.concat([departures, tot_mobility['Tourists Arrivance']], axis=1)
    if 'Tourists Departure' in tourists_cols:
        arrivals = pd.concat([arrivals, tot_mobility['Tourists Departure']], axis=1)


    model.demand[CAD]["departures"] = departures
    model.demand[CAD]["arrivals"] = arrivals

def create_mobility_mix(model):
    compute_number_of_passengers(model, "MPL")
    create_arrival_departure(model)

def compute_number_of_passengers(model, CAD):
    """ Creates a dataframe n_passengers with the number of passengers for each mobility type """   

    departures = model.demand[CAD]["departures"]
    # sum each 24 lines of the departures dataframe
    sum_departures = departures.groupby(departures.index//24).sum()
    # find the idx of the row with the max sum
    idx_max = sum_departures.sum(axis=1).idxmax()
    # take the first rwo of the sum_departures dataframe and put it in a dataframe
    departures_max = pd.DataFrame(sum_departures.iloc[idx_max]).transpose()
   
    n_passengers_islands = pd.DataFrame(columns=model.islands, index=list(model.mobility_types.keys()), data=0)

    for column_name in departures_max.columns:
        if "Tourists" not in column_name:
            island, range = column_name.split(";")
            n_passengers_islands.loc[:, island] += departures_max[column_name][0] * model.demand[CAD]["mix"].loc[range, :]
        else:
            continue # !!! À modif to consider the tourists of one and two days !!!
    
    model.n_passengers = n_passengers_islands.sum(axis=1)
    print(n_passengers_islands)
    print("-----------------------")
    print(model.n_passengers)
 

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
