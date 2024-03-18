import numpy as np
def THERMAL_SOLAR_PANEL(techno):
    # Source : https://www.renewableenergyhub.co.uk/main/solar-thermal-information/how-much-does-a-solar-thermal-system-cost
    # Classical : 4m² residential thermal panels with conversion factor 0.5 -> 2 kWp (at 1kW/m² irradiance)
    # Price : 5000 €
    # Thus 1 MWp costs 2.5 M€ and takes 2 000 m²
    
    # Taking 2 200 kWh produced (for 4m²)
    # Installed capacity is (in MW) = 2.2/8760/0.1118 = 0.002

    # Load factor is 11.18 % (same as PV)
    # params = {"CAPEX": 2.5,    #M€/MW      5000€ pour 2kWpeak
    #           "FOM": 0,   #M€/MW/y    Pas trouvé
    #           "VOM": 0,         #M€/MWh
    #           "lifetime": 30, 
    #           "capacity": 1,   #MW_th
    #           "capacity_unit": "MW_th",
    #           "land use": 2000,   #m²
    #           "display_name": "Thermal solar"
    # }
    #
    # https://ens.dk/sites/ens.dk/files/Analyser/technology_data_catalogue_for_individual_heating_installations.pdf
    # Surface is collector area, we should take 0.7 kWp/m²
    # Thus for 4m² : 2.8 kWp and price of 4500 €
    # For 1 MWp : factor 357.14 -> 1428 m² and 1.607 M€

    # Need elec for circulation pump, ~2% of generated heat


    params = {"CAPEX": 1.6,    #M€/MW      5000€ pour 2kWpeak
              "FOM": 0,   #M€/MW/y    Pas trouvé
              "VOM": 0,         #M€/MWh
              "lifetime": 30, 
              "capacity": 1,   #MW_th
              "capacity_unit": "MW_th",
              "land use": 1428,   #m²
              "display_name": "Thermal solar"
    }


    THERMAL_SOLAR_PANEL = techno(params, "THERMAL_SOLAR_PANEL")
    load_factor = np.full(8760,0.1118)        # Source : computation from europa.eu PVGIS tmy 
    THERMAL_SOLAR_PANEL.data_tech.loc["LTH", "out"] = np.sum(load_factor)*THERMAL_SOLAR_PANEL.capacity    #MWh per year
    THERMAL_SOLAR_PANEL.data_tech.loc["ELEC", "in"] = np.sum(load_factor)*THERMAL_SOLAR_PANEL.capacity * 0.02 # [MWh_e/year]  

    return THERMAL_SOLAR_PANEL

