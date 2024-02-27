import numpy as np 
def WT(techno):


    # Bullshit data en attendant
    params = {"CAPEX": 0,    #M€/MW      
              "FOM": 0,   #M€/MW/y    
              "VOM": 0,         #M€/MWh
              "lifetime": 0,
              "capacity": 0}    #MW

    WT = techno(params, "WT")
    load_factor = np.full(8760,0.4811) # Useless ?
    Wind_speed = np.full(8760,3) # Bullshit data-a prendre de l'excel
    Wind_energy = (Wind_speed**3) * 0.5 * 1.2
    Efficiency = 0.59   # J'ai ici mis Betz limit mais y a plus précis en fonction du modele de l'éolienne (fonction de la vit,...)
    WT.data_tech.loc["ELEC","out"] = np.sum(Wind_energy)*Efficiency   

