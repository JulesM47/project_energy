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
        data.append([techno.name, round(n, 5), round(techno.annualized_cost * n, 5)])
    data.append( ["TOTAL", "-", sum([d[2] for d in data])] )

    headers = ["Technology", "Number", "Total Cost [M€/year]"]

    table = tabulate(data, headers=headers, tablefmt='grid')
    model.tab_data = data
    model.tab_headers = headers
    print(table)



def analysis(model):
    print("Analysis")
    sns.set_palette("Set2")
    piechart_costs(model)


def piechart_costs(model):
    fig, ax = plt.subplots()
    ax.pie([row[1] for row in model.tab_data[:-1]], labels=[row[0] for row in model.tab_data[:-1]], autopct='%1.1f%%')
    plt.title("Annualized costs")
    plt.show()