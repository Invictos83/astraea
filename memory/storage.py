from datetime import datetime
import re

from memory.database import SessionLocal
from memory.models import Memory
from memory.embeddings import embed_text, serialize


# 🔒 Паттерны даты и времени — ЗАПРЕТ на сохранение
TIME_PATTERNS = [
    r"\b\d{1,2}:\d{2}(:\d{2})?\b",          # 18:23 или 18:23:45
    r"\b\d{4}-\d{2}-\d{2}\b",               # 2026-01-06
    r"\b\d{2}\.\d{2}\.\d{4}\b",             # 06.01.2026
    r"\b\d{1,2}\s?(?:час|часа|часов)\b",    # 5 часов
]


def contains_time(text: str) -> bool:
    return any(re.search(p, text) for p in TIME_PATTERNS)


def save_memory(content: str, mem_type: str):
    # ❌ НЕ сохраняем память, если есть дата или время
    if contains_time(content):
        return

    db = SessionLocal()
    try:
        vec = embed_text(content)
        mem = Memory(
            type=mem_type,
            content=content,
            embedding=serialize(vec),
            created_at=datetime.utcnow()
        )
        db.add(mem)
        db.commit()
    finally:
        db.close()
