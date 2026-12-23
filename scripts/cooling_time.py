"""Section 62: how long a hot lower crust takes to cool to what craton rocks record, by conduction alone."""
import math

KAPPA = 1e-6                    # m2/s
YEAR = 3.156e7
SINCE_FLOOD = 4370              # years (P2)
START, SIDES = 850.0, 400.0     # C: hot stage recorded in craton rocks; rock above and below, held cold at once (kind to the idea)
TARGET = 500.0                  # C: most the Slave craton's lower crust can have been when it was brought up


def middle(thickness, years, start=START, sides=SIDES):
    """Temperature (C) in the middle of a slab whose two faces are held at 'sides'."""
    x = KAPPA * years * YEAR / thickness ** 2
    s = sum((-1) ** n / (2 * n + 1) * math.exp(-((2 * n + 1) * math.pi) ** 2 * x) for n in range(400))
    return sides + (start - sides) * 4 / math.pi * s


def years_to_cool(thickness, target=TARGET):
    lo, hi = 1.0, 1e9
    for _ in range(80):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if middle(thickness, mid) > target else (lo, mid)
    return hi


def thickest_cooled(years=SINCE_FLOOD):
    lo, hi = 1.0, 1e5
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if middle(mid, years) < TARGET else (lo, mid)
    return lo


if __name__ == "__main__":
    for km in (1, 5, 10):
        print(f"{km} km layer: middle is {middle(km * 1e3, SINCE_FLOOD):.0f} C after {SINCE_FLOOD} years; {years_to_cool(km * 1e3):,.0f} years to reach {TARGET:.0f} C")
    print(f"thickest layer that could cool to {TARGET:.0f} C since the Flood: {thickest_cooled():.0f} m")
