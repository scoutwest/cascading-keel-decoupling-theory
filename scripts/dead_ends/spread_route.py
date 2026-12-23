"""Section 57: can the land sink by spreading outward a little, while the mantle is too stiff to refill it? (O22; cratons in Section 58)"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from ckdt import constants as c
from ckdt import flood

H = 35e3                                    # m, crust thickness
RHO, RHO_M, RHO_W = 2850.0, 3300.0, 1025.0  # kg/m3: crust, mantle, sea water
RHO_EARTH = 5517.0                          # kg/m3, mean
WATER = 3.35e7                              # km3 (Section 35)
MEAN = 200.0                                # m, mean height of the land
RADIUS = math.sqrt(flood.PANGEA * 1e6 / math.pi)    # m, Pangea as a disc
DIP = math.radians(60)                      # usual dip of a new normal fault
LOVE = {2: 1.00, 3: 1.05, 5: 1.09}          # size of the elastic load Love number h' by degree (from memory, Farrell 1972)
OCEAN_FLOOR = (flood.A_EARTH - flood.PANGEA) * 1e6  # m2


def drop_needed():
    """Uniform drop (m) when the lost rock ends up under the sea and lifts it."""
    return flood.uniform_drop(WATER, MEAN, to_sea_floor=True)


def drop_if_mantle_keeps_up():
    """Share of the thinning left as a drop once the crust floats again (Airy)."""
    return 1 - RHO / RHO_M


def elastic_thinning(degree):
    """Thinning (m) that gives the needed drop after the Earth springs back elastically under the lighter land."""
    k = 3 * LOVE[degree] / (2 * degree + 1) / RHO_EARTH
    depth = flood.HMAX + flood.CUBITS - MEAN            # mean depth of water over the land at the end
    return (drop_needed() - k * RHO_W * depth) / (1 - k * RHO)


def returned(viscosity, days):
    """Share of the thinning refilled by slow mantle flow, half-space, wavelength of two radii."""
    tau = 4 * math.pi * viscosity / (RHO_M * c.G * 2 * RADIUS)
    return 1 - math.exp(-days * 86400 / tau)


def stretch(spacing, thinning):
    """Stretch needed if faults this far apart (m) cut the crust into tilting blocks whose raised edges must also drown."""
    return thinning / (H - spacing * math.tan(DIP) / 2)


def raft_height(water=WATER, mean=MEAN):
    """Highest ground (m) covered on a craton that does not move, once all other land is under water (Section 58)."""
    return water / flood.A_EARTH * 1000 + flood.F * mean - flood.CUBITS


def edge_move(strain):
    return RADIUS * (math.sqrt(1 + strain) - 1)


def push(ocean_depth):
    """Outward push (N/m) of land 200 m high on ocean this deep: extra pressure summed from the surface to where the two are equal."""
    dz, z, p_land, p_sea, total = 10.0, -MEAN, 0.0, 0.0, 0.0
    while z < 60e3:
        p_land += c.G * dz * (RHO if z < H - MEAN else RHO_M)
        if z >= 0:
            p_sea += c.G * dz * (RHO_W if z < ocean_depth else 2900.0 if z < ocean_depth + 7e3 else RHO_M)
        if z > 1000 and p_sea >= p_land:
            break
        total += (p_land - p_sea) * dz
        z += dz
    return total


def strength_allowed(ocean_depth, thinning):
    """Average crust strength (MPa) the push can overcome, less half of what is lost as the land sinks."""
    return (push(ocean_depth) - RHO * c.G * thinning * H / 2) / H / 1e6


def flow_viscosity(spacing, drop=500.0, channel=12.5e3, pressure=50e6):
    """If blocks do not tilt: viscosity (Pa s) at which lower crust drains from under a block to the nearest rift."""
    return pressure * channel ** 3 * c.FLOOD_SECONDS / (3 * drop * (spacing / 2) ** 2)


if __name__ == "__main__":
    print(f"drop needed: {drop_needed():.0f} m (against {flood.uniform_drop(WATER):.0f} m if the rock does not go to sea)")
    print(f"if the mantle keeps up, only {drop_if_mantle_keeps_up():.0%} of the thinning shows; stretch needed {drop_needed() / drop_if_mantle_keeps_up() / H:.0%}")
    thin = [elastic_thinning(n) for n in LOVE]
    print("thinning after elastic spring-back: " + ", ".join(f"{t:.0f} m ({t / H:.1%})" for t in thin))
    t = thin[0]
    for eta in (1e18, 8e18, 1e20, 1e21):
        print(f"  mantle {eta:.0e} Pa s: refilled by day 150 {returned(eta, 150):.1%}, by day 371 {returned(eta, 371):.1%} ({t * returned(eta, 371):.0f} m)")
    for w in (0, 5e3, 10e3, 15e3, 20e3, 30e3):
        e = stretch(w, t)
        print(f"  faults {w / 1e3:.0f} km apart: stretch {e:.1%}, drop on each fault {w * e * math.tan(DIP):.0f} m, edges move {edge_move(e) / 1e3:.0f} km, ocean floor shortens {flood.PANGEA * 1e6 * e / OCEAN_FLOOR:.1%}")
    for d in (2500, 3700, 4500):
        print(f"  pre-Flood ocean {d} m deep: push {push(d):.1e} N/m, crust must average under {strength_allowed(d, t):.0f} MPa, base under {push(d) / RADIUS / 1e6:.2f} MPa")
    print("a craton that stays whole is covered if its ground stood below " + ", ".join(f"{raft_height(w):.0f} m ({w:.1e} km3)" for w in (2.8e7, WATER, 3.9e7)))
    work = strength_allowed(4500, t) * 1e6 * H * stretch(10e3, t) * flood.PANGEA * 1e6
    print(f"heat made in the crust at most {work:.1e} J = {work / 1.4e26:.2f} B")
    print("undivided blocks: lower crust must be runnier than " + ", ".join(f"{flow_viscosity(w):.0e} Pa s at {w / 1e3:.0f} km" for w in (20e3, 50e3, 100e3)))
