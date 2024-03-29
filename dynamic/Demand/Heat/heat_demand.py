import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


df = pd.read_excel('data/tmy_53.121_-9.684_2005_2020.xlsx', skiprows=17)

hdd_setpoint = 16 #°C https://en.wikipedia.org/wiki/Heating_degree_day

df['T to heat'] = np.full(len(df['T2m']),hdd_setpoint) - df['T2m'] 

for i in range(len(df['T to heat'])) :
    if df['T to heat'][i] < 0.0 : df['T to heat'][i] = 0.0
tot_temp_difference = df['T to heat'].sum()

tot_heating_demand = 7760.4 #MWh
prop_hot_water = 0.20 # STRATEGO
# A vérifier
df['Space Heating demand'] = df['T to heat']*(1-prop_hot_water)*tot_heating_demand/tot_temp_difference
df['Hot water demand'] = np.full(len(df),prop_hot_water*tot_heating_demand/8760)
#Without Tourism
df['Heat demand ARAN'] = df['Space Heating demand'] + df['Hot water demand']

df['Heat demand ARAN'].to_csv('Heat_demand_no_tourists', index=False, header=True)

n_hours = 7860

plt.figure(figsize=(5, 4))
plt.plot(np.linspace(0,n_hours-1,n_hours),df['Heat demand ARAN'][:n_hours]*1000)
plt.xlabel('Hours', fontweight='bold')
plt.ylabel('kW', fontweight='bold')
plt.title('Heat demand over one year', fontweight='bold')
plt.ylim(0,None)
ax = plt.gca()

# Removing the top and right spines
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_visible(False)
ax.spines['bottom'].set_visible(False)

plt.show()