"""Image 02 (Section 49.6): high ground has a deeper crust base, so more of it converts and it sinks more."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from ckdt import flood

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "images")
WATER, CRUST, BASE = 3.35e7, 2850.0, 35.0      # km3; kg/m3; km of crust under land at sea level (assumption)
LAND, ROCK, LAYER, SEA = "#8a6236", "#d9c3a3", "#c0392b", "#2a78d6"
INK, MUTED = "#1f1f1f", "#555555"

h = np.linspace(0, flood.HMAX, 200)
fig, axes = plt.subplots(2, 2, figsize=(18, 11), dpi=150, sharex=True, sharey="row",
                         gridspec_kw=dict(height_ratios=[1.15, 1], hspace=0.12, wspace=0.08))
fig.suptitle("The highest ground sinks the most, because its crust reaches deeper", fontsize=19, fontweight="bold", y=0.975)

for col, (gain, note) in enumerate(((0.10, "what the model would like"), (0.06, "measured on one rock in Pakistan"))):
    slope, low, high, sea = flood.self_levelling(gain, WATER, CRUST)
    shrink = gain / (1 + gain)
    layer = low + flood.root_ratio(CRUST) * h / 1e3
    after = h - shrink * layer * 1e3

    ax = axes[0, col]
    ax.set_title(f"Rock becomes {gain:.0%} denser: {note}", fontsize=15, fontweight="bold", pad=10)
    ax.fill_between(h, after, sea, color=SEA, alpha=0.22, lw=0)
    ax.plot(h, h, color=LAND, lw=2.5, ls=(0, (5, 3)))
    ax.plot(h, after, color=LAND, lw=3)
    ax.axhline(sea, color=SEA, lw=2)
    ax.axhline(0, color="#aaaaaa", lw=1)
    ax.annotate("", xy=(585, after[190]), xytext=(585, 583), arrowprops=dict(arrowstyle="-|>", color=INK, lw=2))
    ax.text(572, 330, f"highest ground\nsinks {(h - after)[-1]:.0f} m", ha="right", va="center", fontsize=13, color=INK)
    ax.text(265, 325, "land before", ha="right", fontsize=13, color=INK)
    ax.text(300, sea + 12, f"sea after ({sea:+.0f} m)", fontsize=13, color=INK, va="bottom")
    ax.text(330, min(after[107], 0) - 14, "land after", fontsize=13, color=INK, va="top")
    ax.set_ylim(-470, 640)

    ax = axes[1, col]
    base = BASE + flood.root_ratio(CRUST) * h / 1e3
    top = base - layer
    ax.fill_between(h, 26, top, color=ROCK, lw=0)
    ax.fill_between(h, top, base, color=LAYER, lw=0)
    ax.plot(h, base, color=INK, lw=2)
    ax.text(20, 26.8, "crust that stays as it is", fontsize=13, color=INK, va="center")
    ax.text(430, (top[140] + base[140]) / 2, "rock that converts", fontsize=13, color="white", fontweight="bold", va="center", ha="center")
    ax.text(150, 39.4, "keel or mantle (does not move)", fontsize=13, color=MUTED, va="center", ha="center")
    ax.text(604, 40.4, f"{layer[-1]:.1f} km converts here", fontsize=13, color=INK, ha="right", va="center")
    ax.set_ylim(41.2, 26)
    ax.set_xlabel("Height of the land before the Flood (m)", fontsize=13)
    ax.set_xlim(0, flood.HMAX)

axes[0, 0].set_ylabel("Height against the old sea level (m)", fontsize=13)
axes[1, 0].set_ylabel("Depth below the land surface (km)", fontsize=13)
for ax in axes.flat:
    ax.tick_params(labelsize=12, colors=MUTED)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)

fig.text(0.5, 0.045,
         "Calculated, not observed (Sections 49.6, 53.1). The median lower crust is 11.2 km thick, so the 6% case is just short under the highest ground. \nAssumes floating crust 35 km thick at sea level, a sharp depth where rock starts to convert, hot enough rock everywhere, "
         "and 3.35 x 10^7 km3 of released water.\nCold cratons do not convert (image 04). They, and any other land that does not sink, must have stood below the final sea level.",
         ha="center", va="center", fontsize=12, color=MUTED)
fig.subplots_adjust(left=0.065, right=0.98, top=0.885, bottom=0.145)
for ext in ("png", "svg"):
    fig.savefig(os.path.join(OUT, "02_high_ground_sinks_most." + ext))
print("saved")
