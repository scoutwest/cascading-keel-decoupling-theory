"""Section 49: the numbers behind the shortest version of the model."""
import numpy as np

from ckdt import cascade, flood, heat
from ckdt import constants as c
from ckdt import selfwater as sw

print("1. Water already in the rock (hornblende at 2 wt% water)")
for fill in (0.003, 0.006, 0.03):
    print(f"   to match Section 45's fill of {fill}: {sw.hornblende_to_fill(fill):.0%} hornblende")
print(f"   distance water must go: about a grain; reach in 150 days {sw.grain_reach()*1e3:.1f} mm")

print("\n2. Net density gain and heat, melt kept in the layer")
print("   hornblende | melt | gain (restite 3.27 / 3.50) | layer for 0.5 km (km) | melting cost (K) | own heat (K)")
for h in (0.05, 0.1, 0.2, 0.3, 0.4, 0.6):
    g = [sw.net_density_gain(h, r) for r in sw.RHO_RESTITE]
    lay = [heat.converting_thickness(500, x) / 1e3 for x in g]
    own = [heat.temperature_rise(500, x) for x in g]
    print(f"   {h:>10.0%} | {sw.melt_fraction(h):.1%} | {g[0]:.1%} / {g[1]:.1%} | {lay[0]:.1f} / {lay[1]:.1f} "
          f"| {sw.melting_cost(h):.0f} | {own[0]:.0f} / {own[1]:.0f}")

print(f"\n3. Heat memory since the Flood (4,370 years): {sw.heat_memory(4370):.0f} m")

print("\n4. Land that needs no sinking")
for shape in ((1.5, 3.0), (1.0, 2.0), (2.0, 4.0)):
    h = flood.heights(*shape)
    for water in (2.8e7, 3.9e7):
        x = flood.cap(h, water)
        print(f"   Beta{shape}, {water:.1e} km3: ground below {x:.0f} m, {(h <= x).mean():.0%} of Pangea")

print("\n5. Scour: uniform drop, and the viscosity it needs")
for water in (0.0, 2.8e7, 3.9e7):
    a, b = flood.uniform_drop(water), flood.uniform_drop(water, to_sea_floor=True)
    print(f"   {water:.1e} km3: {a:.0f} m if the material stays, {b:.0f} m if it goes under the sea floor; "
          f"needs {flood.scour_viscosity(b):.0e} Pa s or less")

print("\n6. Cascade by cracking: push about 100 MPa, strengths spread over the stress drop")
for ready in (0.65, 0.75, 0.80, 0.85, 0.95):
    cells = []
    for spread in (50, 100, 200, 300, 1000):
        cover, _ = cascade.average(ready, 100 / spread)
        cells.append(f"{spread} MPa: {cover:.0%}")
    print(f"   ready {ready:.0%} -> " + ", ".join(cells))

print("\n7. High ground has a deeper base, so it sinks more (Airy isostasy; crust 2.80-2.90 g/cm3)")
for gain in (0.06, 0.10, 0.14):
    for crust in (2800.0, 2900.0):
        slope, low, high, sea = flood.self_levelling(gain, 3.35e7, crust)
        print(f"   gain {gain:.0%}, crust {crust:.0f}: sinks {slope:.2f} m per m of height; layer {low:.1f} km under "
              f"land at sea level, {high:.1f} km under the highest; sea ends {sea:+.0f} m")

print("\n8. Energy: mean drop and total")
column = 2800 * c.G * 36e3
for water in (2.8e7, 3.9e7):
    h = flood.heights(); x = flood.cap(h, water)
    mean = (h - np.minimum(h, x)).mean()
    print(f"   {water:.1e} km3: mean drop {mean:.0f} m over Pangea, {column*mean*flood.PANGEA*1e6:.1e} J")
print(f"   uniform 0.8 km: {column*800*flood.PANGEA*1e6:.1e} J")
