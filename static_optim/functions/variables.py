import pyomo.environ as pyo
import pandas as pd



#================================ VARIABLES =================================================
def define_variables(model):
    ## supply
    model.supp_elec         = pyo.Set(initialize = ["WT", "PV"]) 

    model.var_supp_elec     = pyo.Var(model.supp_elec, domain=pyo.NonNegativeReals)

