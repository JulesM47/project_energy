import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


df = pd.read_excel('data/tmy_53.121_-9.684_2005_2020.xlsx', skiprows=17)

hdd_setpoint = 16 #°C https://en.wikipedia.org/wiki/Heating_degree_day

df['T to heat'] = np.maximum(hdd_setpoint - df['T2m'], 0) #°C
tot_temp_difference = df['T to heat'].sum()

tot_heating_demand = 7815.4 #MWh  with knitwear
prop_hot_water = 0.20 # STRATEGO
# A vérifier
df['Space Heating demand'] = df['T to heat']*(1-prop_hot_water)*tot_heating_demand/tot_temp_difference
df['Hot water demand'] = np.full(len(df),prop_hot_water*tot_heating_demand/8760)
#Without Tourism
df['Heat demand ARAN'] = df['Space Heating demand'] + df['Hot water demand']

df['Heat demand ARAN'].to_csv('Demand_LTH', index=False, header=True)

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

#plt.show()

#################################################
###           HIGH T HEAT DEMAND              ###
#################################################
total_HTH_demand = 55
# df['High T Heat demand'] = np.full(8760,tot_heating_demand/8760)
# #df['High T Heat demand'].to_csv('High_T_Heat_demand', index=False, header=True)

# n_hours = 7860

# plt.figure(figsize=(5, 4))
# plt.plot(np.linspace(0,n_hours-1,n_hours),df['High T Heat demand'][:n_hours]*1000)
# plt.xlabel('Hours', fontweight='bold')
# plt.ylabel('kW', fontweight='bold')
# plt.title('High T Heat demand over one year', fontweight='bold')
# plt.ylim(0,None)
# ax = plt.gca()

# # Removing the top and right spines
# ax.spines['top'].set_visible(False)
# ax.spines['right'].set_visible(False)
# ax.spines['left'].set_visible(False)
# ax.spines['bottom'].set_visible(False)

# plt.show()

# Create a datetime index covering the entire year
date_range = pd.date_range(start='2024-01-01', end='2024-12-31', freq='H')
# Count the number of working days in the year (Monday to Friday)
working_days = sum((date_range.dayofweek >= 0) & (date_range.dayofweek < 5))
# Calculate the total number of working hours in the year (Monday to Friday, 9 am to 5 pm)
working_hours_per_day = 8  # 9 am to 5 pm
total_working_hours = working_days * working_hours_per_day
# Initialize the column with NaN values
working_hours = pd.Series(index=date_range)

# Set values to 5 for working hours (Monday to Friday, 9 am to 5 pm)
working_hours[(working_hours.index.dayofweek < 5) &  # Monday to Friday
              (working_hours.index.hour >= 9) &      # 9 am and later
              (working_hours.index.hour < 17)] = total_HTH_demand/total_working_hours   # Before 5 pm

# Fill NaN values with 0 (or any other value you prefer)
working_hours.fillna(0, inplace=True)
df_hth = pd.DataFrame({'HTH DEMAND':working_hours.values})

df_hth['HTH DEMAND'].to_csv('Demand_HTH', index=False, header=True)

##### PLOT #####

n_hours = 100

plt.figure(figsize=(5, 4))
plt.plot(np.linspace(0,n_hours-1,n_hours),working_hours.values[:n_hours]*1000)
plt.xlabel('Hours', fontweight='bold')
plt.ylabel('kW', fontweight='bold')
plt.title('High T Heat demand over one year', fontweight='bold')
plt.ylim(0,None)
ax = plt.gca()

# Removing the top and right spines
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_visible(False)
ax.spines['bottom'].set_visible(False)

plt.show()