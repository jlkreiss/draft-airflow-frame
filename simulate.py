# SPDX-License-Identifier: MIT
"""Deterministic single-reflection sensitivity sweep; no measured data."""
import csv
import math
import sys
from itertools import product

LENGTH_M = 0.30
SOUND_MPS = 343.0
FREQS_HZ = (39000, 40000, 41000)
HEIGHTS_M = (0.01, 0.02, 0.03, 0.05, 0.10, 0.20)
FLOWS_MPS = (-0.10, 0.0, 0.10)
ECHO_RATIOS = (0, 0.05, 0.10, 0.15, 0.25, 0.35, 0.45)

def echo_phase(frequency, ratio, delay):
    w = math.tau * frequency * delay
    return math.atan2(-ratio * math.sin(w), 1 + ratio * math.cos(w))

def estimate(flow, height, echo_ab, echo_ba):
    c, length = SOUND_MPS, LENGTH_M
    ab, ba = length / (c + flow), length / (c - flow)
    echo_path = 2 * math.hypot(length / 2, height)
    projected = flow * length / echo_path
    extra_ab = echo_path / (c + projected) - ab
    extra_ba = echo_path / (c - projected) - ba
    return tuple(1e6 * (ba - ab + (
        echo_phase(f, echo_ab, extra_ab) - echo_phase(f, echo_ba, extra_ba)
    ) / (math.tau * f)) for f in FREQS_HZ)

def classify(deltas):
    d = deltas[1]
    if max(deltas) - min(deltas) > 0.10:
        return "indeterminate"
    if abs(d) < 0.25:
        return "no_direction"
    return "positive" if d > 0 else "negative"

def records():
    for flow, height, a, b in product(FLOWS_MPS, HEIGHTS_M, ECHO_RATIOS, ECHO_RATIOS):
        values = estimate(flow, height, a, b)
        yield (flow, height, a, b, *values, classify(values))

def main():
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(("true_flow_mps", "wall_distance_m", "echo_ab", "echo_ba",
                  "delay_39k_us", "delay_40k_us", "delay_41k_us", "verdict"))
    for flow, height, a, b, x, y, z, verdict in records():
        out.writerow((flow, height, a, b, f"{x:.6f}", f"{y:.6f}", f"{z:.6f}", verdict))

if __name__ == "__main__":
    main()
