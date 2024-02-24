import pyomo.environ as pyo
import pandas as pd

#================================ CONSTRAINTS =================================================
def define_constraints(model):
    def elec_balance_rule(model):
        production = model.var_supp_elec['WT'] + model.var_supp_elec['PV']
        consumption = model.demand_elec

        return production == consumption
         
    model.demand_elec = pyo.Constraint(expr = elec_balance_rule(model))
