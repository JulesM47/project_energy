# -*- coding: utf-8 -*-
"""
Created on Fri Mar 29 13:12:24 2024

@author: julem
"""

import numpy as np
import matplotlib.pyplot as plt

static_population = 1347  # Toute l'année : https://visual.cso.ie/?body=entity/ima/cop/2022

# A scale par un facteur pour l'augementaition du tourisme entre 2008 et 2022
summer_static_population = 1500  # Reste 90 jours
one_day_visitors = 50000
two_day_visitors = 200000

time = 365
population = [static_population] * time
static_population_array = [static_population] * time
day_weight = np.zeros(shape=(time,))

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
        
    if mois.get("mars") <= i < (mois.get("mai") - 15):
        day_weight[i] += 12 #nombre de ferry : 6 Arrivée et 6 Départ
        
    if (mois.get("mai") - 15) <= i < mois.get("juin"):
        #population[i] += summer_static_population
        day_weight[i] += 13 #nombre de ferry : 6 Arrivée et 7 Départ
        
    if mois.get("juin") <= i < mois.get("aout"):
        #population[i] += summer_static_population
        day_weight[i] += 15 #nombre de ferry : 7 Arrivée et 8 Départ
        
    if mois.get("aout") <= i < (mois.get("septembre") - 15):
        day_weight[i] += 13 #nombre de ferry : 6 Arrivée et 7 Départ

    if (mois.get("septembre") - 15) <= i < mois.get("septembre"):
        day_weight[i] += 12 #nombre de ferry : 6 Arrivée et 6 Départ

    if mois.get("septembre") <= i <= mois.get("decembre"):
        day_weight[i] += 4 #nombre de ferry : 2 Arrivée et 2 Départ
    
somme_poids = np.sum(day_weight)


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




plt.plot(static_population_array,label='Static Population')
plt.plot(population, label='Total population')
plt.plot(one_day_array,label='One day visitors')
plt.plot(two_days_array,label='Two days visitors')
plt.plot(summer_permanent_array,label='Summer permanent visitors')

plt.legend()

# Ajouter des labels aux axes
plt.xlabel('Days')
plt.ylabel('Population')

# Afficher le graphique
plt.show()
print(np.sum(population/365))



