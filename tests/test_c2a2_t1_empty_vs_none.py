import requests

BASE_URL = "http://127.0.0.1:8000/chat"


def test_empty_string_and_none_are_not_equivalent():
    """
    C2-A.2.1
    Пустая строка "" и отсутствие текста (None) —
    НЕ должны быть полностью эквивалентны в будущем.
    Пока — фиксируем текущее поведение.
    """

    r1 = requests.post(BASE_URL, json={"text": ""})
    r2 = requests.post(BASE_URL, json={})

    assert r1.status_code == 200
    assert r2.status_code == 200

    reply1 = r1.json()["reply"]
    reply2 = r2.json()["reply"]

    assert isinstance(reply1, str)
    assert isinstance(reply2, str)
