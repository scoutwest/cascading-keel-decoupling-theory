"""Section 68: how far did the ground under Missouri's buried hills sink, relative to the sea, as the layers built up? (O22, P5)"""
FEET = 0.3048
# Thickness range in feet, bottom to top (USGS WRI 2000-4037: Lamotte from its abstract, the rest from its figure).
STACK = {"Lamotte": (50, 60), "Bonneterre": (300, 300), "Davis": (125, 225), "Derby-Doerun": (100, 200), "Potosi": (250, 300),
         "Eminence": (150, 300), "Gasconade": (250, 300), "Roubidoux": (125, 200), "Jefferson City": (200, 300)}
SEA = 123.0                     # m, the model's final sea above the old one, with the hot land sunk and the hills lowered (Section 64.2)
MANTLE, WATER, ROCK = 3300.0, 1025.0, 2700.0


def stack(top="Jefferson City"):
    """(least, most) m of layers from the base up to and including this one."""
    names = list(STACK)[:list(STACK).index(top) + 1]
    return tuple(sum(STACK[n][i] for n in names) * FEET for i in (0, 1))


def room(rise, follows=True):
    """m of layers that fit under a sea that rises this much, if the ground does or does not sink under their weight."""
    return rise * (MANTLE - WATER) / (MANTLE - ROCK) if follows else rise


def extra_sinking(thickness, follows):
    """m of lowering still needed from another cause, starting at the old sea level and ending with the sea at the top layer."""
    return max(thickness / room(1.0, follows) - SEA, 0.0)


if __name__ == "__main__":
    for top in ("Eminence", "Jefferson City"):
        lo, hi = stack(top)
        print(f"up to {top}: {lo:.0f}-{hi:.0f} m of layers; the sea's own rise makes room for {room(SEA, False):.0f} m (stiff ground) or {room(SEA):.0f} m (ground sinks fully under the weight); "
              f"other cause needed {extra_sinking(lo, False):.0f}-{extra_sinking(hi, False):.0f} m (stiff), {extra_sinking(lo, True):.0f}-{extra_sinking(hi, True):.0f} m (full sinking)")
