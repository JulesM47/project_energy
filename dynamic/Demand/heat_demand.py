import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


df = pd.read_excel('data/tmy_53.121_-9.684_2005_2020.xlsx', skiprows=17)
print(df)
hdd_setpoint = 16 #°C https://en.wikipedia.org/wiki/Heating_degree_day
def temperature_difference(temp):
    out = np.zeros(len(temp))
    for i in temp:
        if temp[i]<hdd_setpoint:
            out[i] = hdd_setpoint - temp[i]
        else : out[i] = 0
    return out

df['T to heat'] = np.full(len(df['T2m']),hdd_setpoint) - df['T2m'] 

print(df)
