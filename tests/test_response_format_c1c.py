import requests

BASE_URL = "http://127.0.0.1:8000/chat"


def test_c1c_block_response_format():
    """
    Проверка блочного формата ответа (C1-C):
    - Входной текст отображается 1:1
    - Используется блочная структура
    - Присутствует ограничение T3
    - Нет лишнего текста
    """

    user_input = "Как ты?"
    response = requests.post(
        BASE_URL,
        json={"text": user_input},  # ⚠️ ВАЖНО: корректное поле
        timeout=10
    )

    assert response.status_code == 200, "STATUS CODE не 200"

    reply = response.json().get("reply")
    assert reply is not None, "Поле 'reply' отсутствует"

    expected_reply = (
        'Входной текст:\n'
        '"Как ты?"\n\n'
        'Ограничение:\n'
        'Ответ ограничен предоставленным входным текстом.'
    )

    assert reply == expected_reply, (
        "Формат ответа не соответствует C1-C блочному эталону.\n\n"
        f"Ожидалось:\n{expected_reply}\n\n"
        f"Получено:\n{reply}"
    )
