"""Exploratory column support in an oriented or locally straightened strip."""
from itertools import groupby

import numpy as np


def runs(mask, top, bottom, minimum=1):
    """Half-open column ranges with at least minimum occupied pixels in [top,bottom)."""
    mask = np.asarray(mask, dtype=bool)
    if mask.ndim != 2 or not (0 <= top < bottom <= mask.shape[0] and 1 <= minimum <= bottom-top):
        raise ValueError("invalid strip band or occupancy")
    counts = np.count_nonzero(mask[top:bottom], axis=0)
    start, intervals = 0, []
    for occupied, group in groupby(counts >= minimum):
        end = start + sum(1 for _ in group)
        if occupied:
            intervals.append((start, end))
        start = end
    return intervals


if __name__ == "__main__":
    # Two low blocks and a detached span. Then add one row through the low band.
    strip = [[False]*40 for _ in range(12)]
    for y in range(7, 11):
        strip[y][11:20] = [True]*9
        strip[y][26:34] = [True]*8
    strip[2][18:28] = [True]*10
    low = runs(strip, 7, 11)
    assert low == [(11,20), (26,34)]
    assert runs(strip, 0, 12) == [(11,34)]
    assert runs(strip, 0, 7) == [(18,28)]
    strip[8][20:26] = [True]*6
    assert runs(strip, 7, 11) == [(11,34)]
    assert runs(strip, 7, 11, minimum=2) == low
    print("Band and thin-connection counterexamples passed")
