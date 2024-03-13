
def BUS_ELEC(techno):

    # electric bus

    params = {"CAPEX": 0.239830,        # M€/bus          source (p60): https://info.ballard.com/hubfs/Reports/Economic%20case%20for%20fuel%20cell%20buses%20summary%20-%20May%2031%20(1).pdf?_hsenc=p2ANqtz--TknGT-JiMSIE4FsPaUAtmBNmY1iB1O-HGY7CLTSNDArb0htX9SlNtw-2nHe2caXl16pp8zt1Y8UlNQ4GN3Ozjt0uv-w&_hsmi=53229849&hsCtaTracking=ab225b4f-ce76-41b0-bc82-e8ee8fde3364%7Cfcdbaf80-3105-405e-9457-19f43950db1e
              "FOM": 0.011765,           # M€/year*bus     source (p60): https://info.ballard.com/hubfs/Reports/Economic%20case%20for%20fuel%20cell%20buses%20summary%20-%20May%2031%20(1).pdf?_hsenc=p2ANqtz--TknGT-JiMSIE4FsPaUAtmBNmY1iB1O-HGY7CLTSNDArb0htX9SlNtw-2nHe2caXl16pp8zt1Y8UlNQ4GN3Ozjt0uv-w&_hsmi=53229849&hsCtaTracking=ab225b4f-ce76-41b0-bc82-e8ee8fde3364%7Cfcdbaf80-3105-405e-9457-19f43950db1e
              "VOM": 0,
              "lifetime": 15,         # energyscope.xlsx
              "capacity": 7.7088,        # Mpassenger * km/h * h = Mpassenger * mean speed * hour in 1 year = 22 * 40 * 8760         source : https://fr.wikipedia.org/wiki/Autobus
              "capacity_unit": "Mpassenger . km"}     

    BUS_ELEC = techno(params, "BUS_ELEC")

    load_factor = 0.25      # optimiste
    BUS_ELEC.data_tech.loc["MPL", "out"] = load_factor * BUS_ELEC.capacity
    BUS_ELEC.data_tech.loc["ELEC", "in"] = 90   # MWh/year    90 MWh/year = 150 kWh/100km * 60000 km/year       source: https://info.ballard.com/hubfs/Reports/Economic%20case%20for%20fuel%20cell%20buses%20summary%20-%20May%2031%20(1).pdf?_hsenc=p2ANqtz--TknGT-JiMSIE4FsPaUAtmBNmY1iB1O-HGY7CLTSNDArb0htX9SlNtw-2nHe2caXl16pp8zt1Y8UlNQ4GN3Ozjt0uv-w&_hsmi=53229849&hsCtaTracking=ab225b4f-ce76-41b0-bc82-e8ee8fde3364%7Cfcdbaf80-3105-405e-9457-19f43950db1e

    return BUS_ELEC