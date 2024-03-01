import pyomo.environ as pyo
import pandas as pd
from tabulate import tabulate
from analysis import print_results,analysis
from functions.parameters import define_parameters
from functions.variables import define_variables
from functions.constraints import define_constraints
from functions.objective import define_objective
from technos.PV import PV
from technos.WT import WT
from technos.BUS_ELEC import BUS_ELEC
from technos.CAR_BEV import CAR_BEV
from technos.HP_COMP_SEAWATER_20 import HP_COMP_SEAWATER_20
from technos.DEC_HP_ELEC import DEC_HP_ELEC
from technos.classes import techno

model = pyo.ConcreteModel("Arran Islands Static")

"""
Foreword and convention
The default scales are MW, MWh, Mpassenger (refer to energy scope data)
"""

model.carriers              = ["ELEC", "LTH", "HTH", "MP", "MG"]
model.demand                = {"ELEC": 3026.709, "HTH": 9066.43, "LTH": 55, "MP": 3.39, "MG": 3.32}
model.techno_files          = [PV, WT, BUS_ELEC, CAR_BEV, HP_COMP_SEAWATER_20, DEC_HP_ELEC] #edit this list to add more techno
model.techno_objects        = [file(techno) for file in model.techno_files]
model.techno_vars           = {}
model.debug                 = True #print results in the files

# define_parameters(model) #unutilized for now
define_variables(model)
define_constraints(model)
define_objective(model)


solver = pyo.SolverFactory('gurobi')
solver.solve(model)
print("\n =================== Model Print ===================\n")

print_results(model)
analysis(model)