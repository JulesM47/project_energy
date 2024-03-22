import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Charger le fichier CSV
df = pd.read_csv("population_aged_5_years_and_over_by_time_leaving_home_to_travel_to_work,_school_or_college_067110003.csv")

# Supprimer les lignes avec des valeurs manquantes
df = df.dropna()

# Créer un dictionnaire pour stocker les valeurs de départ
departure_counts = {}

# Parcourir le dataframe et remplir le dictionnaire
for index, row in df.iterrows():
    time = row["Time Leaving Home"]
    value = int(row["VALUE"])
    if "Before" in time:
        if "06:30" in time:
            time = "06:00 - 06:30"
        departure_counts[time] = value
    elif "Total" not in time:
        departure_counts[time] = value

# Supprimer les données "Not Stated"
departure_counts.pop("Not Stated", None)

# Répartir uniformément les personnes "Après 9h30" entre 9h30 et 12h
total_after_930 = departure_counts.get("After 09:30", 0)
if total_after_930 > 0:
    # Répartir uniformément entre 9h30 et 12h
    departure_counts["09:30 - 10:00"] = total_after_930 // 5 + total_after_930 % 5
    departure_counts["10:01 - 10:30"] = total_after_930 // 5
    departure_counts["10:31 - 11:00"] = total_after_930 // 5
    departure_counts["11:01 - 11:30"] = total_after_930 // 5
    departure_counts["11:31 - 12:00"] = total_after_930 // 5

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
return_counts = {f"{hour:02d}:00 - {hour + 1:02d}:00": int(total_departures * prob) for hour, prob in zip(return_hours, return_probabilities)}

# Ajuster les retours pour correspondre à la somme des départs
total_returns = sum(return_counts.values())
scaling_factor = total_departures / total_returns
for key in return_counts:
    return_counts[key] = int(return_counts[key] * scaling_factor)

# Ajouter les valeurs de retour au dictionnaire
for key, value in return_counts.items():
    departure_counts[key] = value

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
plt.show()


# Charger le fichier CSV
df = pd.read_csv("population_aged_5_years_and_over_by_means_of_travel_to_work,_school_or_college_067110003.csv")

# Supprimer les lignes avec des valeurs manquantes
df = df.dropna()

# Filtrer les lignes pour enlever les catégories "Not stated" et "Total"
df_filtered = df[(df["Means of Travel"] != "Not stated") & (df["Means of Travel"] != "Total") & (df["Means of Travel"] != "Work mainly at or from home")]

# Sélectionner uniquement la dernière colonne "total"
total_users = df_filtered["Population aged 5 years and over by means of travel to work, school or college (total) (Number)"]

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
plt.show()

# Calculer les proportions de chaque type de véhicule pour chaque heure de la journée
total_users_by_hour = df_filtered.groupby("Means of Travel")["Population aged 5 years and over by means of travel to work, school or college (total) (Number)"].sum()
total_users_by_hour = total_users_by_hour / total_users_by_hour.sum()  # Calculer les proportions

# Créer le graphe
plt.figure(figsize=(10, 6))
for means_of_travel, proportion in total_users_by_hour.items():
    # Initialiser une liste pour stocker les valeurs de distribution ajustées
    adjusted_distribution = []

    # Multiplier chaque valeur de la distribution des départs par la proportion correspondante
    for count in departure_counts.values():
        adjusted_distribution.append(count * proportion)

    # Plot
    plt.plot(list(departure_counts.keys()), adjusted_distribution, label=means_of_travel)

plt.xlabel("Heure de la journée")
plt.ylabel("Proportion")
plt.title("Proportion de chaque type de véhicule par heure de la journée")
plt.xticks(rotation=45)
plt.legend(loc="upper left")
plt.grid(True)
plt.tight_layout()
plt.show()
