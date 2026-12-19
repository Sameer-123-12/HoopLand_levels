import json
import os

from builder import build_level
from config import STAGES

OUTPUT_DIR = "output"
OUTPUT_FILE = "hopland_levels.json"
SEED_OFFSET = 3     # levels pasand na aayein to ye number badal do, naye levels banenge


def build_all():
    """Sab stages ke levels ek list mein. Level number 1 se aage barhta hai."""
    levels = []
    number = 1
    for stage_index, stage in enumerate(STAGES):
        for i in range(stage["levels"]):
            seed = SEED_OFFSET + stage_index * 1000 + i
            lv = build_level(stage_index, i, seed=seed)
            lv["level"] = number
            levels.append(lv)
            number += 1
    return levels


def export_all():
    levels = build_all()

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_FILE)

    with open(path, "w", encoding="utf-8") as f:
        f.write('{"levels":[\n')
        for li, lv in enumerate(levels):
            items = sorted(lv["items"], key=lambda it: it["x"])
            lines = [json.dumps(it, separators=(",", ":")) for it in items]

            f.write(f'{{"level":{lv["level"]},"length":{lv["length"]},"items":[\n')
            f.write(",\n".join(lines))
            f.write("\n]}")
            f.write(",\n" if li < len(levels) - 1 else "\n")
        f.write("]}\n")

    return path, len(levels)


if __name__ == "__main__":
    path, n = export_all()
    print("saved:", path, "levels:", n)