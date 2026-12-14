"""Toy cascade sweeps (Section 40): python cascade.py"""
from ckdt import cascade

READY = (0.60, 0.75, 0.85, 0.95, 1.00)
PUSH = (0.10, 0.20, 0.25, 0.30, 0.40, 0.50)


def table(title, **kwargs):
    print(f"\n== {title} ==\ncoverage % (steps). rows: ready share; columns: push per neighbour")
    print("ready | " + " | ".join(f"{p:>9.2f}" for p in PUSH))
    for r in READY:
        cells = []
        for p in PUSH:
            cover, steps = cascade.average(r, p, **kwargs)
            cells.append(f"{cover * 100:3.0f} ({steps:3.0f})")
        print(f"{r:5.2f} | " + " | ".join(f"{c:>9}" for c in cells))


if __name__ == "__main__":
    table("A. 1 starting block", starters=1)
    table("B. 100 starting blocks", starters=100)
    for nudge in (0.01, 0.05, 0.20):
        table(f"C. nudge {nudge} everywhere, no chosen starters", nudge=nudge, starters=0)
