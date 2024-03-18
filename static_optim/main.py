import pyomo.environ as pyo
import pandas as pd
from tabulate import tabulate
from analysis import print_results,analysis
from functions.parameters import define_parameters
from functions.variables import define_variables
from functions.constraints import define_constraints
from functions.objective import define_objective

#============================= files import =================================
from technos.PV import PV
from technos.WT import WT
from technos.THERMAL_SOLAR_PANEL import THERMAL_SOLAR_PANEL
from technos.CAR_BEV import CAR_BEV
from technos.CAR_GNV import CAR_GNV
from technos.HP_DEC_7k import HP_DEC_7k
from technos.HP_DEC_FLOOR_7k import HP_DEC_FLOOR_7k
from technos.CHP_STIRLING_BIOMASS_40k import CHP_STIRLING_BIOMASS_40k
from technos.CHP_CH4_10k import CHP_CH4_10k
from technos.WASTE_to_CH4_10 import WASTE_to_CH4_10
from technos.BOAT_H2 import BOAT_H2
from technos.ELEC_to_H2 import ELEC_to_H2
from technos.H2_IND_BOILER import H2_IND_BOILER
from technos.BIKE_ELEC import BIKE_ELEC
from technos.LIGHT_EV_TRUCK import LIGHT_EV_TRUCK
from technos.LIGHT_GNV_TRUCK import LIGHT_GNV_TRUCK
from technos.BUS_URBAIN_ELEC import BUS_URBAIN_ELEC
from technos.BUS_URBAIN_GNV import BUS_URBAIN_GNV
from technos.MOTO_ELEC import MOTO_ELEC
from technos.MINIBUS_ELEC import MINIBUS_ELEC
from technos.classes import techno
#============================= files import =================================

#pd.set_option('future.no_silent_downcasting', True)

# TODO:
# list of techno objects ==> transform into a dictionary



#============================= model definition =================================
model = pyo.ConcreteModel("Arran Islands Static")

"""
Foreword and convention
The default scales are MW, MWh, Mpassenger (refer to energy scope data)
"""
# Subscript:
# A for inishmore
# B for inishmaan
# C for inisheer

model.carriers              = ["ELEC", "LTH", "HTH", "MPL", "MPS", "MGL", "MGS"]
model.demand                = {"ELEC": 2260,
                                "LTH": 7815.4, 
                                "HTH": 55, 
                                "MPL_A": 5.66, "MPL_B": 0.06643, "MPL_C": 0.058254,
                                "MPS": 6.72, 
                                "MGL_A": 0.159, "MGL_B": 0.010512, "MGL_C": 0.007008,
                                "MGS": 0.192, 
                                "H2": 0,
                                "CH4":0}

model.techno_files          = [PV, WT, THERMAL_SOLAR_PANEL, CAR_BEV, CAR_GNV , HP_DEC_7k, BIKE_ELEC, HP_DEC_FLOOR_7k,CHP_STIRLING_BIOMASS_40k, CHP_CH4_10k, WASTE_to_CH4_10 ,BOAT_H2, ELEC_to_H2, H2_IND_BOILER, LIGHT_EV_TRUCK, LIGHT_GNV_TRUCK, MOTO_ELEC, MINIBUS_ELEC, BUS_URBAIN_ELEC, BUS_URBAIN_GNV]

model.techno_objects        = {}
for file in model.techno_files:
    obj = file(techno)
    obj = [obj] if type(obj) != list else obj
    for i in range(len(obj)):
        model.techno_objects[obj[i].name] = obj[i]

model.debug                 = False  #print results in the files
model.savefig               = True  #save the results in a file

#============================= constraints =================================
cases = {"DEFAULT": 0, 
         "SCENARIO_1": 1}
model.mobility_mix = None; model.mobility_absolute = None
CASE = cases["SCENARIO_1"]
# default case:
if CASE == cases["DEFAULT"]:
    model.mobility_absolute    = {"MINIBUS_ELEC"   : [0,30],
                               "BIKE_ELEC"  : [0, 0],
                               "BUS_URBAIN_GNV": [0,0],
                               "BUS_URBAIN_ELEC": [0,0]} # 30% of bike UK      source : https://discerningcyclist.com/bicycle-usage-statistics-by-country/
elif CASE == cases["SCENARIO_1"]:
    model.mobility_mix  = { "CAR_BEV":      [0, 100],
                            "CAR_GNV":      [0, 100],
                            "BIKE_ELEC":    [0, 30],
                            "MINIBUS_ELEC": [0, 80]}

model.hp_mix = {"HP_DEC_FLOOR_7k": [0, 20], "HP_DEC_7k": [0, 80]}

#============================= running model =================================
define_variables(model)
define_constraints(model)
define_objective(model)


solver = pyo.SolverFactory('gurobi')
solver.solve(model)
print("\n =================== Model Print ===================\n")

print_results(model)
analysis(model)
# model.pprint()