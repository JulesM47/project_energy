import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_excel('data/tmy_53.121_-9.684_2005_2020.xlsx', skiprows=17)

## MONOTONE OF SOLAR POWER ##

# Sorting the DataFrame based on 'G kWh/m^2' column
df_sorted = df.sort_values(by='G kWh/m^2', ascending=False)
total_hours = len(df_sorted)

plt.figure(figsize=(5, 4))
plt.plot(range(total_hours), df_sorted['G kWh/m^2'])
plt.xlabel('Hours', fontweight='bold')
plt.ylabel('kW/kWp', fontweight='bold')
plt.title('Monotone of Solar Irradiance', fontweight='bold')
#plt.grid(True)
ax = plt.gca()

# Removing the top and right spines
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_visible(False)
ax.spines['bottom'].set_visible(False)

plt.show()

## PV LOAD FACTOR ##
irradiance_sum = 0
for i in range(total_hours):
    irradiance_sum += df['G kWh/m^2'][i]
print("The PV load factor is:", irradiance_sum/total_hours)   

## WIND SPEED AT 100M ##
z = 100
z0 = 0.0002
zref = 10
df['WS100m'] =df['WS10m']*np.log(z/z0)/np.log(zref/z0)

## WIND POWER ##
df['Wind Power 10m kW/m^2'] = 0.5*1.2*df['WS10m']**3 # rho_air = 1.2 et pas de Betz limit 0.59
df['Wind Power 100m kW/m^2'] = 0.5*1.2*df['WS100m']**3 # rho_air = 1.2 et pas de Betz limit 0.59
#print(df)

## MONOTONE OF WIND AT 10M ##

# Sorting the DataFrame based on 'WS10m' column
df_wind_sorted = df.sort_values(by='WS10m', ascending=False)

# plt.plot(range(total_hours), df_wind_sorted['WS10m'])
# plt.xlabel('Hours')
# plt.ylabel('Wind Speed at 10m (m/s)')
# plt.title('Monotone of Wind Speed at 10m')
# plt.grid(True)
# plt.show()

# plt.plot(range(total_hours), df_wind_sorted['Wind Power 10m kW/m^2'])
# plt.xlabel('Hours')
# plt.ylabel('Wind Power at 10m (W/m²)')
# plt.title('Monotone of Wind Power at 10m')
# plt.grid(True)
# plt.show()

# ## MONOTONE OF WIND AT 100M ##

# plt.figure(figsize=(5, 4))
# plt.plot(range(total_hours), df_wind_sorted['WS100m'])
# plt.xlabel('Hours', fontweight='bold')
# plt.ylabel('m/s', fontweight='bold')
# plt.title('Monotone of Wind Speed at 100m', fontweight='bold')
# #plt.grid(True)
# ax = plt.gca()

# # Removing the top and right spines
# ax.spines['top'].set_visible(False)
# ax.spines['right'].set_visible(False)
# ax.spines['left'].set_visible(False)
# ax.spines['bottom'].set_visible(False)


# plt.show()

# plt.plot(range(total_hours), df_wind_sorted['Wind Power 100m kW/m^2'])
# plt.xlabel('Hours')
# plt.ylabel('Wind Power at 100m (W/m²)')
# plt.title('Monotone of Wind Power at 100m')
# plt.grid(True)
# plt.show()

## HISTOGRAM WIND ##

# Sorting the DataFrame based on 'WS10m' column
df_wind_100m_sorted = df.sort_values(by='WS10m', ascending=True).reset_index(drop=True)

n_point = 1000
wind_speeds = np.linspace(0,26,n_point)
hours = np.zeros(n_point)
hours[0] = 0
idx = 0
for i in range(n_point-1):
    cnt = 0
    while (idx+cnt < 8760 and df_wind_100m_sorted['WS100m'][idx+cnt] <= wind_speeds[i+1]):
        cnt += 1
    hours[i+1] = cnt
    idx += cnt   
plt.figure(figsize=(5, 4)) 
plt.scatter(wind_speeds,hours)
plt.xlabel('m/s',fontweight='bold')
plt.ylabel('Hours',fontweight='bold')
plt.title('Histogram of Wind Speed at 100m',fontweight='bold')

ax = plt.gca()
# Removing the top and right spines
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
plt.show()
## VESTAS 2MW ##
def power_vestas_2MW(ws):
    """
    Power[MW] to wind speed[m/s] curve of a Vestas V
    https://en.wind-turbine-models.com/turbines/1001-vestas-v100-2.0"""
    if ws < 3: return 0
    if ( 3 <= ws and ws < 12): return ws**3*2/(12**3)
    if (12 <= ws and ws < 22): return 2
    if 22 <= ws : return 0

def power_vestas_V120_2_2(ws):
    """
    PRE : ws is a numpy array of wind speeds
    POST: Computes the power yielded by a 120-2.2 MW™ IEC IIB/IEC depending on the wind speed - liam
    https://www.vestas.com/en/products/2-mw-platform
    https://en.wind-turbine-models.com/turbines/1815-vestas-v120-2.2    
    """
    
    return np.where(ws < 3, 0, np.where(ws < 9.4, 2.2*(ws/9.4)**3, np.where(ws < 18,2.2,0)))


speeds = np.linspace(0,25,n_point)
power = np.zeros(n_point)
for i in range(len(speeds)):
    power[i] = power_vestas_2MW(speeds[i])

plt.scatter(speeds,power)
plt.xlabel('Speed (m/s)')
plt.ylabel('Power (MW)')
plt.title('Power to speed Vestas 2MW')
plt.grid(True)
plt.show()

for i in range(len(speeds)):
    power[i] = power_vestas_V120_2_2(speeds[i])
plt.figure(figsize=(5, 4))     
plt.plot(speeds,power)
plt.xlabel('Wind Speed (m/s)',fontweight='bold')
plt.ylabel('Power produced (MW)',fontweight='bold')
plt.title('Power curve Vestas 2.2MW',fontweight='bold')

ax = plt.gca()
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
plt.show()

## LOAD FACTOR WIND ##
tot_energy = 0
for i in range(n_point):
    tot_energy += hours[i]*power[i]
load_factor_wind = tot_energy/(8760*2)
print("The wind load factor is:", load_factor_wind)  

#load factor 
power = power_vestas_V120_2_2(np.array(df_wind_100m_sorted['WS100m']))
load_factor = sum(power)/8760/2.2
print("V120-2.2MW load factor:", load_factor)