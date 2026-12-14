"""Stress one collapsing block puts on the block beside it (O4).

2D elastic estimate: a flat strip of width W closes by d (the drop) in an unbounded
solid. That is the same as two edge dislocations at the strip's ends. In the plane
of the strip, at distance x beyond an end, the added compression is
    G d / (2 pi (1 - nu)) * (1/x - 1/(x + W))
No free surface, no fault at the block edge, elastic rock. All three matter.
"""
import math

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
