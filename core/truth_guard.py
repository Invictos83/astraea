
def ensure_truth(statement: str, confidence: float):
    if confidence < 0.6:
        return f"⚠️ Возможна неточность: {statement}"
    return statement
