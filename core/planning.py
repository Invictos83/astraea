
def plan(goals: dict):
    return sorted(goals.items(), key=lambda x: x[1], reverse=True)
