
def correct(answer: str, confidence: float):
    if confidence < 0.5:
        return answer + " (переформулировано с осторожностью)"
    return answer
