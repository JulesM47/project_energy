import numpy as np
import pyomo.environ as pyo
def PV(techno, model):
    name    = "PV"
    tech_df = model.df[model.df["name"] == name]
    PV = techno(tech_df, name, model)
    
    return PV

