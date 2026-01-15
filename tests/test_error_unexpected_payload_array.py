import requests

BASE_URL = "http://127.0.0.1:8000/chat"


def test_unexpected_payload_array():
    """
    C1-G.1
    Проверка устойчивости при payload = array.
    API не должен падать и обязан вернуть BLOCK-ответ.
    """

    response = requests.post(
        BASE_URL,
        json=["hello", "world"],  # ❗ неожиданный payload
        timeout=10
    )

    assert response.status_code == 200, "STATUS CODE не 200"

    data = response.json()
    assert isinstance(data, dict), "Ответ не является JSON-объектом"
    assert "reply" in data, "Поле 'reply' отсутствует"

    reply = data["reply"]
    assert isinstance(reply, str), "reply должен быть строкой"
    assert "Ответ ограничен" in reply, "Отсутствует ограничение T3"
