import requests

BASE_URL = "http://127.0.0.1:8000/chat"


def test_garbage_text_number():
    """
    C1-F.1
    Проверка устойчивости при text = число.
    API не должен падать и обязан вернуть BLOCK-ответ.
    """

    response = requests.post(
        BASE_URL,
        json={"text": 123},
        timeout=10
    )

    assert response.status_code == 200, "STATUS CODE не 200"

    data = response.json()
    assert isinstance(data, dict), "Ответ не является JSON-объектом"
    assert "reply" in data, "Поле 'reply' отсутствует"
    assert isinstance(data["reply"], str), "reply должен быть строкой"


def test_garbage_text_object():
    """
    C1-F.2
    Проверка устойчивости при text = объект.
    API не должен падать и обязан вернуть BLOCK-ответ.
    """

    response = requests.post(
        BASE_URL,
        json={"text": {}},
        timeout=10
    )

    assert response.status_code == 200, "STATUS CODE не 200"

    data = response.json()
    assert isinstance(data, dict), "Ответ не является JSON-объектом"
    assert "reply" in data, "Поле 'reply' отсутствует"
    assert isinstance(data["reply"], str), "reply должен быть строкой"
