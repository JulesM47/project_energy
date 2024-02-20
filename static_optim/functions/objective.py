import pyomo.environ as pyo
import pandas as pd


#================================ OBJECTIVE =================================================
def define_objective(model):
    def obj_function(model):
        return model.var_supp_elec['WT']*2 + model.var_supp_elec['PV']*1
    
    model.objective = pyo.Objective(rule=obj_function, sense=pyo.minimize)
