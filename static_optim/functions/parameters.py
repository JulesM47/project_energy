import pyomo.environ as pyo
import pandas as pd


#References in GW or GWh ! 
data_tech = pd.read_excel('data/energyscope.xlsx', sheet_name='3.2 TECH')
data_tech = data_tech.rename(columns={"param:": "param"})
data_tech = data_tech.drop(data_tech.columns[0], axis=1)


#================================ PARAMETERS =================================================
def define_parameters(model):
    """
    PRE: model is a pyomo model containing a list of techno_objects accessible through model.techno_object
    POST: instantiate the parameters of the model from the parameter of each techno_object
    """
