from typing import Optional, Callable, List
from dataclasses import dataclass, field
import uuid

# --- Активно используемые модули ---
from core.intent_router import detect_intent
from core.state_anchor import classify_dialog_state


# ======================================================
# C2-D.3 — Continuity Envelope (пассивная оболочка)
# ======================================================
#
# Назначение:
# - Группировка нескольких диалоговых шагов
# - Внешний контроль целостности
# - Поддержка freeze / resume в будущем
#
# ГАРАНТИИ:
# - НЕ память
# - НЕ логика
# - НЕ влияет на ответы
# - НЕ ограничивает автономию
# ======================================================


# ------------------------------------------------------
# Форматирующие функции (якорные, НЕ МЕНЯТЬ ТЕКСТ)
# ------------------------------------------------------

def _format_block(text: str) -> str:
    return (
        "Входной текст:\n"
        f"\"{text}\"\n\n"
        "Ограничение:\n"
        "Ответ ограничен предоставленным входным текстом."
    )


def _format_plain(text: str) -> str:
    return (
        f"\"{text}\"\n"
        "Ответ ограничен предоставленным входным текстом."
    )


_FORMATTERS: dict[str, Callable[[str], str]] = {
    "BLOCK": _format_block,
    "PLAIN": _format_plain,
}


def _resolve_formatter(mode: str) -> Callable[[str], str]:
    return _FORMATTERS.get(mode, _format_block)


# ------------------------------------------------------
# Continuity Envelope (C2-D.3)
# ------------------------------------------------------

@dataclass
class ContinuityEnvelope:
    """
    Пассивная оболочка непрерывности диалога.

    - НЕ принимает решений
    - НЕ интерпретирует
    - НЕ управляет системой
    """

    continuity_id: str
    steps: List[str] = field(default_factory=list)

    def register_step(self, step_id: str) -> None:
        """Фиксация факта шага (без анализа)."""
        self.steps.append(step_id)


# ------------------------------------------------------
# Главный диалоговый шаг
# ------------------------------------------------------

def dialog_step_with_memory(
    text: str,
    format_mode: Optional[str] = None,
    continuity_id: Optional[str] = None,
    envelope: Optional[ContinuityEnvelope] = None,
) -> str:
    """
    Главный диалоговый шаг.

    Гарантии:
    - ВСЕГДА возвращает строку
    - НЕ интерпретирует
    - НЕ изменяет состояние
    - НЕ принимает решений
    """

    # --- Нормализация входа ---
    text = text or ""
    text = text.strip()

    # --- Формат ---
    mode = (format_mode or "BLOCK").upper()
    if mode not in _FORMATTERS:
        mode = "BLOCK"

    formatter = _resolve_formatter(mode)

    # --- Continuity ---
    cid = continuity_id or str(uuid.uuid4())

    if envelope is not None:
        envelope.register_step(cid)

    # --- Intent / State (пассивно) ---
    _intent = detect_intent(text)
    _state = classify_dialog_state(text)

    # --- Ответ ---
    return formatter(text)
