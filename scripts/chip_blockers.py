"""Sections 72-76: water as the clock, how much right rock is needed, the wet route with the lab-chart doubt and the
high-ground link, and which faults a collapse really pushes. (O20, O22, O15, O4)

The wet-route part needs h5py, CRUST1.0 and data/moho_temperature/. About half a minute.
"""
import math
import os

import numpy as np
from scipy.stats import norm, rankdata

import cool_wet_route as wet
from ckdt import flood, stress
from hot_layer import SHAPES
from hot_only import WATER
from same_rock_density import AFTER, BEFORE

WAIT_YEARS = 1656
SLOWER = {"damp, no free water": 1e4, "nearly dry": 10 ** 6.6}  # Al movement along grain edges at 600 C against water-soaked rock (Carlson 2010, 2011)
HOT_LAYER = 10.0                # km of lower crust under hot land (Section 60.2)
HOT, DROP = 0.12, 540.0


# ---- 1. Water as the clock ------------------------------------------------
def part_done(wet_days, slower, years=WAIT_YEARS):
    """Share of the change done after 'years' if it takes 'wet_days' when soaked. Growth slows as the square root of time."""
    return min(1.0, math.sqrt(years * 365.25 / (wet_days * slower)))


def water_film(ppm, grain_mm, density=3000.0):
    """Thickness (nm) of the film if this much water (ppm by weight) coats every grain edge (area 3/d per volume)."""
    return ppm * 1e-6 * density / 1000 / (3 / (grain_mm * 1e-3)) * 1e9


# ---- 2. How much of the lower crust must be the right rock? ----------------
def hot_covered(mafic, shape, share=HOT, highest=False, n=40000):
    """(share of hot land covered, sea level m) if this part of a 10 km lower crust under hot land gains 6.0%."""
    gain = AFTER / BEFORE - 1
    drop = mafic * HOT_LAYER * 1000 * gain / (1 + gain)
    h = flood.heights(*shape, n=n)
    hot = h >= np.quantile(h, 1 - share) if highest else np.random.default_rng(7).random(n) < share
    z = h - drop * hot
    sea = flood.sea_level(z, WATER)
    return (z[hot] <= sea).mean(), sea


# ---- 3. The wet route again -----------------------------------------------
def wet_drops(shift=0.0, mafic=1.0, base=1.2):
    """Drop (m) and weight of each mapped cell; 'shift' (GPa) raises the pressure at which plagioclase goes at 600 C.
    The lab point at 700 C stays put, so the shift fades to nothing there."""
    old = wet.plagioclase_out
    wet.plagioclase_out = lambda t: old(t) + shift * (700 - t) / 100
    try:
        crust, layer, temp, w = wet.cells()
        d = np.array([wet.drop(a, t, l, mafic, base) for a, l, t in zip(crust, layer, temp)])
    finally:
        wet.plagioclase_out = old
    return np.where(temp >= 800, DROP, d), w


def linked_dry(drops, weight, shape, rho, n=40000):
    """(land left dry, km3 to cut so that the rest is covered) if drop and height are linked with this strength (0-1)."""
    r = np.random.default_rng(5)
    h = flood.heights(*shape, n=n)
    d = np.sort(r.choice(drops, n, p=weight / weight.sum()))
    x = rho * norm.ppf((rankdata(h) - .5) / n) + math.sqrt(1 - rho ** 2) * r.normal(size=n)
    z = h - d[(rankdata(x) - 1).astype(int)]
    sea = flood.sea_level(z, WATER)
    # rock cut from above L goes under water, where it lifts the sea by its own volume
    lo, hi = sea, z.max() + 1
    for _ in range(40):
        top = (lo + hi) / 2
        cut = np.maximum(z - top, 0).mean() * flood.PANGEA / 1000
        level = flood.sea_level(np.minimum(z, top), WATER + cut)
        lo, hi = (top, hi) if top + flood.CUBITS <= level else (lo, top)
    return (z > sea).mean(), np.maximum(z - lo, 0).mean() * flood.PANGEA / 1000


def height_link():
    """Rank link between crust thickness and height on mapped land today (CRUST1.0)."""
    from scipy.stats import spearmanr
    b = np.loadtxt(os.path.join(wet.ROOT, "Noah's Pangea v1", "data", "reference", "crust1", "crust1.bnds"))
    top, thick = b[:, 0], b[:, 0] - b[:, 8]
    lon, lat = np.arange(len(b)) % 360 - 179.5, 89.5 - np.arange(len(b)) // 360
    us = (lat > 25) & (lat < 50) & (lon > -125) & (lon < -67) & (top > 0)
    world = (top > 0) & (lat > -60)
    low = world & (top < .61)
    return [(n, spearmanr(thick[m], top[m])[0], int(m.sum())) for n, m in (("lower 48 box", us), ("all land", world), ("land under 610 m", low))]


# ---- 4. Which faults does a collapse push? --------------------------------
def fault_push(x_km, width_km, depth_km, friction, drop=DROP):
    """(normal, thrust) push toward slip in MPa on well-placed faults beside a collapsed strip; negative clamps them."""
    p, zz = stress.pressure_with_surface(np.atleast_1d(x_km) * 1e3, drop, width_km * 1e3, 38e3, depth_km * 1e3)
    xx = 3 * p / (1 + stress.POISSON) - zz
    a = .5 * math.atan2(1, friction)
    s, k = math.sin(a), math.cos(a)

    def slip(big, small):
        return ((big - small) * s * k - friction * (big * s * s + small * k * k)) / 1e6
    return slip(zz, xx), slip(xx, zz)


def common_load(mpa, friction):
    """(normal, thrust) push toward slip when a wide load of this many MPa is added on top (minus: taken off)."""
    side = stress.POISSON / (1 - stress.POISSON) * mpa
    a = .5 * math.atan2(1, friction)
    s, k = math.sin(a), math.cos(a)

    def slip(big, small):
        return (big - small) * s * k - friction * (big * s * s + small * k * k)
    return slip(mpa, side), slip(side, mpa)


def span(values, form):
    return f"{min(values):{form}}-{max(values):{form}}"


if __name__ == "__main__":
    print(f"1. Slow-down needed to wait {WAIT_YEARS} years: " + ", ".join(f"{d} d: {WAIT_YEARS * 365.25 / d:.0f}x" for d in (20, 50, 150)))
    for name, s in SLOWER.items():
        print(f"   {name} ({s:.0e}x slower): full change takes " + ", ".join(f"{d * s / 365.25:.0f} yr" for d in (20, 50, 150))
              + "; done before the Flood " + ", ".join(f"{part_done(d, s):.0%}" for d in (20, 50, 150)))
    print("   film if 1% of 150 / 950 ppm water is freed: " + "; ".join(f"{g} mm grains {water_film(1.5, g):.1f} / {water_film(9.5, g):.1f} nm" for g in (1, 5)))
    print("2. Hot land covered, by share of its 10 km lower crust that is the right rock")
    for m in (.25, .5, .75, .9, 1):
        print(f"   {m:.0%}: any height {span([hot_covered(m, s)[0] for s in SHAPES], '.0%')}; hot is highest {span([hot_covered(m, s, highest=True)[0] for s in SHAPES], '.0%')}")
    print("3. Height and crust thickness: " + "; ".join(f"{n} {r:.2f} ({k} cells)" for n, r, k in height_link()))
    ozarks = wet.crust_at(37.5, -90.9)
    for shift in (0.0, .1, .2, .3):
        for mafic in (1.0, .5):
            cases = [wet_drops(shift, mafic, b) for b in (1.2, 1.0)]
            text = []
            for rho in (0, .5, 1):
                out = [linked_dry(d, w, s, rho) for d, w in cases for s in SHAPES]
                text.append(f"link {rho}: dry {span([o[0] for o in out], '.0%')}, cut {span([o[1] / 1e7 for o in out], '.1f')}e7")
            print(f"   plagioclase +{shift} GPa at 600 C, right rock {mafic:.0%}: " + "; ".join(text))
    hot_only = np.array([0.0, DROP]), np.array([1 - HOT, HOT])
    for rho in (0, .5, 1):
        out = [linked_dry(*hot_only, s, rho) for s in SHAPES]
        print(f"   hot 12% only, link {rho}: dry {span([o[0] for o in out], '.0%')}, cut {span([o[1] / 1e7 for o in out], '.1f')}e7")
    x = (10, 20, 40, 60, 80, 100, 150, 200)
    print("4. Push toward slip (MPa) at", x, "km; friction 0.1-0.6, strips 72 and 500 km wide")
    for z in (15, 38):
        n, t = zip(*(fault_push(x, w, z, f) for w in (72, 500) for f in (.1, .4, .6)))
        print(f"   {z} km deep: normal " + ", ".join(f"{a:.0f} to {b:.0f}" for a, b in zip(np.min(n, 0), np.max(n, 0))))
        print("              thrust " + ", ".join(f"{a:.0f} to {b:.0f}" for a, b in zip(np.min(t, 0), np.max(t, 0))))
    for name, mpa in (("groundwater leaving", -1.0), ("sea on land, low", .5), ("sea on land, high", 1.4)):
        print(f"   {name}: " + "; ".join("friction {}: normal {:+.2f}, thrust {:+.2f}".format(f, *common_load(mpa, f)) for f in (.1, .4)))
