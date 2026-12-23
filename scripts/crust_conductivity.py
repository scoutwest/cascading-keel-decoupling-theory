"""Section 63: is the lower crust of the lower 48 states conductive enough to be hot, iron-rich (mafic) rock?

One-sided test. Melt, salty water and graphite can only raise conductivity, so rock that is more RESISTIVE than hot dry mafic
granulite is either cooler or not mafic. Conductive rock proves nothing by itself.
Conductivity: CONUS-MT (Kelbert et al. 2026; Murphy et al. 2023). Lower-crust depths: CRUST1.0. Needs h5py, pyshp, shapely.
"""
import os
import sys

import numpy as np

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.environ.get("FLOOD_MODELS_ROOT", os.path.dirname(REPO))
MODELS = {"2026": "CONUS-MT-2026.r0.2-n4c.nc", "2023": "CONUS-MT-2023.r0.0-n4c.nc"}
IRON = (8.0, 8.6, 10.7)         # wt% FeO total: low; average lower crust (Rudnick & Gao, from memory); the Jijal rock (Section 53.1)
ERROR = 0.16                    # log units, the authors' misfit


def log_sigma(celsius, iron):
    """Conductivity (log10 S/m) of dry mafic granulite, Jennings et al. 2023. Fitted at 500-700 C, so 800 C is stretched."""
    return 0.006 * (celsius + 273.15) + 0.3 * iron - 11.35


def with_melt(share, melt=0.5):
    """Conductivity (log10 S/m) of rock with a connected share of melt; water-bearing melt near 800 C taken as 0.5 S/m (from memory, 0.3-1)."""
    return float(np.log10(2 / 3 * share * melt))


def lower_crust(path, bnds):
    """(lon, lat, mean and largest log conductivity within the lower crust of each grid point)."""
    import h5py
    with h5py.File(path) as f:
        lon, lat, z = (f[k][:].astype(float) for k in ("longitude", "latitude", "depth"))
        s = f["log_10sigma"][:].astype(float)
    s[np.abs(s) > 90] = np.nan
    LON, LAT = np.meshgrid(np.where(lon > 180, lon - 360, lon), lat)
    cell = np.clip(np.floor(90 - LAT), 0, 179).astype(int) * 360 + np.clip(np.floor(LON + 180), 0, 359).astype(int)
    top, base = (bnds[:, 0] - bnds[:, 7])[cell], (bnds[:, 0] - bnds[:, 8])[cell]
    levels = np.arange(5, 71, 1.0)
    k = np.array([np.abs(z - x).argmin() for x in levels])
    inside = (levels[:, None, None] >= top) & (levels[:, None, None] <= base)
    v = np.where(inside, s[k], np.nan)
    with np.errstate(all="ignore"):
        n = np.isfinite(v).sum(0)
        return LON, LAT, np.where(n, np.nansum(v, 0) / np.maximum(n, 1), np.nan), np.nanmax(np.where(np.isfinite(v), v, -99), 0), bnds[:, 0][cell]


def share(mask, w, cond):
    return w[mask & cond].sum() / w[mask].sum()


def control(LON, LAT, mean, surf, w):
    """How often does crust pass where the heat map (Schutt et al. 2018) says it is cool, or hot?"""
    import h5py
    with h5py.File(os.path.join(REPO, "data", "moho_temperature", "Moho_Temperature.r0.0-n4c.nc")) as f:
        lat, lon, t = f["latitude"][:], f["longitude"][:], f["temperature"][:].astype(float)
    lon = np.where(lon > 180, lon - 360, lon)
    t = t[np.ix_(np.abs(lat[:, None] - LAT[:, 0]).argmin(0), np.abs(lon[:, None] - LON[0]).argmin(0))]
    ok = (t > -900) & np.isfinite(mean) & (surf > 0) & (LAT >= lat.min()) & (LAT <= lat.max()) & (LON >= lon.min()) & (LON <= lon.max())
    print(f"control: correlation with the heat map {np.corrcoef(t[ok], mean[ok])[0, 1]:.2f}")
    for a, b in ((0, 600), (600, 700), (700, 800), (800, 2000)):
        m = ok & (t >= a) & (t < b)
        print(f"   map says {a}-{b} C: passes 800 C test {share(m, w, mean >= log_sigma(800, 8.6) - ERROR):.0%}, as conductive as 2% melt {share(m, w, mean >= with_melt(.02)):.0%}")


if __name__ == "__main__":
    import shapefile
    import shapely
    from shapely.geometry import shape
    bnds = np.loadtxt(os.path.join(ROOT, "Noah's Pangea v1", "data", "reference", "crust1", "crust1.bnds"))
    cratons = shapely.unary_union([shape(x.__geo_interface__).buffer(0) for x in shapefile.Reader(os.path.join(ROOT, "Noah's Pangea v2", "data", "hasterok_2022", "cratons.shp")).shapes()])
    for t in (600, 700, 800):
        print(f"expected at {t} C: " + ", ".join(f"{i}% iron {log_sigma(t, i):.2f}" for i in IRON))
    print("expected with melt: " + ", ".join(f"{m:.0%} {with_melt(m):.2f}" for m in (.01, .02, .05)))
    for name in sys.argv[1:] or MODELS:
        LON, LAT, mean, peak, surf = lower_crust(os.path.join(REPO, "data", "conductivity", MODELS[name]), bnds)
        us = np.isfinite(mean) & (surf > 0) & (LAT < 49) & (LAT > 29) & (LON > -124.5) & (LON < -70) & ~((LON > -84) & (LAT > 43.5)) & ~((LON < -106) & (LAT < 31.5))
        w, craton = np.cos(np.radians(LAT)), shapely.contains_xy(cratons, LON, LAT)
        areas = {"all": us, "west of 105 W": us & (LON < -105), "east of 105 W": us & (LON >= -105), "east, not craton": us & (LON >= -105) & ~craton, "craton": us & craton,
                 "Great Basin": us & (LON > -119) & (LON < -112.5) & (LAT > 37.5) & (LAT < 41), "Rio Grande Rift": us & (LON > -107.3) & (LON < -106) & (LAT > 32) & (LAT < 36)}
        print(f"-- model {name}")
        for a, m in areas.items():
            print(f"{a:18s} median {np.median(mean[m]):.2f}; conductive enough for 800 C (8 / 8.6 / 10.7% iron): "
                  + " / ".join(f"{share(m, w, mean >= log_sigma(800, i) - ERROR):.0%}" for i in IRON) + "; for 700 C: "
                  + " / ".join(f"{share(m, w, mean >= log_sigma(700, i) - ERROR):.0%}" for i in IRON)
                  + f"; most conductive level passes 800 C: {share(m, w, peak >= log_sigma(800, 8.6) - ERROR):.0%}"
                  + "; as conductive as 1 / 2 / 5% melt: " + " / ".join(f"{share(m, w, mean >= with_melt(x)):.0%}" for x in (.01, .02, .05)))
        control(LON, LAT, mean, surf, w)
