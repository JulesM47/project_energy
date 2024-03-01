def DEC_HP_ELEC(techno):
    #creating a Heat pump, Ground source - single-family house - existing building, floor heating

    # Source : https://ens.dk/en/our-services/projections-and-models/technology-data/technology-data-individual-heating-plants
    params = {"CAPEX": 0.01451, # [M€]
              "FOM": 0.000287,  # [M€/y] 
              "VOM": 0,         # [M€]          
              "lifetime": 20,   # [years]    
              "capacity": 0.007,# [MW]  
              "land_use": 0.3}  # [(m^2)]   hypotetic    
    DEC_HP_ELEC = techno(params, "DEC_HP_ELEC")
    load_factor = 0.7 #to verify and change
    DEC_HP_ELEC.data_tech.loc["LTH", "out"] = load_factor * DEC_HP_ELEC.capacity * 8760 # [MWh_th/year]          
    DEC_HP_ELEC.data_tech.loc["ELEC", "in"] = load_factor * DEC_HP_ELEC.capacity / 4.45 * 8760 # [MWh_e/year]    
    return DEC_HP_ELEC
