
def prioritize(items):
    return sorted(items, key=lambda x: x.get("priority",0), reverse=True)
