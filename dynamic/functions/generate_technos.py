import pandas as pd
#from file classes in folder functions import the classes renewable, storage, general
from functions.classe import renewable, storage, general, transport
def generate_technologies(model):
    """
    PRE : model is a pyomo model containing the following attributes:
        - model.df : a pandas dataframe containing the parameters of the technologies
        - model.techno_names : a list of the names of the technologies to be created
    POST :
        Return a dictionnary containing all the  the technologies contained in the model.techno_names list
        The dictionnary is organised as follow:
        - The keys are the type of technology (renewable, storage, general) as declared
        - The values are a list of the technologies of the corresponding type
        Each technology is created based on its type indicated in the dataframe
    """
    model.types             = {"renewable": renewable, "storage": storage, "general": general, "transport": transport}
    model.techno_objects    = {}
    techno_to_create        = model.techno_names + model.mobility_names
    for techno_name in techno_to_create:
        generate_techno(techno_name,model)
        # if model.techno_objects[techno_name].CAD_in == "ELEC" and model.techno_objects[techno_name].type == "transport":
        #     generate_techno(techno_name+"_BATT",model)

def generate_techno(techno_name,model):
    if model.debug: print(f"Creating {techno_name}")
    techno_df = model.df[model.df["display_name"] == techno_name]
    techno = model.types[techno_df["type"].values[0]](techno_df, model)
    if model.debug: print(techno)
    model.techno_objects[techno.display_name] = techno