import numpy as np
import pyomo.environ as pyo
def E_BATT(techno, model):
    name    = "E_BATT"
    tech_df = model.df[model.df["name"] == name]
    E_BATT = techno(tech_df, name, model)
    
    return E_BATT

