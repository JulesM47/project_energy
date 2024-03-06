import pyomo.environ as pyo
import pandas as pd

#================================ CONSTRAINTS =================================================
def define_constraints(model):
    """
    PRE : takes a pyomo model containing a list of techno objects stored in a list accessible through model.techno_objects
    POST : instantiate the constraints of the model from the parameter of each techno_object
    """
    set_carrier_constraints(model)
    set_constraint_mobility_mix(model)
    set_constraint_mobility_between_islands(model)
    set_constraint_input_waste(model)


def set_carrier_constraints(model):
    """
    PRE : takes a pyomo model containing a list of techno objects stored in a list accessible through model.techno_objects
    POST: set a constraint model.carrier_balance for each carrier balance
    # """
    model.elec_balance  = pyo.Constraint(rule=carrier_balance(model, "ELEC"))
    model.lth_balance   = pyo.Constraint(rule=carrier_balance(model, "LTH"))
    model.hth_balance   = pyo.Constraint(rule=carrier_balance(model, "HTH"))
    model.mp_balance    = pyo.Constraint(rule=carrier_balance(model, "MP"))
    # model.mg_balance   = pyo.Constraint(rule=carrier_balance(model, "MG"))
    model.h2_balance    = pyo.Constraint(rule=carrier_balance(model, "H2"))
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
        if bound is None: continue
        print("setting mobility mix constraint for {} between {} and {}".format(techno.name, bound[0], bound[1]))
        var = model.techno_vars[techno.name]
        output = techno.data_tech.loc["MP"]["out"]
        setattr(model, f"constraint_mobility_mix_{techno.name}_lower", pyo.Constraint(expr=var*output >= bound[0]*model.demand["MP"]))
        setattr(model, f"constraint_mobility_mix_{techno.name}_upper", pyo.Constraint(expr=var*output <= bound[1]*model.demand["MP"]))

def set_constraint_mobility_between_islands(model):
    """
    PRE: takes a pyomo model containing a list of techno objects stored in a list accessible through model.techno_objects
    POST: set the number of boats to 1
    """
    var = model.techno_vars["BOAT_H2"]
    setattr(model, f"constraint_mobility_between_islands_Boat", pyo.Constraint(expr=var >= 1))

def set_constraint_input_waste(model):
    model.max_food_w    = pyo.Constraint(rule=maxOrganic(model, "Food Waste"))
    model.max_paper_w   = pyo.Constraint(rule=maxOrganic(model, "Paper/cardboard"))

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

def maxOrganic(model, waste_in_type):
    available_inputs      = {"Food Waste": 986, "Paper/cardboard": 2073} # in MWh (food waste in biomethanisation, paper/cardboard to burn)
    demand  = 0
    supply  = available_inputs[waste_in_type]
    for techno in model.techno_objects:
        if techno.name in ["CHP_WASTE_10k", "CHP_STIRLING_BIOMASS_40k", "CHP_WASTE_8M"]: #add other biomass users if needed
            demand += techno.data_tech.loc["ELEC"]["out"]*model.techno_vars[techno.name]*techno.other_params["factor_elec_to_waste"]
    print("SUPPLY:",supply, "\n", "DEMAND:", demand)
    return demand <= supply

