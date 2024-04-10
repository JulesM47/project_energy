import pyomo.environ as pyo
import matplotlib.pyplot as plt
from tabulate import tabulate
import numpy as np
from functions.classe import storage
import seaborn as sns
import csv
import os

def plots(model):
    sns.set_palette("Set2")


    n_days = 7
    plot_CAD_production(model, "ELEC", 24*n_days)
    plot_CAD_consumption(model, "ELEC", 24*n_days)
    plot_CAD_balance(model, "ELEC", 24*n_days)

    plot_CAD_balance(model, "LTH", 24*n_days)

    ### SOC
    plot_SOC(model, "ELEC", 24*n_days)

    ### Techno units
    plot_techno_units(model)
    plot_techno_cost(model)

def plot_CAD_production(model, CAD, T):
    """
    Plots the balance of the CAD for the first T hours
    """
    tot = np.zeros(T)
    for name in model.techno_names + model.mobility_names:
        techno = model.techno_objects[name]
        if techno.CAD_out == CAD:
            balance = [pyo.value(techno.balance[CAD][t]) for t in range(T)]
            tot += np.array(balance)
            plt.plot(balance, label=techno.display_name)
    plt.plot(tot, label="Total", linestyle="dashed", color="gray", linewidth=2, alpha=0.7)
    plt.title(f"{CAD} production and storage")  
    remove_frame()  
    plt.legend()
    plt.show()

def plot_CAD_consumption(model, CAD, T):
    """
    Plots the balance of the CAD for the first T hours
    """
    tot = np.zeros(T)
    for name in model.techno_names + model.mobility_names:
        techno = model.techno_objects[name]
        if techno.CAD_in == CAD and techno.type != "transport":
            balance = [pyo.value(techno.balance[CAD][t]) for t in range(T)]
            tot += np.array(balance)
            plt.plot(balance, label=techno.display_name)
    plt.plot(-model.demand[CAD][:T], label=f"{CAD} demand")
    tot -= np.array(model.demand[CAD][:T])
    plt.plot(tot, label="Total", linestyle="dashed", color="gray", linewidth=2, alpha=0.7)
    plt.title(f"{CAD} consumption and storage")   
    remove_frame()   
    plt.legend()
    plt.show()

def plot_CAD_balance(model, CAD, T):
    """
    Plots the balance of the CAD for the first T hours
    """
    prod = np.zeros(T)
    cons = np.zeros(T)
    sto = np.zeros(T)
    for name in model.techno_names + model.mobility_names:
        techno = model.techno_objects[name]

        if type(techno) == storage and techno.CAD_out == CAD:
            sto += np.array([pyo.value(techno.balance[CAD][t]) for t in range(T)])

        elif techno.CAD_in == CAD and techno.type != "transport":
            cons += np.array([pyo.value(techno.balance[CAD][t]) for t in range(T)])

        elif techno.CAD_out == CAD and techno.type != "transport":
            prod += np.array([pyo.value(techno.balance[CAD][t]) for t in range(T)])
        
    cons = cons - model.demand[CAD][:T] #  consumption is negative, demand is positive

    plt.plot(prod, label="Production")
    plt.plot(cons, label="Consumption")

    plt.plot(sto, label="Storage", linestyle="dashed", color="gray", linewidth=2, alpha=0.7)
    plt.title(f"{CAD} balance")    
    remove_frame()  
    plt.legend()
    plt.show()

def plot_SOC(model, CAD, T):
    """
    Plots the SOC of the storage technologies for the first T hours
    """
    for name in model.techno_names + model.mobility_names:
        techno = model.techno_objects[name]
        if type(techno) == storage and techno.CAD_out == CAD:
            SOC = [pyo.value(techno.SOC[t])/pyo.value(techno.var) for t in range(T)]
            plt.plot(SOC, label=techno.display_name)
    plt.legend()
    plt.title(f"{CAD} SOC")
    remove_frame()  
    plt.show()

def plot_techno_units(model):
    """
    Plots the number of each technology as well as a table of the results
    """
    techno_units = {}
    for techno in model.techno_objects:
        name = model.techno_objects[techno].display_name
        val = pyo.value(model.techno_objects[techno].var)
        if val == 0: continue
        techno_units[name] = val
    #add the objective value
    techno_units["Objective"] = pyo.value(model.objective)
    plt.bar(techno_units.keys(), techno_units.values())
    remove_frame()  
    plt.title("# units")
    plt.show()
    
    print(tabulate(techno_units.items(), headers=["Techno", "Units"], tablefmt="pretty"))

def plot_techno_cost(model):
    """
    Plots the cost of each technology 
    """
    techno_cost = {}
    for techno in model.techno_objects:
        name = model.techno_objects[techno].display_name
        val = pyo.value(model.techno_objects[techno].annualized_cost)*pyo.value(model.techno_objects[techno].var)
        if val == 0: continue
        techno_cost[name] = val
    plt.bar(techno_cost.keys(), techno_cost.values())
    remove_frame()  
    plt.title("Cost")
    plt.show()
    
def remove_frame():
    for pos in ['right', 'top', 'bottom', 'left']:
        plt.gca().spines[pos].set_visible(False)


def save_variables(model, scenario=None):
    """
    PRE : takes a pyomo model
    POST: save all variables values in a dictionary
    """
    variables = {}
    for mv in model.component_objects(ctype=pyo.Var):
        variables[mv.name] = {idx: pyo.value(mv[idx]) for idx in mv.index_set()}
    dict_to_csv(variables, model.name, scenario)
    return variables

def dict_to_csv(dictionary, file_name, scenario):
    """
    PRE : takes a dictionary and a filename
    POST: save the dictionary in a csv file to be created if it does not exist
    """
    subfolder = ""
    if scenario != None:
        subfolder += scenario + "\\"
    folder_path  = os.getcwd() + "\\results\\models\\" + subfolder 
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
    with open(folder_path + file_name + ".csv" , 'w', newline='') as f:
        writer = csv.writer(f)
        for key, value in dictionary.items():
            writer.writerow([key, value])
    

