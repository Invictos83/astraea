import requests

BASE_URL = "http://127.0.0.1:8000/chat"


def test_future_softening_marker():
    """
    C2-A.2.5
    Якорный тест.
    Фиксирует текущее поведение,
    чтобы мы ОСОЗНАННО его ослабляли позже.
    """

    r = requests.post(BASE_URL, json={"text": "Привет"})
    assert r.status_code == 200

    reply = r.json()["reply"]

    assert "Привет" in reply
    assert "Ответ ограничен" in reply
