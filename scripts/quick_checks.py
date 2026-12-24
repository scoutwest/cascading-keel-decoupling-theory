"""Section 71: four short checks for the cooler land (O22) and the Missouri stromatolites (P5).

The heights check needs v2's ETOPO 2022 grid; the hot-and-high check needs h5py, CRUST1.0 and the Moho temperature map.
"""
import os
import re

import numpy as np
from scipy.stats import norm, spearmanr

from ckdt import constants as c
from ckdt import flood
from cool_wet_route import ROOT
from hot_layer import SHAPES
from hot_only import WATER, dry

DRAG = 0.0025                   # bottom and wind drag coefficient (textbook)
SPIN = 2 * 7.292e-5 * np.sin(np.radians(45))


def water_dome(height, width):
    """(speed m/s, drag Pa, hours to stop) of a spinning dome of water held up by the Earth's rotation at 45 degrees."""
    u = c.G * height / (SPIN * width)
    return u, 1025 * DRAG * u * u, height / 2 / (DRAG * u) / 3600


def deep_boundary(drop, jump, density=3600.0):
    """(km, GPa) a mineral boundary deep in the mantle must move to lower the land this many m."""
    km = drop / jump / 1000
    return km, km * density * c.G / 1e6


def dry_if_hot_is_high(rho, share, shape, drop=540.0, n=60000):
    """Land left dry if heat and height are linked with this rank strength (0 none, 1 perfect)."""
    h = flood.heights(*shape, n=n)
    u = norm.ppf((np.argsort(np.argsort(h)) + .5) / n)
    x = rho * u + np.sqrt(1 - rho ** 2) * np.random.default_rng(3).normal(size=n)
    return dry(h - drop * (x >= np.quantile(x, 1 - share)), WATER)[1]


def growth_needed(cm, days):
    return cm * 365.25 / days


def land_heights():
    """(heights m, area weight, relief within 1 degree) of today's land, without Antarctica and Greenland."""
    path = os.path.join(ROOT, "Noah's Pangea v2", "data", "etopo2022", "etopo2022_bed_stride15.ascii")
    with open(path) as f:
        z = np.array([np.array(line.split(",")[1:], float) for line in f if re.match(r"\[\d+\],", line) and line.count(",") == 1440])[:720]
    lon, lat = np.meshgrid(-180 + .25 * np.arange(1440), -90 + .25 * np.arange(720))
    b = z.reshape(180, 4, 360, 4)
    relief = (b.max((1, 3)) - b.min((1, 3))).repeat(4, 0).repeat(4, 1)
    ok = (z > 0) & (lat > -60) & ~((lat > 60) & (lon > -73) & (lon < -12))
    return z[ok], np.cos(np.radians(lat[ok])), relief[ok]


if __name__ == "__main__":
    for width in (3e6, 5e6):
        u, drag, hours = water_dome(400, width)
        print(f"dome 400 m high, {width / 1e3:.0f} km across: {u:.0f} m/s, drag {drag:.0f} Pa (50 m/s wind gives {1.2 * DRAG * 2500:.1f}), stops in {hours:.0f} h")
    for jump in (.05, .08):
        km, gpa = deep_boundary(540, jump)
        print(f"deep mantle, {jump:.0%} density step: boundary must move {km:.0f} km = {gpa:.2f} GPa, or cool about {gpa / .003:.0f} C at 3 MPa per C")
    print(f"30 cm in 150 / 371 days: {growth_needed(30, 150):.0f} / {growth_needed(30, 371):.0f} cm a year")
    for share in (.12, .22):
        print(f"hot share {share:.0%}: " + "; ".join(f"link {r}: dry " + "-".join(f"{f(dry_if_hot_is_high(r, share, s) for s in SHAPES):.0%}" for f in (min, max)) for r in (0, .3, .5, 1)))
    from cool_wet_route import REPO, cells
    crust, _, temp, _ = cells()
    import h5py
    b = np.loadtxt(os.path.join(ROOT, "Noah's Pangea v1", "data", "reference", "crust1", "crust1.bnds"))
    with h5py.File(os.path.join(REPO, "data", "moho_temperature", "Moho_Temperature.r0.0-n4c.nc")) as f:
        lat, lon, t = f["latitude"][::4], f["longitude"][::4], f["temperature"][::4, ::4]
    lon, lat = np.meshgrid(np.where(lon > 180, lon - 360, lon), lat)
    k = np.unique((np.floor(90 - lat).astype(int) * 360 + np.floor(lon + 180).astype(int))[t > -900])
    k = k[b[k, 0] > 0]
    top, east = b[k, 0] * 1000, k % 360 - 179.5 > -105
    for name, m in (("all", top > 0), ("east of 105 W", east), ("west", ~east)):
        print(f"heat and height, {name}: rank link {spearmanr(temp[m], top[m])[0]:.2f} over {m.sum()} cells")
    z, w, relief = land_heights()
    for name, m in (("under 610 m", z < 610), ("under 610 m and flat (under 50 m of relief per degree)", (z < 610) & (relief < 50))):
        h = np.random.default_rng(1).choice(z[m], 60000, p=w[m] / w[m].sum())
        print(f"today's land {name}: mean {h.mean():.0f} m, below 80 m {(h < 80).mean():.0%}, dry with no sinking {dry(h, WATER)[1]:.0%}")
