def CHP_WASTE_10k(techno):
    #creating a 10kW Waste CHP 

    # Source : https://www.reseau-pwdr.be/sites/default/files/140714_carnet_biomethanisation_agricole.pdf https://www.ale08.org/L-experience-de-la.html
    params = {"CAPEX": 0.15,      # [M€]
              "FOM": 0.0225,          # [M€/y] 
              "VOM": 2.5e-5,          # [M€/MWh_e]          
              "lifetime": 25,       # [years]
              "capacity": [0.01, 0.033], # SEE BELOW 
              "capacity_e": 0.01,   # [MW_e]
              "capacity_h": 0.033,   # [MW_h]    to verify 
              "capacity_unit": ["MW_e", "MW_th"], 
              "land_use": 2e2}      # [(m^2)]  (only the power plant)
    
    CHP_WASTE_10k = techno(params, "CHP_WASTE_10k")
    CHP_WASTE_10k.capacity_e = params["capacity_e"]
    CHP_WASTE_10k.capacity_h = params["capacity_h"]
    load_factor = 0.95 #max
    CHP_WASTE_10k.other_params = {"factor_elec_to_waste": 100/25}

    CHP_WASTE_10k.data_tech.loc["LTH", "out"]   = load_factor * CHP_WASTE_10k.capacity_h * 8760*load_factor  # [MWh_h/year]          
    CHP_WASTE_10k.data_tech.loc["ELEC", "out"]  = load_factor * CHP_WASTE_10k.capacity_e * 8760*load_factor  # [MWh_e/year]   
    return CHP_WASTE_10k
