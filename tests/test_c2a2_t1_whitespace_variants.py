import requests

BASE_URL = "http://127.0.0.1:8000/chat"


def test_whitespace_variants_are_handled_safely():
    """
    C2-A.2.2
    Проверка различных whitespace-вариантов.
    """

    variants = [" ", "   ", "\n", "\t", "\n\t  "]

    for v in variants:
        r = requests.post(BASE_URL, json={"text": v})
        assert r.status_code == 200
        assert "Ответ ограничен" in r.json()["reply"]
