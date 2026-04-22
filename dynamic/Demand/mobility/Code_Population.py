# -*- coding: utf-8 -*-
"""
Created on Mon Apr 15 23:21:11 2024

@author: julem
"""

# -*- coding: utf-8 -*-
"""
Created on Fri Mar 29 13:12:24 2024

@author: julem
"""
import csv
import numpy as np
import matplotlib.pyplot as plt

static_population = 1347  # Toute l'année : https://visual.cso.ie/?body=entity/ima/cop/2022

# A scale par un facteur pour l'augementaition du tourisme entre 2008 et 2022
summer_static_population = 1500  # Reste 90 jours
one_day_visitors = 50000
two_day_visitors = 200000

# POIDS à modifier si on veut considérer qu'il y a plus de touristes qui arrivent à un momment ou à un autre
# À Rajouter les trajets effectués par les touristes pendant leur séjour et pas seulement les arrivées et les départs

time = 365
population = [static_population] * time
static_population_array = [static_population] * time
day_weight = np.zeros(shape=(time,))
arrivance_matrix  = np.zeros((time, 24))
departure_matrix  = np.zeros((time, 24))

mois = {
    "janvier": 31,
    "fevrier": 59,
    "mars": 90,
    "avril": 120,
    "mai": 151,
    "juin": 181,
    "juillet": 212,
    "aout": 243,
    "septembre": 273,
    "octobre": 304,
    "novembre": 334,
    "decembre": 365
}

for i in range(time):
    if i < mois.get("mars"): 
        day_weight[i] += 4 #nombre de ferry : 2 Arrivée et 2 Départ
        arrivance_matrix[i][11] = 1
        arrivance_matrix[i][19] = 1
        departure_matrix[i][8] = 1
        departure_matrix[i][16] = 1
        
    if mois.get("mars") <= i < (mois.get("mai") - 15):
        day_weight[i] += 12 #nombre de ferry : 6 Arrivée et 6 Départ
        arrivance_matrix[i][10] = 1
        arrivance_matrix[i][12] = 1
        arrivance_matrix[i][16] = 1
        departure_matrix[i][9] = 1
        departure_matrix[i][11] = 1
        departure_matrix[i][15] = 1

        arrivance_matrix[i][11] = 1
        arrivance_matrix[i][14] = 1
        arrivance_matrix[i][19] = 1
        departure_matrix[i][8] = 1
        departure_matrix[i][11] = 1
        departure_matrix[i][16] = 1
        
    if (mois.get("mai") - 15) <= i < mois.get("juin"):
        day_weight[i] += 13 #nombre de ferry : 6 Arrivée et 7 Départ
        arrivance_matrix[i][10] = 1
        arrivance_matrix[i][12] = 1
        arrivance_matrix[i][16] = 1
        departure_matrix[i][9] = 1
        departure_matrix[i][11] = 1
        departure_matrix[i][15] = 1

        arrivance_matrix[i][11] = 1
        arrivance_matrix[i][14] = 1
        arrivance_matrix[i][19] = 1
        departure_matrix[i][8] = 1
        departure_matrix[i][11] = 1
        departure_matrix[i][15] = 1
        departure_matrix[i][16] = 1
        
    if mois.get("juin") <= i < mois.get("aout"):
        day_weight[i] += 15 #nombre de ferry : 7 Arrivée et 8 Départ
        arrivance_matrix[i][10] = 1
        arrivance_matrix[i][12] = 1
        arrivance_matrix[i][16] = 1
        departure_matrix[i][9] = 1
        departure_matrix[i][11] = 1
        departure_matrix[i][15] = 1

        arrivance_matrix[i][11] = 1
        arrivance_matrix[i][12] = 1
        arrivance_matrix[i][14] = 1
        arrivance_matrix[i][19] = 1
        departure_matrix[i][8] = 1
        departure_matrix[i][11] = 1
        departure_matrix[i][15] = 1
        departure_matrix[i][16] = 1
        departure_matrix[i][18] = 1
        
    if mois.get("aout") <= i < (mois.get("septembre") - 15):
        day_weight[i] += 13 #nombre de ferry : 6 Arrivée et 7 Départ
        arrivance_matrix[i][10] = 1
        arrivance_matrix[i][12] = 1
        arrivance_matrix[i][16] = 1
        departure_matrix[i][9] = 1
        departure_matrix[i][11] = 1
        departure_matrix[i][15] = 1

        arrivance_matrix[i][11] = 1
        arrivance_matrix[i][14] = 1
        arrivance_matrix[i][19] = 1
        departure_matrix[i][8] = 1
        departure_matrix[i][11] = 1
        departure_matrix[i][15] = 1
        departure_matrix[i][16] = 1

    if (mois.get("septembre") - 15) <= i < mois.get("septembre"):
        day_weight[i] += 6 #nombre de ferry : 6 Arrivée et 6 Départ
        arrivance_matrix[i][11] = 1
        arrivance_matrix[i][14] = 1
        arrivance_matrix[i][19] = 1
        departure_matrix[i][8] = 1
        departure_matrix[i][11] = 1
        departure_matrix[i][16] = 1
        

    if mois.get("septembre") <= i <= mois.get("decembre"):
        day_weight[i] += 4 #nombre de ferry : 2 Arrivée et 2 Départ
        arrivance_matrix[i][11] = 1
        arrivance_matrix[i][19] = 1
        departure_matrix[i][8] = 1
        departure_matrix[i][16] = 1
    
somme_poids = np.sum(day_weight)

somme_arrivance = np.sum(arrivance_matrix)
somme_departure = np.sum(departure_matrix)

arrivance_matrix *= (one_day_visitors + two_day_visitors) / somme_arrivance
departure_matrix *= (one_day_visitors + two_day_visitors) / somme_arrivance

arrivance_lst  = arrivance_matrix.flatten()
departure_lst  = departure_matrix.flatten()


#=========== Summer permanents =================
summer_permanent_array = np.zeros(shape=(time,))
inhabitant_array = np.full(shape=(time,), fill_value=static_population)

# Use np.put to fill summer_permanent_array
np.put(summer_permanent_array, range(mois.get("mai"), mois.get("aout")), summer_static_population)

resident_scale_factor_lst = (inhabitant_array + summer_permanent_array) / static_population

population += summer_permanent_array


#=========== One day visitors =================

facteur_one_day = one_day_visitors / somme_poids
one_day_array = np.array(day_weight * facteur_one_day)
population += one_day_array

#=========== Two days visitors =================

### Arrivée ###
facteur_two_days = two_day_visitors / somme_poids
two_days_array = np.array(day_weight * facteur_two_days)

### Duration ###

population += two_days_array




#plt.plot(static_population_array,label='Static Population')
plt.plot(population, label='Total population', color='blue', linewidth=2.0)
#plt.plot(one_day_array,label='One day visitors')
#plt.plot(two_days_array,label='Two days visitors')
#plt.plot(summer_permanent_array,label='Summer permanent visitors')

plt.box(False)

plt.legend()

# Ajouter des labels aux axes
plt.xlabel('Days')
plt.ylabel('Population')

# Afficher le graphique

x_ticks = [0, len(static_population_array) // 2, len(static_population_array) - 1]
plt.xticks(x_ticks)

# Personnaliser les graduations de l'axe des y
y_ticks = [min(min(static_population_array), min(population), min(one_day_array), min(two_days_array), min(summer_permanent_array)),
           max(max(static_population_array), max(population), max(one_day_array), max(two_days_array), max(summer_permanent_array))]
plt.yticks(y_ticks)

for i in range(int(min(y_ticks)), int(max(y_ticks)) + 1, 1000):
    plt.axhline(y=i, color='gray', linestyle='--', linewidth=0.5)


plt.show()
print(np.sum(population/365))



def ecrire_dans_csv(nom_fichier, liste):
    # Ouvrir le fichier CSV en mode écriture et spécifier le séparateur comme une virgule
    with open(nom_fichier, mode='a', newline='') as fichier_csv:
        writer = csv.writer(fichier_csv)
        
        # Écrire chaque élément de la liste dans une nouvelle ligne
        for element in liste:
            writer.writerow([element])

# Exemple d'utilisation
nom_fichier = 'Population.csv'  # Nom du fichier CSV
ma_liste = population   # Liste à écrire dans le fichier CSV

# Appel de la fonction pour écrire dans le fichier CSV
ecrire_dans_csv(nom_fichier, ma_liste)

print("Les données ont été écrites dans le fichier CSV avec succès.")


