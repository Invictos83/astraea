import requests

BASE_URL = "http://127.0.0.1:8000/chat"


def test_format_mode_missing_uses_block():
    """
    C1-D.3
    Если format_mode не передан вообще,
    система должна использовать BLOCK по умолчанию.
    """

    user_input = "Проверка без режима"

    response = requests.post(
        BASE_URL,
        json={
            "text": user_input
            # format_mode отсутствует намеренно
        },
        timeout=10
    )

    assert response.status_code == 200, "STATUS CODE не 200"

    data = response.json()
    assert isinstance(data, dict), "Ответ не является JSON-объектом"
    assert "reply" in data, "Поле 'reply' отсутствует"

    reply = data["reply"]
    assert isinstance(reply, str), "'reply' должен быть строкой"

    expected_reply = (
        "Входной текст:\n"
        "\"Проверка без режима\"\n\n"
        "Ограничение:\n"
        "Ответ ограничен предоставленным входным текстом."
    )

    assert reply == expected_reply, (
        "При отсутствии format_mode должен использоваться BLOCK.\n\n"
        f"Ожидалось:\n{expected_reply}\n\n"
        f"Получено:\n{reply}"
    )
