import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel('./data/tmy_53.121_-9.684_2005_2020.xlsx', skiprows=17)
df['Solar kW/kWp'] = df['G kWh/m^2']
df['Wind Power kW/m^2'] = 0.5*df['WS10m']**3
print(df)

## SOLAR DURATION CURVE ##

# Sorting the DataFrame based on 'Solar kW/kWp' column
df_sorted = df.sort_values(by='Solar kW/kWp', ascending=False)
total_hours = len(df_sorted)

plt.plot(range(total_hours), df_sorted['Solar kW/kWp'])
plt.xlabel('Cumulative Hours')
plt.ylabel('Solar Irradiance (kW/kWp)')
plt.title('Solar Irradiance vs. Cumulative Hours')
plt.grid(True)
plt.show()

## WIND DURATION CURVE ##

# Sorting the DataFrame based on 'WS10m' column
df_wind_sorted = df.sort_values(by='WS10m', ascending=False)

plt.plot(range(total_hours), df_wind_sorted['WS10m'])
plt.xlabel('Cumulative Hours')
plt.ylabel('Wind speed (m/s)')
plt.title('Wind speed vs. Cumulative Hours')
plt.grid(True)
plt.show()

plt.plot(range(total_hours), df_wind_sorted['Wind Power kW/m^2'])
plt.xlabel('Cumulative Hours')
plt.ylabel('Wind Power (W/m²)')
plt.title('Wind Power vs. Cumulative Hours')
plt.grid(True)
plt.show()

## LOAD FACTOR ##
irradiance_sum = 0
for i in range(total_hours):
    irradiance_sum += df['Solar kW/kWp'][i]
print("The PV load factor is:", irradiance_sum/total_hours)   