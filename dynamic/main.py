import pyomo.environ as pyo
import pandas as pd
import numpy as np
from tabulate import tabulate
from analysis import plots
from functions.constraints import define_constraints
from functions.objective import define_objective

#============================= files import =================================
from technos.PV import PV
from technos.HP import HP
from technos.E_BATT import E_BATT
from classe import renewable, storage

#============================= files import =================================


model = pyo.ConcreteModel("Arran Islands Static")
techno_data         = pd.read_excel("dynamic/parameters.xlsx")
model.global_params = {"rate": 0.07}
model.T             = 8760                       #number of time steps
model.df            = techno_data

# Subscript:
# A for inishmore
# B for inishmaan
# C for inisheer

model.carriers              = ["ELEC", "LTH", "HTH", "MPL", "MPS", "MGL", "MGS"]
model.demand                = {"ELEC": 3026.709,
                                "LTH": 9066.43, 
                                "HTH": 55, 
                                "MPL_A": 5.85342, "MPL_B": 0.06643, "MPL_C": 0.058254,
                                "MPS": 6.72, 
                                "MGL_A": 0.149504, "MGL_B": 0.010512, "MGL_C": 0.007008,
                                "MGS": 0.188, 
                                "H2": 0,
                                "CH4": 0}
random = np.random.rand(model.T)

for carrier in model.demand:
    model.demand[carrier] = model.demand[carrier] * random

print(pd.read_csv('dynamic\Demand\Electricity\ARAN_demand.csv').columns)
model.demand["ELEC"] = pd.read_csv('dynamic\Demand\Electricity\ARAN_demand.csv', )["ARAN Demand"][:model.T]
print(model.demand)

model.techno_files          = {"renewable": [PV], "storage": [E_BATT]}
classes                     = {"renewable": renewable, "storage": storage}
model.techno_objects        = {}

for key, files in model.techno_files.items():
    cls = classes[key]
    for file in files:
        obj = file(cls, model)
        obj = [obj] if type(obj) != list else obj
        for i in range(len(obj)):
            model.techno_objects[obj[i].name] = obj[i]
            print(obj[i])

model.debug                 = False  #print results in the files
model.savefig               = False  #save the results in a file


define_constraints(model)
define_objective(model)


solver = pyo.SolverFactory('gurobi')
solver.solve(model)
print("\n =================== Model Print ===================\n")
model.pprint()
plots(model)
# print_results(model)
# analysis(model)
