
def CAR_BEV(techno):
    # Shift Project

    #creating a Battery Electric Vehicle
    
    #- small electric car of 5 seats + recharging station
    params = {"CAPEX": 0.048,       # [M€]  -  Sources :https://evplugchargers.com/the-15-cheapest-electric-cars-you-can-buy-in-europ/  https://ev-database.org/#sort:path~type~order=.rank~number~desc|priceweight.be/fr-be/bornes-de-recharge/achat/
              "FOM": 0.00192,       # [M€/y]  - Source (ratio opex/capex): https://energie.hec.ca/wp-content/uploads/2021/02/Rapport-d%C3%A9tude_2021-1_DOUILLARD.pdf
              "VOM": 0,             # no good data finding 
              "lifetime": 15,       # [years] -Source : https://blog.evbox.com/ev-battery-longevity
              "capacity": 1.752,    # [Mpassenger km] (using 40 km/h as average speed because "A road network exists on each of the islands, and a speed limit of 50 km/h (31 mph) applies" and 8760h in a year)
              "capacity_unit": "Mpassenger . km",
              "land_use": 7,
              "display_name": "E-car"}        # [m^2]
    
    CAR_BEV = []
    islands = ["A", "B", "C"]
    distance_year = [15795, 4380, 1825] # see excel
    MPL = [0.006132, 0.002555, 0.001533]

    for i in range(len(islands)):
        CAR_BEV.append(techno(params, "CAR_BEV_"+islands[i]))
        set_car(CAR_BEV[i], islands[i], distance_year[i], MPL[i])

    return CAR_BEV

def set_car(car, island, distance_year, MPL):
    car.data_tech.loc["MPL_"+island, "out"] = MPL
    car.data_tech.loc["ELEC", "in"] = distance_year * 1.6e-4 # [MWh/year] 16kWh/100km - Source : https://ev-database.org/#sort:path~type~order=.rank~number~desc|price-checkbox-dropdown:pathGroup=.price_filter20-40|seats-checkbox-dropdown:pathGroup
    car.diff_islands = True
    car.islands = island
