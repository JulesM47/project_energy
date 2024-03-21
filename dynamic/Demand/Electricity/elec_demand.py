import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_excel('dynamic\Demand\Electricity\System-Data-Qtr-Hourly-2018-2019.xlsx', usecols=range(13))
# print(df)

df_hourly = df.groupby(df.index//4).mean()
print(df_hourly)

n_hours = 30
plt.scatter(np.linspace(0,n_hours-1,n_hours),df_hourly['IE Demand'][:n_hours])
plt.show()
