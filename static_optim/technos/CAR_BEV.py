
def CAR_BEV(techno):
    #creating a Battery Electric Vehicle
    
    #données bidon pour l'instant
    params = {"CAPEX": 0.449,   
              "FOM": 0.00725,      
              "VOM": 0,         
              "lifetime": 25,
              "capacity": 2}    #passenger-km

    CAR_BEV = techno(params, "CAR_BEV")
    load_factor = 1        
    CAR_BEV.data_tech.loc["MP", "out"] = load_factor*CAR_BEV.capacity    
    CAR_BEV.data_tech.loc["ELEC", "in"] = 0.2*CAR_BEV.capacity    #MWh per year
    return CAR_BEV
