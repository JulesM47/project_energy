import pyomo.environ as pyo
import pandas as pd
from tabulate import tabulate
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

def print_results(model):
    headers = ["Technology", "Installed capacity", "Units", "Total Cost [M€/year]", "# units", "Object"]
    data = pd.DataFrame(columns=headers)
    for name in model.techno_objects:
        techno = model.techno_objects[name]

        if techno.diff_islands:

            if data.loc[data["Technology"] == techno.display_name].empty :
                n = pyo.value(model.techno_objects[name].var) 
                data = data._append({"Technology": techno.display_name, "Installed capacity": list(n * np.array(techno.capacity)) if type(techno.capacity) == list else [n * np.array(techno.capacity)], "Units": techno.capacity_unit, "Total Cost [M€/year]": techno.annualized_cost * n, "# units": n, "Object": techno}, ignore_index=True)

            else: 
                n = pyo.value(model.techno_objects[name].var) 
                idx = data.loc[data["Technology"] == techno.display_name].index[0]
                data.at[idx, "Installed capacity"][0] += n * techno.capacity
                data.at[idx, "Total Cost [M€/year]"] += techno.annualized_cost * n
                data.at[idx, "# units"] += n

        else:
            n = pyo.value(model.techno_objects[name].var)
            data = data._append({"Technology": techno.display_name, "Installed capacity": list(n * np.array(techno.capacity)) if type(techno.capacity) == list else [n * np.array(techno.capacity)], "Units": techno.capacity_unit, "Total Cost [M€/year]": techno.annualized_cost * n, "# units": n, "Object": techno}, ignore_index=True)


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

    colors= colors[0:3] + [colors[-3]] + [colors[-2]] + [colors[-1]]
    for _,row in model.tab_data.iterrows():
        name = row["Technology"]

        # find corresponding color
        if name in ["PV", "WT"]:
            color = colors[0]
        elif name in ["HP", "H2 boiler"]:
            color = colors[1]
        elif name in ["H2 boat", "GNV car", "E-minibus", "E-truck", "E-bike"]:
            color = colors[2]

        elif name in ["CHP_STIRLING_BIOMASS_40k", "CHP_CH4_10k"]:
            color = colors[-3]
        elif name in ["Electrolyser"]:
            color = colors[-2]
        elif name in ["Biomethanisation"]:
            color = colors[-1]

        ax.barh(name, row["Total Cost [M€/year]"], color=color)

    plt.xticks([0, 0.25, 0.5])
    plt.title("Annualized costs [M€]")

    legend = [plt.Rectangle((0, 0), 1, 1, fc=colors[i]) for i in range(len(colors))]
    plt.legend(legend, ["Elec", "Heat", "Mobility", "Elec & Heat", "Elec to $H_2$", "Waste to $CH_4$"])

    if model.savefig: plt.savefig("plots/annualized_costs.pdf", bbox_inches='tight')
    plt.show()

