def CHP_STIRLING_BIOMASS_40k(techno):
    ### 
    #creating a Stirling engine - back pressure - biomass - medium  
    # SOURCE: https://backend.orbit.dtu.dk/ws/portalfiles/portal/4544497/Niels.pdf
    ### WARNING !!!!### READ THE PAPER TO SEE WICH BIOMASS (CAN WE USE PAPER? OR NH4 FROM WASTE) AND ADD THE PRICE OF THE BIOMETHANISATION IF WE CAN USE WASTE 

    # Source : https://ens.dk/en/our-services/projections-and-models/technology-data/technology-data-generation-electricity-and
    params = {"CAPEX": 0.1616,          # [M€]       (only the engine)
              "FOM": 1.3611e-3,         # [M€/y]     (only the engine)
              "VOM": 2.233e-5,          # [M€/MWh_e] (only the engine)        
              "lifetime": 15,           # [years]
              "capacity": [0.04, 0.12], # SEE BELOW 
              "capacity_e": 0.04,       # [MW_e]
              "capacity_h": 0.12,       # [MW_h]   
              "capacity_unit": ["MW_e", "MW_th"],
              "land_use": 1.04,
              "display_name": "Biomass CHP"}      # [(m^2)]       (only the engine)
    
    CHP_STIRLING_BIOMASS_40k            = techno(params, "CHP_STIRLING_BIOMASS_40k")
    CHP_STIRLING_BIOMASS_40k.capacity_e = params["capacity_e"]
    CHP_STIRLING_BIOMASS_40k.capacity_h = params["capacity_h"]
    load_factor = 0.931 #max

    CHP_STIRLING_BIOMASS_40k.data_tech.loc["ELEC", "out"]   = load_factor * CHP_STIRLING_BIOMASS_40k.capacity_e * 8760          # [MWh_e/year]
    CHP_STIRLING_BIOMASS_40k.data_tech.loc["LTH", "out"]    = load_factor * CHP_STIRLING_BIOMASS_40k.capacity_h * 8760          # [MWh_h/year]          
    CHP_STIRLING_BIOMASS_40k.data_tech.loc["CH4", "in"]     = CHP_STIRLING_BIOMASS_40k.data_tech.loc["ELEC", "out"] * 100/22    # [MWh_CH4/year]

    return CHP_STIRLING_BIOMASS_40k
