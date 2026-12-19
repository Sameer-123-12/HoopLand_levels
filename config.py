GROUND_TOP = -4
GROUND_Y = -6
LEVEL_START_X = 0
MAX_Y = 4.5         
HANG_TOP_Y = MAX_Y   

# ---------- Obstacles (patterns inhi se chunte hain) ----------
PREFABS = {
    "1cubeObstacle": {"w": 4,   "h": 1, "y": -3.6},
    "2cubeObstacle": {"w": 4,   "h": 2, "y": -3},
    "2cubebrick":    {"w": 4,   "h": 2},
    "3cubeObstacle": {"w": 4,   "h": 3, "y": -2.5},
    "2Linebrick":    {"w": 3,   "h": 1},
    "3brick":        {"w": 3,   "h": 3},
    "4cube":         {"w": 2.5, "h": 4},
    "4cubebrick":    {"w": 4,   "h": 4},
    "4linebrick":    {"w": 3,   "h": 2},
    "brick":         {"w": 4,   "h": 1},
    "cone":          {"w": 1.5, "h": 1.5, "can_float": False},
    "crow":          {"w": 1,   "h": 1},
    "crow1cube":     {"w": 1,   "h": 2},
    "crow2cubes":    {"w": 1.2, "h": 3},
     "L1brick":       {"w": 5.5, "h": 1},
    "longBrick":     {"w": 8,   "h": 1},
    "S1brick":       {"w": 2,   "h": 1},
    "SimpleBrick":   {"w": 2,   "h": 1},
    "Star":          {"w": 1,   "h": 1},          # reward

    # ---- stage 2 / stage 3 ----
    "2cube_s2":       {"w": 3,   "h": 2},
    "2cube_s3":       {"w": 3.5, "h": 3},
    "2cubebrick_s2":  {"w": 4,   "h": 2},
    "2cubebrick_s3":  {"w": 5,   "h": 2},
    "2linebrick_s2":  {"w": 5,   "h": 1},
    "2linebrick_s3":  {"w": 4.5, "h": 1},
    "3brick_s2":      {"w": 4,   "h": 3},
    "3brick_s3":      {"w": 4,   "h": 3},
    "3cube_s2":       {"w": 4,   "h": 3},
    "4cube_s3":       {"w": 3.5, "h": 4},
    "4cubebrick_s3":  {"w": 3,   "h": 4},
    "4linebrick_s2":  {"w": 3.5, "h": 2},
    "4linebrick_s3":  {"w": 4,   "h": 2},
    "5cube_s3":       {"w": 2,   "h": 5},
    "6line_s2":       {"w": 2.5, "h": 3},
    "6linebrick_s3":  {"w": 3,   "h": 3},
    "brick_s2":       {"w": 3,   "h": 1},
    "brick_s3":       {"w": 3,   "h": 1},
    "cone_s2":        {"w": 1.8, "h": 1.9, "can_float": False},
    "cube4_s2":       {"w": 3,   "h": 4},
    "longbrick_s3":   {"w": 6,   "h": 1},
    "s1brick_s2":     {"w": 4,   "h": 1},
    "S1brick_s3":     {"w": 3,   "h": 1},
    "s2_3cube":       {"w": 3,   "h": 3},
    "s2_l2cube":      {"w": 4,   "h": 2},
    "staris_s3":      {"w": 3,   "h": 4},
        # stage 4
    "2linebrick_s4": {"w": 4, "h": 1},
    "3brick_s4":     {"w": 4,   "h": 3},
    "4cube_s4":      {"w": 3, "h": 4},
    "4linebrick_s4": {"w": 4,   "h": 2},
    "5cube_s4":      {"w": 2,   "h": 5},
    "brick-s4":      {"w": 3,   "h": 1},
    "cone_s4":       {"w": 1.5, "h": 1.5, "can_float": False},
    "cube4_s4":      {"w": 2,   "h": 4},
    "cube_s4":       {"w": 2,   "h": 1.5},
    "l1brick_s4":    {"w": 4, "h": 1},
    "longbrick_s4":  {"w": 6,   "h": 1},
    "s1brick_s4":    {"w": 3,   "h": 2},
    "simplebrick_s4": {"w": 1.5,  "h": 1},
    "smallcube_s4":  {"w": 3,   "h": 1},
    "staris_s4":     {"w": 3,   "h": 4},

    # ---- stage 5 ---- 
    "2cube_s5":         {"w": 3,   "h": 2},
    "2cubebrick_s5":    {"w": 3.5,   "h": 2},
    "2linebrick_s5":    {"w": 5, "h": 1},
    "3brick_s5":        {"w": 3.5,   "h": 3},
    "3cube_s5":         {"w": 3.5,   "h": 3},
    "4cubebrick_s5":    {"w": 4,   "h": 4},
    "4linebrick_s5":    {"w": 4,   "h": 2},
    "brick_s5":         {"w": 3,   "h": 1},
    "cone_s5":          {"w": 1.5, "h": 1.5, "can_float": False},
    "cube3_s5":         {"w": 4,   "h": 3},
    "cube4_s5":         {"w": 2,   "h": 4},
    "l1brick_s5":       {"w": 4, "h": 1},
    "longbrick_s5":      {"w": 6,   "h": 1},
    "s1brick_s5":          {"w": 3,   "h": 1},
    "smallbrick_s5":    {"w": 2,   "h": 2},
    "staris_s5":        {"w": 3,   "h": 4},
    #stage6
    "2cube_s6":     {"w": 3, "h": 2},      # ye tumne pehle hi likha tha
    "2linebrick_s6": {"w": 4, "h": 1},
    "3brick_s6":    {"w": 3, "h": 3},
    "4cube_s6":     {"w": 3, "h": 4},
    "4linebrick_s6": {"w": 4, "h": 2},
    "5cube_s6":     {"w": 2.5, "h": 5},
    "brick_s6":     {"w": 3, "h": 1},
    "cone_s6":      {"w": 1.5, "h": 1.5, "can_float": False},
    "cube5_s6":     {"w": 3, "h": 5},
    "cube_s6":      {"w": 2, "h": 1},
    "l1brick_s6":   {"w": 4.5, "h": 1},
    "s1brick_s6":   {"w": 2.5, "h": 1},
    "topcube_s6":   {"w": 3, "h": 5},
    "longbrick_s6":  {"w": 6, "h": 1},
    #stage7
    "2cube_s7":      {"w": 3, "h": 2},
    "2cubebrick_s7": {"w": 3.5, "h": 2},
    "2linebrick_s7": {"w": 5, "h": 1},
    "3brick_s7":     {"w": 3.5, "h": 3},
    "3cubebrick_s7": {"w": 3.5, "h": 3},
    "4linebrick_s7": {"w": 4, "h": 2},
    "5cube_s7":      {"w": 2.5, "h": 5},
    "brick_s7":      {"w": 3, "h": 1},
    "cone_s7":       {"w": 1.5, "h": 1.5, "can_float": False},
    "cube5_s7":      {"w": 3, "h": 5},
    "longbrick_s7":  {"w": 6, "h": 1},
    "s1brick_s7":    {"w": 3, "h": 1},
    "staris_s7":     {"w": 3, "h": 4},
    "topcube_s7":    {"w": 3, "h": 5},
    #stage8
    "2cubebrick_s8": {"w": 4, "h": 2},
    "2cubeS_s8":     {"w": 2, "h": 2},
    "2linebrick_s8": {"w": 4, "h": 1},
    "3brick_s8":     {"w": 3, "h": 3},
    "3cubebrick_s8": {"w": 4, "h": 3},
    "4cube_s8":      {"w": 3, "h": 4},
    "4cubebrick_s8": {"w": 3, "h": 4},
    "4linebrick_s8": {"w": 3, "h": 2},
    "5cube_s8":      {"w": 3, "h": 5},
    "5line_s8":      {"w": 2, "h": 2},
    "brick_s8":      {"w": 3, "h": 1},
    "cube_s8":       {"w": 3, "h": 1},
    "longbrick_s8":  {"w": 6, "h": 1},
    "smallbrick_s8": {"w": 2, "h": 2},
    "topcube_s8":    {"w": 3, "h": 6},
    "topbar_s8":     {"w": 10, "h": 1},
    #stage9
    "2cube_s9":      {"w": 3, "h": 2},
    "2cubebrick_s9": {"w": 3.5, "h": 2},
    "2linebrick_s9": {"w": 4, "h": 1},
    "3cube_s9":     {"w": 3, "h": 3},
    "4cube_s9":      {"w": 3, "h": 4},
    "4linebrick_s9": {"w": 4, "h": 2},
    "5line_s9":      {"w": 3, "h": 2},
    "6cube_s9":      {"w": 3, "h": 6},
    "7cube_s9":      {"w": 3, "h": 7},
    "brick_s9":      {"w": 3, "h": 1},
    "staris_s9":     {"w": 3, "h": 4},
    "top3cube_s9":   {"w": 4, "h": 3},
      #stage10
    "2cube_s10":      {"w": 4, "h": 2},
    "2linebrick_s10": {"w": 4, "h": 1},
    "3brick_s10":     {"w": 3, "h": 3},
    "3cube_s10":      {"w": 2.5, "h": 3},
    "4cube_s10":      {"w": 4, "h": 4},
    "4cubebrick_s10": {"w": 3, "h": 4},
    "5cube_s10":      {"w": 2.5, "h": 5},
    "5line_s10":      {"w": 4, "h": 2},
    "6cube_s10":      {"w": 2, "h": 6},
    "6line_s10":      {"w": 2, "h": 2}, 
    "7cube_s10":      {"w": 2.5, "h": 7},
    "brick_s10":      {"w": 3, "h": 1},
    "longbrick_s10":      {"w": 6, "h": 1},                  
}

# ---------- Ground jaisi obstacles (y = GROUND_Y par) ----------
GROUND_OBSTACLES = {
    "LongT":     {"w": 6, "h": 6},
    "LongT_s2":  {"w": 6, "h": 7},
    "longT_s3":  {"w": 6, "h": 7},
    "longT_s4":  {"w": 6, "h": 7},
    "smallT":    {"w": 6, "h": 5},
    "SmallT_s2": {"w": 6, "h": 6},
    "SmallT_s3": {"w": 6, "h": 6},
    "smallT_s4": {"w": 6, "h": 6},
    "longT_s6":  {"w": 6, "h": 7},
    "midT_s6":   {"w": 6, "h": 6},
    "smallT_s6": {"w": 6, "h": 5},
     "longT_s8":  {"w": 8, "h": 7},
    "longT_s9":   {"w": 6, "h": 8},
    "midT_s9":    {"w": 6, "h": 7},
    "simpleT_s9": {"w": 6, "h": 8},
    "smallT_s9":  {"w": 8, "h": 4},
}

# ---------- Ground pieces ----------
GROUND = {"10X": 10, "20X": 20, "30X": 30, "50X": 50, "100X": 100}

# ---------- Gap aur uske parts ----------
GAP_PARTS = {
    "gapSupport": {"w": 1, "y": -6},
    "gapfill":    {"w": 2, "y": -6},
}
GAP_PARTS_S7 = {
    "gapsupportBig_s7":   {"w": 1, "h": 6, "y": -6},
    "gapsupportSmall_s7": {"w": 1, "h": 5, "y": -6},
    "gapfillBig_s7":      {"w": 3, "h": 6, "y": -6},
    "gapfillSmall_s7":    {"w": 3, "h": 5, "y": -6},
}
GAP = {"prefab": "Gap", "widths": [3.5, 5, 7], "y": -5}
# Stage 7 pillar patterns: har gap par kitni dafa pillars use hon (difficulty d ke hisaab se)
PILLARS = {
    "single_chance_at_max": 0.5,   # gap ke beech mein ek pillar
    "fill_row_min_d": 0.5,         # Big-Small-Big wide pillars is difficulty ke baad
    "fill_row_chance_at_max": 0.4,
    "support_row_min_d": 0.7,      # 5 narrow pillars is difficulty ke baad
    "support_row_chance_at_max": 0.3,
    "spaces": [1.5, 2.5, 3.5],     # pillars ke beech khali jagah (difficulty ke saath bari hoti hai)
}
# ---------- Finish line ----------
# ---------- Finish flag ----------
FINISH = {
    "prefab": "flag",          # <-- apne flag prefab ka asal naam likho
    "w": 2,
    "h": 2,
    "offset_from_end": 10,
}
FINISH["y"] = GROUND_TOP + FINISH["h"] / 2   # ground ke upar: -4 + 1 = -3

def finish_y(ground_top=GROUND_TOP):
    # agar finish ke neeche ground upar/neeche ho to usi ke hisab se flag rakho
    return ground_top + FINISH["h"] / 2

# ---------- Difficulty (sab knobs yahin hain) ----------
DIFFICULTY = {
    "first_level_start": 0.40,  
    "stage_step": 0.03,         
    "max": 1.0,
    "spacing_easy": 12,          
    "spacing_hard": 6,         
    "gap_chance_at_max": 0.5,   
    "min_patterns": 2,          
    "max_patterns": 4,
    "ground_obstacle_chance_at_max": 0.2,          
}
GROUND_VARIATION = {
    "levels": [0, 1],    
    "chance": 0.4,      
}
T_BRIDGE = {
    "min_pieces": 2,
    "max_pieces": 5,
    "bridge_chance": 0.6,   # when a T zone is made: 60% bridge, 40% single T
}

# ---------- Stages ----------
STAGES = [
    {
        "name": "stage1",
        "prefabs": [
            "1cubeObstacle", "2cubeObstacle", "2cubebrick", "2Linebrick",
            "3brick", "3cubeObstacle", "4cube", "4cubebrick", "4linebrick",
            "brick", "cone", "crow", "crow1cube", "crow2cubes",
             "L1brick", "longBrick", "S1brick", "SimpleBrick",
        ],
        "ground_obstacles": ["LongT", "smallT"],
        "levels": 500,
        "min_length": 100, "max_length": 500,
        "min_stars": 3,    "max_stars": 15,
    },
    {
        "name": "stage2",
        "prefabs": [
            "1cubeObstacle", "2cubeObstacle", "2cube_s2", "2cubebrick_s2", "2linebrick_s2",
            "3brick_s2", "3cube_s2", "3cubeObstacle", "cube4_s2", "4linebrick_s2", "6line_s2",
            "brick_s2", "cone", "crow", "crow1cube", "crow2cubes", "s2_3cube", "s2_l2cube",
            "s1brick_s2", "SimpleBrick",
        ],
        "ground_obstacles": ["LongT_s2", "SmallT_s2"],
        "levels": 500,
        "min_length": 120, "max_length": 500,
        "min_stars": 3,    "max_stars": 15,
    },
    {
        "name": "stage3",
        "prefabs": [
            "1cubeObstacle", "2cubeObstacle","3cubeObstacle", "2cube_s3", "2cubebrick_s3", "2linebrick_s3",
            "3brick_s3", "4cube_s3", "4cubebrick_s3", "4linebrick_s3", "6linebrick_s3",
            "brick_s3",  "crow", "crow1cube", "crow2cubes", "staris_s3",
            "S1brick_s3", "SimpleBrick", "5cube_s3", "longbrick_s3", 
        ],
        "ground_obstacles": ["longT_s3", "SmallT_s3"],
        "levels": 500,
        "min_length": 120, "max_length": 500,
        "min_stars": 3,    "max_stars": 15,
    },
    {
        "name": "stage4",
        "prefabs": [
            "1cubeObstacle", "2cubeObstacle", "3cubeObstacle", "2linebrick_s4",
            "3brick_s4", "4cube_s4",  "4linebrick_s4", "5cube_s4","cube4_s4", 
            "brick-s4", "cone", "crow", "crow1cube", "crow2cubes", "staris_s4","cube_s4", "l1brick_s4",
            "s1brick_s4", "simplebrick_s4",  "longbrick_s4", "smallcube_s4"
        ],
        "ground_obstacles": ["longT_s4", "smallT_s4"],
        "levels": 500,
        "min_length": 120, "max_length": 500,
        "min_stars": 3,    "max_stars": 15,
    },
    {
        "name": "stage5",
        "prefabs": [
            "1cubeObstacle", "2cubeObstacle", "3cubeObstacle", "2cube_s5", "2cubebrick_s5", "2linebrick_s5",
            "3brick_s5", "3cube_s5",  "4cubebrick_s5", "4linebrick_s5", "cube3_s5", "cube4_s5",
            "brick_s5", "cone", "crow", "crow1cube", "crow2cubes", "staris_s5","l1brick_s5",
            "s1brick_s5",  "longbrick_s5",  "smallbrick_s5"
        ],
        "levels": 500,
        "min_length": 120, "max_length": 500,
        "min_stars": 3,    "max_stars": 15,
    },
        {
        "name": "stage6",
        "prefabs": [
           "1cubeObstacle", "2cubeObstacle", "3cubeObstacle", "2cube_s6", "2linebrick_s6", "3brick_s6", "4cube_s6", "4linebrick_s6",
            "5cube_s6", "brick_s6", "cone", "cube5_s6", "cube_s6",
            "l1brick_s6", "s1brick_s6","longbrick_s6",
            "crow", "crow1cube", "crow2cubes",
        ],
        "hanging":["topcube_s6"],
        "ground_obstacles": ["longT_s6", "midT_s6", "smallT_s6"],
        "levels": 500,
        "min_length": 120, "max_length": 500,
        "min_stars": 3,    "max_stars": 15,
    },
    {
        "name": "stage7",
        "prefabs": [
            "1cubeObstacle", "2cubeObstacle", "3cubeObstacle", "2cube_s7", "2cubebrick_s7", "2linebrick_s7", "3brick_s7", "3cubebrick_s7",
            "4linebrick_s7", "5cube_s7", "brick_s7", "cone", "cube5_s7",
            "longbrick_s7", "s1brick_s7", "staris_s7",
            "crow", "crow1cube", "crow2cubes",
        ],
        "hanging":["topcube_s7"],
      
        "gap_parts": "GAP_PARTS_S7",
        "levels": 500,
        "min_length": 120, "max_length": 500,
        "min_stars": 3,    "max_stars": 15,
    },
    {
        "name": "stage8",
        "prefabs": [
            "1cubeObstacle", "2cubeObstacle", "3cubeObstacle", "2cubebrick_s8", "2cubeS_s8", "2linebrick_s8", "3brick_s8", "3cubebrick_s8",
            "4cube_s8", "4cubebrick_s8", "4linebrick_s8", "5cube_s8", "5line_s8",
            "brick_s8", "cube_s8", "longbrick_s8", "smallbrick_s8", 
            "crow", "crow1cube", "crow2cubes","cone"
        ],
        "ground_obstacles": ["longT_s8"],
        "hanging": ["topcube_s8", "topbar_s8"],
        "levels": 500,
        "min_length": 120, "max_length": 500,
        "min_stars": 3,    "max_stars": 15,
    },
    {
        "name": "stage9",
        "prefabs": [
            "1cubeObstacle", "2cubeObstacle", "3cubeObstacle", "2cube_s9", "2cubebrick_s9", "2linebrick_s9",  "4cube_s9",
            "4linebrick_s9", "5line_s9", "6cube_s9", "7cube_s9", "brick_s9",
            "staris_s9", "3cube_s9","SimpleBrick",
            "crow", "crow1cube", "crow2cubes","cone"        
        ],
        "ground_obstacles": ["longT_s9", "midT_s9", "simpleT_s9", "smallT_s9"],
        "hanging": ["top3cube_s9"],
        "levels": 500,
        "min_length": 120, "max_length": 500,
        "min_stars": 3,    "max_stars": 15,
    },
    {
        "name": "stage10",
        "prefabs": [
            "1cubeObstacle", "2cubeObstacle", "3cubeObstacle", "2cube_s10", "2linebrick_s10", "3brick_s10", "3cube_s10", "4cube_s10",
            "4cubebrick_s10", "5cube_s10", "5line_s10", "6cube_s10", "6line_s10","7cube_s10", "brick_s10", "longbrick_s10",
            "crow", "crow1cube", "crow2cubes","cone"
        ],
        "levels": 500,
        "min_length": 120, "max_length": 500,
        "min_stars": 3,    "max_stars": 15,
    },
]



def rest_y(name):
    p = PREFABS[name]
    return p.get("y", GROUND_TOP + p["h"] / 2)
for _s in STAGES:
    for _n in _s["prefabs"] + _s.get("hanging", []):
        assert _n in PREFABS, f'{_s["name"]}: {_n} PREFABS mein nahi hai'
    for _n in _s.get("ground_obstacles", []):
        assert _n in GROUND_OBSTACLES, f'{_s["name"]}: {_n} GROUND_OBSTACLES mein nahi hai'
if "gap_parts" in _s:
        assert _s["gap_parts"] in globals(), f'{_s["name"]}: {_s["gap_parts"]} config mein nahi hai'
