import pyomo.environ as pyo
import pandas as pd


#References in GW or GWh ! 
data_tech = pd.read_excel('data/energyscope.xlsx', sheet_name='3.2 TECH')
data_tech = data_tech.rename(columns={"param:": "param"})
data_tech = data_tech.drop(data_tech.columns[0], axis=1)


#================================ PARAMETERS =================================================
def define_parameters(model):
    ##ELEC
    #elec data
    model.WT_data   = data_tech[data_tech['param'] == 'WIND_OFFSHORE']
    # model.WT_data["load_factor"] = 0.5
    model.PV_data   = data_tech[data_tech['param'] == 'PV']
    # model.PV_data["load_factor"] = 0.118

    model.demand_elec = 3.027
