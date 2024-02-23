import pyomo.environ as pyo
import pandas as pd

model = pyo.ConcreteModel()

"""

Foreword and convention
The default scales are GW, GWh, Mpassenger (refer to energy scope data)

"""

#References in GW or GWh ! 
data_tech = pd.read_excel('data/energyscope.xlsx', sheet_name='3.2 TECH')
data_tech = data_tech.rename(columns={"param:": "param"})
data_tech = data_tech.drop(data_tech.columns[0], axis=1)

#================================ PARAMETERS =================================================

##ELEC
#elec data
model.WT_data   = data_tech[data_tech['param'] == 'WIND_OFFSHORE']
# model.WT_data["load_factor"] = 0.5
model.PV_data   = data_tech[data_tech['param'] == 'PV']
# model.PV_data["load_factor"] = 0.118

##HEAT
#LTH data
model.GEOT_data         = data_tech[data_tech['param'] == 'GEOTHERMAL']
model.DHN_HP_ELEC       = data_tech[data_tech['param'] == 'DHN_HP_ELEC']
model.DHN_COGEN_WASTE   = data_tech[data_tech['param'] == 'DHN_COGEN_WASTE']
model.DHN_SOLAR_THERMAL = data_tech[data_tech['param'] == 'DHN_SOLAR_THERMAL']
#HHT data
model.IND_DIRECT_ELEC   = data_tech[data_tech['param'] == 'IND_DIRECT_ELEC']

### mobility data
#passengers
model.CAR_BEV           = data_tech[data_tech['param'] == 'CAR_BEV']
#freight
model.TRUCK_ELEC        = data_tech[data_tech['param'] == 'TRUCK_ELEC']


#================================ VARIABLES =================================================

## demand  
model.dem_elec          = pyo.Set(initialize=['ELEC'])
model.dem_heat          = pyo.Set(initialize=['HLT', 'HHT'])
model.dem_mobility      = pyo.Set(initialize=['PASSENGER_MOBILITY', 'FREIGHT_MOBILITY'])

model.var_dem_elec      = pyo.Var(model.dem_elec, domain=pyo.NonNegativeReals, initialize={'ELEC': 3.027})
model.var_dem_heat      = pyo.Var(model.dem_heat, domain=pyo.NonNegativeReals, initialize={'HLT': 9.067, 'HHT': 0.055})
model.var_dem_mobility  = pyo.Var(model.dem_mobility, domain=pyo.NonNegativeReals, initialize={'PASSENGER_MOBILITY': 2.6, 'FREIGHT_MOBILITY': 3.085})


## supply
model.supp_elec         = pyo.Set(initialize = ["WT", "PV"]) 
model.supp_heat         = pyo.Set(initialize = ["DHN_HP_ELEC", "DHN_COGEN_WASTE", "DHN_DEEP_GEO", "DHN_SOLAR_THERMAL", "IND_DIRECT_ELEC"])
model.supp_mobility     = pyo.Set(initialize = ["CAR_BEV", "TRUCK_ELEC"])

model.var_supp_elec     = pyo.Var(model.supp_elec, domain=pyo.NonNegativeReals)
model.var_supp_heat     = pyo.Var(model.supp_heat, domain=pyo.NonNegativeReals)
model.var_supp_mobility = pyo.Var(model.supp_mobility, domain=pyo.NonNegativeReals)

#================================ CONSTRAINTS =================================================

def elec_balance_rule(model):
    production = model.var_supp_elec['WT'] + model.var_supp_elec['PV']
    COP = 3 # to be updated
    consumption = model.var_dem_elec['ELEC'] 
    consumption += (model.var_supp_heat['DHN_HP_ELEC']+model.var_supp_heat['DHN_COGEN_WASTE'])*COP
    #add mobility
    return production == consumption
    
model.elec_balance = pyo.Constraint(expr = elec_balance_rule(model))

model.LTH_balance  = pyo.Constraint(expr = model.var_supp_heat['DHN_HP_ELEC'] + model.var_supp_heat['DHN_COGEN_WASTE'] + model.var_supp_heat['DHN_SOLAR_THERMAL'] + model.var_supp_heat["DHN_DEEP_GEO"] == model.var_dem_heat['HLT'])
model.HHT_balance  = pyo.Constraint(expr = model.var_supp_heat['IND_DIRECT_ELEC'] == model.var_dem_heat['HHT'])

model.passenger_mobility_balance    = pyo.Constraint(expr = model.var_supp_mobility['CAR_BEV'] == model.var_dem_mobility['PASSENGER_MOBILITY'])
model.freight_mobility_balance      = pyo.Constraint(expr = model.var_supp_mobility['TRUCK_ELEC'] == model.var_dem_mobility['FREIGHT_MOBILITY'])

#================================ OBJECTIVE =================================================
def obj_function(model):
    # cost = model.var_supp_elec['WT']*(model.WT_data['c_inv']/model.WT_data['lifetime'] + model.WT_data['c_maint'])
    # cost += model.var_supp_elec['PV']*(model.PV_data['c_inv']/model.PV_data['lifetime'] + model.PV_data['c_maint'])
    # cost += model.var_supp_heat['DHN_HP_ELEC']*(model.DHN_HP_ELEC['c_inv']/model.DHN_HP_ELEC['lifetime'] + model.DHN_HP_ELEC['c_maint'])
    # cost += model.var_supp_heat['DHN_COGEN_WASTE']*(model.DHN_COGEN_WASTE['c_inv']/model.DHN_COGEN_WASTE['lifetime'] + model.DHN_COGEN_WASTE['c_maint'])
    # cost += model.var_supp_heat['DHN_SOLAR_THERMAL']*(model.DHN_SOLAR_THERMAL['c_inv']/model.DHN_SOLAR_THERMAL['lifetime'] + model.DHN_SOLAR_THERMAL['c_maint'])
    # cost += model.var_supp_heat['DHN_DEEP_GEO']*(model.GEOT_data['c_inv']/model.GEOT_data['lifetime'] + model.GEOT_data['c_maint'])
    # cost += model.var_supp_heat['IND_DIRECT_ELEC']*(model.IND_DIRECT_ELEC['c_inv']/model.IND_DIRECT_ELEC['lifetime'] + model.IND_DIRECT_ELEC['c_maint'])
    return model.var_supp_elec["WT"]*300 + model.var_supp_elec["PV"]*150 + model.var_supp_heat["DHN_HP_ELEC"]*100 + model.var_supp_heat["DHN_COGEN_WASTE"]*200 + model.var_supp_heat["DHN_SOLAR_THERMAL"]*100 + model.var_supp_heat["DHN_DEEP_GEO"]*200 + model.var_supp_heat["IND_DIRECT_ELEC"]*100 + model.var_supp_mobility["CAR_BEV"]*100 + model.var_supp_mobility["TRUCK_ELEC"]*100

model.objective = pyo.Objective(rule=obj_function, sense=pyo.minimize)

model.dual = pyo.Suffix(direction=pyo.Suffix.IMPORT)
model.rc = pyo.Suffix(direction=pyo.Suffix.IMPORT)

solver = pyo.SolverFactory('gurobi')
solver.solve(model)

# model.pprint()
model.display()
# model.dual.display()
# model.rc.display()