"""Mode G with the water already in the rock, as hornblende (Section 49)."""
import math

from . import constants as c
from . import heat

HBL_WATER = 0.02        # weight fraction of water in hornblende (assumption, textbook value)
RHO_START = 3050.0      # kg/m3, hornblende-bearing mafic lower crust (Hacker et al. 2015 average: 3070)
RHO_RESTITE = (3270.0, 3500.0)  # kg/m3: average lowermost crust (Hacker et al. 2015);
                                # garnet clinopyroxenite with 41% garnet (Wolf & Wyllie 1993)
RHO_MELT = 2500.0       # kg/m3, hydrous melt (assumption)
MELT_WATER = 0.08       # weight fraction, top of the 2-8 wt% Wolf & Wyllie report
MELT_LATENT = 400e3     # J/kg (assumption)
SECONDS_PER_YEAR = 3.156e7


def rock_water(hornblende):
    """Weight fraction of water in a rock with this weight fraction of hornblende."""
    return HBL_WATER * hornblende


def hornblende_to_fill(fill, rock_density=c.RHO_LOWER):
    """Hornblende (weight fraction) whose water fills 'fill' of the rock's volume (Section 45)."""
    return fill * 1000.0 / rock_density / HBL_WATER


def melt_fraction(hornblende, melt_water=MELT_WATER):
    """Melt (weight fraction) if all the hornblende's water ends up in melt."""
    return rock_water(hornblende) / melt_water


def net_density_gain(hornblende, restite, start=RHO_START, melt_water=MELT_WATER):
    """Density gain of the whole layer with the melt still in it (nothing leaves)."""
    m = melt_fraction(hornblende, melt_water)
    return 1 / ((1 - m) / restite + m / RHO_MELT) / start - 1


def melting_cost(hornblende, melt_water=MELT_WATER):
    """Cooling (K) the layer would suffer from making that melt."""
    return melt_fraction(hornblende, melt_water) * MELT_LATENT / c.CP_ROCK


def heat_memory(years):
    """Distance (m) heat conducts in the given years: rock deeper than this inside a
    layer still has the temperature it had then."""
    return heat.conduction_length(years * SECONDS_PER_YEAR)


def grain_reach(seconds=c.FLOOD_SECONDS, diffusivity=1e-12):
    """Distance (m) water spreads along wet grain boundaries (Section 44)."""
    return math.sqrt(diffusivity * seconds)
