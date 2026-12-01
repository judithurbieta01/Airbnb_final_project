"""Run the Airbnb-style market simulation and save graph1.png."""
import random

import matplotlib.pyplot as plt

from final_project.city import City

# Fixed seed so the results are the same every time we run the code
random.seed(42)

area_rates = {
    0: (100, 200),
    1: (50, 250),
    2: (250, 350),
    3: (150, 450),
}

city = City(size=10, area_rates=area_rates)
city.initialize()

# Simulate 15 years = 180 monthly steps
for _ in range(180):
    city.iterate()

# Wealth of each host = profits + latest sale price of every owned place
wealth = []
for host in city.hosts:
    assets_value = 0
    for pid in host.assets:
        place = city.places[pid]
        assets_value += place.price[max(place.price.keys())]
    wealth.append({
        "host_id": host.host_id,
        "area": host.area,
        "wealth": host.profits + assets_value,
    })

# Sort from smallest to largest wealth
wealth.sort(key=lambda w: w["wealth"])

# Colour of each bar = area of origin
colors = {0: "tab:blue", 1: "tab:orange", 2: "tab:green", 3: "tab:red"}
bar_colors = [colors[w["area"]] for w in wealth]

plt.figure(figsize=(14, 6))
plt.bar(range(len(wealth)), [w["wealth"] for w in wealth], color=bar_colors)
plt.title("Host wealth after 15 years (sorted)")
plt.xlabel("Hosts (sorted by wealth)")
plt.ylabel("Wealth")
handles = [plt.Rectangle((0, 0), 1, 1, color=c) for c in colors.values()]
plt.legend(handles, [f"Area {a}" for a in colors], title="Area of origin")
plt.tight_layout()
plt.savefig("reports/graph1.png")
plt.show()
"""Run the Airbnb-style market simulation and save graph1.png."""
import random

import matplotlib.pyplot as plt

from final_project.city import City

# Fixed seed so the results are the same every time we run the code
random.seed(42)

area_rates = {
    0: (100, 200),
    1: (50, 250),
    2: (250, 350),
    3: (150, 450),
}

city = City(size=10, area_rates=area_rates)
city.initialize()

# Simulate 15 years = 180 monthly steps
for _ in range(180):
    city.iterate()

# Wealth of each host = profits + latest sale price of every owned place
wealth = []
for host in city.hosts:
    assets_value = 0
    for pid in host.assets:
        place = city.places[pid]
        assets_value += place.price[max(place.price.keys())]
    wealth.append({
        "host_id": host.host_id,
        "area": host.area,
        "wealth": host.profits + assets_value,
    })

# Sort from smallest to largest wealth
wealth.sort(key=lambda w: w["wealth"])

# Colour of each bar = area of origin
colors = {0: "tab:blue", 1: "tab:orange", 2: "tab:green", 3: "tab:red"}
bar_colors = [colors[w["area"]] for w in wealth]

plt.figure(figsize=(14, 6))
plt.bar(range(len(wealth)), [w["wealth"] for w in wealth], color=bar_colors)
plt.title("Host wealth after 15 years (sorted)")
plt.xlabel("Hosts (sorted by wealth)")
plt.ylabel("Wealth")
handles = [plt.Rectangle((0, 0), 1, 1, color=c) for c in colors.values()]
plt.legend(handles, [f"Area {a}" for a in colors], title="Area of origin")
plt.tight_layout()
plt.savefig("reports/graph1.png")
plt.show()

# ---------- Graph 2 (v0): number of places owned by each host ----------
n_assets = [len(host.assets) for host in city.hosts]
areas = [host.area for host in city.hosts]

# Sort hosts from the fewest to the most places owned
order = sorted(range(len(n_assets)), key=lambda i: n_assets[i])
sorted_assets = [n_assets[i] for i in order]
sorted_colors = [colors[areas[i]] for i in order]

plt.figure(figsize=(14, 6))
plt.bar(range(len(sorted_assets)), sorted_assets, color=sorted_colors)
plt.title("Places owned by each host after 15 years")
plt.xlabel("Hosts (sorted by number of places)")
plt.ylabel("Number of places owned")
plt.legend(handles, [f"Area {a}" for a in colors], title="Area of origin")
plt.tight_layout()
# Saved as v1 with the NEW rule (v0 was generated with the original rule)
plt.savefig("reports/graph2_v1.png")
plt.show()

