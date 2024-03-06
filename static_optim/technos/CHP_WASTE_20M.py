def CHP_WASTE_20M(techno):
    #creating a 20MW Waste CHP 
    ### WARNING !!!!### We need the waste disponibility on the island

    # Source : https://ens.dk/en/our-services/projections-and-models/technology-data/technology-data-generation-electricity-and
    params = {"CAPEX": 178.66,      # [M€]
              "FOM": 5.18,          # [M€/y] 
              "VOM": 5e-4,          # [M€/MWh_e]          
              "lifetime": 25,       # [years]
              "capacity": [18.6, 67.7], # SEE BELOW 
              "capacity_e": 18.6,   # [MW_e]
              "capacity_h": 67.7,   # [MW_h]    to verify 
              "capacity_unit": ["MW_e", "MW_th"], 
              "land_use": 3e4}      # [(m^2)]  (only the power plant)
    
    CHP_WASTE_20M = techno(params, "CHP_WASTE_20M")
    CHP_WASTE_20M.capacity_e = params["capacity_e"]
    CHP_WASTE_20M.capacity_h = params["capacity_h"]
    load_factor = 0.9 #hypotetic, to verify and change
    CHP_WASTE_20M.data_tech.loc["LTH", "out"]   = load_factor * CHP_WASTE_20M.capacity_h * 8760*load_factor  # [MWh_h/year]          
    CHP_WASTE_20M.data_tech.loc["ELEC", "out"]  = load_factor * CHP_WASTE_20M.capacity_e * 8760*load_factor  # [MWh_e/year] 
    CHP_WASTE_20M.other_params                  = {"factor_elec_to_waste": 5} #to verify   
    return CHP_WASTE_20M
