import numpy as np
def WASTE_to_CH4_10(techno):
   #creating a 10 [Nm^3 CH4/h] digestion line (11 [kWh /Nm^3 CH4])

   params = {"CAPEX": 3.1e5,          # [M€]         # https://energie.wallonie.be/servlet/Repository/de-la-conception-a-la-gestion-de-son-unite-de-biomehanisation.pdf?IDR=47139
            "FOM": 0.04 * 3.1e5,     # [M€/y]    
            "VOM": 9e-6,             # [M€/MWh]
            "lifetime": 25,          # [years]
            "capacity": [0.11],      # SEE BELOW
            "capacity_CH4": 0.11,  # [MWh_CH4/h]       
            "capacity_unit": ["MWh_CH4/h"],
            "land_use": 500}         # [(m^2)]     

   WASTE_to_CH4_10 = techno(params, "WASTE_to_CH4_10")
   WASTE_to_CH4_10.capacity_CH4 = params["capacity_CH4"]
   load_factor = 0.95 #max

   
   WASTE_to_CH4_10.data_tech.loc["CH4", "out"]   =  WASTE_to_CH4_10.capacity_CH4 * 8760 * load_factor # [MWh CH4/year]
   WASTE_to_CH4_10.data_tech.loc["Waste", "in"]    =  WASTE_to_CH4_10.data_tech.loc["CH4", "out"]       # [MWh CH4/year]

   return WASTE_to_CH4_10
