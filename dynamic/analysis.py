import pyomo.environ as pyo
import matplotlib.pyplot as plt


def plots(model):
    print("=================== Model Print ===================")

    ### SOC storages
    batt = model.techno_objects["E_BATT"]
    print(batt)

    SOC = [pyo.value(model.var_E_BATT_SOC[i])/pyo.value(batt.var)  for i in range(model.T)]
    print(SOC)

    plt.plot(SOC)
    plt.show()