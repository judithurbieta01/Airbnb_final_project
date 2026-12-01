"""Run the market simulation and save graph1, graph2_v0 and graph2_v1."""
import random

import matplotlib.pyplot as plt

from final_project.city import City

area_rates = {
    0: (100, 200),
    1: (50, 250),
    2: (250, 350),
    3: (150, 450),
}

COLORS = {0: "tab:blue", 1: "tab:orange", 2: "tab:green", 3: "tab:red"}


def run_simulation(new_rule):
    """Simulate 15 years (180 months). Same seed -> same results."""
    random.seed(42)
    city = City(size=10, area_rates=area_rates, new_rule=new_rule)
    city.initialize()
    for _ in range(180):
        city.iterate()
    return city


def legend():
    handles = [plt.Rectangle((0, 0), 1, 1, color=c) for c in COLORS.values()]
    plt.legend(handles, [f"Area {a}" for a in COLORS], title="Area of origin")


def graph_wealth(city, filename):
    """Bars = hosts sorted by wealth (profits + latest price of assets)."""
    wealth = []
    for host in city.hosts:
        assets_value = sum(
            city.places[pid].price[max(city.places[pid].price)]
            for pid in host.assets)
        wealth.append((host.profits + assets_value, host.area))
    wealth.sort()

    plt.figure(figsize=(14, 6))
    plt.bar(range(len(wealth)), [w[0] for w in wealth],
            color=[COLORS[w[1]] for w in wealth])
    plt.title("Host wealth after 15 years (sorted)")
    plt.xlabel("Hosts (sorted by wealth)")
    plt.ylabel("Wealth")
    legend()
    plt.tight_layout()
    plt.savefig(filename)
    plt.close()


def graph_ownership(city, filename, title, ymax):
    """Bars = hosts sorted by number of places they own."""
    owned = sorted((len(h.assets), h.area) for h in city.hosts)

    plt.figure(figsize=(14, 6))
    plt.bar(range(len(owned)), [o[0] for o in owned],
            color=[COLORS[o[1]] for o in owned])
    plt.title(title)
    plt.xlabel("Hosts (sorted by number of places)")
    plt.ylabel("Number of places owned")
    plt.ylim(0, ymax)
    legend()
    plt.tight_layout()
    plt.savefig(filename)
    plt.close()


# Original rule: graph1 and graph2_v0

# Run both models with identical initial random seeds.
city_v0 = run_simulation(new_rule=False)
city_v1 = run_simulation(new_rule=True)

# Use the same vertical axis for a fair comparison.
ymax = max(
    max(len(h.assets) for h in city_v0.hosts),
    max(len(h.assets) for h in city_v1.hosts)
) + 1

graph_wealth(city_v0, "reports/graph1.png")

graph_ownership(
    city_v0,
    "reports/graph2_v0.png",
    "Places owned by each host (original rule)",
    ymax
)

graph_ownership(
    city_v1,
    "reports/graph2_v1.png",
    "Places owned by each host (new rule: pay asking price)",
    ymax
)

print("Done: graphs saved in reports/")

