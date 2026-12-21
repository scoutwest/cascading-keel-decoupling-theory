"""Could the continents have separated in the ~400 years after the Flood? (Section 50.6)

Tests the new ocean floor that needs against heat flow measured today. No deep-time ages are used.
Input, by path: ../../Noah's Pangea v2/data/heatflow/x/NGHF.csv (Lucazeau 2019 compilation).
"""
import csv
import math
import os
import statistics

from ckdt import constants as c

YEAR = 3.156e7
YEARS, SINCE = 400.0, (3970.0, 4370.0)      # length of the epoch; age of the youngest and oldest new floor
DISTANCE, NEW_FLOOR = 3.841e6, 1.08e14      # m and m2 (DTAT DE-12)
K_ROCK = 3.3                                # W/m/K, mantle conductivity (assumption)
B, FLOOR_HEAT = 1.4e26, 3.9e14              # J (Section 3.2); J/m2 to cool new floor fully (DTAT DE-12)
EARTH = 5.10e14                             # m2
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "Noah's Pangea v2", "data", "heatflow", "x", "NGHF.csv")
BOXES = {"North Atlantic 20-40N 70-20W": (20, 40, -70, -20), "South Atlantic 35-5S 30W-5E": (-35, -5, -30, 5),
         "Indian Ocean 35-5S 55-110E": (-35, -5, 55, 110)}

t = YEARS * YEAR
speed = DISTANCE / t
print(f"speed {speed * 86400:.0f} m/day ({DISTANCE / 1e3 / YEARS:.1f} km/yr)")
print("coasting from 0.3 m/s stops within "
      + ", ".join(f"{0.5 * c.RHO_CRUST * 35e3 * 0.3 ** 2 / s:.0f} m at {s / 1e6:g} MPa" for s in (0.2e6, 1e6)))
for hot, name in ((600, "mantle already at 600 C"), (1300, "new floor at 1300 C")):
    now = [1e3 * K_ROCK * hot / math.sqrt(math.pi * c.KAPPA * y * YEAR) for y in SINCE]
    lost = 4 / 3 * K_ROCK * hot * math.sqrt(t / (math.pi * c.KAPPA)) * NEW_FLOOR
    print(f"{name}: should give off {now[1]:.0f}-{now[0]:.0f} mW/m2 today; gives the ocean {lost / B:.2f} B in {YEARS:.0f} years by conduction")
print(f"cooling it fully in {YEARS:.0f} years: {FLOOR_HEAT * NEW_FLOOR / B:.0f} B, {FLOOR_HEAT * NEW_FLOOR / t / EARTH:.0f} W/m2 over the whole Earth")

rows = []
with open(DATA, encoding="latin1") as f:
    for r in csv.DictReader(f):
        try:
            rows.append([float(r[k]) for k in ("latitude", "longitude", "elevation (m)", "heat-flow (mW/m2)")])
        except (TypeError, ValueError):
            pass
print("measured today, sea floor deeper than 3,000 m:")
for name, (s, n, w, e) in BOXES.items():
    v = [h for y, x, z, h in rows if s <= y <= n and w <= x <= e and z < -3000]
    print(f"  {name}: median {statistics.median(v):.0f} mW/m2 ({len(v)} sites; {sum(h > 1000 for h in v)} above 1,000)")
