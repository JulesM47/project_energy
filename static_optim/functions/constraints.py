import pyomo.environ as pyo
import pandas as pd

#================================ CONSTRAINTS =================================================
def define_constraints(model):
    """
    PRE : takes a pyomo model containing a list of techno objects stored in a list accessible through model.techno_objects
    POST : instantiate the constraints of the model from the parameter of each techno_object
    """
    set_carrier_constraints(model)


def set_carrier_constraints(model):
    """
    PRE : takes a pyomo model containing a list of techno objects stored in a list accessible through model.techno_objects
    POST: set a constraint model.carrier_balance for each carrier balance
    # """
    model.elec_balance = pyo.Constraint(rule=carrier_balance(model, "ELEC"))
    # model.lth_balance  = pyo.Constraint(rule=carrier_balance(model, "LTH"))
    # model.hth_balance  = pyo.Constraint(rule=carrier_balance(model, "HTH"))
    # model.mp_balance   = pyo.Constraint(rule=carrier_balance(model, "MP"))
    # model.mg_balance   = pyo.Constraint(rule=carrier_balance(model, "MG"))
    # for carrier in model.carriers:
    #     setattr(model, f"constraint_{carrier.lower()}", pyo.Constraint(rule=carrier_balance(model, carrier)))


        
        

def carrier_balance(model, carrier):
    """
    PRE : takes a pyomo model containing a list of techno objects stored in a list accessible through model.techno_objects
    POST: create a pyomo constraint, ensuring the balance for the carrier
    """
    demand  = model.demand[carrier]
    supply  = 0
    for techno in model.techno_objects:
        supply += techno.data_tech.loc[carrier]["out"]*model.techno_vars[techno.name]
        demand += techno.data_tech.loc[carrier]["in"]*model.techno_vars[techno.name]

    if model.debug : print("{} balance : supply = {} | demand = {} \n".format(carrier, supply, demand))
    return demand == supply
