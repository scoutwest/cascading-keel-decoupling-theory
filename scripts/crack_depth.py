"""Section 77: how deep can cracks beside a sinking block go, and can water follow them down? (O4, O20, O22)"""
import math

import numpy as np

from chip_blockers import DROP, fault_push
from ckdt import constants as c
from ckdt import stress
from shear_route import creep_rate

BASE = 38.0                     # km, depth of the collapsing layer (Section 52.3)
WATER = 1000.0                  # kg/m3
BEND = DROP / 20e3              # shear if the drop is spread over 20 km
DEPTHS = np.arange(.25, 37.01, .25)


def side_pull(x_km, width_km, depths=DEPTHS, drop=DROP):
    """MPa taken off the sideways squeeze (plus: pulled apart) x km beyond the edge, at each depth (km)."""
    out = []
    for z in depths:
        p, zz = stress.pressure_with_surface(np.array([x_km * 1e3]), drop, width_km * 1e3, BASE * 1e3, z * 1e3)
        out.append(-(3 * p / (1 + stress.POISSON) - zz)[0] / 1e6)
    return np.array(out)


def open_depth(pull, water_share, depths=DEPTHS):
    """Deepest km to which a crack stays open from the surface down. The water inside pushes back with 'water_share' of the
    rock's weight: 0.36 for water standing open to the surface, 1 for water trapped at full rock pressure."""
    shut = pull < (1 - water_share) * c.RHO_CRUST * c.G * depths * 1e3 / 1e6
    return 0.0 if shut[0] else float(depths[np.argmax(shut) - 1] if shut.any() else depths[-1])


def slip_depth(x_km, width_km, friction, depths=DEPTHS):
    """Deepest km at which the collapse still pushes pulled-apart (normal) faults toward slip, from the surface down."""
    push = np.array([fault_push(x_km, width_km, z, friction)[0][0] for z in depths])
    held = push <= 0
    return 0.0 if held[0] else float(depths[np.argmax(held) - 1] if held.any() else depths[-1])


def flow_strength(rate, celsius, kind, grain=1000):
    """MPa of stress difference at which plagioclase rock flows at this rate (1/s)."""
    lo, hi = -6.0, 9.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if creep_rate(10 ** mid, celsius, grain, kind) > rate else (mid, hi)
    return 10 ** hi


def break_depth(base_c, rate, kind, water_share=WATER / c.RHO_CRUST, friction=.6, crust=40.0):
    """Deepest km at which pulled-apart rock breaks before it flows; straight-line heat from 15 C to the crust base."""
    ratio = 1 - 1 / (math.sqrt(1 + friction ** 2) + friction) ** 2
    for z in np.arange(1, crust + .1, .5):
        if flow_strength(rate, 15 + (base_c - 15) * z / crust, kind) < ratio * (1 - water_share) * c.RHO_CRUST * c.G * z / 1e3:
            return float(z - .5)
    return crust


def soft_edge(x_km, width_km, friction, taper_km, depths=DEPTHS[3::4], steps=10):
    """As slip_depth and side_pull, but the drop fades to nothing over the last 'taper_km' of the strip.
    Returns (deepest km pushed toward slip, deepest km open to surface water, MPa of push 15 km down)."""
    back = (np.arange(steps) + .5) / steps * taper_km
    a = .5 * math.atan2(1, friction)
    s, k = math.sin(a), math.cos(a)
    xx, zz = np.zeros(len(depths)), np.zeros(len(depths))
    for i, z in enumerate(depths):
        p, v = stress.pressure_with_surface((x_km + back) * 1e3, DROP, (width_km - taper_km) * 1e3, BASE * 1e3, z * 1e3)
        zz[i], xx[i] = v.mean() / 1e6, (3 * p / (1 + stress.POISSON) - v).mean() / 1e6
    push = (zz - xx) * s * k - friction * (zz * s * s + xx * k * k)
    held = push <= 0
    deep = 0.0 if held[0] else float(depths[np.argmax(held) - 1] if held.any() else depths[-1])
    return deep, open_depth(-xx, WATER / c.RHO_CRUST, depths), float(np.interp(15, depths, push))


if __name__ == "__main__":
    spots = (5, 10, 20, 40, 80)
    print("1. Km down, strips 72 / 500 km wide, at", spots, "km from the edge")
    for w in (72, 500):
        pulls = [side_pull(x, w) for x in spots]
        print(f"   {w} km: open crack, water open to the surface: " + ", ".join(f"{open_depth(p, WATER / c.RHO_CRUST):.1f}" for p in pulls)
              + "; water at 90% of rock weight: " + ", ".join(f"{open_depth(p, .9):.1f}" for p in pulls)
              + "; at full rock weight: " + ", ".join(f"{open_depth(p, 1):.1f}" for p in pulls))
        for f in (.1, .6):
            print(f"      faults pushed toward slip down to, friction {f}: " + ", ".join(f"{slip_depth(x, w, f):.1f}" for x in spots))
    print("2. Rock breaks before it flows down to (km of 40)")
    rates = (("slow, 1e-15 /s", 1e-15), ("bend in 150 days", BEND / c.FLOOD_SECONDS), ("bend in 1 day", BEND / 86400))
    for kind in ("wet", "dry"):
        for name, r in rates:
            print(f"   {kind}, {name} ({r:.0e}): " + ", ".join(f"base {t} C {break_depth(t, r, kind):.0f}" for t in (450, 550, 635, 800)))
    print("3. Drop fading out over the edge: km pushed toward slip / km open to surface water / MPa of push 15 km down (friction 0.6)")
    for taper in (5, 10, 20, 40):
        print(f"   over {taper} km: " + "; ".join("{} km away {:.0f} / {:.0f} / {:.0f}".format(x, *soft_edge(x, 500, .6, taper)) for x in (1, 5, 10, 20, 40)))
