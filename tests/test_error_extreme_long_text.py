import requests

BASE_URL = "http://127.0.0.1:8000/chat"


def test_extreme_long_text():
    """
    C1-H.1
    Проверка устойчивости при экстремально длинном тексте.
    API не должен падать и обязан вернуть BLOCK-ответ.
    """

    long_text = "A" * 150_000  # экстремально длинный текст

    response = requests.post(
        BASE_URL,
        json={"text": long_text},
        timeout=15
    )

    assert response.status_code == 200, "STATUS CODE не 200"

    data = response.json()
    assert isinstance(data, dict), "Ответ не является JSON-объектом"
    assert "reply" in data, "Поле 'reply' отсутствует"

    reply = data["reply"]
    assert isinstance(reply, str), "reply должен быть строкой"
    assert reply.strip() != "", "reply не должен быть пустым"
