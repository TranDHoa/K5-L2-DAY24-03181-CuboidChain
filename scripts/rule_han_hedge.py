"""Han's Day 24 candidate rule: flag vehicle boxes that sit on a hedge or tree line.

In round 1, 11 of the 14 E6 rows found at pass 2 were pre-label boxes projected
onto roadside hedges, tree lines or vegetation (camera shows no vehicle). Two
point-cloud signs separate these boxes from real vehicles:

1. Continuation: a hedge keeps going past BOTH ends of the box along the main
   direction of its points, at the same heights. A vehicle normally has a gap at
   least at one end. Measured as the point density in a 1.5 m strip beyond each
   end, divided by the density inside the box; the smaller end must be >= 0.20.
2. Flatness: a hedge face is close to one plane. With >= 150 points in the box,
   the smallest / largest eigenvalue of the 3-D point covariance is <= 0.02
   (a vehicle seen from a corner gives an L shape, which is less flat).

Thresholds were chosen on the round-1 T snapshots of L1, L2 and L4 against the
round-1 audit: 5/11 E6 boxes flagged, 2 flags on 212 boxes the reviewers kept.
They are tuned on that same data, so the round-1 precision/recall of this rule
is optimistic. This is an E6 review flag, never an automatic deletion: open the
camera view before removing a box.
"""

import math

import numpy as np

STRIP_M = 1.5        # length of the strip checked beyond each end of the box
END_RATIO = 0.20     # min(end density) / inside density to call it a continuing hedge
FLAT_RATIO = 0.02    # smallest / largest eigenvalue of the 3-D point covariance
FLAT_MIN_POINTS = 150


def rule_hedge(box, ctx):
    """Return E6 when a vehicle box looks like part of a hedge or tree line."""
    if box["cls"] not in {"Car", "Truck", "Bus"}:
        return []
    inside = ctx.points_in_box(box)
    if len(inside) < 20:
        return []  # too few points: rule_pts already covers this case

    xy = inside[:, :2] - inside[:, :2].mean(axis=0)
    values, vectors = np.linalg.eigh(np.cov(xy.T))
    along, across = vectors[:, 1], vectors[:, 0]
    s = xy @ along
    half = (s.max() - s.min()) / 2
    centre = inside[:, :2].mean(axis=0) + along * (s.max() + s.min()) / 2

    pts = ctx.points
    rel = pts[:, :2] - centre
    a = rel @ along
    p = rel @ across
    low, high = inside[:, 2].min(), inside[:, 2].max()
    width = max(0.3, 2 * math.sqrt(max(values[0], 1e-6)))
    band = (pts[:, 2] >= low) & (pts[:, 2] <= high) & (np.abs(p) <= width)
    density = len(inside) / max(2 * half, 0.5)
    ends = [np.count_nonzero(band & (sign * a > half + 0.2) & (sign * a <= half + 0.2 + STRIP_M))
            / STRIP_M / density for sign in (1, -1)]
    if min(ends) >= END_RATIO:
        return ["E6"]

    if len(inside) >= FLAT_MIN_POINTS:
        xyz = inside[:, :3] - inside[:, :3].mean(axis=0)
        eig = np.sort(np.linalg.eigvalsh(np.cov(xyz.T)))
        if eig[0] / eig[2] <= FLAT_RATIO:
            return ["E6"]
    return []
