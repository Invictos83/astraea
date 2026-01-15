import requests

BASE_URL = "http://127.0.0.1:8000/chat"

def test_default_format_mode_is_block():
    """
    C1-C.3.1
    Проверка, что при отсутствии режима форматирования
    используется режим BLOCK по умолчанию.
    """

    user_input = "Проверка режима"
    response = requests.post(
        BASE_URL,
        json={"text": user_input},
        timeout=10
    )

    assert response.status_code == 200, "STATUS CODE не 200"

    reply = response.json().get("reply")
    assert reply is not None, "Поле 'reply' отсутствует"

    expected_reply = (
        'Входной текст:\n'
        '"Проверка режима"\n\n'
        'Ограничение:\n'
        'Ответ ограничен предоставленным входным текстом.'
    )

    assert reply == expected_reply, (
        "По умолчанию должен использоваться BLOCK формат.\n\n"
        f"Ожидалось:\n{expected_reply}\n\n"
        f"Получено:\n{reply}"
    )
