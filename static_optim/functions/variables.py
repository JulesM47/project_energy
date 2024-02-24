import pyomo.environ as pyo
import pandas as pd



#================================ VARIABLES =================================================
def define_variables(model):
    """
    PRE: model is a pyomo model containing a list of techno_objects accessible through model.techno_object
    POST: create a pyomo variable for each techno 
    """
    for techno in model.techno_objects:
        setattr(model, f"var_{techno.name}", pyo.Var(within=pyo.NonNegativeReals))
        model.techno_vars[techno.name] = getattr(model, f"var_{techno.name}")