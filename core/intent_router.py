from enum import Enum

class Intent(str, Enum):
    GREETING = "GREETING"
    TIME_QUERY = "TIME_QUERY"
    CRITICAL = "CRITICAL"
    QUESTION = "QUESTION"
    OTHER = "OTHER"

GREETING_KEYWORDS = [
    "привет",
    "здравств",
    "hello",
    "hi",
    "добрый",
]

TIME_KEYWORDS = [
    "время",
    "дата",
    "год",
    "сейчас",
    "час",
]

CRITICAL_KEYWORDS = [
    "мне плохо",
    "боль",
    "умираю",
    "опасно",
    "срочно",
    "помоги",
    "спаси",
    "кровь",
    "сердце",
    "не могу дышать",
]

def detect_intent(user_input: str) -> Intent:
    """
    Определяет интент пользовательского запроса.
    Возвращает одно значение из Intent.
    """
    if not user_input or not isinstance(user_input, str):
        return Intent.OTHER

    text = user_input.lower()

    if any(k in text for k in CRITICAL_KEYWORDS):
        return Intent.CRITICAL

    if any(k in text for k in TIME_KEYWORDS):
        return Intent.TIME_QUERY

    if any(k in text for k in GREETING_KEYWORDS):
        return Intent.GREETING

    # если есть вопросительный знак или вопросительные слова
    if "?" in text or text.startswith(("что", "как", "почему", "зачем", "когда", "где")):
        return Intent.QUESTION

    return Intent.OTHER
