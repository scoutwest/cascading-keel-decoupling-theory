"""Section 65: can rock that weakens as it changes carry the collapse through cooler crust? (O20, O22)

Laboratory values: Incel et al. 2019 (Holsnoy granulite powder, 90% plagioclase, 2.5-3 GPa); Shi et al. 2018.
"""
from ckdt import flood

RUNS = {"750 C": (0.35, None, 0.01), "900 C": (0.37, 1.8e9, 0.025), "722-952 C": (0.34, 2.3e9, 0.05), "722-952 C, 3 GPa": (0.36, 2.3e9, 0.10)}  # strain, peak stress Pa, share changed
PUSH = 0.3e9                    # Pa, most a collapsing block gives (Section 52.3)
SHRINK = 0.0566                 # thickness lost at a 6.0% gain
PRESSURE = 1.07e9               # Pa at the crust base
HOT, DROP, LAYER = 0.12, 540.0, 9600.0


def paid_back(changed):
    """J per m3 of rock released by the sinking when this share of it has changed."""
    return PRESSURE * SHRINK * changed


def cost(strain, stress):
    """J per m3 spent squashing the laboratory sample (peak stress held throughout: an upper figure)."""
    return strain * stress


if __name__ == "__main__":
    for name, (strain, stress, changed) in RUNS.items():
        if stress:
            print(f"{name}: {changed:.1%} changed; cost {cost(strain, stress):.1e} J/m3, paid back {paid_back(changed):.1e}, {cost(strain, stress) / paid_back(changed):.0f} times short; stress {stress / PUSH:.0f} times the best push")
        else:
            print(f"{name}: under {changed:.0%} changed")
    cold = (1 - HOT) * flood.PANGEA * 1e6 * LAYER
    given = PRESSURE * DROP * HOT * flood.PANGEA * 1e6
    print(f"hot land's whole collapse: {given:.1e} J, {given / cold:.1e} J per m3 of cooler layer; strain of the collapse itself {SHRINK:.1%}, laboratory 34-40%")
