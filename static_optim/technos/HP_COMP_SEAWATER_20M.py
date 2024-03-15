def HP_COMP_SEAWATER_20M(techno):
    #creating a 20MW HEAT PUMP using compressor and seawater

    # Source : https://ens.dk/en/our-services/projections-and-models/technology-data/technology-data-generation-electricity-and
    params = {"CAPEX": 10.2,    # [M€]
              "FOM": 0.085,     # [M€/y] 
              "VOM": 0.00000127,# [M€/MWh]          
              "lifetime": 25,   # [years]    
              "capacity": 20,   # [MW]  
              "capacity_unit": "MW_th",
              "land_use": 600,
              "display_name": "Seawater HP 20M"}  # [(m^2)]       
    HP_COMP_SEAWATER_20M = techno(params, "HP_COMP_SEAWATER_20M")
    load_factor = 0.9 #hypotetic, to verify and change
    HP_COMP_SEAWATER_20M.data_tech.loc["LTH", "out"] = load_factor * HP_COMP_SEAWATER_20M.capacity * 8760       # [MWh_h/year]          
    HP_COMP_SEAWATER_20M.data_tech.loc["ELEC", "in"] = load_factor * HP_COMP_SEAWATER_20M.capacity / 3.7 * 8760 # [MWh_e/year]    
    return HP_COMP_SEAWATER_20M
