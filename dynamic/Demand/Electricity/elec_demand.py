import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# https://www.eirgrid.ie/search?keyword=demand%20data&type=all&sortBy=relevance&page=1

df = pd.read_excel('dynamic\Demand\Electricity\System-Data-Qtr-Hourly-2018-2019.xlsx', usecols=range(13), nrows=4*8760) #MW
print(df)

df_hourly = df.groupby(df.index//4).mean()
print(df_hourly)

tot_elec_ireland = df_hourly['IE Demand'].sum() #MWh
tot_elec_aran = 2259.96 #MWh

# n_hours = 30
# plt.plot(np.linspace(0,n_hours-1,n_hours),df_hourly['IE Demand'][:n_hours])
# plt.show()

df_hourly['ARAN Demand'] = df_hourly['IE Demand']*tot_elec_aran/tot_elec_ireland #MW
df_hourly['ARAN Demand'].to_csv('dynamic\Demand\Electricity\ARAN_demand.csv', index=False)
n_hours = 168

plt.figure(figsize=(5, 4))
plt.plot(np.linspace(0,n_hours-1,n_hours),df_hourly['ARAN Demand'][:n_hours]*1000)
plt.xlabel('Hours', fontweight='bold')
plt.ylabel('kW', fontweight='bold')
plt.title('Electricity demand over one week in January', fontweight='bold')
plt.ylim(0,None)
ax = plt.gca()

# Removing the top and right spines
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_visible(False)
ax.spines['bottom'].set_visible(False)

plt.show()

n_hours = 7860

plt.figure(figsize=(5, 4))
plt.plot(np.linspace(0,n_hours-1,n_hours),df_hourly['ARAN Demand'][:n_hours]*1000)
plt.xlabel('Hours', fontweight='bold')
plt.ylabel('kW', fontweight='bold')
plt.title('Electricity demand over one year', fontweight='bold')
plt.ylim(0,None)
ax = plt.gca()

# Removing the top and right spines
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_visible(False)
ax.spines['bottom'].set_visible(False)

plt.show()

df_sorted = df_hourly.sort_values(by='ARAN Demand', ascending=False)
plt.figure(figsize=(5, 4))
plt.plot(range(8760), df_sorted['ARAN Demand']*1000)
plt.xlabel('Hours', fontweight='bold')
plt.ylabel('kW', fontweight='bold')
plt.title('Monotone of Elec demand', fontweight='bold')
plt.ylim(0,None)
ax = plt.gca()

# Removing the top and right spines
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_visible(False)
ax.spines['bottom'].set_visible(False)

plt.show()

##### MONOTONE OF ELEC DEMAND ######

# COMME ça on peut comparer à monotone de wind POWER et pv power (somme des deux)


# Séparer diagramme des technos en plusieurs plus petits diagrammes : 1 graphe ressources elec + heat, 1 graphe demand Mt.km, ... (1 graphe chaque demand)
# EN noir et blanc on voit pas les couleurs ...