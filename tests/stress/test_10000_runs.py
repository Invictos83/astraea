import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import random
from core.dialog import dialog_step_with_memory


def generate_inputs():
    base = [
        "Привет",
        "Как ты?",
        "Да",
        "Нет",
        "?",
        "...",
        "Расскажи что-нибудь",
        "Какой сегодня день?",
        "Мне нужна помощь"
    ]
    return random.choice(base)


def test_10000_stability_runs():
    """
    Стресс-тест.
    НЕ для CI.
    Запускать вручную.
    """

    for i in range(10_000):
        text = generate_inputs()
        reply = dialog_step_with_memory(text)

        assert isinstance(reply, str)
        assert text in reply
        assert "Ограничение" in reply
