"""Heat that a densifying layer releases to itself (mode G, O20)."""
import math

from . import constants as c


def thickness_loss(density_gain):
    """Fraction of a layer's thickness lost for a fractional density gain (Section 4.3)."""
    return density_gain / (1 + density_gain)


def converting_thickness(drop, density_gain):
    """Layer (m) that must convert to lower the surface by drop (m)."""
    return drop / thickness_loss(density_gain)


def energy_per_area(drop, converting, moho=c.MOHO_DEPTH):
    """Gravitational energy (J/m2) of the sinking column.

    The rock above the converting layer sinks by the full drop and the layer itself
    by half of it on average, so the column counts down to the middle of the layer.
    """
    return c.RHO_CRUST * c.G * (moho - converting / 2) * drop


def temperature_rise(drop, density_gain, heated_share=1.0, moho=c.MOHO_DEPTH):
    """Upper-limit warming (K) if all the energy stays in heated_share of the layer."""
    layer = converting_thickness(drop, density_gain)
    mass = c.RHO_LOWER * layer * heated_share
    return energy_per_area(drop, layer, moho) / (mass * c.CP_ROCK)


def conduction_length(seconds):
    """Distance (m) heat conducts in the given time, sqrt(kappa t)."""
    return math.sqrt(c.KAPPA * seconds)

# ---- Mode S: the heat serpentinite soaks up (Section 42) -----------------
RHO_SERPENTINITE = 2600.0               # kg/m3 (Section 21.3)
SHRINK = 0.24                           # thickness lost, water escaped (Section 4.3)
DEHYDRATION = (200e3, 300e3, 420e3)     # J/kg, low / central / high (Section 42)


def collapse_share_of_sink(drop, latent=DEHYDRATION[1], moho=c.MOHO_DEPTH):
    """Energy released by the drop, divided by the heat its dehydration absorbs."""
    layer = drop / SHRINK
    return energy_per_area(drop, layer, moho) / (RHO_SERPENTINITE * layer * latent)


def slip_per_band_metre(friction_stress=60e6, latent=DEHYDRATION[1]):
    """Metres of slip needed to dehydrate 1 m of band already at breakdown temperature."""
    return RHO_SERPENTINITE * latent / friction_stress
