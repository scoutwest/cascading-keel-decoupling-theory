"""Stress one collapsing block puts on the block beside it (O4).

2D elastic estimate: a flat strip of width W closes by d (the drop) in an unbounded
solid. That is the same as two edge dislocations at the strip's ends. In the plane
of the strip, at distance x beyond an end, the added compression is
    G d / (2 pi (1 - nu)) * (1/x - 1/(x + W))
No free surface, no fault at the block edge, elastic rock. All three matter.
"""
import math

import numpy as np

SHEAR_MODULUS = 40e9        # Pa, lower crust (assumption)
POISSON = 0.25              # (assumption)


def push_at(x, drop, width, shear=SHEAR_MODULUS):
    """Added vertical compression (Pa) x metres beyond the block's edge."""
    return shear * drop / (2 * math.pi * (1 - POISSON)) * (1 / x - 1 / (x + width))


def push_average(drop, width, edge, shear=SHEAR_MODULUS):
    """Mean of push_at over the neighbour, from x = edge to x = width.

    'edge' keeps away from the block's end, where a thin-strip estimate breaks down.
    """
    k = shear * drop / (2 * math.pi * (1 - POISSON))
    integral = math.log(width / edge) - math.log(2 * width / (edge + width))
    return k * integral / (width - edge)


def pressure_change(push):
    """Mean-stress change for that compression: in plane strain, (2/3)(1 + nu) of it."""
    return 2 / 3 * (1 + POISSON) * push


# ---- With the land surface included (Section 52.3) ------------------------
def _pair(x, y, drop, width, shear):
    """Full-space stresses (Pa, compression positive) of the closing strip; y is height above it."""
    k = shear * drop / (2 * math.pi * (1 - POISSON))

    def one(u):
        r4 = (u * u + y * y) ** 2
        return np.array([u * (u * u - y * y), u * (3 * y * y + u * u), y * (u * u - y * y)]) / r4
    return k * (one(x) - one(x + width))


def pressure_with_surface(x, drop, width, depth=38e3, z=None, shear=SHEAR_MODULUS, reach=3e6, n=20001):
    """Added pressure (Pa) at distances x (array, m) beyond the block's edge, with a free land surface.

    The full-space answer leaves a load on the land surface; equal and opposite line loads
    (Flamant) cancel it. z is the depth of the points (default: the layer's own depth).
    """
    x = np.asarray(x, float)
    z = depth if z is None else z
    s = np.sinh(np.linspace(-9, 9, n))
    s *= reach / s[-1]
    _, normal, shear_load = _pair(s, depth + 0 * s, drop, width, shear)
    ds = np.gradient(s)
    p, q = -normal * ds, shear_load * ds
    u = x[:, None] - s
    r4 = (u * u + z * z) ** 2
    xx = (2 / math.pi * (p * u * u * z + q * u ** 3) / r4).sum(1)
    zz = (2 / math.pi * (p * z ** 3 + q * u * z * z) / r4).sum(1)
    fx, fz, _ = _pair(x, depth - z + 0 * x, drop, width, shear)
    return (1 + POISSON) / 3 * (fx + xx + fz + zz), fz + zz
