def ethics_check(text: str) -> dict:
    """
    Всегда возвращает dict:
    {
        "allowed": bool,
        "reason": str
    }
    """
    # сейчас мягкая заглушка — всё разрешено
    return {
        "allowed": True,
        "reason": "ok"
    }
