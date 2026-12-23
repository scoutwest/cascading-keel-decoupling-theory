"""Section 60.2: is the lower crust under today's HOT land thick enough for the layer the collapse needs? (O15)

Moho temperature: Schutt et al. 2018 (as in moho_temperature_map.py). Thickness: CRUST1.0. Needs h5py.
"""
import os

import h5py
import numpy as np

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.environ.get("FLOOD_MODELS_ROOT", os.path.dirname(REPO))
STEP = 4
NEED = (9.4, 9.6, 10.6)         # km at a 6.0% gain (hot_layer.py, 800 C case)

with h5py.File(os.path.join(REPO, "data", "moho_temperature", "Moho_Temperature.r0.0-n4c.nc")) as f:
    lat, lon = f["latitude"][::STEP], f["longitude"][::STEP]
    temp = f["temperature"][::STEP, ::STEP].astype(float)
LON, LAT = np.meshgrid(lon, lat)
LON = np.where(LON > 180, LON - 360, LON)
bnds = np.loadtxt(os.path.join(ROOT, "Noah's Pangea v1", "data", "reference", "crust1", "crust1.bnds"))
cell = np.clip(np.floor(90 - LAT), 0, 179).astype(int) * 360 + np.clip(np.floor(LON + 180), 0, 359).astype(int)
lower, crust, top = (bnds[:, 7] - bnds[:, 8])[cell], (bnds[:, 5] - bnds[:, 8])[cell], bnds[:, 0][cell]
weight = np.cos(np.radians(LAT))


def median(x, m):
    o = np.argsort(x[m])
    return np.interp(0.5, np.cumsum(weight[m][o]) / weight[m].sum(), x[m][o])


for name, m in (("all", temp > -900), ("800 C or more", temp >= 800), ("750 C or more", temp >= 750), ("under 750 C", (temp > -900) & (temp < 750))):
    print(f"{name:14s} lower crust median {median(lower, m):.1f} km, whole crust {median(crust, m):.1f} km, surface {median(top, m) * 1000:.0f} m; "
          + "lower crust at least " + ", ".join(f"{n} km: {weight[m & (lower >= n)].sum() / weight[m].sum():.0%}" for n in NEED))
