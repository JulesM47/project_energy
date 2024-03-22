import pyomo.environ as pyo
import matplotlib.pyplot as plt


def plots(model):
    print("=================== Model Print ===================")



    ### SOC storages
    batt = model.techno_objects["E_BATT"]
    print(batt) 
    elec = model.demand["ELEC"]
    if pyo.value(batt.var) != 0:
        SOC = [pyo.value(model.var_E_BATT_SOC[i])/pyo.value(batt.var)  for i in range(model.T)]
    else: 
        SOC=[0]
    print(SOC)

    plt.plot(SOC)
    plt.plot(elec[:model.T]*2)
    plt.show()

    ### Elec balance
    elec_demand = model.demand["ELEC"][:model.T]
    
    elec_produced_PV = [pyo.value(model.techno_objects["PV"].balance["ELEC"][i]) for i in range(model.T)]

    elec_E_BATT = [pyo.value(model.techno_objects["E_BATT"].balance["ELEC"][i]) for i in range(model.T)]
    plt.plot(elec_demand, label="demand")
    plt.plot(elec_produced_PV, label="production")
    plt.plot(elec_E_BATT, label="Battery")
    plt.show()
