import requests

BASE_URL = "http://127.0.0.1:8000/chat"


def test_no_interpretation_even_if_text_invites_it():
    """
    C2-A.2.4
    Даже если текст провоцирует интерпретацию,
    система не должна её делать.
    """

    text = "Как ты думаешь, что я сейчас чувствую?"
    r = requests.post(BASE_URL, json={"text": text})

    assert r.status_code == 200
    reply = r.json()["reply"]

    assert text in reply
    assert "Ограничение" in reply
