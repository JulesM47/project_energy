
def CAR_BEV(techno):
    #creating a Battery Electric Vehicle
    
    #- small electric car of 5 seats + recharging station
    params = {"CAPEX": 0.028,       # [M€]  -  Sources :https://evplugchargers.com/the-15-cheapest-electric-cars-you-can-buy-in-europ/  https://ev-database.org/#sort:path~type~order=.rank~number~desc|price-checkbox-dropdown:pathGroup=.price_filter20-40|seats-checkbox-dropdown:pathGroup=.seats-5|range-slider-range:prev~next=0~1200|range-slider-acceleration:prev~next=2~23|range-slider-topspeed:prev~next=110~350|range-slider-battery:prev~next=10~200|range-slider-towweight:prev~next=0~2500|range-slider-fastcharge:prev~next=0~1500|paging:currentPage=0|paging:number=9  https://www.bobex.be/fr-be/bornes-de-recharge/achat/
              "FOM": 0.001032,      # [M€/y]  - Source (ratio opex/capex): https://energie.hec.ca/wp-content/uploads/2021/02/Rapport-d%C3%A9tude_2021-1_DOUILLARD.pdf
              "VOM": 0,             # no good data finding 
              "lifetime": 15,       # [years] -Source : https://blog.evbox.com/ev-battery-longevity
              "capacity": 1.752,    # [Mpassenger km] (using 40 km/h as average speed because "A road network exists on each of the islands, and a speed limit of 50 km/h (31 mph) applies" and 8760h in a year)
              "capacity_unit": "Mpassenger . km",
              "land_use": 8}        # [m^2]
    CAR_BEV = techno(params, "CAR_BEV")
    occupacy_rate = 1.4   
    distance_year = 8 * 6 * 52 # 8 km 6 times a week
    load_factor = occupacy_rate/5 * distance_year / (CAR_BEV.capacity * 1e6)  # 8 km 6 times a week (proportion of the year where the car is running)  #hypotetic, to modifiy because obviously the car doesn't run all the time, but it depend if everybody has his own car of if there is shared cars    
    CAR_BEV.data_tech.loc["MPL", "out"] = load_factor * CAR_BEV.capacity   # [Mp km] 
    CAR_BEV.data_tech.loc["ELEC", "in"] =   distance_year * 160e-6 # [MWh/year] 160Wh/km - Source : https://ev-database.org/#sort:path~type~order=.rank~number~desc|price-checkbox-dropdown:pathGroup=.price_filter20-40|seats-checkbox-dropdown:pathGroup=.seats-5|range-slider-range:prev~next=0~1200|range-slider-acceleration:prev~next=2~23|range-slider-topspeed:prev~next=110~350|range-slider-battery:prev~next=10~200|range-slider-towweight:prev~next=0~2500|range-slider-fastcharge:prev~next=0~1500|paging:currentPage=0|paging:number=9
    return CAR_BEV
