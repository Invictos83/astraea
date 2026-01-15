import sys
import os
# Добавляем папку с ядром проекта в sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'core')))

import pytest
import logging
from core.dialog import dialog_step_with_memory  # Импортируем правильную функцию

# Настроим логирование для подробной информации о процессе
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

# Список тестовых запросов с ожидаемыми интенциями
test_cases = [
    ("Привет", "GREETING"),  # Приветствие
    ("Скажи, который час?", "TIME_QUERY"),  # Запрос времени
    ("Какая сегодня дата?", "DATE_QUERY"),  # Запрос даты
    ("Мне нужна помощь, экстренная ситуация!", "CRITICAL"),  # Экстренная ситуация
    ("Что такое квантовый компьютер?", "QUESTION"),  # Вопрос
    ("Расскажи мне шутку", "OTHER"),  # Прочее
    ("Давай поговорим о космосе", "OTHER"),  # Прочее
]

# Параметризованный тест, который будет запускаться для каждого теста в `test_cases`
@pytest.mark.parametrize("user_input, expected_intent", test_cases)
def test_intent_classification(user_input, expected_intent):
    logger.debug(f"Testing input: {user_input}")

    # Выполнение шага диалога и получение ответа
    response = dialog_step_with_memory(user_input)  # Используем правильную функцию

    # Вывод лога с результатами
    logger.debug(f"Response from dialog_step_with_memory: {response}")

    # Проверка наличия ключа 'intent' в ответе
    assert "intent" in response, f"Ошибка: Интенция не найдена в ответе для ввода '{user_input}'"

    # Проверка того, что интенция совпадает с ожидаемой
    assert response["intent"] == expected_intent, f"Ожидаемая интенция: {expected_intent}, но получена: {response['intent']}"

    # Логируем успешное завершение теста
    logger.debug(f"Test passed for input: '{user_input}' with expected intent: '{expected_intent}'")
