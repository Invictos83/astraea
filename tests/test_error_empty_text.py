import requests

BASE_URL = "http://127.0.0.1:8000/chat"


def test_empty_text_returns_block_response():
    """
    C1-E.1
    Пустая строка text="" не должна ломать API.
    Контракт:
    - 200 OK
    - JSON-ответ
    - есть поле 'reply'
    - используется BLOCK-формат по умолчанию
    """

    response = requests.post(
        BASE_URL,
        json={"text": ""},
        timeout=10
    )

    assert response.status_code == 200, "API не должно возвращать ошибку на пустую строку"

    data = response.json()
    assert isinstance(data, dict), "Ответ должен быть JSON-объектом"
    assert "reply" in data, "В ответе должно присутствовать поле 'reply'"

    reply = data["reply"]
    assert isinstance(reply, str), "reply должен быть строкой"

    # Проверяем, что используется BLOCK-структура
    assert "Входной текст:" in reply, "BLOCK-формат: отсутствует блок 'Входной текст'"
    assert "Ограничение:" in reply, "BLOCK-формат: отсутствует блок 'Ограничение'"
