import pyomo.environ as pyo
import pandas as pd
import numpy as np
import time
from tabulate import tabulate
import os
import matplotlib.pyplot as plt
#============================= function import ================================
from functions.analysis import plots, save_variables
from functions.constraints import define_constraints
from functions.objective import define_objective
from functions.generate_technos import generate_technologies
from functions.mobility import create_mobility_mix, get_departure_arrivals


params = {"rate": 0.07,
                    "departure_time": 5,
                    "arrival_time": 20,
                    "departure_SOC": 0.9,
                    "D": 365,
                    "techno_names": ["PV", "WT", "E_BATT", "SOLAR_PANEL", "HP","LARGE_SCALE_HOT_WATER_TANK","SMALL_SCALE_HOT_WATER_TANK"],
                    "mobility_names": ["EV_BATT","EV"],
                    "debug": False,
                    "savefig": True}

def initialize_model(name):
    initialize_start = time.time()
    model = pyo.ConcreteModel(name)
    model.name = name
    for key, value in params.items():
        setattr(model, key, value)
    model.T             = 24*model.D
    model.df            = pd.read_excel(os.path.join(os.getcwd(), "data/parameters.xlsx"), na_filter=False)
    model.CADS          = ["ELEC", "LTH"]
    model.mCADS         = ["MPL"]           # Mobility demand
    model.demand        = {}
    model.islands       = ["Mor", "Meain", "Oirr"]
    model.mobility_types = {"car" :[], "bike" :[], "bus" :[], "foot" :[]}

    for CAD in model.CADS:
        model.demand[CAD]   = pd.read_csv(f"data/Demand_{CAD}.csv")[CAD][:model.T]
    for CAD in model.mCADS:
        model.demand[CAD]           = {}
        get_departure_arrivals(model, CAD)
        model.demand[CAD]["mix"]     = pd.read_excel(f"data/Demand_{CAD}_mix.xlsx", index_col="range")

    create_mobility_mix(model)
    generate_technologies(model)
    define_constraints(model)
    define_objective(model)
    print("Initialization time {} seconds".format(time.time() - initialize_start))
    return model

def solve_model(model):
    start   = time.time()
    solver  = pyo.SolverFactory('gurobi')
    solver.solve(model)
    print("Solving time {} seconds".format(time.time() - start))
    
def analyze_scenario(model,scenario):
    save_variables(model, scenario)
    if model.savefig:
        plots(model)

def param_analysis(param_name, param_values):
    results = []
    for param_value in param_values:
        name  = "scenario_{}".format(param_name+"_"+str(param_value))
        params[param_name] = param_value
        model = initialize_model(name)
        solve_model(model)
        analyze_scenario(model, param_name)
        results.append(model.objective())
    return results

def Scenario_departure_SOC():
    SOC_values = np.arange(0.1, 1.1, 0.1)
    name       = "departure_SOC"
    results    = param_analysis(name, SOC_values)
    print(tabulate(zip(SOC_values, results), headers=[name, "Objective"], tablefmt="pretty"))

if __name__ == "__main__":
    name = "base"
    model = initialize_model(name)
    solve_model(model)
    analyze_scenario(model, name)
    # Scenario_departure_SOC()
    



