"""Image 04 (Sections 19, 24.6, 49.1, 49.4, 52.1): the pressure fits; garnet grows in weeks at 700 C in wet rock."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "images")
NATURE, LAB, ZONE, BAND = "#2a78d6", "#c0392b", "#f6dfb0", "#dcdcdc"
INK, MUTED = "#1f1f1f", "#555555"

fig, (a, b) = plt.subplots(2, 1, figsize=(18, 11), dpi=150, sharex=True, gridspec_kw=dict(height_ratios=[1.25, 1], hspace=0.2))
fig.suptitle("The pressure fits, but at 650-750 °C solid rock changed only within 2 cm of cracks", fontsize=19, fontweight="bold", y=0.975)
for ax in (a, b):
    ax.axvspan(750, 850, color=ZONE, lw=0, zorder=0)
    ax.axvspan(575, 750, color=ZONE, alpha=0.4, lw=0, zorder=0)
    ax.set_xlim(250, 1000)
    ax.tick_params(labelsize=12, colors=MUTED, labelbottom=True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)

a.set_title("Where the reaction has been seen, against the pressure at the base of the cratons", fontsize=14, fontweight="bold", loc="left", pad=8)
a.axhspan(0.87, 1.28, color=BAND, alpha=0.6, lw=0, zorder=0.5)
a.axhline(1.07, color=MUTED, lw=1.5, ls="--", zorder=1)
a.text(262, 1.25, "Craton Moho pressure today, middle 90% of area", fontsize=13, color=INK, va="center")
a.text(262, 1.045, "median 1.07 GPa", fontsize=13, color=INK, va="center")
a.errorbar(800, 1.1, xerr=50, yerr=0.1, fmt="o", ms=12, color=NATURE, lw=2.5, capsize=5, zorder=4)
a.errorbar(825, 1.0, xerr=25, fmt="s", ms=12, color=LAB, lw=2.5, capsize=5, zorder=4)
a.text(862, 1.12, "Nature: Jijal, Pakistan\n1.1 ± 0.1 GPa, 800 ± 50 °C", fontsize=13, color=INK, va="center")
a.text(862, 0.985, "Laboratory: 8-day runs\n1.0 GPa, 825 ± 25 °C", fontsize=13, color=INK, va="center")
# Ernst & Liu (1998), wet basalt: runs near this pressure, and boundaries read from their Figure 1
WET = "#2e8b57"
a.plot([700, 700, 750, 800], [1.0, 1.2, 1.0, 1.0], "D", ms=10, color=WET, zorder=5)
a.plot([700], [0.8], "D", ms=10, mfc="white", mec=WET, mew=2, zorder=5)
a.plot([603, 845], [0.80, 1.00], color=WET, lw=2, zorder=2)
a.plot([605, 725], [1.08, 1.36], color=WET, lw=2, ls="--", zorder=2)
a.text(596, 0.79, "garnet starts", fontsize=13, color=WET, ha="right", va="center")
a.text(596, 1.10, "plagioclase gone", fontsize=13, color=WET, ha="right", va="center")
a.text(688, 0.985, "24 days", fontsize=13, color=WET, ha="right", va="center")
a.text(712, 1.2, "11-21 days", fontsize=13, color=WET, ha="left", va="center")
a.text(712, 0.8, "no garnet", fontsize=13, color=WET, va="center")
a.text(862, 1.33, "Green: laboratory runs\non wet basalt powder", fontsize=13, color=WET, va="center")
a.errorbar(675, 1.2, xerr=25, fmt="o", ms=12, mfc="white", color=NATURE, lw=2.5, capsize=5, zorder=4)
a.plot([750], [1.4], "o", ms=12, mfc="white", mec=NATURE, mew=2.5, zorder=4)
a.text(590, 1.37, "Nature: Fiordland, New Zealand (open circles, two estimates)\nonly within about 2 cm of cracks, or where sheared", fontsize=13, color=INK, ha="right", va="center")
a.set_ylim(1.45, 0.75)
a.set_ylabel("Pressure (GPa), deeper is down", fontsize=13)

b.set_title("Measured temperature at the base of the crust (from rocks carried up by eruptions)", fontsize=14, fontweight="bold", loc="left", pad=8)
rows = [("Siberian craton", None, 400, "below 400 °C: too cold"),
        ("Tanzanian craton", 500, 600, "500-600 °C: borderline"),
        ("Mozambique Belt", 650, None, "above 650 °C: not excluded"),
        ("Montana", 650, None, "above 650 °C: not excluded")]
for i, (name, lo, hi, note) in enumerate(rows):
    y = len(rows) - 1 - i
    if lo is None:
        b.annotate("", xy=(275, y), xytext=(hi, y), arrowprops=dict(arrowstyle="-|>", color=INK, lw=3))
        b.plot([hi, hi], [y - .13, y + .13], color=INK, lw=3)
        b.text(hi + 12, y, note, fontsize=13, va="center", color=INK)
    elif hi is None:
        b.annotate("", xy=(735, y), xytext=(lo, y), arrowprops=dict(arrowstyle="-|>", color=INK, lw=3))
        b.plot([lo, lo], [y - .13, y + .13], color=INK, lw=3)
        b.text(862, y, note, fontsize=13, va="center", color=INK)
    else:
        b.plot([lo, hi], [y, y], color=INK, lw=8, solid_capstyle="butt")
        b.text(hi + 12, y, note, fontsize=13, va="center", color=INK)
b.set_yticks(range(len(rows)), [r[0] for r in rows][::-1], fontsize=13, color=INK)
b.set_ylim(-0.6, len(rows) - 0.15)
b.text(800, len(rows) - 0.2, "low-water rock seen", ha="center", va="top", fontsize=13, fontweight="bold", color=INK)
b.text(662, len(rows) - 0.2, "only if cracked every 7-36 mm", ha="center", va="top", fontsize=13, fontweight="bold", color=INK)
b.set_xlabel("Temperature (°C)", fontsize=13)

fig.text(0.5, 0.04,
         "Heat has moved only about 370 m through rock since the Flood, so a thick layer is still close to its temperature then (Section 49.4). Wet rock gains only 1-6% in density (52.2).\n"
         "Arrows are limits: the true value lies somewhere along them or beyond.\nSources: CRUST1.0; Ernst & Liu 1998; Daczko et al. 2001; and abstracts of Bradshaw 1989, Garrido et al. 2016, Wolf & Wyllie 1993, Rudnick et al. 2024.",
         ha="center", va="center", fontsize=12, color=MUTED)
fig.subplots_adjust(left=0.115, right=0.98, top=0.89, bottom=0.14)
for ext in ("png", "svg"):
    fig.savefig(os.path.join(OUT, "04_temperature_test." + ext))
print("saved")
