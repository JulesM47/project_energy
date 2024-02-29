import numpy as np
import pandas as pd
def WT(techno):


    # https://uclouvain-my.sharepoint.com/personal/paulin_eliat-eliat_student_uclouvain_be/_layouts/15/onedrive.aspx?ct=1708022019493&or=OWA%2DNT&cid=2c0fd431%2Da936%2D7729%2De70e%2D3a93f67e6ccf&ga=1&id=%2Fpersonal%2Fpaulin%5Feliat%2Deliat%5Fstudent%5Fuclouvain%5Fbe%2FDocuments%2FMaster%2FQ8%2FLELME2003%2FProject%2Dshared%2FDocumentation%2FLitterature%2Ffenrg%2D09%2D671279%2Epdf&parent=%2Fpersonal%2Fpaulin%5Feliat%2Deliat%5Fstudent%5Fuclouvain%5Fbe%2FDocuments%2FMaster%2FQ8%2FLELME2003%2FProject%2Dshared%2FDocumentation%2FLitterature
    params = {"CAPEX": 1.040,    #M€/MW      
              "FOM": 0.0126,   #M€/MW/y    
              "VOM": 0.00000135,         #M€/MWh
              "lifetime": 30,
              "capacity": 3}    #MW     #https://www.ecologie.gouv.fr/eolien-terrestre#:~:text=Caract%C3%A9ristiques%20d'une%20%C3%A9olienne%20terrestre,1%2C8%20et%203%20MW

    WT = techno(params, "WT")
    #load_factor = np.full(8760,0.4811) # Useless ?
    
    #====== Wind speed ======
    #file_name = 'WS_100m.xlsx'
    #wind_speed_data = pd.read_excel(file_name)
    #wind_speed_array = np.array(wind_speed_data['Wind speed'])
    #=================================

    
    #Wind_energy = (wind_speed_array**3) * 0.5 * 1.2
    Efficiency = 0.59 - 0.09   # J'ai ici mis Betz limit ( arrondi à 0.5) mais y a plus précis en fonction du modele de l'éolienne (fonction de la vit,...)
    #WT.data_tech.loc["ELEC","out"] = np.sum(Wind_energy)*Efficiency
    WT.data_tech.loc["ELEC", "out"] = WT.capacity * 0.4818    #i think it's not really logical to apply a load factor on a power

    return WT 

