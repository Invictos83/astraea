
goals = {}

def add_goal(goal: str, priority: int = 1):
    goals[goal] = priority

def get_goals():
    return goals
