
import random
import hashlib
from pathlib import Path
from collections import Counter

# =============================
# CONFIG
# =============================

DATA_VF = Path("Data-VF") if Path("Data-VF").is_dir() else Path("data/Data-VF")
LOCAL = Path("local")

SEED = 3181
MEMBERS = ["HOA", "HAN", "PHONG", "HUYEN"]

FRAMES_PER_MEMBER = 6
EXPECTED_TOTAL = 24

LOCAL.mkdir(parents=True, exist_ok=True)

rng = random.Random(SEED)

# =============================
# 1. VALIDATE DATA
# =============================

all_frames = {}

for seq_id in range(1, 6):
    lidar_dir = (
        DATA_VF
        / f"sequence_{seq_id:02d}"
        / "lidar"
    )

    files = sorted(lidar_dir.glob("*.bin"))

    if len(files) != 60:
        raise ValueError(
            f"Sequence {seq_id}: "
            f"expected 60 BIN, found {len(files)}"
        )

    for idx, path in enumerate(files):
        frame_id = f"s{seq_id:02d}f{idx:02d}"
        all_frames[frame_id] = path

print(f"Total available frames: {len(all_frames)}")

# =============================
# 2. STRATIFIED SAMPLING
# =============================

groups = [[] for _ in MEMBERS]

for seq_id in range(1, 6):

    # Divide each sequence into four temporal strata.
    picks = [
        rng.randrange(start, start + 15)
        for start in range(0, 60, 15)
    ]

    rng.shuffle(picks)

    # Each member receives one frame per sequence.
    for group, idx in zip(groups, picks):
        group.append(f"s{seq_id:02d}f{idx:02d}")

    # One additional frame for each member.
    # Avoid selecting an immediate neighbor.
    if seq_id <= 4:
        candidates = [
            idx for idx in range(60)
            if all(abs(idx - p) >= 4 for p in picks)
        ]

        idx = rng.choice(candidates)

        groups[seq_id - 1].append(
            f"s{seq_id:02d}f{idx:02d}"
        )

groups = [sorted(group) for group in groups]

selected = [
    frame
    for group in groups
    for frame in group
]

# =============================
# 3. VALIDATE SELECTED FRAMES
# =============================

assert len(selected) == EXPECTED_TOTAL
assert len(set(selected)) == EXPECTED_TOTAL

for group in groups:
    assert len(group) == FRAMES_PER_MEMBER
    assert len({f[:3] for f in group}) == 5

for frame in selected:
    path = all_frames[frame]

    assert path.is_file(), f"Missing: {frame}"

    size = path.stat().st_size

    assert size > 0 and size % 16 == 0, (
        f"Invalid BIN: {frame}"
    )

# =============================
# 4. EXPORT FRAME LISTS
# =============================

payload = "\n".join(selected) + "\n"

(LOCAL / "frames.txt").write_bytes(
    payload.encode("utf-8")
)

for i, (member, frames) in enumerate(
    zip(MEMBERS, groups),
    start=1,
):
    lat = f"L{i}"

    path = LOCAL / f"frames_{lat}.txt"

    path.write_bytes(
        ("\n".join(frames) + "\n").encode("utf-8")
    )

    print(f"\n{member} - {lat}: {len(frames)} frames")

    for frame in frames:
        print(f"  {frame}")

# =============================
# 5. SUMMARY
# =============================

sha256 = hashlib.sha256(
    payload.encode("utf-8")
).hexdigest()

print("\n========== SUMMARY ==========")
print(f"Seed: {SEED}")
print(f"Available: {len(all_frames)}")
print(f"Selected: {len(selected)}")
print(f"Unique: {len(set(selected))}")
print(f"Duplicates: {len(selected) - len(set(selected))}")

print("\nSequence distribution:")

for seq, count in sorted(
    Counter(f[:3] for f in selected).items()
):
    print(f"  {seq}: {count}")

print(f"\nSHA256: {sha256}")
print("\nPASS - Frame selection completed.")
