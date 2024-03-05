import pyomo.environ as pyo
import pandas as pd
from tabulate import tabulate
import matplotlib.pyplot as plt
import seaborn as sns

def print_results(model):
    model.techno_vars = {k: pyo.value(v) for k, v in model.techno_vars.items()}

    data = []
    for i in range(len(model.techno_objects)):
        techno = model.techno_objects[i]
        n = model.techno_vars[techno.name]
        if type(techno.capacity) != list:
            data.append([techno.name, str(round(n * techno.capacity, 2)) + techno.capacity_unit, round(techno.annualized_cost * n, 5)])
        else:
            data.append([techno.name, [str(round(n * techno.capacity[i], 2)) + techno.capacity_unit[i] for i in range(len(techno.capacity))], round(techno.annualized_cost * n, 5)])
        #data.append([techno.name, round(n, 5), round(techno.annualized_cost * n, 5), round(n * techno.capacity, 2)])
    headers = ["Technology", "Installed capacity", "Total Cost [M€/year]"]
    # headers = ["Technology", "# Units", "Total Cost [M€/year]", "Capacity [carrier]" ]
    total_cost = sum([row[2] for row in data])
    table = tabulate(data, headers=headers, tablefmt='grid')
    model.tab_data = data
    model.tab_headers = headers
    print(table)
    print("Total cost: ", round(total_cost, 2), " M€/year")




def analysis(model):
    print("=================== Model Print ===================")
    sns.set_palette("Set2")
    piechart_costs(model)


def piechart_costs(model):
    fig, ax = plt.subplots()
    index_nonnull = [i for i in range(len(model.tab_data)) if model.tab_data[i][2] != 0]
    ax.bar([model.tab_data[i][0] for i in index_nonnull], [model.tab_data[i][2] for i in index_nonnull])
    plt.title("Annualized costs")
    plt.show()