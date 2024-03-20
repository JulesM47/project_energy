import numpy as np
import pyomo.environ as pyo
def HP(techno, model):
    name    = "HP"
    tech_df = model.df[model.df["name"] == name]
    HP = techno(tech_df, name, model)
    
    return HP

