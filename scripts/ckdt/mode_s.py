"""Dead End DE-17 (mode S): serpentinite dehydration heat, magma sheet, water store.
Kept so Sections 42, 43 and 46 can be reproduced."""
from . import constants as c
from .heat import energy_per_area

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


def serpentinite_holding(fill, layer=5500.0, water_wt=0.13, rock_density=2600.0):
    """Thickness (m) of serpentinite that holds the water to fill a layer (Section 46)."""
    return fill * layer * 1000.0 / (water_wt * rock_density)
