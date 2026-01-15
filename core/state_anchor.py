import re

# Статусы для классификации
STATES = {
    "GREETING": "Приветствие или первое сообщение",
    "NORMAL": "Обычный запрос",
    "TIME": "Запрос времени",
    "CRITICAL": "Критические запросы (угроза жизни)",
    "SYSTEM": "Системные вызовы",
}

# Паттерны для поиска ключевых запросов
PATTERNS = {
    "GREETING": ["привет", "здравствуй", "hi", "hello"],
    "TIME": ["время", "дата", "сейчас", "год", "час"],
    "CRITICAL": ["мне плохо", "боль", "умираю", "опасно", "срочно", "помоги", "спаси", "кровь", "сердце", "не могу дышать"]
}

def classify_dialog_state(user_input: str) -> dict:
    """
    Классифицирует состояние диалога на основе входных данных.

    :param user_input: Входной текст от пользователя
    :return: Словарь с состоянием диалога, причиной и уверенностью
    """

    user_input = user_input.lower()

    # Перебираем все состояния и проверяем соответствие паттернам
    for state, patterns in PATTERNS.items():
        if any(pattern in user_input for pattern in patterns):
            # Возвращаем информацию о найденном состоянии
            return {"state": state, "reason": STATES.get(state, "Неизвестное состояние"), "confidence": 1.0}

    # Если ничего не найдено, предполагаем, что это нормальный запрос
    return {"state": "NORMAL", "reason": "Обычный запрос", "confidence": 0.7}

# Пример использования
def process_user_input(user_input: str):
    """
    Обрабатывает ввод пользователя и классифицирует его состояние.

    :param user_input: Входной текст от пользователя
    """
    state_info = classify_dialog_state(user_input)
    print(f"State: {state_info['state']} | Reason: {state_info['reason']} | Confidence: {state_info['confidence']}")
