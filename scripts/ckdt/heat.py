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

def diffusion_reach(diffusivity, seconds):
    """Distance (m) a fluid species spreads by diffusion, sqrt(D t) (Section 44)."""
    return math.sqrt(diffusivity * seconds)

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


# ---- Magma plus snap: a magma sheet as mode S's missing heat (Section 43) --
MAGMA_T = 1200.0            # C, basalt at emplacement (assumption, from memory)
MAGMA_LATENT = 400e3        # J/kg, heat of crystallization of basalt (assumption, 350-500)
MAGMA_CP = 1200.0           # J/kg/K (assumption)
RHO_MAGMA = 3000.0          # kg/m3, solidified sheet (assumption)
BREAKDOWN_T = 550.0         # C, the magma can give heat only down to the layer's
                            # breakdown temperature (antigorite at 1.2 GPa, Section 21.2)


def missing_heat(drop, latent=DEHYDRATION[1], preheat=0.0, moho=c.MOHO_DEPTH):
    """Heat (J/m2) the drop's own energy does not supply.

    latent: heat dehydration absorbs; preheat: K the layer must first be warmed to
    reach its breakdown temperature (0 means it already sits there, as in Section 42).
    """
    layer = drop / SHRINK
    need = RHO_SERPENTINITE * layer * (latent + c.CP_ROCK * preheat)
    return max(need - energy_per_area(drop, layer, moho), 0.0)


def magma_heat_per_kg(magma_t=MAGMA_T, end_t=BREAKDOWN_T):
    """Heat one kg of magma gives as it crystallizes and cools to end_t."""
    return MAGMA_LATENT + MAGMA_CP * (magma_t - end_t)


def magma_sheet(drop, latent=DEHYDRATION[1], preheat=0.0):
    """Solid thickness (m) of a magma sheet that supplies the missing heat."""
    return missing_heat(drop, latent, preheat) / (RHO_MAGMA * magma_heat_per_kg())


def net_drop(drop, latent=DEHYDRATION[1], preheat=0.0):
    """Drop (m) left after the added sheet lifts the land: the keel is fixed (P9),
    so every metre of rock added between keel and surface raises the surface a metre."""
    return drop - magma_sheet(drop, latent, preheat)


def gross_drop_for(net, latent=DEHYDRATION[1], preheat=0.0, ceiling=20e3):
    """Dehydration drop (m) needed to leave net (m) after the lift, or None if no
    drop up to ceiling does (the sheet grows as fast as the drop)."""
    if net_drop(ceiling, latent, preheat) < net:
        return None
    lo, hi = net, ceiling
    for _ in range(100):
        mid = (lo + hi) / 2
        if net_drop(mid, latent, preheat) < net:
            lo = mid
        else:
            hi = mid
    return hi
