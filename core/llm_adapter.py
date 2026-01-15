from typing import Optional


class LLMAdapter:
    """
    Абстрактный интерфейс LLM.
    В C3 используется только как источник вариантов,
    не решений.
    """

    def generate(self, prompt: str) -> Optional[str]:
        raise NotImplementedError


class NullLLMAdapter(LLMAdapter):
    """
    Пассивная заглушка LLM.
    Ничего не генерирует.
    Используется для:
    - тестов
    - изоляции
    - проверки архитектуры
    """

    def generate(self, prompt: str) -> Optional[str]:
        return None
