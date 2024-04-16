import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

#################################################
###            LOW T HEAT DEMAND              ###
#################################################

df = pd.read_excel('data/Ressources/tmy_53.121_-9.684_2005_2020.xlsx', skiprows=17)

hdd_setpoint = 16 #°C https://en.wikipedia.org/wiki/Heating_degree_day

df['T to heat'] = np.maximum(hdd_setpoint - df['T2m'], 0) #°C
tot_temp_difference = df['T to heat'].sum()

tot_heating_demand = 7815.4 #MWh  with knitwear
prop_hot_water = 0.20 # STRATEGO

df['Space Heating demand'] = df['T to heat']*(1-prop_hot_water)*tot_heating_demand/tot_temp_difference
space_heating = prop_hot_water*tot_heating_demand/8760
df['Hot water demand'] = np.full(len(df),space_heating)
#Without Tourism
df['Heat demand ARAN'] = df['Space Heating demand'] + df['Hot water demand']

#df['Heat demand ARAN'].to_csv('Demand_LTH', index=False, header=True)


### OVER ONE YEAR ###

n_hours = 8760

plt.figure(figsize=(5, 4))
x = np.linspace(0,n_hours-1,n_hours)
plt.plot(x,df['Heat demand ARAN'][:n_hours]*1000, color='orange', linewidth=0.000005)
plt.xlabel('Hours', fontweight='bold')
plt.ylabel('kW', fontweight='bold')
plt.title('LT Heat demand over one year', fontweight='bold')
plt.ylim(0,None)
ax = plt.gca()

# Removing the top and right spines
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_visible(False)
ax.spines['bottom'].set_visible(False)

# Plot the filled rectangles
plt.fill_between(x, 0, df['Hot water demand'][:n_hours]*1000, color='blue', alpha=0.5, label='Hot water')  # Blue rectangle from 0 to min(y)
plt.fill_between(x, df['Hot water demand'][:n_hours]*1000, df['Heat demand ARAN'][:n_hours]*1000, color='orange', alpha=0.9, label='Space Heating')  # Orange rectangle from min(y) to y
plt.legend()

#plt.savefig('LT_Heat_demand_over_one_year.pdf', format='pdf')
#plt.show()

### OVER ONE WEEK ###

n_hours = 168

plt.figure(figsize=(5, 4))
x = np.linspace(0,n_hours-1,n_hours)
plt.plot(x,df['Heat demand ARAN'][:n_hours]*1000, color='orange', linewidth=0.000005)
plt.xlabel('Hours', fontweight='bold')
plt.ylabel('kW', fontweight='bold')
plt.title('LT Heat demand over one week in January', fontweight='bold')
plt.ylim(0,None)
ax = plt.gca()

# Removing the top and right spines
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_visible(False)
ax.spines['bottom'].set_visible(False)

# Plot the filled rectangles
plt.fill_between(x, 0, df['Hot water demand'][:n_hours]*1000, color='blue', alpha=0.5, label='Hot water')  # Blue rectangle from 0 to min(y)
plt.fill_between(x, df['Hot water demand'][:n_hours]*1000, df['Heat demand ARAN'][:n_hours]*1000, color='orange', alpha=0.9, label='Space Heating')  # Orange rectangle from min(y) to y
plt.legend()

#plt.savefig('LT_Heat_demand_over_one_week.pdf', format='pdf')
#plt.show()

#################################################
###           HIGH T HEAT DEMAND              ###
#################################################
total_HTH_demand = 55

# Create a datetime index covering the entire year
date_range = pd.date_range(start='2018-01-01', end='2018-12-31', freq='H') #2018 pour commencer un lundi
# Count the number of working days in the year (Monday to Friday)
working_days = sum((date_range.dayofweek >= 0) & (date_range.dayofweek < 5))
# Calculate the total number of working hours in the year (Monday to Friday, 9 am to 5 pm)
working_hours_per_day = 8  # 9 am to 5 pm
total_working_hours = working_days * working_hours_per_day

# Initialize the column with NaN values
working_hours = pd.Series(index=date_range)
# Set values of HTH demand for working hours (Monday to Friday, 9 am to 5 pm)
working_hours[(working_hours.index.dayofweek < 5) &  # Monday to Friday
              (working_hours.index.hour >= 9) &      # 9 am and later
              (working_hours.index.hour < 17)] = total_HTH_demand/total_working_hours   # Before 5 pm

# Fill NaN values with 0
working_hours.fillna(0, inplace=True)

# df_hth = pd.DataFrame({'HTH DEMAND': working_hours.values})
# df_hth['HTH DEMAND'].to_csv('Demand_HTH', index=False, header=True)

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