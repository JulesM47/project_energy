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
    departures_max.reset_index(inplace=True, drop=True)

    kilometers = [(0+2)/2, (2+10)/2, (10+17)/2, (0+2)/2, 3, 1, 3, 20]
    departures_max.loc[1] = kilometers
    departures_max.index = ["n_passengers", "kilometers"]

    print(departures_max)
    mobility_on_islands = pd.DataFrame(columns=["p on " + island for island in model.islands] + ["km on " + island for island in model.islands], index=list(model.mobility_types.keys()), data=0)

    for column_name in departures_max.columns:
        if "Tourists" not in column_name:
            island, range = column_name.split(";")
            mobility_on_islands.loc[:, "p on " + island] += departures_max[column_name]["n_passengers"] * model.demand[CAD]["mix"].loc[range, :]
            mobility_on_islands.loc[:, "km on " + island] += departures_max[column_name]["n_passengers"] * departures_max[column_name]["kilometers"] * model.demand[CAD]["mix"].loc[range, :]

        else: # Tourists
            island = "Mor"   # hypothesis: only tourists on Mor
            mobility_on_islands.loc[:, "p on " + island] += departures_max[column_name]["n_passengers"] * model.demand[CAD]["mix"].loc["tourists", :]
            mobility_on_islands.loc[:, "km on " + island] += departures_max[column_name]["kilometers"] * model.demand[CAD]["mix"].loc["tourists", :]
    
    # sum the first three columns of the dataframe but not the last three
    model.n_passengers = mobility_on_islands.iloc[:, 0:3].sum(axis=1)
    model.n_kils       = mobility_on_islands.iloc[:, 3:6].sum(axis=1)

    n_passenger_per_type = {"car" : 1.4, "bike": 1, "bus": 15, "foot": 1}

    model.n_vehicles = model.n_passengers.copy()
    for mobility_type in model.mobility_types.keys():
        model.n_vehicles[mobility_type] = model.n_passengers[mobility_type] / n_passenger_per_type[mobility_type]

    model.average_km_per_vehicle = model.n_kils / model.n_passengers

    print(mobility_on_islands)
    print("-----------------------")
    print(model.n_passengers)
    print(model.n_vehicles)
    print(model.n_kils)
    print(model.average_km_per_vehicle)
 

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
