def CHP_CH4_10k(techno):
    #creating a 10kWe CH4 CHP 'SOLO Stirling 161' (only the engine)
    # https://fr.scribd.com/document/353312261/SOLO-Stirling-161

    # Source : 
    params = {"CAPEX": 0.023,           # [M€]          https://www.voiles-aventures.com/shop/_download/ce3f201b88730e9e4f89fbe2067a92bb4852a3ea
              "FOM": 0.04*0.023,        # [M€/y] 
              "VOM": 2.5e-5,            # [M€/MWh_e]    https://www.reseau-pwdr.be/sites/default/files/140714_carnet_biomethanisation_agricole.pdf https://www.ale08.org/L-experience-de-la.html       
              "lifetime": 25,           # [years]
              "capacity": [0.01, 0.026],# SEE BELOW 
              "capacity_e": 0.01,       # [MW_e]
              "capacity_h": 0.026,      # [MW_h]    
              "capacity_unit": ["MW_e", "MW_th"], 
              "land_use": 0.9,
              "display_name": "CHP"}          # [(m^2)]  
    
    CHP_CH4_10k = techno(params, "CHP_CH4_10k")
    CHP_CH4_10k.capacity_e = params["capacity_e"]
    CHP_CH4_10k.capacity_h = params["capacity_h"]
    load_factor = 0.95 #max

    CHP_CH4_10k.data_tech.loc["ELEC", "out"]    = CHP_CH4_10k.capacity_e * 8760 * load_factor       # [MWh_e/year] 
    CHP_CH4_10k.data_tech.loc["LTH", "out"]     = CHP_CH4_10k.capacity_h * 8760 * load_factor       # [MWh_h/year]  
    CHP_CH4_10k.data_tech.loc["CH4", "in"]      = CHP_CH4_10k.data_tech.loc["ELEC", "out"] * 100/25 # [MWh_CH4/year]
    return CHP_CH4_10k
