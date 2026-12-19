import math
import random

import config
import patterns as pt
from config import (GROUND, GROUND_Y, STAGES, GAP, FINISH, PREFABS,
                    DIFFICULTY, GROUND_VARIATION, T_BRIDGE, PILLARS)
from difficulty import level_difficulty, level_length

RUN_IN = 10      # level shuru mein itni khali jagah
RUN_OUT = 20     # level ke end par khali ground (finish line yahan aati hai)
T_MIN_D = 0.55   # ground obstacle (T) is difficulty se pehle nahi aayega


# ------------------------------------------------------------
# Ground
# ------------------------------------------------------------
def fill_ground(start_x, length):
    """start_x se length tak ground pieces bichhata hai.
    Wapas: (pieces ki list, ground kahan khatam hua)"""
    length = round(length / 10) * 10          # ground sirf 10 ke multiples mein

    items = []
    x = start_x
    remaining = length

    # sab se bara piece pehle: 100X, 50X, 30X, 20X, 10X
    pieces = sorted(GROUND.items(), key=lambda p: p[1], reverse=True)

    for name, w in pieces:
        while remaining >= w:
            items.append({
                "prefab": name,
                "x": round(x + w / 2, 2),
                "y": GROUND_Y,
                "z": 0,
            })
            x += w
            remaining -= w

    return items, x


def pick_dy(cur_dy, rng):
    """Naye zone ke ground ka level: kabhi wohi, kabhi badla hua."""
    levels = GROUND_VARIATION["levels"]
    others = [lv for lv in levels if lv != cur_dy]
    if others and rng.random() < GROUND_VARIATION["chance"]:
        return rng.choice(others)
    return cur_dy


# ------------------------------------------------------------
# Level builder
# ------------------------------------------------------------
def make_pattern(x, d, stage, rng):
    """Difficulty d ke hisaab se ek pattern chunta hai.
    Wapas: (items, width, stars_ok)"""
    names = stage["prefabs"]
    cones = [n for n in names if n.lower().startswith("cone")]
    crows = [n for n in names if n.lower().startswith("crow")]
    # crows alag: ye kisi normal pattern (stairs, floating, etc.) me nahi jayenge
    solid = [n for n in names if n not in cones and n not in crows]
    small = [n for n in solid if PREFABS[n]["h"] <= 3]
    floaters = [n for n in solid
                if PREFABS[n].get("can_float", True) and PREFABS[n]["h"] <= 2]
    slabs = [n for n in solid if PREFABS[n]["h"] == 1]
    # topcube wale (stage ki "hanging" list) + baqi chhote pieces bhi latak sakte hain
    hang_names = stage.get("hanging", []) + floaters

    # crow + base obstacle ke wo jode jinka upar ka hissa MAX_Y se neeche rahe
    crow_pairs = [(c, b) for c in crows for b in solid
                  if config.GROUND_TOP + PREFABS[b]["h"] + PREFABS[c]["h"] <= config.MAX_Y]

    def by_height(lst):
        return sorted(lst, key=lambda n: PREFABS[n]["h"])

    def stairs_up():
        return pt.stairs(x, by_height(rng.choices(small, k=rng.choice([2, 3]))))

    def stairs_down():
        return pt.stairs(x, by_height(rng.choices(small, k=rng.choice([2, 3])))[::-1])

    def mesa():
        up = by_height(rng.choices(small, k=2))
        return pt.stairs(x, up + up[::-1])

    def float_single():
        return pt.floating(x, rng.choice(floaters), rng.choice([1, 2]))

    def float_stairs():
        lifts = rng.choice([[1, 2, 3], [3, 2, 1], [1, 3, 1]])
        return pt.lifted_stairs(x, rng.choices(floaters, k=3), lifts)

    def arch():
        lifts = rng.choice([[1, 2, 3, 2, 1], [2, 3, 4, 3, 2]])
        return pt.lifted_stairs(x, rng.choices(floaters, k=5), lifts)

    def hang_one():
        return pt.hanging(x, rng.choice(hang_names), rng.choice([0, 0, 1]))

    def slab_stack():
        return pt.slab_stack(x, rng.choice(slabs), rng.choice([2, 3]), rng.choice([1, 2]))

    def crow_ground():
        # crow akela ground par, koi dosra obstacle nahi
        return pt.single(x, rng.choice(crows))

    def crow_on_top():
        # ek obstacle ground par, aur uske upar sirf crow
        crow, base = rng.choice(crow_pairs)
        items, w = pt.single(x, base)
        b = items[0]
        crow_y = b["y"] + PREFABS[base]["h"] / 2 + PREFABS[crow]["h"] / 2
        items.append({"prefab": crow, "x": b["x"], "y": round(crow_y, 2), "z": 0})
        return items, w

    # (kam az kam difficulty, function, stars_ok)
    pool = [(0.0, lambda: pt.single(x, rng.choice(solid)), True)]
    if cones:
        pool.append((0.0, lambda: pt.cone_group(x, rng.choice([2, 3]), rng.choice(cones)), True))
    if small:
        pool += [(0.3, stairs_up, True), (0.3, stairs_down, True), (0.8, mesa, True)]
    if floaters:
        pool += [(0.45, float_single, True), (0.5, arch, True), (0.6, float_stairs, True)]
    if hang_names:
        pool.append((0.5, hang_one, False))
    if slabs:
        pool.append((0.55, slab_stack, False))
    if crows:
        pool.append((0.0, crow_ground, False))
    if crow_pairs:
        pool.append((0.3, crow_on_top, False))

    allowed = [(fn, ok) for min_d, fn, ok in pool if d >= min_d]
    fn, ok = rng.choice(allowed)
    items, w = fn()
    return items, w, ok


def build_zone(x, d, stage, rng, first, dy=0):
    """Ground + us par patterns. dy = is zone ke ground ka level.
    Wapas: (items, obstacles, free_spots, end_x)"""
    lo = DIFFICULTY["min_patterns"]
    hi = max(lo, round(d * DIFFICULTY["max_patterns"]))
    count = rng.randint(lo, hi)
    spacing = DIFFICULTY["spacing_easy"] - (DIFFICULTY["spacing_easy"] - DIFFICULTY["spacing_hard"]) * d

    items, obstacles, free_spots = [], [], []
    cur = RUN_IN if first else spacing      # zone ke andar x se kitna aage
    prev_end = 0

    for _ in range(count):
        free_spots.append((x + (prev_end + cur) / 2, dy))   # khali jagah ka center
        pat, w, stars_ok = make_pattern(x + cur, d, stage, rng)
        items += pat
        if stars_ok:
            obstacles += pat
        prev_end = cur + w
        cur = prev_end + spacing

    seg_len = math.ceil(round(cur, 2) / 10) * 10
    ground, end_x = fill_ground(x, seg_len)

    all_items = ground + items
    for it in all_items:                    # poora zone dy ke hisaab se upar/neeche
        it["y"] = round(it["y"] + dy, 2)
    return all_items, obstacles, free_spots, end_x


def build_ground_obstacle_zone(x, names, rng, dy):
    """Single T ya T bridge (2-5 mixed T pieces). Neeche ground nahi.
    Wapas: (items, star_targets, end_x)"""
    if rng.random() < T_BRIDGE["bridge_chance"]:
        count = rng.randint(T_BRIDGE["min_pieces"], T_BRIDGE["max_pieces"])
        picks = [rng.choice(names) for _ in range(count)]
        items, w = pt.t_bridge(x, picks)
        targets = [it for it in items if it["prefab"] in picks]
    else:
        items, w = pt.ground_obstacle(x, rng.choice(names))
        targets = items

    for it in items:
        it["y"] = round(it["y"] + dy, 2)
    return items, targets, x + w

def build_normal_gap_zone(x, d, rng, dy_before, dy_after):
    """1 ya 2 gaps. Pehla support pichle ground ke level par, baqi agle ground ke level par.
    Wapas: (items, end_x)"""
    count = 1 if d < 0.6 else rng.choice([1, 2])
    allowed = GAP["widths"][: 1 if d < 0.5 else (2 if d < 0.8 else 3)]
    widths = [rng.choice(allowed) for _ in range(count)]
    items, w = pt.build_gap(x, widths, fill=True)

    supports = [i for i in items if i["prefab"] == "gapSupport"]
    supports[0]["y"] = round(supports[0]["y"] + dy_before, 2)
    for s in supports[1:]:
        s["y"] = round(s["y"] + dy_after, 2)
    for i in items:
        if i["prefab"] == "gapfill":
            i["y"] = round(i["y"] + dy_before, 2)
    return items, x + w

def pick_pillar_kind(d, rng):
    """Stage 7 ka gap pattern, difficulty ke hisaab se."""
    if d >= PILLARS["support_row_min_d"] and rng.random() < PILLARS["support_row_chance_at_max"] * d:
        return "support_row"
    if d >= PILLARS["fill_row_min_d"] and rng.random() < PILLARS["fill_row_chance_at_max"] * d:
        return "fill_row"
    if rng.random() < PILLARS["single_chance_at_max"] * d:
        return "single"
    return "plain"


def build_pillar_gap_zone(x, d, rng, dy_before, dy_after, parts):
    """Stage 7 gap: pillars wala. Pehla support pichle ground ke level par,
    baqi supports agle ground ke level par, fill pillars pichle level par."""
    kind = pick_pillar_kind(d, rng)
    n = 1 if d < 0.5 else (2 if d < 0.8 else 3)
    if kind == "plain":
        space = rng.choice(GAP["widths"][:n])
    else:
        space = rng.choice(PILLARS["spaces"][:n])

    items, w = pt.pillar_gap(x, parts, kind, space, small_fill=rng.random() < 0.5)

    first_support = True
    for it in items:
        if it["prefab"] not in parts:        # Gap trigger ko haath nahi lagate
            continue
        if "support" in it["prefab"].lower():
            it["y"] = round(it["y"] + (dy_before if first_support else dy_after), 2)
            first_support = False
        else:
            it["y"] = round(it["y"] + dy_before, 2)
    return items, x + w


def build_gap_zone(x, d, rng, dy_before, dy_after, stage=None):
    """Stage ke paas 'gap_parts' ho to pillars wala gap, warna normal gap."""
    if stage and stage.get("gap_parts"):
        parts = getattr(config, stage["gap_parts"])
        return build_pillar_gap_zone(x, d, rng, dy_before, dy_after, parts)
    return build_normal_gap_zone(x, d, rng, dy_before, dy_after)

def build_level(stage_index, level_index, seed=None):
    stage = STAGES[stage_index]
    n = stage["levels"]
    rng = random.Random(seed)
    ground_obs = stage.get("ground_obstacles", [])

    d = level_difficulty(stage_index, level_index, n)
    progress = level_index / (n - 1) if n > 1 else 0
    target = level_length(stage, progress)
    gap_chance = d * DIFFICULTY["gap_chance_at_max"]
    t_chance = d * DIFFICULTY["ground_obstacle_chance_at_max"]

    items, obstacles, free_spots = [], [], []
    x, first, last_was_block = 0, True, False
    cur_dy = 0                              # ground ka abhi ka level

    while x < target - RUN_OUT:
        can_block = not first and not last_was_block     # do blocks ke beech ground chahiye
        roll = rng.random()

        if can_block and roll < gap_chance:
            dy_after = pick_dy(cur_dy, rng)
            gap_items, x = build_gap_zone(x, d, rng, cur_dy, dy_after, stage)
            items += gap_items
            cur_dy = dy_after
            last_was_block = True

        elif can_block and ground_obs and d >= T_MIN_D and roll < gap_chance + t_chance:
            t_items, t_targets, x = build_ground_obstacle_zone(x, ground_obs, rng, cur_dy)
            items += t_items
            obstacles += t_targets
            last_was_block = True

        else:
            if not first and not last_was_block:
                cur_dy = pick_dy(cur_dy, rng)
            z_items, z_obs, z_spots, x = build_zone(x, d, stage, rng, first, cur_dy)
            items += z_items
            obstacles += z_obs
            free_spots += z_spots
            last_was_block = False

        first = False

    run_out, x = fill_ground(x, RUN_OUT)
    for it in run_out:
        it["y"] = round(it["y"] + cur_dy, 2)
    items += run_out
    length = x

    items.append({"prefab": FINISH["prefab"],
                  "x": round(length - FINISH["offset_from_end"], 2),
                  "y": round(FINISH["y"] + cur_dy, 2), "z": 0})

    # stars: obstacles ke upar ya khali jagah par
    candidates = [pt.star_over(o) for o in obstacles]
    for sx, sdy in free_spots:
        s = pt.star_free(sx, rng.choice([1, 2]))
        s["y"] = round(s["y"] + sdy, 2)
        candidates.append(s)
    count = rng.randint(stage["min_stars"], stage["max_stars"])
    items += rng.sample(candidates, min(count, len(candidates)))

    return {"level": level_index + 1, "length": round(length, 2), "items": items}