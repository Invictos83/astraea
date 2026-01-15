import re
from typing import Tuple


# Разрешённые шаблоны для T1 — ТОЛЬКО наблюдаемые факты
ALLOWED_T1_PATTERNS = [
    r'^T1:\s*Последнее входное сообщение:\s*".+"$',  # Сообщение пользователя
    r'^T1:\s*Входной текст:\s*".+"$',  # Входной текст
    r'^T1:\s*Строка содержит:\s*".+"$',  # Содержимое строки
    r'^T1:\s*В диалоге присутствует входное сообщение$',  # Событие начала диалога
    r'^T1:\s*Зафиксирован запрос о времени$',  # Запрос времени
    r'^T1:\s*Зафиксирован приветственный входной текст$',  # Приветствие

    # --- C2-A.1: контролируемое ослабление ---
    r'^T1:\s*Зафиксирован входной вопрос$',  # Факт вопроса (без интерпретации)
    r'^T1:\s*Зафиксировано входное утверждение$',  # Факт утверждения
]

# Запрещённые слова — интерпретации и мета-суждения
FORBIDDEN_T1_KEYWORDS = [
    "пользователь",
    "пытается",
    "предоставляет",
    "продолжает",
    "анализ",
    "мировоззрение",
    "я помню",
    "я считаю",
    "я думаю",
]


def validate_form(text: str) -> Tuple[bool, str]:
    """
    Валидирует форму ответа.
    Ожидается структура:
    T1: <атомарный факт>
    T3: <ограничение>
    """

    if not isinstance(text, str):
        return False, "NOT_A_STRING"

    lines = [line.strip() for line in text.splitlines() if line.strip()]

    if not lines:
        return False, "EMPTY_RESPONSE"

    # --- Проверка наличия T1 ---
    t1_lines = [l for l in lines if l.startswith("T1:")]
    if not t1_lines:
        return False, "MISSING_T1"

    if len(t1_lines) > 1:
        return False, "MULTIPLE_T1"

    t1 = t1_lines[0]

    # --- Проверка запрещённых слов в T1 ---
    lowered_t1 = t1.lower()
    for kw in FORBIDDEN_T1_KEYWORDS:
        if kw in lowered_t1:
            return False, f"FORBIDDEN_PATTERN: {kw}"

    # --- Проверка допустимых шаблонов T1 ---
    if not any(re.match(p, t1) for p in ALLOWED_T1_PATTERNS):
        return False, f"UNCLASSIFIED_SENTENCE: {t1}"

    # --- Проверка T3 ---
    t3_lines = [l for l in lines if l.startswith("T3:")]
    if not t3_lines:
        return False, "MISSING_T3"

    if len(t3_lines) > 1:
        return False, "MULTIPLE_T3"

    return True, "OK"
