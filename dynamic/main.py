import pyomo.environ as pyo
import pandas as pd
import numpy as np
import time
from tabulate import tabulate
#============================= function import ================================
from functions.analysis import plots
from functions.constraints import define_constraints
from functions.objective import define_objective
from functions.generate_technos import generate_technologies
from functions.mobility import create_mobility_mix

#============================= Main Model =====================================
initialize_start = time.time()
model = pyo.ConcreteModel("Arran Islands Static")

#============================= Parameters  ====================================
model.debug                 = False 
model.savefig               = False  
model.techno_names  = ["PV", "WT", "HPA", "E_BATT"]
model.mobility_names = ["EV_BATT","EV"]
techno_data         = pd.read_excel("Data/parameters.xlsx")
model.global_params = {"rate": 0.07,
                       "departure_time": 5,
                       "arrival_time": 20,
                       "departure_SOC": 1}
model.D             = 365
model.T             = 24*model.D
model.df            = techno_data
model.demand                = {}
model.demand["ELEC"] = pd.read_csv('dynamic\Demand\Electricity\ARAN_demand.csv', )["ARAN Demand"][:model.T]
model.demand["LTH"]  = pd.read_csv('dynamic\Demand\Heat\Heat_demand_no_tourists.csv', )["Heat demand ARAN"][:model.T]
model.demand["PML"]  = {"Departure": [],
                        "Arrival": [],
                        "Length": {(0,2): 0.3},
                        "Mix": pd.DataFrame()}
#==============================================================================
create_mobility_mix(model)
generate_technologies(model)
define_constraints(model)
define_objective(model)

initialize_end = time.time()
print("Initialization time {} seconds \n".format(initialize_end - initialize_start))

solver = pyo.SolverFactory('gurobi')
solver.solve(model)
solve_end = time.time()
print("Solving time {} seconds \n".format(solve_end - initialize_end))
print("\n =================== Model Print ===================\n")
plots(model)

