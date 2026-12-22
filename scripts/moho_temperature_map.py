"""Section 51.1: how much of the western and central United States has a crust base hot enough (O20)?

Temperatures come from the speed of Pn, the seismic wave that runs just under the Moho (Schutt, Lowry & Buehler
2018), not from heat flow or a steady-state geotherm, so P1 allows them. They are today's values (P10).
Needs h5py, pyshp and shapely.
"""
import os

import h5py
import numpy as np
import shapefile
import shapely
from shapely.geometry import shape

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
ROOT = os.environ.get("FLOOD_MODELS_ROOT", os.path.dirname(REPO))
GRID = os.path.join(REPO, "data", "moho_temperature", "Moho_Temperature.r0.0-n4c.nc")
CRATONS = os.path.join(ROOT, "Noah's Pangea v2", "data", "hasterok_2022", "cratons.shp")
LIMITS = (500, 550, 575, 600, 650, 700, 750, 800)
STEP = 4        # use every 4th grid point each way; the map is much smoother than its grid

with h5py.File(GRID) as f:
    lat, lon = f["latitude"][::STEP], f["longitude"][::STEP]
    temp = f["temperature"][::STEP, ::STEP].astype(float)
    err = f["temperature_uncertainty"][::STEP, ::STEP].astype(float)
temp[temp < -900] = np.nan
LON, LAT = np.meshgrid(lon, lat)
ok, weight = np.isfinite(temp), np.cos(np.radians(LAT))
polygons = shapely.unary_union([shape(s.__geo_interface__).buffer(0) for s in shapefile.Reader(CRATONS).shapes()])
craton = shapely.contains_xy(polygons, LON, LAT)


def report(name, mask):
    t, w = temp[mask], weight[mask]
    order = np.argsort(t)
    median = np.interp(0.5, np.cumsum(w[order]) / w.sum(), t[order])
    print(f"{name:28s} median {median:.0f} C; at least " + ", ".join(f"{x}: {w[t >= x].sum() / w.sum():.0%}" for x in LIMITS))


print("Share of area with a crust base at least this hot (C)")
report("all", ok)
report("craton polygons", ok & craton)
report("not craton", ok & ~craton)
report("not craton, east of 105 W", ok & ~craton & (LON > -105))
report("not craton, west of 105 W", ok & ~craton & (LON <= -105))
print(f"median uncertainty {np.median(err[ok & (err > -900)]):.0f} C")
