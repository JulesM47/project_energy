import pyomo.environ as pyo
import pandas as pd

#================================ CONSTRAINTS =================================================
def define_constraints(model):
    """
    PRE : takes a pyomo model containing a list of techno objects stored in a list accessible through model.techno_objects
    POST : instantiate the constraints of the model from the parameter of each techno_object
    """
    set_carrier_constraints(model)
    if model.mobility_mix != None: set_constraint_mobility_mix(model)
    if model.mobility_absolute != None: set_constraint_mobility_absolute(model)
    set_constraint_mobility_between_islands(model)
    model.ch4_production  = pyo.Constraint(rule=maxCH4production(model))
    set_consrtaint_HP(model)



def set_carrier_constraints(model):
    """
    PRE : takes a pyomo model containing a list of techno objects stored in a list accessible through model.techno_objects
    POST: set a constraint model.carrier_balance for each carrier balance
    # """
    model.elec_balance  = pyo.Constraint(rule=carrier_balance(model, "ELEC"))
    model.lth_balance   = pyo.Constraint(rule=carrier_balance(model, "LTH"))
    model.hth_balance   = pyo.Constraint(rule=carrier_balance(model, "HTH"))
    for island in ["A", "B", "C"]:
        setattr(model, f"mpl_balance_{island}", pyo.Constraint(rule=carrier_balance(model, f"MPL_{island}")))
        setattr(model, f"mgl_balance_{island}", pyo.Constraint(rule=carrier_balance(model, f"MGL_{island}")))
    model.mps_balance    = pyo.Constraint(rule=carrier_balance(model, "MPS"))
    model.mgs_balance   = pyo.Constraint(rule=carrier_balance(model, "MGS"))
    model.h2_balance    = pyo.Constraint(rule=carrier_balance(model, "H2"))
    model.ch4_balance   = pyo.Constraint(rule=carrier_balance(model, "CH4"))
    # for carrier in model.carriers:
    #     setattr(model, f"constraint_{carrier.lower()}", pyo.Constraint(rule=carrier_balance(model, carrier)))

def set_constraint_mobility_mix(model):
    """
    PRE : takes a pyomo model containing a list of techno objects stored in a list accessible through model.techno_objects
    POST: set a constraint model.mobility_mix for each carrier balance
    """
    for techno in model.techno_objects:
        #extract the key and the bound from the mobility_mix dictionary if the techno is in the dictionary
        bound = model.mobility_mix.get(techno.name, None)
        if bound is None:
            bound = model.mobility_mix.get(techno.name[:-2], None)
            if bound is None:
                continue
        var = model.techno_vars[techno.name]
        for island in ["A", "B", "C"]:
            output = techno.data_tech.loc["MPL_"+island]["out"]
            if output == 0.0: continue
            print("setting mobility mix constraint for {} between {} and {}".format(techno.name, bound[0], bound[1]))
            setattr(model, f"constraint_mobility_mix_{techno.name}_lower", pyo.Constraint(expr=var*output >= 0.01*bound[0]*model.demand["MPL_"+island]))
            setattr(model, f"constraint_mobility_mix_{techno.name}_upper", pyo.Constraint(expr=var*output <= 0.01*bound[1]*model.demand["MPL_"+island]))

def set_consrtaint_HP(model):
    for techno in model.techno_objects:
        bound = model.hp_mix.get(techno.name, None)
        if bound is None:
            bound = model.mobility_mix.get(techno.name[:-2], None)
            if bound is None:
                continue
        var = model.techno_vars[techno.name]
        output = techno.data_tech.loc["LTH"]["out"]
        if output == 0.0: continue
        print("setting hp mix constraint for {} between {} and {}".format(techno.name, bound[0], bound[1]))
        setattr(model, f"constraint_hp_mix_{techno.name}_lower", pyo.Constraint(expr=var*output >= 0.01*bound[0]*model.demand["LTH"]))
        setattr(model, f"constraint_hp_mix_{techno.name}_upper", pyo.Constraint(expr=var*output <= 0.01*bound[1]*model.demand["LTH"]))
        


def set_constraint_mobility_absolute(model):
    """
    PRE : takes a pyomo model containing a list of techno objects stored in a list accessible through model.techno_objects
    POST: set a constraint model.mobility_absolute for each carrier balance
    """
    for techno in model.techno_objects:
        #extract the key and the bound from the mobility_absolute dictionary if the techno is in the dictionary
        bound = model.mobility_absolute.get(techno.name, None)
        if bound is None: 
            bound = model.mobility_absolute.get(techno.name[:-2], None)
            if bound is None:
                continue
        print("setting mobility absolute number constraint for {} between {} and {}".format(techno.name, bound[0], bound[1]))
        var = model.techno_vars[techno.name]
        setattr(model, f"constraint_mobility_absolute_{techno.name}_lower", pyo.Constraint(expr=var >= bound[0]))
        setattr(model, f"constraint_mobility_absolute_{techno.name}_upper", pyo.Constraint(expr=var <= bound[1]))
        


def set_constraint_mobility_between_islands(model):
    """
    PRE: takes a pyomo model containing a list of techno objects stored in a list accessible through model.techno_objects
    POST: set the number of boats to 1
    """
    var = model.techno_vars["BOAT_H2"]
    setattr(model, f"constraint_mobility_between_islands_Boat", pyo.Constraint(expr=var >= 1))

def carrier_balance(model, carrier):
    """
    PRE : takes a pyomo model containing a list of techno objects stored in a list accessible through model.techno_objects
    POST: create a pyomo constraint, ensuring the balance for the carrier
    """
    demand  = model.demand[carrier]
    supply  = 0
    for techno in model.techno_objects:
        tech_out = techno.data_tech.loc[carrier]["out"]
        tech_in  = techno.data_tech.loc[carrier]["in"]
        if tech_out != 0:
            supply += tech_out*model.techno_vars[techno.name] 
        if tech_in != 0:
            demand += tech_in*model.techno_vars[techno.name]

    if model.debug : print("{} balance : supply = {} | demand = {} \n".format(carrier, supply, demand))
    return demand == supply

def maxCH4production(model):
    available_inputs  =  {"Food": 370, "P&C": 460, "Timber": 0}     # {"Type of waste": [t of intrant]}
    methanogene_capacity = {"Food": 115, "P&C": 300, "Timber": 279} # {"Type of waste": [Nm^3_CH4/t of intrant]}
    MWh_CH4_factor  = 11/1e3 # [MWh/Nm^3_CH4]
    supply  = 0 # [MWhCH4]
    for type_of_waste in available_inputs.keys():
        supply += available_inputs[type_of_waste] * methanogene_capacity[type_of_waste]*MWh_CH4_factor
    
    for techno in model.techno_objects:
        if techno.name in ["WASTE_to_CH4_10"]: 
            tech_out   = techno.data_tech.loc["CH4"]["out"]
            CH4_output = tech_out*model.techno_vars[techno.name] 
    return supply >= CH4_output

    # for techno in model.techno_objects:
    #     if techno.name in ["WASTE_to_CH4_10"]: 
    #         demand += techno.data_tech.loc["WASTE"]["in"]*model.techno_vars[techno.name] * 1e3 / 11 # 1e3 [kwh/Mwh] & 11 [kWh/Nm^3_CH4]
    # print("SUPPLY:",supply, "\n", "DEMAND:", demand)
    # return demand <= supply

