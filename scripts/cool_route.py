"""Section 52.1-52.2: garnet growth below the melting point, from Ernst & Liu (1998).

Part 1 scales the run lengths they found necessary. These are lengths the experimenters chose, not measured
reaction rates, so the result is a guide only. Part 2 finds the mineral mix, and so the density, of wet basalt
from their measured mineral compositions at 700 C.
"""
import numpy as np
from scipy.optimize import nnls

R = 8.314
DAYS = {900: 4, 800: 7, 700: 30, 650: 50}      # average run length, days (their "Experimental duration")

# weight %: SiO2 Al2O3 FeO(total) MgO MnO TiO2 CaO Na2O K2O
BULK = [50.10, 14.80, 10.72 + 0.8998 * 1.89, 7.00, .22, 1.25, 11.10, 2.57, .14]
AMPHIBOLE = {0.8: [43.96, 11.93, 16.78, 9.67, .20, 1.19, 11.52, 1.71, .14],
             1.0: [43.47, 12.84, 16.50, 9.51, .15, 1.26, 11.68, 1.89, .14],
             1.2: [43.62, 13.70, 16.22, 9.27, .16, 1.24, 11.19, 2.16, .15],
             1.4: [43.55, 13.39, 16.20, 9.51, .26, 1.37, 10.79, 2.42, .17]}
GARNET = {1.2: [38.55, 20.83, 22.16, 2.36, 1.99, .88, 13.86, 0, 0],
          1.4: [38.27, 20.38, 22.30, 3.13, 1.54, 1.07, 12.94, 0, 0]}
GARNET[1.0] = GARNET[1.2]                       # none analysed at 1.0 GPa (assumption)
PLAGIOCLASE = {0.8: [58.85, 23.43, 1.40, 0, 0, 0, 9.30, 4.55, .14],
               1.0: [59.24, 25.57, .57, 0, 0, 0, 8.00, 6.92, .04],
               1.2: [61.67, 24.28, .79, 0, 0, 0, 6.51, 7.68, .12]}
QUARTZ, TITANITE, RUTILE = [100] + [0] * 8, [30.65, 0, 0, 0, 0, 40.74, 28.6, 0, 0], [0] * 5 + [100, 0, 0, 0]
DENSITY = dict(amphibole=3.23, garnet=3.95, plagioclase=2.68, quartz=2.65, titanite=3.53, rutile=4.25)  # g/cm3, assumed
WEIGHT = 1 / np.array([1, .5, .5, .4, .5, .3, .4, .3, 1.])


def activation_energy():
    """Slope of ln(run length) against 1/T, J/mol."""
    t = np.array([1 / (c + 273) for c in DAYS])
    return R * np.polyfit(t, np.log(list(DAYS.values())), 1)[0]


def days_at(celsius):
    return DAYS[650] * np.exp(activation_energy() / R * (1 / (celsius + 273) - 1 / 923))


def temperature_for(days):
    """Coolest rock (C) whose scaled run length fits in this many days."""
    return 1 / (1 / 923 + R * np.log(days / DAYS[650]) / activation_energy()) - 273


def mix(pressure):
    """(weight share of each mineral, density in g/cm3) that best matches the bulk rock."""
    phases = dict(amphibole=AMPHIBOLE[pressure], quartz=QUARTZ)
    if pressure in GARNET:
        phases["garnet"] = GARNET[pressure]
    if pressure in PLAGIOCLASE:
        phases["plagioclase"] = PLAGIOCLASE[pressure]
    phases["rutile" if pressure >= 1.4 else "titanite"] = RUTILE if pressure >= 1.4 else TITANITE
    m = np.array(list(phases.values()), float).T
    share, _ = nnls(m * WEIGHT[:, None], np.array(BULK) * WEIGHT)
    share /= share.sum()
    return dict(zip(phases, share)), 1 / sum(s / DENSITY[p] for p, s in zip(phases, share))


if __name__ == "__main__":
    print(f"1. Run lengths scale like {activation_energy() / 1e3:.0f} kJ/mol")
    for c in (700, 650, 600, 570, 550, 500):
        print(f"   {c} C: about {days_at(c):.0f} days")
    print(f"   150 days fits rock at {temperature_for(150):.0f} C or hotter")
    print("2. Wet basalt at 700 C")
    start = mix(0.8)[1]
    for p in (0.8, 1.0, 1.2, 1.4):
        share, rho = mix(p)
        print(f"   {p} GPa: {rho:.2f} g/cm3 ({rho / start - 1:+.1%}); " + ", ".join(f"{k} {v:.0%}" for k, v in share.items()))
