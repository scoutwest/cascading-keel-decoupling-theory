"""Toy cascade of blocks (O4). Not physics: a way to see what a chain reaction would need.

A grid of equal blocks. A share of them is 'ready' (has the rock and water to collapse);
the rest never collapse. Each ready block has a strength drawn evenly from 0 to 1.
It collapses when  nudge + push x (collapsed neighbours)  reaches its strength.
'nudge' is a load applied to every block at once; 'push' is what one neighbour adds.
All blocks that can collapse in a step do so together.
"""
import numpy as np

SEED = 1656


def run(ready_share, push, nudge=0.0, starters=1, size=200, seed=SEED):
    """Return (share of all blocks collapsed, list of new collapses per step)."""
    rng = np.random.default_rng(seed)
    ready = rng.random((size, size)) < ready_share
    strength = rng.random((size, size))
    fallen = np.zeros((size, size), bool)

    choices = np.flatnonzero(ready)
    fallen.flat[rng.choice(choices, min(starters, choices.size), replace=False)] = True
    history = [int(fallen.sum())]

    while True:
        around = np.zeros((size, size))
        around[1:, :] += fallen[:-1, :]
        around[:-1, :] += fallen[1:, :]
        around[:, 1:] += fallen[:, :-1]
        around[:, :-1] += fallen[:, 1:]
        new = ready & ~fallen & (nudge + push * around >= strength)
        if not new.any():
            return float(fallen.mean()), history
        fallen |= new
        history.append(int(new.sum()))


def average(ready_share, push, nudge=0.0, starters=1, size=200, runs=5):
    """Mean coverage and step count over several random grids."""
    results = [run(ready_share, push, nudge, starters, size, SEED + i) for i in range(runs)]
    cover = sum(r[0] for r in results) / runs
    steps = sum(len(r[1]) - 1 for r in results) / runs
    return cover, steps
