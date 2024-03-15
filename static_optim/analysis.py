import pyomo.environ as pyo
import pandas as pd
from tabulate import tabulate
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

def print_results(model):
    model.techno_vars = {k: pyo.value(v) for k, v in model.techno_vars.items()}
    headers = ["Technology", "Installed capacity", "Units", "Total Cost [M€/year]", "# units", "Object"]
    data = pd.DataFrame(columns=headers)
    for i in range(len(model.techno_objects)):
        techno = model.techno_objects[i]
        name = techno.name
        if name[-2:] in ["_A", "_B", "_C"]:

            if data.loc[data["Technology"] == name[:-2]].empty :
                n = model.techno_vars[techno.name]
                data = data._append({"Technology": techno.name[:-2], "Installed capacity": list(n * np.array(techno.capacity)) if type(techno.capacity) == list else [n * np.array(techno.capacity)], "Units": techno.capacity_unit, "Total Cost [M€/year]": techno.annualized_cost * n, "# units": n, "Object": techno}, ignore_index=True)

            else: 
                n = model.techno_vars[techno.name]
                idx = data.loc[data["Technology"] == name[:-2]].index[0]
                data.at[idx, "Installed capacity"][0] += n * techno.capacity
                data.at[idx, "Total Cost [M€/year]"] += techno.annualized_cost * n
                data.at[idx, "# units"] += n

        else:
            n = model.techno_vars[techno.name]
            data = data._append({"Technology": techno.name, "Installed capacity": list(n * np.array(techno.capacity)) if type(techno.capacity) == list else [n * np.array(techno.capacity)], "Units": techno.capacity_unit, "Total Cost [M€/year]": techno.annualized_cost * n, "# units": n, "Object": techno}, ignore_index=True)


    data.sort_values("Total Cost [M€/year]", inplace=True, ascending=False)
    total_cost = data["Total Cost [M€/year]"].sum()


    if model.debug:
        table = tabulate(data, headers="keys", tablefmt='grid', showindex=False)
    else:
        
        table = tabulate(data[data["Total Cost [M€/year]"] > 0].drop(columns=["Object"], inplace=False), headers="keys", tablefmt='grid', showindex=False)
    model.tab_data = data
    print(table)
    print("Total cost: ", round(total_cost, 2), " M€/year")




def analysis(model):
    print("=================== Model Print ===================")
    sns.set_palette("Set2")
    barchart_costs(model)


def barchart_costs(model):
    fig, ax = plt.subplots()
    ax.set_frame_on(False)
    colors= sns.color_palette("Set2")
    model.tab_data = model.tab_data[model.tab_data["Total Cost [M€/year]"] > 0]
    model.tab_data.sort_values("Total Cost [M€/year]", inplace=True)

    names = {"HP_DEC_FLOOR_7k": "HP dec floor",
             "HP_DEC_7k": "HP dec",
             "CAR_BEV": "Car EV",
             "CAR_GNV": "Car GNV",
             "MINIBUS_ELEC": "Minibus elec",
             "BUS_ELEC": "E Bus",
             "CHP_STIRLING_BIOMASS_40k": "big CHP",
             "CHP_CH4_10k": "small CHP",
             "WASTE_to_CH4_10": "biomethanization",
             "LIGHT_EV_TRUCK": "EV truck",
             "LIGHT_GNV_TRUCK": "GNV truck",
             "PV": "PV",
             "WT": "WT",
             "H2_IND_BOILER": "$H_2$ boiler",
             "ELEC_to_H2": "Hydrolyser",
             "BOAT_H2": "$H_2$ boat",
             "BIKE_ELEC": "E bike",
             "BUS_URBAIN_ELEC": "Bus urbain elec",
             "BUS_URBAIN_GNV": "Bus urbain GNV"
             }
    colors= colors[0:3] + [colors[-3]] + [colors[-2]] + [colors[-1]]
    for _,row in model.tab_data.iterrows():
        name = row["Technology"]

        # find corresponding color
        if name in ["PV", "WT"]:
            color = colors[0]
        elif name in ["HP_DEC_7k", "HP_DEC_FLOOR_7k", "H2_IND_BOILER"]:
            color = colors[1]
        elif name in ["BUS_ELEC", "CAR_BEV", "CAR_GNV", "BOAT_H2", "LIGHT_EV_TRUCK", "LIGHT_GNV_TRUCK", "BIKE_ELEC", "BUS_URBAIN_ELEC", "BUS_URBAIN_GNV", "MINIBUS_ELEC"]:
            color = colors[2]

        elif name in ["CHP_STIRLING_BIOMASS_40k", "CHP_CH4_10k"]:
            color = colors[-3]
        elif name in ["ELEC_to_H2"]:
            color = colors[-2]
        elif name in ["WASTE_to_CH4_10"]:
            color = colors[-1]

        ax.barh(names[name], row["Total Cost [M€/year]"], color=color)

    plt.xticks([0, 0.25, 0.5])
    plt.title("Annualized costs [M€]")

    legend = [plt.Rectangle((0, 0), 1, 1, fc=colors[i]) for i in range(len(colors))]
    plt.legend(legend, ["Elec", "Heat", "Mobility", "Elec & Heat", "Elec to $H_2$", "Waste to $CH_4$"])

    if model.savefig: plt.savefig("plots/annualized_costs.pdf", bbox_inches='tight')
    plt.show()

