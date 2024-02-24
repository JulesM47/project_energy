def PV(techno):
    #creating a PV for a 300W PV

    params = {"CAPEX": 1000, 
              "OPEX": 100, 
              "lifetime": 20}

    PV = techno(params, "PV")

    PV.data_tech["in"]["elec [MWh_e]"] = 100 #MWh_e per year


    return PV

