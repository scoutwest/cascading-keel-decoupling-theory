"""Section 59: can the outward push of the land pay for stretching the crust AND shortening the ocean floor? (DE-20)"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from ckdt import constants as c
from ckdt import flood
from spread_route import RADIUS, H, RHO, RHO_M, edge_move, push

PUBLISHED = (14e12, 37e12)      # N/m, force to start one plate under another at a passive margin (Candioti et al. 2022; Kiss et al. 2020)
WEAKEST = 0.08                  # apparent friction, Tohoku fault in the 2011 earthquake (Fulton et al. 2013)
PLATE = 40e3                    # m, depth to which ocean floor breaks rather than flows (assumed; old floor has quakes about this deep)
SLAB_PULL = 35e12               # N/m, top of the 18-35 range (Candioti et al. 2022)


def ratio(mu):
    """Largest to smallest stress that well-placed faults of friction mu can hold."""
    return (math.sqrt(mu * mu + 1) + mu) ** 2


def shorten(mu, depth=PLATE):
    return (ratio(mu) - 1) * RHO_M * c.G * depth ** 2 / 2


def stretch_cost(mu, depth=H):
    return (1 - 1 / ratio(mu)) * RHO * c.G * depth ** 2 / 2


def friction_allowed(force):
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if shorten(mid) + stretch_cost(mid) < force else (lo, mid)
    return lo


if __name__ == "__main__":
    best = push(4500)
    print(f"push: {push(2500):.2e} to {best:.2e} N/m")
    print(f"published cost of the ocean side alone: {PUBLISHED[0] / best:.0f} to {PUBLISHED[1] / push(2500):.0f} times the push")
    for mu in (0.6, 0.2, WEAKEST):
        a, b = shorten(mu), stretch_cost(mu)
        print(f"  friction {mu}: shorten ocean {a:.1e} + stretch land {b:.1e} = {a + b:.1e} N/m, {(a + b) / best:.0f}-{(a + b) / push(2500):.0f} times the push")
    print(f"friction would have to be below {friction_allowed(push(2500)):.3f}-{friction_allowed(best):.3f} everywhere")
    print(f"ocean plate only 20 km thick, friction {WEAKEST}: {(shorten(WEAKEST, 20e3) + stretch_cost(WEAKEST)) / best:.1f} times")
    v = edge_move(0.02) / c.FLOOD_SECONDS
    print(f"edge speed {v:.1e} m/s, {v / (0.015 / 3.156e7):.1e} times the model's 1.5 cm/yr")
    print(f"existing trenches: mantle must be below about {SLAB_PULL / v:.0e} Pa s for a slab to sink that fast")
