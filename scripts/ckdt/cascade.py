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


def run_timed(ready_share, push, starters, react_days, shape=1.0, full_drop=False,
              limit=150.0, step=1.0, size=200, seed=SEED):
    """The same toy with a clock (Section 53.2). Returns (share of blocks finished by 'limit' days,
    share of the full drop reached over all blocks by then).

    A block that cracks drops over react_days, following (t/react_days)**shape: 1 is steady, 2 or 3 a slow
    start. Its push grows with its drop, so a neighbour can crack before the drop is finished.
    full_drop=True makes neighbours wait for the whole drop, as the untimed toy assumes.
    """
    rng = np.random.default_rng(seed)
    ready = rng.random((size, size)) < ready_share
    strength = rng.random((size, size))
    began = np.full((size, size), np.inf)
    choices = np.flatnonzero(ready)
    began.flat[rng.choice(choices, min(starters, choices.size), replace=False)] = 0.0

    def dropped(now):
        return np.clip((now - began) / react_days, 0, 1) ** shape

    for now in np.arange(step, limit + step / 2, step):
        done = dropped(now)
        if full_drop:
            done = (done >= 1).astype(float)
        around = np.zeros((size, size))
        around[1:, :] += done[:-1, :]
        around[:-1, :] += done[1:, :]
        around[:, 1:] += done[:, :-1]
        around[:, :-1] += done[:, 1:]
        began[ready & np.isinf(began) & (push * around >= strength)] = now
    end = dropped(limit)
    return float((end >= 1).mean()), float(end.mean())
