import requests

BASE_URL = "http://127.0.0.1:8000/chat"


def test_error_missing_text_field():
    """
    C1-E.3
    Проверка поведения при отсутствии поля 'text' в payload.
    API не должен падать и обязан вернуть предсказуемый BLOCK-ответ.
    """

    response = requests.post(
        BASE_URL,
        json={},  # ❗ поле text отсутствует
        timeout=10
    )

    assert response.status_code == 200, "STATUS CODE не 200"

    data = response.json()
    assert isinstance(data, dict), "Ответ не является JSON-объектом"
    assert "reply" in data, "Поле 'reply' отсутствует"

    reply = data["reply"]
    assert isinstance(reply, str), "reply должен быть строкой"

    assert "Входной текст" in reply, "BLOCK-формат не использован"
    assert "Ограничение" in reply, "Отсутствует T3-ограничение"
