import requests

BASE_URL = "http://127.0.0.1:8000/chat"


def test_short_meaningful_text_not_rejected():
    """
    C2-A.2.3
    Короткий, но осмысленный ввод
    не должен ломать формат.
    """

    r = requests.post(BASE_URL, json={"text": "Да"})
    assert r.status_code == 200

    reply = r.json()["reply"]
    assert "Да" in reply
    assert "Ответ ограничен" in reply
