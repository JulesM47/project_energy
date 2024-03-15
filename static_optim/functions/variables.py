import pyomo.environ as pyo
import pandas as pd



#================================ VARIABLES =================================================
def define_variables(model):
    """
    PRE: model is a pyomo model containing a list of techno_objects accessible through model.techno_object
    POST: create a pyomo variable for each techno 
    """
    for name in model.techno_objects:
        techno = model.techno_objects[name]
        setattr(model, f"var_{techno.name}", pyo.Var(within=pyo.NonNegativeReals))
        model.techno_objects[techno.name].var = getattr(model, f"var_{techno.name}")