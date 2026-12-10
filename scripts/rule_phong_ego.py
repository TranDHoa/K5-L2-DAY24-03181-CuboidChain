"""Phong's Day 24 candidate rule: flag vehicles at the LiDAR origin.

The VF LiDAR is mounted on the recording car. A detected vehicle whose BEV
footprint contains or nearly contains (0, 0) is normally an ego-car pre-label,
not a road user. The 0.30 m tolerance covers imprecise model geometry.
This is an E6 review flag, never an automatic deletion. The reviewer must
confirm the camera/point cloud before changing CVAT.
"""

import math


def rule_ego(box, ctx):
    """Return E6 when the sensor is inside or within 0.30 m of the footprint."""
    if box["cls"] not in {"Car", "Truck", "Bus"}:
        return []
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    longitudinal = abs(c * box["x"] + s * box["y"])
    lateral = abs(-s * box["x"] + c * box["y"])
    return ["E6"] if longitudinal < box["l"] / 2 + 0.30 and lateral < box["w"] / 2 + 0.30 else []
