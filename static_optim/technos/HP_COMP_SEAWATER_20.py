def HP_COMP_SEAWATER_20(techno):
    #creating a 20MW HEAT PUMP using compressor and seawater

    # Source : https://ens.dk/en/our-services/projections-and-models/technology-data/technology-data-generation-electricity-and
    params = {"CAPEX": 0.51,    # [M€/MWh]
              "FOM": 4.253,     # [M€/MWh/y] 
              "VOM": 0.00127,   # [M€/MWh]          
              "lifetime": 25,   # [years]    
              "capacity": 20,   # [MW]  
              "land_use": 0.03} # [(m^2)/Wh]       
    HP_COMP_SEAWATER_20 = techno(params, "HP_COMP_SEAWATER_20")
    load_factor = 0.9 #to verify and change
    HP_COMP_SEAWATER_20.data_tech.loc["LTH", "out"] = load_factor * HP_COMP_SEAWATER_20.capacity * 8760 # [MWh_th/year]          
    HP_COMP_SEAWATER_20.data_tech.loc["ELEC", "in"] = load_factor * HP_COMP_SEAWATER_20.capacity / 3.7 * 8760 # [MWh_e/year]    
    return HP_COMP_SEAWATER_20
