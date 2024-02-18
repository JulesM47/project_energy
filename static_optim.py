import pyomo.environ as pyo
import pandas as pd

model = pyo.ConcreteModel()

"""

Foreword and convention
The default scales are GW, GWh, Mpassenger (refer to energy scope data)

"""

#References in GW or GWh ! 
data_tech = pd.read_excel('data_energyscope.xlsx', sheet_name='3.2 TECH')
data_tech = data_tech.drop(data_tech.columns[0], axis=1)

#================================ PARAMETERS =================================================

##ELEC
#elec data
model.WT_data   = data_tech[data_tech['param'] == 'WIND_OFFSHORE']
model.WT_data["load_factor"] = 0.5
model.PV_data   = data_tech[data_tech['param'] == 'PV']
model.PV_data["load_factor"] = 0.118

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

## demand  
model.dem_elec          = pyo.Set(initialize=['ELEC'])
model.dem_heat          = pyo.Set(initialize=['HLT', 'HHT'])
model.dem_mobility      = pyo.Set(initialize=['PASSENGER_MOBILITY', 'FREIGHT_MOBILITY'])

model.var_dem_elec      = pyo.Var(model.dem_elec, domain=pyo.NonNegativeReals, initialize={'ELEC': 3.027})
model.var_dem_heat      = pyo.Var(model.dem_heat, domain=pyo.NonNegativeReals, initialize={'HLT': 9.067, 'HHT': 0.055})
model.var_dem_mobility  = pyo.Var(model.dem_mobility, domain=pyo.NonNegativeReals, initialize={'PASSENGER_MOBILITY': 2.6, 'FREIGHT_MOBILITY': 3.085})


#================================ VARIABLES =================================================

# Variables
model.supp_elec         = pyo.Set(initialize = ["WT", "PV"]) 
model.supp_heat         = pyo.Set(initialize = ["GEOT", "DHN_HP_ELEC", "DHN_COGEN_WASTE", "DHN_DEEP_GEO", "DHN_SOLAR_THERMAL"])
model.supp_mobility     = pyo.Set(initialize = ["CAR_BEV", "TRUCK_ELEC"])

model.var_supp_elec     = pyo.Var(model.supp_elec, domain=pyo.NonNegativeReals)
model.var_supp_heat     = pyo.Var(model.supp_heat, domain=pyo.NonNegativeReals)
model.var_supp_mobility = pyo.Var(model.supp_mobility, domain=pyo.NonNegativeReals)

#================================ CONSTRAINTS =================================================

model.elec_balance = pyo.Constraint(expr = model.var_supp_elec['WT'] + model.var_supp_elec['PV'] == model.var_dem_elec['ELEC'])

model.LTH_balance  = pyo.Constraint(expr = model.var_supp_heat['GEOT'] + model.var_supp_heat['DHN_HP_ELEC'] + model.var_supp_heat['DHN_COGEN_WASTE'] + model.var_supp_heat['DHN_SOLAR_THERMAL'] == model.var_dem_heat['HLT'])
model.HHT_balance  = pyo.Constraint(expr = model.var_supp_heat['DHN_DEEP_GEO'] == model.var_dem_heat['HHT'])

model.passenger_mobility_balance    = pyo.Constraint(expr = model.var_supp_mobility['CAR_BEV'] == model.var_dem_mobility['PASSENGER_MOBILITY'])
model.freight_mobility_balance      = pyo.Constraint(expr = model.var_supp_mobility['TRUCK_ELEC'] == model.var_dem_mobility['FREIGHT_MOBILITY'])

# model.objective = pyo.Objective(expr=model.boatsCH4*model.volumeBoat*model.densityCH4*model.H2inCH4+model.boatsNH3*model.volumeBoat*model.densityNH3*model.H2inNH3, sense=pyo.maximize)


# print(model.boatsCH4.value)
# print(model.boatsNH3.value)
# #print all variable values 
# model.pprint()
# model.display()
# model.dual.display()
# model.rc.display()