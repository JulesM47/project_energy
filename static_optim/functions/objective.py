import pyomo.environ as pyo
import pandas as pd


#================================ OBJECTIVE =================================================
def define_objective(model):
    def obj_function(model):
        """
        PRE : takes a pyomo model containing a list of techno objects stored in a list accessible through model.techno_objects
        POST: create a pyomo objective function, minimizing the annualized cost of the system
        """
        return sum(model.techno_objects[name].annualized_cost * model.techno_objects[name].var for name in model.techno_objects)
    
    model.objective = pyo.Objective(rule=obj_function, sense=pyo.minimize)
