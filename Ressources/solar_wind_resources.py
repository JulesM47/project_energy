import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_excel('data/tmy_53.121_-9.684_2005_2020.xlsx', skiprows=17)

## MONOTONE OF SOLAR POWER ##

# Sorting the DataFrame based on 'G kWh/m^2' column
df_sorted = df.sort_values(by='G kWh/m^2', ascending=False)
total_hours = len(df_sorted)

plt.plot(range(total_hours), df_sorted['G kWh/m^2'])
plt.xlabel('Hours')
plt.ylabel('Solar Irradiance (kW/kWp)')
plt.title('Monotone of Solar Irradiance')
plt.grid(True)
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
print(np.log(z/z0))
print(np.log(zref/z0))
df['WS100m'] =df['WS10m']*np.log(z/z0)/np.log(zref/z0)

## WIND POWER ##
df['Wind Power 10m kW/m^2'] = 0.5*1.2*df['WS10m']**3*0.59 # rho_air = 1.2 et Betz limit 0.59
df['Wind Power 100m kW/m^2'] = 0.5*1.2*df['WS100m']**3*0.59 # rho_air = 1.2 et Betz limit 0.59
print(df)

## MONOTONE OF WIND AT 10M ##

# Sorting the DataFrame based on 'WS10m' column
df_wind_sorted = df.sort_values(by='WS10m', ascending=False)

plt.plot(range(total_hours), df_wind_sorted['WS10m'])
plt.xlabel('Hours')
plt.ylabel('Wind Speed at 10m (m/s)')
plt.title('Monotone of Wind Speed at 10m')
plt.grid(True)
plt.show()

plt.plot(range(total_hours), df_wind_sorted['Wind Power 10m kW/m^2'])
plt.xlabel('Hours')
plt.ylabel('Wind Power at 10m (W/m²)')
plt.title('Monotone of Wind Power at 10m')
plt.grid(True)
plt.show()

## MONOTONE OF WIND AT 100M ##


plt.plot(range(total_hours), df_wind_sorted['WS100m'])
plt.xlabel('Hours')
plt.ylabel('Wind Speed at 100m (m/s)')
plt.title('Monotone of Wind Speed at 100m')
plt.grid(True)
plt.show()

plt.plot(range(total_hours), df_wind_sorted['Wind Power 100m kW/m^2'])
plt.xlabel('Hours')
plt.ylabel('Wind Power at 100m (W/m²)')
plt.title('Monotone of Wind Power at 10m')
plt.grid(True)
plt.show()

## LOAD FACTOR WIND ##

# Sorting the DataFrame based on 'WS10m' column
df_wind_100m_sorted = df.sort_values(by='WS10m', ascending=True).reset_index(drop=True)

print(df_wind_100m_sorted)
print(df_wind_100m_sorted['WS100m'][0])
print(df_wind_100m_sorted['WS100m'][1])
print(df_wind_100m_sorted['WS100m'][2])
print(df_wind_100m_sorted['WS100m'][3])
print(df_wind_100m_sorted['WS100m'][8756])
print(df_wind_100m_sorted['WS100m'][8757])
print(df_wind_100m_sorted['WS100m'][8758])
print(df_wind_100m_sorted['WS100m'][8759])
n_point = 27
wind_speeds = np.linspace(0,26,n_point)
print(wind_speeds)
hours = np.zeros(n_point-1)
idx = 0
for i in range(n_point-1):
    cnt = 0
    while (idx+cnt < 8760 and df_wind_100m_sorted['WS100m'][idx+cnt] <= wind_speeds[i+1]):
        cnt += 1
    hours[i] = cnt
    idx += cnt   
print(hours)     
plt.scatter(wind_speeds[1:],hours)
plt.xlabel('Wind Speed at 100m (m/s)')
plt.ylabel('Hours')
plt.title('Histogram of Wind Speed at 100m')
plt.grid(True)
plt.show()





