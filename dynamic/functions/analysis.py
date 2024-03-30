import pyomo.environ as pyo
import matplotlib.pyplot as plt
from tabulate import tabulate


def plots(model):

    for name in ["E_BATT", "EV_BATT"]:
        batt = model.techno_objects[name]
        if pyo.value(batt.var) != 0:
            SOC = [pyo.value(batt.SOC[t]) for t in range(model.T)]
        else: 
            SOC=[0]
        plt.plot(SOC, label="SOC_" + name)
    elec = model.demand["ELEC"]
    #plot in dash the elec demand
    plt.plot(elec[:model.T], label="demand", linestyle="dashed")
    plt.legend()
    plt.xlabel("Time")
    plt.ylabel("SOC and demand")
    plt.show()

    ### Elec balance
    elec_demand = model.demand["ELEC"][:model.T]
    
    elec_produced_PV = [pyo.value(model.techno_objects["PV"].balance["ELEC"][i]) for i in range(model.T)]
    elec_produced_WT = [pyo.value(model.techno_objects["WT"].balance["ELEC"][i]) for i in range(model.T)]
    elec_E_BATT = [pyo.value(model.techno_objects["E_BATT"].balance["ELEC"][i]) for i in range(model.T)]
    elec_EV_BATT = [pyo.value(model.techno_objects["EV_BATT"].balance["ELEC"][i]) for i in range(model.T)]
    
    plt.plot(elec_produced_PV, label="PV")
    plt.plot(elec_produced_WT, label="WT")
    plt.plot(elec_E_BATT, label="E_BATT")
    plt.plot(elec_EV_BATT, label="EV_BATT")
    plt.plot(elec_demand, label="demand")
    plt.legend()
    plt.show()
    plot_techno_units(model)

def plot_techno_units(model):
    """
    Plots the number of each technology as well as a table of the results
    """
    techno_units = {}
    for techno in model.techno_objects:
        techno_units[techno] = pyo.value(model.techno_objects[techno].var)
    plt.bar(techno_units.keys(), techno_units.values())
    plt.show()
    
    print(tabulate(techno_units.items(), headers=["Techno", "Units"], tablefmt="pretty"))
