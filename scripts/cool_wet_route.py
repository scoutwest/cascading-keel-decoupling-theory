"""Section 69: does WET mafic rock shrink enough, and fast enough, where the crust base is cool? (O20, O22)

Ernst & Liu (1998), Figure 1 as read in Section 52.1: garnet starts at 0.80 GPa at 600 C and 0.87 at 700 C; plagioclase is
gone at 1.1 GPa at 600 C and 1.3 at 700 C. Section 52.2 worked out the gains at 700 C only. Here the same gains are placed by
how far the rock is between those two lines, so they can be read at other temperatures. Below 600 C the lines are extended.
The per-cell part needs h5py, CRUST1.0 and data/moho_temperature/.
"""
import os

import numpy as np

import cool_route
from ckdt import constants as c
from ckdt import flood
from hot_only import WATER

R, GPA_PER_KM = 8.314, 0.0275
GAIN_AT_700 = {0.8: 0.0, 1.0: 0.012, 1.2: 0.021, 1.4: 0.058}       # Section 52.2
COOLING_UP = 12.0               # C per km up from the crust base (assumed)
SPACE = 0.06 / 3010             # m3/kg the change saves (6%)
MOLE = 0.3                      # kg of rock per mole of reaction (assumed; 0.1-0.45 changes days by under a third)
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.environ.get("FLOOD_MODELS_ROOT", os.path.dirname(REPO))


def garnet_in(t):
    return 0.80 + 0.0007 * (t - 600)


def plagioclase_out(t):
    return 1.10 + 0.0020 * (t - 600)


def progress(p, t):
    """0 where garnet starts, 1 where plagioclase is gone."""
    return (p - garnet_in(t)) / (plagioclase_out(t) - garnet_in(t))


def gain(p, t):
    xs = [progress(q, 700) for q in GAIN_AT_700]
    return np.interp(progress(p, t), xs, list(GAIN_AT_700.values()))


def drive(p, t):
    """0-1: how strongly the reaction is pushed; 0 on the garnet-in line."""
    over = np.maximum(p - garnet_in(t), 0) * 1e9
    return -np.expm1(-over * SPACE * MOLE / (R * (t + 273)))


def days(p, t, base=1.2):
    """Scaled run length. 'base' (GPa) is the pressure the 700 C runs are taken to stand for: 1.0 kinder, 1.2 stricter."""
    with np.errstate(divide="ignore"):
        return cool_route.days_at(t) * drive(base, 700) / drive(p, t)


def drop(crust_km, base_t, layer_km=c.LOWER_CRUST / 1e3, mafic=1.0, base=1.2, limit=150):
    """m of sinking if this much of the lowest crust is wet mafic rock; rock too slow for the Flood does not count."""
    up = (np.arange(40) + .5) / 40 * layer_km
    p, t = (crust_km - up) * GPA_PER_KM, base_t - COOLING_UP * up
    g = np.where(days(p, t, base) <= limit, gain(p, t), 0)
    return mafic * (g / (1 + g)).mean() * layer_km * 1000


def cells():
    """(crust km, lower crust km, Moho temperature C, area weight) for each 1-degree land cell under the map."""
    import h5py
    b = np.loadtxt(os.path.join(ROOT, "Noah's Pangea v1", "data", "reference", "crust1", "crust1.bnds"))
    with h5py.File(os.path.join(REPO, "data", "moho_temperature", "Moho_Temperature.r0.0-n4c.nc")) as f:
        lat, lon, temp = f["latitude"][::4], f["longitude"][::4], f["temperature"][::4, ::4].astype(float)
    lon, lat = np.meshgrid(np.where(lon > 180, lon - 360, lon), lat)
    k = np.floor(90 - lat).astype(int) * 360 + np.floor(lon + 180).astype(int)
    ok = temp > -900
    n = np.bincount(k[ok], minlength=len(b))
    t = np.bincount(k[ok], temp[ok], minlength=len(b)) / np.maximum(n, 1)
    use = (n > 0) & (b[:, 0] > 0)
    return (b[:, 5] - b[:, 8])[use], (b[:, 7] - b[:, 8])[use], t[use], n[use].astype(float)


SITES = {"Ozarks, Missouri": (37.5, -90.9, 635, (334, 334)), "Decatur, Illinois": (39.8, -89.0, 530, (189, 433)),
         "Pike County, Illinois": (39.6, -90.8, 565, (124, 124))}     # lat, lon, C, m of lowering needed (Section 66.2)


def crust_at(lat, lon):
    b = np.loadtxt(os.path.join(ROOT, "Noah's Pangea v1", "data", "reference", "crust1", "crust1.bnds"))
    row = b[int(90 - lat) * 360 + int(lon + 180)]
    return row[5] - row[8], row[7] - row[8]


def left_dry(drops, weight, shape, n=40000):
    h = flood.heights(*shape, n=n)
    z = h - np.random.default_rng(5).choice(drops, n, p=weight / weight.sum())
    sea = flood.sea_level(z, WATER)
    return sea, (z > sea).mean()


if __name__ == "__main__":
    print("gain at 600 / 650 / 700 C: " + "; ".join(f"{p} GPa " + " / ".join(f"{gain(p, t):.1%}" for t in (600, 650, 700)) for p in (1.0, 1.1, 1.2, 1.4)))
    print("days at 1.1 GPa: " + ", ".join(f"{t} C {days(1.1, t, 1.0):.0f}-{days(1.1, t):.0f}" for t in (500, 530, 565, 600, 650)))
    print("days at 1.6 GPa: " + ", ".join(f"{t} C {days(1.6, t, 1.0):.0f}-{days(1.6, t):.0f}" for t in (500, 530, 565, 600, 650)))
    for km in (40, 45, 50, 62):
        print(f"crust {km} km: " + ", ".join(f"{t} C {drop(km, t):.0f}-{drop(km, t, base=1.0):.0f} m" for t in (530, 565, 600, 635, 700)))
    for name, (lat, lon, t, need) in SITES.items():
        km, low = crust_at(lat, lon)
        print(f"{name}: crust {km:.0f} km, lower crust {low:.0f} km, {t} C; drop {drop(km, t, low):.0f}-{drop(km, t, low, base=1.0):.0f} m; if 11.2 km: {drop(km, t):.0f}-{drop(km, t, base=1.0):.0f} m; needed {need[0]}-{need[1]} m")
    crust, layer, temp, w = cells()
    for hot_too in (False, True):
        for mafic in (1.0, 0.5, 0.25):
            out = []
            for base in (1.2, 1.0):
                d = np.array([drop(a, t, l, mafic, base) for a, l, t in zip(crust, layer, temp)])
                d = np.where(temp >= 800, 540.0 if hot_too else d, d)
                dry = [left_dry(d, w, s)[1] for s in ((1.5, 3.), (1., 2.), (2., 4.))]
                cool = temp < 800
                out.append(f"mean drop of cooler land {np.average(d[cool], weights=w[cool]):.0f} m, 300 m or more under {w[cool & (d >= 300)].sum() / w[cool].sum():.0%}, dry {min(dry):.0%}-{max(dry):.0%}")
            print(f"hot land {'540 m' if hot_too else 'by the wet route'}, wet mafic share {mafic:.0%}: strict {out[0]} | kind {out[1]}")
