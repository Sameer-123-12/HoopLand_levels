from config import (PREFABS, GAP, GAP_PARTS, GROUND_OBSTACLES, GROUND_TOP,
                    GROUND_Y, rest_y, MAX_Y, HANG_TOP_Y, GROUND_VARIATION)

# Ground can be raised by dy (up to max of GROUND_VARIATION levels), so keep that margin.
LIMIT = MAX_Y - max(GROUND_VARIATION["levels"])

def place(x, name, lift=0):
    """Ek prefab left edge x par rakhta hai.
    lift = ground se kitna upar (0 = ground par, >0 = floating)
    Top edge kabhi LIMIT se upar nahi jayegi."""
    p = PREFABS[name]
    w = p["w"]
    base = rest_y(name)
    top = base + p["h"] / 2
    lift = max(0, min(lift, LIMIT - top))
    item = {
        "prefab": name,
        "x": round(x + w / 2, 2),            # JSON mein x center hota hai
        "y": round(base + lift, 2),
        "z": 0,
    }
    return item, w


def single(x, name, lift=0):
    """Ek akela obstacle."""
    item, w = place(x, name, lift)
    return [item], w


def floating(x, name, lift):
    """Hawa mein obstacle, neeche se cubes guzar sakte hain."""
    if PREFABS[name].get("can_float", True) is False:
        raise ValueError(name + " floating nahi ho sakta")
    return single(x, name, lift)


def stairs(x, names):
    
    items = []
    cur = x
    for name in names:
        item, w = place(cur, name)
        items.append(item)
        cur += w
    return items, cur - x

def cone_group(x, count, name="cone"):
    """Cone sirf ground par, 2 ya 3 ka group (aap ka rule)."""
    return stairs(x, [name] * count)

def lifted_stairs(x, names, lifts):
    items=[]
    cur = x
    for name ,lift in zip(names , lifts):
        item, w = place(cur, name, lift)
        items.append(item)
        cur += w
    return items, cur - x

def ground_obstacle(x, name):
  
    w = GROUND_OBSTACLES[name]["w"]
    item = {"prefab": name, "x": round(x + w / 2, 2), "y": GROUND_Y, "z": 0}
    return [item], w

def _gap_part(x, name):
    w = GAP_PARTS[name]["w"]
    return {"prefab": name, "x": round(x + w / 2, 2), "y": GAP_PARTS[name]["y"], "z": 0}, w

def build_gap(x, widths, fill=False):
   
    items = []
    cur = x

    part, w = _gap_part(cur, "gapSupport")        # pehla support
    items.append(part)
    cur += w

    for gw in widths:
        items.append({"prefab": GAP["prefab"], "x": round(cur + gw / 2, 2),
                      "y": GAP["y"], "z": 0, "scaleX": gw})
        if fill and gw >= 5:
            fill_w = GAP_PARTS["gapfill"]["w"]
            part, _ = _gap_part(cur + gw / 2 - fill_w / 2, "gapfill")   # bilkul beech mein
            items.append(part)
        cur += gw

        part, w = _gap_part(cur, "gapSupport")    # har gap ke baad support
        items.append(part)
        cur += w

    return items, cur - x


def _height(name):
    """Obstacle ki height: pehle PREFABS mein dhoondo, warna GROUND_OBSTACLES mein."""
    if name in PREFABS:
        return PREFABS[name]["h"]
    return GROUND_OBSTACLES[name]["h"]


def star_over(item, clearance=0.5):
    """Kisi obstacle ke bilkul upar ek Star (player upar se guzray to le le)."""
    top = item["y"] + _height(item["prefab"]) / 2
    star_h = PREFABS["Star"]["h"]
    y = min(top + star_h / 2 + clearance, LIMIT - star_h / 2)
    return {"prefab": "Star", "x": item["x"], "y": round(y, 2), "z": 0}


def star_free(x, lift=1):
    """Khali jagah par Star (x = center). lift = ground se kitna upar."""
    star_h = PREFABS["Star"]["h"]
    return {"prefab": "Star", "x": round(x, 2),
            "y": round(GROUND_TOP + star_h / 2 + lift, 2), "z": 0}


def hanging(x, name, drop=0):
    """Upar se latka hua piece. drop = LIMIT se kitna neeche latke (0 = sab se upar)."""
    p = PREFABS[name]
    item = {"prefab": name,
            "x": round(x + p["w"] / 2, 2),
            "y": round(LIMIT - p["h"] / 2 - drop, 2),
            "z": 0}
    return [item], p["w"]


def slab_stack(x, name, count, space=1):
    """Ek hi x par patli bricks upar neeche, beech mein khali jagah (ladder jaisa)."""
    p = PREFABS[name]
    items = []
    for k in range(count):
        lift = k * (p["h"] + space)
        if rest_y(name) + p["h"] / 2 + lift > LIMIT:
            break
        item, _ = place(x, name, lift)
        items.append(item)
    return items, p["w"]


def t_bridge(x, names):
    """Ground T pieces ek line mein (2-5), neeche khali + Gap trigger.
    Pehle aur baad mein gapSupport (jaise normal gap). Wapas: (items, width)"""
    items = []
    cur = x

    part, w = _gap_part(cur, "gapSupport")            # pehla support
    items.append(part)
    cur += w

    total = sum(GROUND_OBSTACLES[n]["w"] for n in names)
    items.append({"prefab": GAP["prefab"], "x": round(cur + total / 2, 2),
                  "y": GAP["y"], "z": 0, "scaleX": total})

    for n in names:
        t_items, tw = ground_obstacle(cur, n)
        items += t_items
        cur += tw

    part, w = _gap_part(cur, "gapSupport")            # akhri support
    items.append(part)
    cur += w

    return items, cur - x

def _find(parts, *keys):
    """parts dict mein woh naam dhoondta hai jis mein sab keys hon (jaise 'support', 'big')."""
    for n in parts:
        low = n.lower()
        if all(k in low for k in keys):
            return n
    raise KeyError("parts mein nahi mila: " + " ".join(keys))


def _part(x, name, parts):
    """Stage ke gap parts se ek pillar rakhta hai. x = left edge."""
    w = parts[name]["w"]
    return {"prefab": name, "x": round(x + w / 2, 2),
            "y": parts[name]["y"], "z": 0}, w


def _space(x, sw):
    """Do pillars ke beech khali jagah + Gap trigger. x = left edge."""
    return {"prefab": GAP["prefab"], "x": round(x + sw / 2, 2),
            "y": GAP["y"], "z": 0, "scaleX": sw}, sw


def pillar_run(x, parts, names, spaces, edge_spaces=False):
    """names ke pillars ek line mein, har do pillars ke beech khali jagah.
    spaces = har khali jagah ki width ki list.
    edge_spaces=True: pehle pillar se pehle aur aakhri ke baad bhi khali jagah."""
    items = []
    cur = x
    sp = iter(spaces)

    if edge_spaces:
        item, w = _space(cur, next(sp))
        items.append(item)
        cur += w

    for i, name in enumerate(names):
        item, w = _part(cur, name, parts)
        items.append(item)
        cur += w
        if i < len(names) - 1 or edge_spaces:
            item, w = _space(cur, next(sp))
            items.append(item)
            cur += w

    return items, cur - x


def pillar_gap(x, parts, kind, space, small_fill=False):
    """Stage 7 ke gap patterns. Wapas: (items, width)
    kind:
      'plain'       Big support, khali, Big support
      'single'      Big support, khali, ek fill pillar beech mein, khali, Big support
      'fill_row'    (khali) fillBig, fillSmall, fillBig (khali)   [dusri picture]
      'support_row' Big, Small, Big, Small, Big supports         [pehli picture]
    space = pillars ke beech khali jagah ki width."""
    sup_big = _find(parts, "support", "big")
    sup_small = _find(parts, "support", "small")
    fill_big = _find(parts, "fill", "big")
    fill_small = _find(parts, "fill", "small")

    edge = False
    if kind == "plain":
        names = [sup_big, sup_big]
    elif kind == "single":
        names = [sup_big, fill_small if small_fill else fill_big, sup_big]
    elif kind == "fill_row":
        names = [fill_big, fill_small, fill_big]
        edge = True
    elif kind == "support_row":
        names = [sup_big, sup_small, sup_big, sup_small, sup_big]
    else:
        raise ValueError("unknown kind: " + kind)

    count = len(names) - 1 + (2 if edge else 0)
    return pillar_run(x, parts, names, [space] * count, edge)