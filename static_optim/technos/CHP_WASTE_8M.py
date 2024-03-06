def CHP_WASTE_8M(techno):
    #creating a 20MW Waste CHP 

    # Source : https://ens.dk/en/our-services/projections-and-models/technology-data/technology-data-generation-electricity-and
    params = {"CAPEX": 87.56,      # [M€]
              "FOM": 3.48,          # [M€/y] 
              "VOM": 2.77e-5,          # [M€/MWh_e]          
              "lifetime": 25,       # [years]
              "capacity": [7.96, 27.45], # SEE BELOW 
              "capacity_e": 7.96,   # [MW_e]
              "capacity_h": 27.45,   # [MW_h]    to verify 
              "capacity_unit": ["MW_e", "MW_th"], 
              "land_use": 2e4}      # [(m^2)]  (only the power plant)
    
    CHP_WASTE_8M = techno(params, "CHP_WASTE_8M")
    CHP_WASTE_8M.capacity_e = params["capacity_e"]
    CHP_WASTE_8M.capacity_h = params["capacity_h"]
    load_factor = 0.923 #max
    CHP_WASTE_8M.other_params = {"factor_elec_to_waste": 100/22}

    CHP_WASTE_8M.data_tech.loc["LTH", "out"]   = load_factor * CHP_WASTE_8M.capacity_h * 8760*load_factor  # [MWh_h/year]          
    CHP_WASTE_8M.data_tech.loc["ELEC", "out"]  = load_factor * CHP_WASTE_8M.capacity_e * 8760*load_factor  # [MWh_e/year]   
    return CHP_WASTE_8M
