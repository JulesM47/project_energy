import numpy as np
def THERMAL_SOLAR_PANEL(techno):
    # Source : https://www.renewableenergyhub.co.uk/main/solar-thermal-information/how-much-does-a-solar-thermal-system-cost
    # https://assets.publishing.service.gov.uk/media/65dc416287005a1daa80f83a/Solar_Thermal_TIL_-_April_2020.pdf

    # Classical 4m² residential thermal panels
    # Supposing load factor is 11.18 % (same as PV)
    # Taking 2 200 kWh produced (for 4m²)
    # Installed capacity is (in MW) = 2.2/8760/0.1118 = 0.002
    params = {"CAPEX": 2.5,    #M€/MW      5000€ pour 2kWpeak
              "FOM": 0,   #M€/MW/y    Pas trouvé
              "VOM": 0,         #M€/MWh
              "lifetime": 25, # to verify
              "capacity": 1,   #MW_th
              "capacity_unit": "MW_th",
              "land use": 4,   #m²
              "display_name": "Thermal solar"
    }


    THERMAL_SOLAR_PANEL = techno(params, "THERMAL_SOLAR_PANEL")
    load_factor = np.full(8760,0.1118)        # Source : computation from europa.eu PVGIS tmy 
    THERMAL_SOLAR_PANEL.data_tech.loc["LTH", "out"] = np.sum(load_factor)*THERMAL_SOLAR_PANEL.capacity    #MWh per year

    return THERMAL_SOLAR_PANEL

