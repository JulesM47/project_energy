import pyomo.environ as pyo
import pandas as pd



#================================ VARIABLES =================================================
def define_variables(model):
    ## supply
    for i in range(len(model.techno_names)):
        model.techno_var.append(pyo.Var(domain=pyo.NonNegativeReals))
