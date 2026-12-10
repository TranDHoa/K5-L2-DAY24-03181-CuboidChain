"""Restore box IDs after a task was handed over as a CVAT backup.

Restoring a CVAT backup on another machine gives every shape a new ID, so the
snapshot of the next pass no longer shares IDs with the previous pass. This
script pairs each box of the new snapshot with a box of the previous snapshot
(same frame, same class first, then any class, nearest BEV centre within
--max-dist metres, one-to-one, closest pairs first) and writes the new snapshot
with the previous IDs. Unpaired boxes keep their CVAT ID: they are boxes the
reviewer added, or boxes moved further than --max-dist (check them by hand).

A mapping CSV (new_id -> old_id) is written too, so audit rows that quote the
reviewer's CVAT IDs can be translated.
"""

import argparse
import csv
import math
from pathlib import Path
import sys

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")


def read(path):
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != FIELDS:
            sys.exit(f"{path}: cột phải là {','.join(FIELDS)}")
        return list(reader)


def pair(prev, new, max_dist, same_class):
    candidates = []
    for i, n in enumerate(new):
        for j, p in enumerate(prev):
            if p["frame"] != n["frame"] or (same_class and p["class"] != n["class"]):
                continue
            d = math.hypot(float(p["x"]) - float(n["x"]), float(p["y"]) - float(n["y"]))
            if d <= max_dist:
                candidates.append((d, i, j))
    return sorted(candidates)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("previous", type=Path, help="Snapshot lượt trước, ví dụ r1_L1_T.csv")
    parser.add_argument("new", type=Path, help="Snapshot xuất từ CVAT sau khi nạp backup, ví dụ r1_L1_K1.csv")
    parser.add_argument("--out", type=Path, required=True, help="Snapshot mới mang ID của lượt trước")
    parser.add_argument("--map-out", type=Path, required=True, help="CSV new_id,old_id,frame,class,dist_m")
    parser.add_argument("--max-dist", type=float, default=1.0, help="Khoảng cách tâm tối đa (m), mặc định 1,0")
    args = parser.parse_args()

    prev, new = read(args.previous), read(args.new)
    used_new, used_prev, mapping = set(), set(), {}
    for same_class in (True, False):
        for d, i, j in pair(prev, new, args.max_dist, same_class):
            if i in used_new or j in used_prev:
                continue
            used_new.add(i)
            used_prev.add(j)
            mapping[i] = (prev[j]["id"], d)

    prev_ids = {p["id"] for p in prev}
    rows, map_rows, clashes = [], [], []
    for i, n in enumerate(new):
        row = dict(n)
        if i in mapping:
            old_id, d = mapping[i]
            row["id"] = old_id
            map_rows.append((n["id"], old_id, n["frame"], n["class"], f"{d:.3f}"))
        else:
            if n["id"] in prev_ids:
                clashes.append(n["id"])
            map_rows.append((n["id"], "", n["frame"], n["class"], ""))
        rows.append(row)
    if clashes:
        sys.exit(f"ID mới trùng ID lượt trước nhưng không ghép được: {clashes}. Kiểm tay trước khi ghi.")

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    args.map_out.parent.mkdir(parents=True, exist_ok=True)
    with args.map_out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(("new_id", "old_id", "frame", "class", "dist_m"))
        writer.writerows(map_rows)

    added = [r for r in map_rows if not r[1]]
    removed = [p for j, p in enumerate(prev) if j not in used_prev]
    moved = sorted((float(r[4]), r[1]) for r in map_rows if r[1] and float(r[4]) > 0.3)
    print(f"Ghép {len(mapping)}/{len(new)} hộp. Hộp mới (giữ ID CVAT): {len(added)}. "
          f"Hộp lượt trước không còn: {len(removed)}.")
    if moved:
        print("Ghép với tâm lệch > 0,3 m, kiểm tay: " + ", ".join(f"{i} ({d:.2f} m)" for d, i in moved))
    for r in added:
        print(f"  thêm/không ghép: {r[0]} {r[2]} {r[3]}")
    for p in removed:
        print(f"  không còn: {p['id']} {p['frame']} {p['class']}")


if __name__ == "__main__":
    main()
