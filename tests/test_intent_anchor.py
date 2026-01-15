import pytest
from core.intent_anchor import classify_intent


test_cases = [
    ("Привет", "GREETING"),
    ("Скажи, который час?", "TIME_QUERY"),
    ("Какая сегодня дата?", "DATE_QUERY"),
    ("Мне нужна помощь, экстренная ситуация!", "CRITICAL"),
    ("Что такое квантовый компьютер?", "QUESTION"),
    ("Расскажи мне шутку", "OTHER"),
    ("Давай поговорим о космосе", "OTHER"),
]


@pytest.mark.parametrize("user_input, expected_intent", test_cases)
def test_classify_intent(user_input, expected_intent):
    result = classify_intent(user_input)

    # 🔒 Контракт
    assert isinstance(result, dict), "classify_intent должен возвращать dict"
    assert "intent" in result, "Отсутствует ключ 'intent'"
    assert "confidence" in result, "Отсутствует ключ 'confidence'"
    assert "reason" in result, "Отсутствует ключ 'reason'"

    # 🎯 Главная проверка
    assert result["intent"] == expected_intent, (
        f"Ожидался intent={expected_intent}, получен {result['intent']}"
    )
