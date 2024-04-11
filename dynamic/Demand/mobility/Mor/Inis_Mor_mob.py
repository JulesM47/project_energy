import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import csv
import copy
import sys
sys.path.insert(0, '../')

import Tourism_population as tp


# Charger le fichier CSV
df = pd.read_csv("Inis_Mor_population_aged_5_years_and_over_by_time_leaving_home_to_travel_to_work,_school_or_college.csv")

# Supprimer les lignes avec des valeurs manquantes
df = df.dropna()

# Créer un dictionnaire pour stocker les valeurs de départ
departure_counts = {}

# Parcourir le dataframe et remplir le dictionnaire
for index, row in df.iterrows():
    time = row["Time Leaving Home"]
    value = int(row["VALUE"])
    # Si l'heure est avant 06:30
    if "Before" in time and "06:30" in time:
        time = "06:00"
    elif "Total" not in time and "After" not in time:
        # Si l'heure est de type 07:01 - 07:30, etc.
        if "-" in time:
            hour_start = int(time.split(":")[0])
            minute_start = int(time.split("-")[0].split(":")[1])
            if minute_start == 30:
                hour_start += 1
                minute_start = 0
            time = f"{hour_start:02d}:00"  # Prendre seulement l'heure de début
    if time in departure_counts:
        departure_counts[time] += value
    else:
        departure_counts[time] = value

# Supprimer les données "Not Stated"
departure_counts.pop("Not Stated", None)
# Supprimer les données "Total"
departure_counts.pop("Total", None)

# Répartir uniformément les personnes "Après 9h30" entre 9h et 12h
total_after_930 = departure_counts.get("After 09:30", 0)
if total_after_930 > 0:
    # Répartir uniformément entre 9h et 12h
    departure_counts["09:00"] = departure_counts.get("09:00", 0) + total_after_930 // 4 + total_after_930 % 4
    departure_counts["10:00"] = departure_counts.get("10:00", 0) + total_after_930 // 4
    departure_counts["11:00"] = departure_counts.get("11:00", 0) + total_after_930 // 4
    departure_counts["12:00"] = departure_counts.get("12:00", 0) + total_after_930 // 4
    
# Supprimer la clé "After 09:30"
departure_counts.pop("After 09:30", None)

# Définir les paramètres de la distribution gaussienne pour les retours
peak_hour = 17
std_deviation = 0.8

# Créer une distribution gaussienne centrée autour de l'heure de pointe
return_hours = np.arange(0, 24)
return_probabilities = np.exp(-0.5 * ((return_hours - peak_hour) / std_deviation) ** 2)
return_probabilities /= return_probabilities.sum()  # Normalisation

# Calculer les retours probables en fonction de la distribution
total_departures = sum(departure_counts.values())
return_counts = {f"{hour:02d}:00": int(total_departures * prob) for hour, prob in zip(return_hours, return_probabilities)}

# Ajuster les retours pour correspondre à la somme des départs
total_returns = sum(return_counts.values())
scaling_factor = total_departures / total_returns
for key in return_counts:
    return_counts[key] = int(return_counts[key] * scaling_factor)

# Ajouter les valeurs de retour au dictionnaire
for key, value in return_counts.items():
    departure_counts[key] = departure_counts.get(key, 0) + value

# Trier les dictionnaires par clé
departure_counts = dict(sorted(departure_counts.items()))

# Plot
plt.figure(figsize=(10, 6))
plt.plot(list(departure_counts.keys()), list(departure_counts.values()), label="Départ")
plt.xlabel("Heure de la journée")
plt.ylabel("Nombre de personnes")
plt.title("Répartition des départs et retours tout au long de la journée")
plt.xticks(rotation=45)
plt.legend()
plt.grid(True)
plt.tight_layout()
#plt.show()

# Charger le fichier CSV
df = pd.read_csv("Inis_Mor_population_aged_5_years_and_over_by_means_of_travel_to_work,_school_or_college.csv")

# Supprimer les lignes avec des valeurs manquantes
df = df.dropna()

# Filtrer les lignes pour enlever les catégories "Not stated" et "Total"
df_filtered = df[(df["Means of Travel"] != "Not stated") & (df["Means of Travel"] != "Total") & (df["Means of Travel"] != "Work mainly at or from home")]

# Sélectionner uniquement les lignes avec un total d'utilisateurs différent de zéro
df_filtered = df_filtered[df_filtered["Usually resident by means of travel to work, school, college or childcare (total) (Number)"] != 0]

# Sélectionner uniquement la dernière colonne "total"
total_users = df_filtered["Usually resident by means of travel to work, school, college or childcare (total) (Number)"]

# Sélectionner les moyens de transport correspondants
means_of_travel = df_filtered["Means of Travel"]

# Créer le graphe
plt.figure(figsize=(10, 6))
plt.bar(means_of_travel, total_users)
plt.xlabel("Means of Travel")
plt.ylabel("Total Users")
plt.title("Total Users by Means of Travel")
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
#plt.show()

# Calculer les proportions de chaque type de véhicule pour chaque heure de la journée
absolute_users_by_means = df_filtered.groupby("Means of Travel")["Usually resident by means of travel to work, school, college or childcare (total) (Number)"].sum()
proportion_users_by_means = absolute_users_by_means / absolute_users_by_means.sum()  # Calculer les proportions


# Créer le graphe
plt.figure(figsize=(10, 6))
for means_of_travel, proportion in proportion_users_by_means.items():
    # Initialiser une liste pour stocker les valeurs de distribution ajustées
    adjusted_distribution = []

    # Multiplier chaque valeur de la distribution des départs par la proportion correspondante
    for count in departure_counts.values():
        adjusted_distribution.append(count * proportion)

    # Plot
    plt.plot(list(departure_counts.keys()), adjusted_distribution, label=means_of_travel)

plt.xlabel("Heure de la journée")
plt.ylabel("Nombre d'usager par type de véhicule")
plt.title("Nombre d'usager par type de véhicule par heure de la journée")
plt.xticks(rotation=45)
plt.legend(loc="upper left")
plt.grid(True)
plt.tight_layout()
#plt.show()


# Charger le fichier CSV
df = pd.read_csv("Inis_Mor_population_aged_5_years_and_over_by_journey_time_to_work,_school_or_college.csv")

# Supprimer les lignes avec des valeurs manquantes
df = df.dropna()

df_filtered = df[(df["Journey Time"] != "Not stated") & (df["Journey Time"] != "Total")]

journey_time = df_filtered["Journey Time"]
users_time = df_filtered["VALUE"]
total_users_time = df_filtered["VALUE"].sum()


# Créer le graphe
plt.figure(figsize=(10, 6))
plt.bar(journey_time, users_time)
plt.xlabel("Journey Time")
plt.ylabel("Total Users")
plt.title("Total Users by Journey Time")
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
#plt.show()


# Source vitesse en fonction des moyen de trasport voir google maps pour chaque ile, valeur temps et vitesse à adapter aussi pour chaque ile
distance_dict = {"0 - 2 [km]" : 0, "2 - 10 [km]" : 0, "10 - 17 [km]" : 0}
for means_of_travel, proportion in proportion_users_by_means.items():
    for index, row in df_filtered.iterrows():
        time = row["Journey Time"]
        value = int(row["VALUE"])
        distance = 0
        if time == "Under 15 mins":
            time_hour = 10 / 60
            if means_of_travel == "On Foot":
                distance = time_hour * 4
                adjusted_proportion = proportion
            elif means_of_travel == "Bicycle":
                distance = time_hour * 17
                adjusted_proportion = proportion
            else:
                distance = time_hour * 34
                adjusted_proportion = proportion
        elif time == "1/4 hour - under 1/2 hour":
            time_hour =  22.5 / 60
            if means_of_travel == "On Foot":
                distance = time_hour * 4
                adjusted_proportion = proportion
            elif means_of_travel == "Bicycle":
                distance = time_hour * 17
                adjusted_proportion = proportion
            else:
                distance = time_hour * 34
                adjusted_proportion = proportion
        elif time == "1/2 hour - under 3/4 hour":
            time_hour = 37.5 / 60
            if means_of_travel == "On Foot":
                distance = time_hour * 4
                adjusted_proportion = proportion_users_by_means["On Foot"] / (proportion_users_by_means["On Foot"] + proportion_users_by_means["Bicycle"])
            elif means_of_travel == "Bicycle":
                distance = time_hour * 17
                adjusted_proportion = proportion_users_by_means["Bicycle"] / (proportion_users_by_means["On Foot"] + proportion_users_by_means["Bicycle"])
        elif time == "3/4 hour - under 1 hour":
            time_hour = 52.5 / 60
            if means_of_travel == "On Foot":
                adjusted_proportion = proportion_users_by_means["On Foot"] / (proportion_users_by_means["On Foot"] + proportion_users_by_means["Bicycle"])
                distance = time_hour * 4
            elif means_of_travel == "Bicycle":
                distance = time_hour * 17
                adjusted_proportion = proportion_users_by_means["Bicycle"] / (proportion_users_by_means["On Foot"] + proportion_users_by_means["Bicycle"])
        elif time == "1 hour - under 1 1/2 hours":
            time_hour = 75 / 60
            if means_of_travel == "On Foot":
                distance = time_hour * 3.5
                adjusted_proportion = 1
        elif time == "1 1/2 hours and over":
            time_hour = 100 / 60
            if means_of_travel == "On Foot":
                distance = time_hour * 3.5
                adjusted_proportion = 1
        else:
            print("PROBLEM: not in time")
        
        if 0 < distance <= 2:
            distance_dict["0 - 2 [km]"] += value * adjusted_proportion
        elif 2 < distance <= 10:
            distance_dict["2 - 10 [km]"] += value * adjusted_proportion
        elif 10 < distance <= 17:
            distance_dict["10 - 17 [km]"] += value * adjusted_proportion

for dist, occur in distance_dict.items():
    distance_dict[dist] = round(occur)
sum_occur_over_distances = sum(distance_dict.values())

matrice = []
rangeList = []
# Créer le graphe
plt.figure(figsize=(10, 6))
for dist, occur in distance_dict.items():
    # Initialiser une liste pour stocker les valeurs de distribution ajustées
    adjusted_distribution = []

    # Multiplier chaque valeur de la distribution des départs par la proportion correspondante
    for count in departure_counts.values():
        adjusted_distribution.append(count * occur / sum_occur_over_distances)

    matrice.append(adjusted_distribution)
    rangeList.append(dist)
    # Plot
    plt.plot(list(departure_counts.keys()), adjusted_distribution, label=dist)

plt.xlabel("Heure de la journée")
plt.ylabel("Nombre de départ par range de distance")
plt.title("Nombre de départ par range de distance par heure de la journée")
plt.xticks(rotation=45)
plt.legend(loc="upper left")
plt.grid(True)
plt.tight_layout()
#plt.show()


#########################
### write in csv file ###
#########################

# Sample data structured as rows
copy = copy.deepcopy(matrice)
for i in range(0, len(matrice)):
    for j in range(364):
        matrice[i].extend([x * tp.resident_scale_factor_lst[j] for x in copy[i]])


    title = 'Mor '+rangeList[i]
    matrice[i].insert(0, title)

# Convertir les nombres en chaînes de caractères
arrivance_lst_str = list(map(str, tp.arrivance_lst))
departure_lst_str = list(map(str, tp.departure_lst))

# Ajouter les listes en tant que nouvelles lignes
matrice.append(['Tourists Arrivance'] + arrivance_lst_str)
matrice.append(['Tourists Departure'] + departure_lst_str)

data_rows = matrice

# File path to write CSV data
file_path = 'Mobility_demand_tourist_Mor.csv'

# Transpose the data
data_columns = list(map(list, zip(*data_rows)))

# Writing transposed data to the CSV file
with open(file_path, 'w', newline='') as csvfile:
    csv_writer = csv.writer(csvfile)
    csv_writer.writerows(data_columns)


#######################
### end of csv file ###
#######################


sum_time_travel = 0

for index, row in df_filtered.iterrows():
    time = row["Journey Time"]
    value = int(row["VALUE"])
    if time == "Under 15 mins":
        sum_time_travel += 10 * value
    elif time == "1/4 hour - under 1/2 hour":
        sum_time_travel += 22.5 * value
    elif time == "1/2 hour - under 3/4 hour":
        sum_time_travel += 37.5 * value
    elif time == "3/4 hour - under 1 hour":
        sum_time_travel += 52.5 * value
    elif time == "1 hour - under 1 1/2 hours":
        sum_time_travel += 75 * value
    elif time == "1 1/2 hours and over":
        sum_time_travel += 100 * value
    else:
        print("PROBLEM: not in time")

sum_time_travel *= 2 # prendre en compte le matin et le soir

sum_time_travel_hour = sum_time_travel/60

mean_time_travel = sum_time_travel_hour / total_users_time

proportion_engine = 0 #propostion de la mobilité qui est motorisée

mobility_tot = [0 for i in range(len(list(departure_counts.keys())))]

# Créer le graphe
plt.figure(figsize=(10, 6))
for means_of_travel, proportion in proportion_users_by_means.items():
    if means_of_travel not in ["On Foot", "Bicycle"]:
        proportion_engine += proportion

    mobility_val = 0

    if means_of_travel not in ["On Foot", "Bicycle"]:
        mobility_val = 40 * mean_time_travel * proportion

    # Initialiser une liste pour stocker les valeurs de distribution ajustées
    adjusted_distribution = []

    # Multiplier chaque valeur de la distribution des départs par la proportion correspondante
    for count in departure_counts.values():
        adjusted_distribution.append(count * mobility_val)

    for i in range(len(adjusted_distribution)):
        mobility_tot[i] += adjusted_distribution[i]

    # # Plot
    # plt.plot(list(departure_counts.keys()), adjusted_distribution, label=means_of_travel)
        
plt.plot(list(departure_counts.keys()), mobility_tot)
plt.xlabel("Heure de la journée")
plt.ylabel("Passager-km (motorised mobility)")
plt.title("Passager-km par heure de la journée")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()

