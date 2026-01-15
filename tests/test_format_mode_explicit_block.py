import requests

BASE_URL = "http://127.0.0.1:8000/chat"


def test_explicit_block_format_mode():
    """
    C1-C.3.2
    Проверка, что при явном указании format_mode=BLOCK
    используется стандартный блочный формат ответа (C1-C),
    идентичный режиму по умолчанию.
    """

    user_input = "Проверка явного режима"

    response = requests.post(
        BASE_URL,
        json={
            "text": user_input,
            "format_mode": "BLOCK"
        },
        timeout=10
    )

    assert response.status_code == 200, "STATUS CODE не 200"

    data = response.json()
    assert "reply" in data, "Поле 'reply' отсутствует в ответе"

    expected_reply = (
        'Входной текст:\n'
        '"Проверка явного режима"\n\n'
        'Ограничение:\n'
        'Ответ ограничен предоставленным входным текстом.'
    )

    assert data["reply"] == expected_reply, (
        "Явный режим BLOCK работает некорректно.\n\n"
        f"Ожидалось:\n{expected_reply}\n\n"
        f"Получено:\n{data['reply']}"
    )
