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
from technos.BUS_ELEC import BUS_ELEC
from technos.CAR_BEV import CAR_BEV
from technos.HP_DEC_7k import HP_DEC_7k
from technos.HP_DEC_FLOOR_7k import HP_DEC_FLOOR_7k
from technos.CHP_STIRLING_BIOMASS_40k import CHP_STIRLING_BIOMASS_40k
from technos.BOAT_H2 import BOAT_H2
from technos.ELEC_to_H2 import ELEC_to_H2
from technos.H2_IND_BOILER import H2_IND_BOILER
from technos.BIKE_ELEC import BIKE_ELEC
from technos.classes import techno
#============================= files import =================================

#pd.set_option('future.no_silent_downcasting', True)

model = pyo.ConcreteModel("Arran Islands Static")

"""
Foreword and convention
The default scales are MW, MWh, Mpassenger (refer to energy scope data)
"""

model.carriers              = ["ELEC", "LTH", "HTH", "MP", "MG"]
model.demand                = {"ELEC": 3026.709, "LTH": 9066.43, "HTH": 55, "MP": 10.11, "MG": 7.33, "H2": 0}
model.techno_files          = [PV, WT, BUS_ELEC, CAR_BEV, HP_DEC_7k, HP_DEC_FLOOR_7k, CHP_STIRLING_BIOMASS_40k, BOAT_H2, ELEC_to_H2, H2_IND_BOILER, BIKE_ELEC] #edit this list to add more techno
#don't add CHP --> multi output problem in annualized cost, COMP_SEAWATER_20M removed
model.techno_objects        = [file(techno) for file in model.techno_files]
model.techno_vars           = {}
model.debug                 = True  #print results in the files
model.mobility_mix          = {"CAR_BEV"    : [0.3,1], #choice min-max
                               "BUS_ELEC"   : [0,0.8],
                               "BIKE_ELEC"  : [0.0, 0.3]} # 30% of bike UK      source : https://discerningcyclist.com/bicycle-usage-statistics-by-country/

define_variables(model)
define_constraints(model)
define_objective(model)


solver = pyo.SolverFactory('gurobi')
solver.solve(model)
print("\n =================== Model Print ===================\n")

print_results(model)
analysis(model)
# model.pprint()