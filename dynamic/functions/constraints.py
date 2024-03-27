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
    POST: for each time t of T, create a balance constraint for each carrier
    # """
    for CAD in ["ELEC", "LTH"]:
        setattr(model, f"constraint_{CAD}", pyo.ConstraintList())
        constraint = getattr(model, f"constraint_{CAD}")
        for t in range(model.T):
            constraint.add(carrier_balance(model, CAD, t))

def carrier_balance(model, carrier, t):
    """
    PRE : takes a pyomo model containing a list of techno objects stored in a list accessible through model.techno_objects
    POST: create a pyomo constraint, ensuring the balance for the carrier
    """
    demand  = model.demand[carrier][t]
    supply  = 0
    for techno in model.techno_objects.values():
        supply += techno.balance[carrier][t] if carrier in techno.balance else 0.0
    if model.debug : print("{} balance : supply = {} | demand = {} \n".format(carrier, supply, demand))
    return demand == supply

