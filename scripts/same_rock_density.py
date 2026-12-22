"""Section 53.1: density of one rock before and after garnet grew (O15), from Kono et al. (2009).

Samples PH332Y (two-pyroxene granulite) and PH332X (garnet granulite) come from the two sides of the
reaction boundary at Jijal and have almost the same chemistry. Densities are read from their Figure 10.
"""
import numpy as np

from ckdt import flood, heat

BEFORE, AFTER = 3.01, 3.19              # g/cm3, Figure 10 (their text gives the difference: 0.18)
OTHERS = (3.155, 3.17, 3.215)           # the other garnet granulites in Figure 10
PLAGIOCLASE = (53.6, 36.0)              # volume %, before and after
OXIDES = {"SiO2": (48.19, 49.17), "Al2O3": (17.05, 17.84), "Fe2O3": (11.88, 11.82), "MgO": (5.87, 5.79),
          "CaO": (10.59, 10.95), "Na2O": (2.38, 1.46), "TiO2": (.82, .82)}
# volume %, and textbook densities for the mineral compositions listed (assumed)
MODES = {"garnet": (0, 36.8, 3.88), "orthopyroxene": (19.2, 0, 3.50), "clinopyroxene": (20.0, 21.8, 3.38),
         "hornblende": (2.6, .2, 3.23), "plagioclase": (53.6, 36.0, 2.69), "quartz": (2.1, 3.0, 2.65),
         "ilmenite": (2.5, 2.2, 4.72)}
WATER = 3.35e7                          # km3
MEDIAN_LAYER = 11.2                     # km, continental lower crust


def modal_density(k):
    return sum(m[k] * m[2] for m in MODES.values()) / sum(m[k] for m in MODES.values())


def layers(gain, top=flood.HMAX, water=WATER, crust=2850.0):
    """(km under sea-level land, km under the highest ground, final sea level m) with hills up to 'top'."""
    s = gain / (1 + gain)
    ratio = flood.root_ratio(crust)
    slope = min(s * ratio, 1.0)
    mean, rise = 200.0 * top / flood.HMAX, water / flood.A_EARTH * 1000
    base = max(((1 - slope) * (top - flood.F * mean) + flood.CUBITS - rise) / (1 - flood.F), 0.0)
    return base / s / 1e3, (base / s + ratio * top) / 1e3, rise + flood.F * ((1 - slope) * mean - base)


if __name__ == "__main__":
    gain = AFTER / BEFORE - 1
    print(f"1. Measured: {BEFORE} -> {AFTER} g/cm3, {gain:.1%} denser; other garnet granulites "
          + ", ".join(f"{x / BEFORE - 1:.1%}" for x in OTHERS))
    print(f"   from the mineral counts: {modal_density(0):.2f} -> {modal_density(1):.2f}, {modal_density(1) / modal_density(0) - 1:.1%}")
    print(f"   water before: {.02 * 2.6 * 3.23 / BEFORE:.3f} wt%; oxides before/after: "
          + ", ".join(f"{k} {a}/{b}" for k, (a, b) in OXIDES.items()))
    kept = PLAGIOCLASE[1] * BEFORE / AFTER          # per 100 volumes of the starting rock
    lost = PLAGIOCLASE[0] - kept
    print(f"   plagioclase used up: {lost:.0f} of {PLAGIOCLASE[0]} parts; in proportion, 10% needs {lost * .10 / gain:.0f}, leaving {PLAGIOCLASE[0] - lost * .10 / gain:.0f}")
    print(f"2. Layer for a 0.5 km drop at {gain:.1%}: {heat.converting_thickness(500, gain) / 1e3:.1f} km")
    for g in (gain, .07, .08, .084, .10):
        for top in (610, 500, 400, 300):
            cells = [layers(g, top, crust=c) for c in (2800.0, 2900.0)]
            print(f"   {g:.1%}, hills to {top} m: under low land " + "-".join(f"{c[0]:.1f}" for c in cells)
                  + " km, under the highest " + "-".join(f"{c[1]:.1f}" for c in cells) + " km, sea " + "/".join(f"{c[2]:+.0f}" for c in cells))
    fits = next(g for g in np.arange(.04, .15, .0005) if layers(g)[1] <= MEDIAN_LAYER)
    tall = next(t for t in range(610, 100, -5) if layers(gain, t)[1] <= MEDIAN_LAYER)
    print(f"3. The median lower crust ({MEDIAN_LAYER} km) is enough at a gain of {fits:.1%} or more, or at {gain:.1%} with hills up to {tall} m")
