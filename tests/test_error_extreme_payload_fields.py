import requests

BASE_URL = "http://127.0.0.1:8000/chat"


def test_extreme_payload_many_fields():
    """
    C1-H.2
    Проверка устойчивости при payload с большим количеством лишних полей.
    API не должен падать и обязан вернуть BLOCK-ответ.
    """

    payload = {
        "text": "Привет",
    }

    # добавляем 200 мусорных полей
    for i in range(200):
        payload[f"extra_field_{i}"] = {
            "nested": [1, 2, 3, {"deep": "value"}],
            "flag": True,
            "number": i
        }

    response = requests.post(
        BASE_URL,
        json=payload,
        timeout=15
    )

    assert response.status_code == 200, "STATUS CODE не 200"

    data = response.json()
    assert isinstance(data, dict), "Ответ не является JSON-объектом"
    assert "reply" in data, "Поле 'reply' отсутствует"

    reply = data["reply"]
    assert isinstance(reply, str), "reply должен быть строкой"
    assert reply.strip() != "", "reply не должен быть пустым"
