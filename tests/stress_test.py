import requests
import time

# =========================
# НАСТРОЙКИ
# =========================

BASE_URL = "http://127.0.0.1:8000"
ENDPOINT = "/chat"

# Пример тестового запроса
test_cases = [
    "Привет",                # Приветствие
    "Сколько сейчас времени?",  # Запрос времени
    "Какое время?",         # Запрос времени
    "Какая сегодня дата?",  # Запрос даты
    "Сегодня какое число?", # Запрос даты
    "Что это?"              # Общий запрос
]

# =========================
# СТРЕСС-ТЕСТ
# =========================

def stress_test(num_requests: int = 1000):
    start_time = time.time()
    
    for i in range(num_requests):
        test_case = test_cases[i % len(test_cases)]  # Выбираем случайный запрос из списка
        payload = {"text": test_case}

        response = requests.post(
            f"{BASE_URL}{ENDPOINT}",
            json=payload,
            timeout=10
        )

        # Проверка статуса кода
        if response.status_code != 200:
            print(f"Ошибка на запросе {i + 1}: Статус код {response.status_code}")
        
        # Проверка ответа
        data = response.json()
        if "reply" not in data or not isinstance(data["reply"], str) or not data["reply"].strip():
            print(f"Ошибка на запросе {i + 1}: Неверный ответ от API")

        if (i + 1) % 100 == 0:
            print(f"{i + 1}/{num_requests} запросов прошло успешно")

    end_time = time.time()
    total_time = end_time - start_time
    print(f"\n✅ Стресс тест завершен. {num_requests} запросов выполнено за {total_time:.2f} секунд.")

# Запуск теста
if __name__ == "__main__":
    stress_test()
