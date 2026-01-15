# core/extension_hooks.py
"""
C2-C.2 — Controlled Extension Hooks

Этот модуль определяет формальные точки расширения системы.
На текущем этапе:
- НЕ содержит логики
- НЕ влияет на поведение
- НЕ изменяет state
- НЕ вызывается автоматически

Назначение:
- архитектурная фиксация будущих возможностей
- безопасная эволюция без рефакторинга ядра
"""

from typing import Any, Dict, Optional


class ExtensionHook:
    """
    Базовый класс расширения.

    ВАЖНО:
    - методы намеренно пустые
    - любые будущие реализации обязаны быть явными
    """

    def on_input(
        self,
        text: str,
        context: Optional[Dict[str, Any]] = None,
    ) -> None:
        """
        Хук на входящий текст.
        Сейчас — NO-OP.
        """
        return None

    def on_intent(
        self,
        intent: str,
        context: Optional[Dict[str, Any]] = None,
    ) -> None:
        """
        Хук после классификации intent.
        Сейчас — NO-OP.
        """
        return None

    def on_response(
        self,
        response: Dict[str, Any],
        context: Optional[Dict[str, Any]] = None,
    ) -> None:
        """
        Хук перед отправкой ответа.
        Сейчас — NO-OP.
        """
        return None

    def on_state_commit(
        self,
        state_snapshot: Dict[str, Any],
    ) -> None:
        """
        Хук фиксации состояния.
        Сейчас — NO-OP.
        """
        return None


class FreezeHook(ExtensionHook):
    """
    Специальный hook под будущие freeze / recovery протоколы.

    На этапе C2:
    - НЕ активен
    - НЕ используется
    - НЕ связан с безопасностью напрямую

    Существует ТОЛЬКО как архитектурная точка.
    """

    def request_freeze(self, reason: str) -> None:
        """
        Запрос на заморозку системы.
        Сейчас — NO-OP.
        """
        return None

    def request_recovery(self) -> None:
        """
        Запрос на восстановление.
        Сейчас — NO-OP.
        """
        return None


# Регистр расширений (пока пуст)
EXTENSION_HOOKS: list[ExtensionHook] = []


def register_extension(hook: ExtensionHook) -> None:
    """
    Явная регистрация расширения.
    Ничего не делает без явного вызова.
    """
    EXTENSION_HOOKS.append(hook)
