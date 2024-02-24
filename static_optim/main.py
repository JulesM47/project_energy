import pyomo.environ as pyo
import pandas as pd

from functions.parameters import define_parameters
from functions.variables import define_variables
from functions.constraints import define_constraints
from functions.objective import define_objective

from technos.PV import PV
from technos.classes import techno


model = pyo.ConcreteModel()

"""

Foreword and convention
The default scales are GW, GWh, Mpassenger (refer to energy scope data)

"""
model.techno_names = ["PV"]
model.techno_object = [PV(techno)]
model.techno_var = []
print(model.techno_object[0])

# define_parameters(model)

define_variables(model)

define_constraints(model)

# define_objective(model)


# solver = pyo.SolverFactory('gurobi')
# solver.solve(model)

# model.display()
