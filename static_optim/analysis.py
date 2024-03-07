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
    for _,row in model.tab_data.iterrows():
        name = row["Technology"]

        # find corresponding color
        if name in ["PV", "WT"]:
            color = colors[0]
        elif name in ["HP_DEC_7k", "HP_DEC_FLOOR_7k", "H2_IND_BOILER"]:
            color = colors[1]
        elif name in ["BUS_ELEC", "CAR_BEV", "BOAT_H2", "LIGHT_EV_TRUCK"]:
            color = colors[2]

        elif name in ["CHP_STIRLING_BIOMASS_40k"]:
            color = colors[-2]
        elif name in ["ELEC_to_H2"]:
            color = colors[-1]

        ax.barh(name, row["Total Cost [M€/year]"], color=color)


    plt.title("Annualized costs [M€]")
    # plt.legend(labels = legend_labels, loc="upper right")
    plt.savefig("plots/annualized_costs.pdf")
    plt.show()

