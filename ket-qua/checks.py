"""Flag cuboids for review using a local VF point cloud and a snapshot CSV."""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls):
        return tuple((low * 0.85, high * 1.15) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


def rule_day(box, ctx):
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


# Additional QC heuristics. They flag candidates, not confirmed annotation errors.
# Thresholds are initial proposals; calibrate with visual review and the audit log.
DUP_IOU_3D = 0.65
MAX_SUPPORT_RANGE = 30.0
MIN_SUPPORT_POINTS = 20
CENTER_OFFSET_M = 0.30
ASPECT_SLACK = 0.05
EMPTY_MARGIN_FRAC = 0.20


def _bev_corners(box):
    """Counter-clockwise corners of the oriented horizontal rectangle."""
    l, w = box["l"] / 2, box["w"] / 2
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    return [(box["x"] + c*u - s*v, box["y"] + s*u + c*v)
            for u, v in ((-l, -w), (l, -w), (l, w), (-l, w))]


def _cross(a, b, p):
    return (b[0]-a[0])*(p[1]-a[1]) - (b[1]-a[1])*(p[0]-a[0])


def _clip_polygon(subject, clip):
    """Clip a convex polygon against another CCW convex polygon."""
    for a, b in zip(clip, clip[1:] + clip[:1]):
        if not subject:
            break
        output = []
        p = subject[-1]
        dp = _cross(a, b, p)
        for q in subject:
            dq = _cross(a, b, q)
            pin, qin = dp >= 0, dq >= 0
            if pin != qin:
                t = dp / (dp - dq)
                output.append((p[0] + t*(q[0]-p[0]), p[1] + t*(q[1]-p[1])))
            if qin:
                output.append(q)
            p, dp = q, dq
        subject = output
    return subject


def _polygon_area(poly):
    if len(poly) < 3:
        return 0.0
    return abs(sum(a[0]*b[1] - a[1]*b[0]
                   for a, b in zip(poly, poly[1:] + poly[:1]))) / 2


def _iou_3d(a, b):
    overlap_z = min(a["z"]+a["h"]/2, b["z"]+b["h"]/2) - max(
        a["z"]-a["h"]/2, b["z"]-b["h"]/2)
    if overlap_z <= 0:
        return 0.0
    va, vb = a["l"]*a["w"]*a["h"], b["l"]*b["w"]*b["h"]
    inter = min(va, vb, _polygon_area(_clip_polygon(_bev_corners(a), _bev_corners(b))) * overlap_z)
    return inter / (va + vb - inter)


def rule_duplicate(box, ctx):
    """E6 candidate: strong 3D overlap with another box in the same frame."""
    # Bounding-circle rejection avoids polygon clipping for distant boxes.
    r = math.hypot(box["l"], box["w"]) / 2
    for other in ctx.boxes:
        if other["id"] == box["id"]:
            continue
        if math.hypot(other["x"]-box["x"], other["y"]-box["y"]) > r + math.hypot(other["l"], other["w"])/2:
            continue
        if _iou_3d(box, other) >= DUP_IOU_3D:
            return ["E6"]  # Both boxes are candidates; a reviewer chooses which to keep.
    return []


def _support_bounds(box, ctx):
    """Robust signed local XY support; skip sparse, distant or occluded boxes."""
    if box["occluded"] or math.hypot(box["x"], box["y"]) > MAX_SUPPORT_RANGE:
        return None
    pts = ctx.points_in_box(box)
    pts = pts[np.isfinite(pts[:, :3]).all(axis=1)]
    # Exclude the bottom 10% of height to reduce road-return contamination.
    pts = pts[pts[:, 2] > box["z"] - 0.4*box["h"]]
    if len(pts) < MIN_SUPPORT_POINTS:
        return None
    dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    uv = np.column_stack((c*dx+s*dy, -s*dx+c*dy))
    lo, hi = np.percentile(uv, [5, 95], axis=0)
    return lo, hi


def rule_center_offset(box, ctx):
    """E7 candidate: robust support midpoint is displaced horizontally > 0.30 m."""
    bounds = _support_bounds(box, ctx)
    if bounds is None:
        return []
    lo, hi = bounds
    return ["E7"] if np.linalg.norm((lo+hi)/2) > CENTER_OFFSET_M else []


def rule_aspect_ratio(box, ctx):
    """E3 candidate: L/W, L/H or W/H outside class nominal ratio envelope."""
    dims = (box["l"], box["w"], box["h"])
    ranges = SIZES[box["cls"]]
    for i, j in ((0, 1), (0, 2), (1, 2)):
        lower = ranges[i][0] / ranges[j][1] * (1-ASPECT_SLACK)
        upper = ranges[i][1] / ranges[j][0] * (1+ASPECT_SLACK)
        if not lower <= dims[i]/dims[j] <= upper:
            return ["E3"]
    return []


def rule_point_distribution(box, ctx):
    """E3 candidate: large empty margins on BOTH sides of a local XY axis."""
    bounds = _support_bounds(box, ctx)
    if bounds is None:
        return []
    lo, hi = bounds
    dims = np.array([box["l"], box["w"]])
    margin_low = lo + dims/2
    margin_high = dims/2 - hi
    # Both margins >20% means central support spans <60% of that dimension.
    return ["E3"] if np.any((margin_low > EMPTY_MARGIN_FRAC*dims) &
                            (margin_high > EMPTY_MARGIN_FRAC*dims)) else []


# R_HEDGE contributed by HAN (scripts/rule_han_hedge.py).
# Round-1 tuned thresholds; not independent evaluation.
# Review camera before deleting any cuboid.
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
        if eig[2] > 0 and eig[0] / eig[2] <= FLAT_RATIO:
            return ["E6"]
    return []


# R_EGO contributed by PHONG (scripts/rule_phong_ego.py).
# Candidate flag only; confirm camera/point cloud before changing labels.
def rule_ego(box, ctx):
    """Return E6 when the sensor is inside or within 0.30 m of the footprint."""
    if box["cls"] not in {"Car", "Truck", "Bus"}:
        return []
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    longitudinal = abs(c * box["x"] + s * box["y"])
    lateral = abs(-s * box["x"] + c * box["y"])
    return ["E6"] if longitudinal < box["l"] / 2 + 0.30 and lateral < box["w"] / 2 + 0.30 else []


def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= 50:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    """Quick check on one snapshot. Only meaningful when the audit errors still exist in it;
    on a K2 snapshot they were already fixed, so recall would be near zero by construction."""
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
