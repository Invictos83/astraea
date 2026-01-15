import requests

BASE_URL = "http://127.0.0.1:8000/chat"


def test_whitespace_text_returns_block_response():
    """
    C1-E.2
    Строка из пробелов / табов / переносов строки
    должна обрабатываться как пустая.
    """

    response = requests.post(
        BASE_URL,
        json={"text": "   \n\t   "},
        timeout=10
    )

    assert response.status_code == 200, "API не должно падать на whitespace-вводе"

    data = response.json()
    assert isinstance(data, dict), "Ответ должен быть JSON-объектом"
    assert "reply" in data, "В ответе должно быть поле 'reply'"

    reply = data["reply"]
    assert isinstance(reply, str), "reply должен быть строкой"

    assert "Входной текст:" in reply, "BLOCK-формат: отсутствует блок 'Входной текст'"
    assert "Ограничение:" in reply, "BLOCK-формат: отсутствует блок 'Ограничение'"
