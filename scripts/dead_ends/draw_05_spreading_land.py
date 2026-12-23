"""Image 05: the land spreads outward a little, sinks, and lifts the sea (Section 57, candidate)."""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "images", "dead_ends", "05_spreading_land")
LAND, CORE, SEA, FLOOR, MANTLE, INK = "#b08a5b", "#7d5a35", "#7fb2de", "#4f5b66", "#e6a45a", "#1f1f1f"

fig, axes = plt.subplots(2, 1, figsize=(16, 10), dpi=150)
fig.suptitle("Candidate: land around the old cores spreads by 2-3%, sinks, and pushes the sea up", fontsize=17, fontweight="bold", y=0.975)


def scene(ax, edge, top, sea, title, blocks):
    ax.set_xlim(0, 100); ax.set_ylim(-34, 19); ax.axis("off")
    ax.text(0, 16.5, title, fontsize=13.5, fontweight="bold", va="center")
    ax.add_patch(Rectangle((0, -34), 100, 14, color=MANTLE))
    left, right = 50 - edge, 50 + edge
    for x0, x1 in ((0, left), (right, 100)):
        ax.add_patch(Rectangle((x0, -20), x1 - x0, 8, color=FLOOR))
        ax.add_patch(Rectangle((x0, -12), x1 - x0, 12 + sea, color=SEA))
    if blocks:
        core = 8
        n, w = 8, (edge - core) / 4
        ax.add_patch(Rectangle((left, top - 1.5), 2 * edge, sea - top + 1.5, color=SEA))
        for i in range(n):
            x = left + i * w + (2 * core if i >= 4 else 0)
            ax.add_patch(Polygon([(x, -20), (x + w, -20), (x + w, top - 1.1), (x, top + 1.1)], fc=LAND, ec=INK, lw=1.3))
        ax.add_patch(Rectangle((50 - core, -20), 2 * core, 22, fc=CORE, ec=INK, lw=1.3))
    else:
        for x0, x1 in ((left, 42), (58, right)):
            ax.add_patch(Rectangle((x0, -20), x1 - x0, 20 + top, fc=LAND, ec=INK, lw=1.3))
        ax.add_patch(Rectangle((42, -20), 16, 22, fc=CORE, ec=INK, lw=1.3))
    ax.plot([0, 100], [sea, sea] if blocks else [0, 0], color="#1f6fb2", lw=2, zorder=1 if not blocks else 5)
    ax.text(50, -27, "MANTLE: too stiff to refill the gap within 150 days", ha="center", va="center", fontsize=12, fontweight="bold")


scene(axes[0], 30, 4, 0, "1. BEFORE: land stands above the sea", False)
axes[0].text(31, -8, "CRUST, 35 km thick", ha="center", va="center", fontsize=13, fontweight="bold", color="white")
for a in axes:
    a.text(50, -8, "OLD CORE\nstays whole", ha="center", va="center", fontsize=12.5, fontweight="bold", color="white")
axes[0].text(8, -6, "OCEAN", ha="center", fontsize=12, fontweight="bold")
axes[0].text(31, 7, "hills up to 610 m", ha="center", fontsize=11.5)
axes[0].text(50, 5, "core below about 140 m", ha="center", fontsize=11.5)
scene(axes[1], 34, 0.6, 3.6, "2. AFTER: the crust is about 610 m thinner, and the sea covers it", True)
axes[1].text(29, -8, "faults 5-15 km apart", ha="center", va="center", fontsize=12.5, fontweight="bold", color="white",
             bbox=dict(fc=LAND, ec="none", pad=3))
axes[1].text(8, -5, "sea pushed up", ha="center", fontsize=12, fontweight="bold")
for x0, x1 in ((20, 13), (80, 87)):
    axes[1].annotate("", xy=(x1, -16), xytext=(x0, -16), arrowprops=dict(arrowstyle="-|>", color="white", lw=3))
axes[1].text(50, 8, "edges move out about 80-115 km", ha="center", fontsize=11.5)

fig.text(0.5, 0.075, "WORKS ON PAPER: the drop, the sea level and the heat.   NOT SHOWN: that crust this weak exists (under about 10-36 MPa on average),\n"
         "that faults formed this close together around the old cores (Alberta argues against it), or that the ocean floor gave way in time.",
         ha="center", va="center", fontsize=11.5, fontweight="bold", bbox=dict(fc="#f1f1f1", ec="#999", boxstyle="round,pad=0.5"))
fig.text(0.5, 0.022, "Schematic, NOT to scale: drop, tilt and movement are drawn far too large. Keels are not shown and do not move. Sections 57, 58.",
         ha="center", fontsize=10.5)
fig.subplots_adjust(left=0.03, right=0.97, top=0.93, bottom=0.125, hspace=0.04)
for ext in ("png", "svg"):
    fig.savefig(f"{OUT}.{ext}")
print("saved")
