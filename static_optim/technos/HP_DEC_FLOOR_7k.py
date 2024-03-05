def HP_DEC_FLOOR_7k(techno):
    #creating a Heat pump, Ground source - single-family house - existing building,floor heating 

    # Source : https://ens.dk/en/our-services/projections-and-models/technology-data/technology-data-individual-heating-plants
    params = {"CAPEX": 0.01451, # [M€]
              "FOM": 0.000287,  # [M€/y] 
              "VOM": 0,         # [M€]          
              "lifetime": 20,   # [years]    
              "capacity": 0.007,# [MW]
              "capacity_unit": "MW_th", 
              "land_use": 0.3}  # [(m^2)]   hypotetic    
    HP_DEC_FLOOR_7k = techno(params, "HP_DEC_FLOOR_7k")
    load_factor = 0.7 #hypotetic, to verify and change
    HP_DEC_FLOOR_7k.data_tech.loc["LTH", "out"] = load_factor * HP_DEC_FLOOR_7k.capacity * 8760        # [MWh_th/year]          
    HP_DEC_FLOOR_7k.data_tech.loc["ELEC", "in"] = load_factor * HP_DEC_FLOOR_7k.capacity / 4.45 * 8760 # [MWh_e/year]    
    return HP_DEC_FLOOR_7k
