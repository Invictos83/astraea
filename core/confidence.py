# core/confidence.py

def estimate_confidence(text: str) -> float:
    """
    Оценивает уверенность ответа Астреи.
    Пока используется простая эвристика.
    """

    if not text or len(text.strip()) < 20:
        return 0.3

    uncertainty_markers = [
        "возможно",
        "я думаю",
        "не уверена",
        "предположительно",
        "может быть"
    ]

    penalty = sum(1 for m in uncertainty_markers if m in text.lower())
    score = max(0.3, 1.0 - penalty * 0.15)

    return round(score, 2)

