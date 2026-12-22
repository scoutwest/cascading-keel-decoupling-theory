"""Flood geometry: which land must sink, and what a raised sea floor changes (Sections 35, 49)."""
import numpy as np

from . import constants as c

A_EARTH = 5.10e8        # km2
PANGEA = 2.105e8        # km2
F = PANGEA / A_EARTH
HMAX, CUBITS = 610.0, 6.86      # m (P5; 15 cubits)


def heights(a=1.5, b=3.0, n=400000):
    """Invented pre-Flood heights, 0-610 m, mean about 200 m (Section 35.2)."""
    return HMAX * np.random.default_rng(1656).beta(a, b, n)


def cap(h, water_km3):
    """Highest ground (m) that is covered without sinking, when all higher land sinks to it."""
    rise = water_km3 / A_EARTH * 1000.0
    lo, hi = 0.0, HMAX
    for _ in range(60):
        x = (lo + hi) / 2
        if x + CUBITS > rise + F * np.minimum(h, x).mean():
            hi = x
        else:
            lo = x
    return (lo + hi) / 2


def uniform_drop(water_km3, mean=200.0, to_sea_floor=False):
    """Uniform drop (m) that covers the highest ground. If the lost thickness is moved under the
    sea floor (mode X), it displaces the water it makes room for and sea level does not fall."""
    d = HMAX + CUBITS - F * mean - water_km3 / A_EARTH * 1000.0
    return d if to_sea_floor else d / (1 - F)


def scour_viscosity(drop, channel=12.5e3, pressure=50e6, seconds=c.FLOOD_SECONDS):
    """Highest viscosity (Pa s) at which a layer squeezes out from under a disc of Pangea's area
    in time: p = 3 eta v R^2 / b^3."""
    radius2 = PANGEA * 1e6 / np.pi
    return pressure * channel ** 3 * seconds / (3 * drop * radius2)


def root_ratio(crust=2850.0, mantle=3300.0):
    """Extra crust thickness per metre of height if the land floats (Airy isostasy)."""
    return mantle / (mantle - crust)


def self_levelling(gain, water_km3, crust=2850.0, mean=200.0):
    """If all crust deeper than one fixed level converts, high ground, with its deeper base, sinks
    more. Returns (metres sunk per metre of height, layer in km that must convert under land at sea
    level, layer in km under the highest ground, final sea level in m) that just covers the land."""
    s = gain / (1 + gain)
    slope = min(s * root_ratio(crust), 1.0)
    rise = water_km3 / A_EARTH * 1000.0
    base = max(((1 - slope) * (HMAX - F * mean) + CUBITS - rise) / (1 - F), 0.0)
    sea = rise + F * ((1 - slope) * mean - base)
    return slope, base / s / 1e3, (base / s + root_ratio(crust) * HMAX) / 1e3, sea


def water_load(depth, density=1025.0):
    """Pressure (MPa) that a depth (m) of sea water adds everywhere beneath it."""
    return density * c.G * depth / 1e6


def sea_level(surface, water_km3, floor_rise=0.0):
    """Sea level (m above the pre-Flood sea) when some land may stay dry. Water is conserved: what is added,
    or pushed up by a rising sea floor, fills the ocean area plus every piece of land below the new level."""
    supply = water_km3 / A_EARTH * 1000.0 + (1 - F) * floor_rise
    lo, hi = -2000.0, 5000.0
    for _ in range(60):
        s = (lo + hi) / 2
        lo, hi = (s, hi) if (1 - F) * s + F * np.maximum(s - surface, 0).mean() < supply else (lo, s)
    return (lo + hi) / 2


def water_to_cover(surface):
    """Net water (km3) that covers every piece of this land by 15 cubits, sea floor fixed."""
    s = surface.max() + CUBITS
    return ((1 - F) * s + F * (s - surface).mean()) * A_EARTH / 1000.0
