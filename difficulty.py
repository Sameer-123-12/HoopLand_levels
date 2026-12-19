from config import DIFFICULTY, STAGES
def level_difficulty(stage_index, level_index, levels_in_stage):
    start = DIFFICULTY["first_level_start"] + stage_index * DIFFICULTY["stage_step"]
    start = min(start, DIFFICULTY["max"])
    if levels_in_stage <= 1:
        return start
    progress = level_index / (levels_in_stage - 1)   
    return start + (DIFFICULTY["max"] - start) * progress
def level_length(stage, difficulty_progress):
    return stage["min_length"] + (stage["max_length"] - stage["min_length"]) * difficulty_progress