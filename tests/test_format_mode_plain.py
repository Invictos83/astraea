import requests

BASE_URL = "http://127.0.0.1:8000/chat"


def test_format_mode_plain():
    """
    C1-D.1
    Проверка формата PLAIN при явном указании format_mode="PLAIN"
    """

    user_input = "Как ты?"
    response = requests.post(
        BASE_URL,
        json={
            "text": user_input,
            "format_mode": "PLAIN"
        },
        timeout=10
    )

    assert response.status_code == 200, "STATUS CODE не 200"

    data = response.json()
    assert "reply" in data, "Поле 'reply' отсутствует"

    reply = data["reply"]

    expected_reply = (
        '"Как ты?"\n'
        'Ответ ограничен предоставленным входным текстом.'
    )

    assert reply == expected_reply, (
        "Формат PLAIN не соответствует ожидаемому.\n\n"
        f"Ожидалось:\n{expected_reply}\n\n"
        f"Получено:\n{reply}"
    )

    # Дополнительные гарантии
    assert "T1:" not in reply, "PLAIN формат не должен содержать T1"
    assert "T3:" not in reply, "PLAIN формат не должен содержать T3"
