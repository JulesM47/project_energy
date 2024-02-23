import pyomo.environ as pyo
import pandas as pd



#================================ VARIABLES =================================================
def define_variables(model):
    ## supply
    model.var_PV          = pyo.Var(domain=pyo.NonNegativeReals)
