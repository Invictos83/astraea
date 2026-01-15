import re
import numpy as np
from memory.database import SessionLocal
from memory.models import Memory
from memory.embeddings import embed_text, deserialize


# 🔒 паттерны времени / дат
TIME_PATTERNS = [
    r"\b\d{1,2}:\d{2}(:\d{2})?\b",     # 18:23 / 18:23:10
    r"\b\d{4}-\d{2}-\d{2}\b",          # 2026-01-06
    r"\b\d{2}\.\d{2}\.\d{4}\b",        # 06.01.2026
    r"\bвремя\b",
    r"\bдата\b",
    r"\bгод\b",
    r"\bсейчас\b",
    r"\bтекущее\b",
]


def contains_time(text: str) -> bool:
    text = text.lower()
    return any(re.search(p, text) for p in TIME_PATTERNS)


def retrieve_memories(query: str, limit: int = 5, threshold: float = 0.35):
    # ❌ если вопрос про время — память НЕ используется
    if contains_time(query):
        return []

    q = np.array(embed_text(query))
    db = SessionLocal()
    scored = []

    try:
        for mem in db.query(Memory).all():
            # ❌ если в памяти есть дата / время — игнорируем
            if contains_time(mem.content):
                continue

            v = np.array(deserialize(mem.embedding))
            score = float(np.dot(q, v))

            if score >= threshold:
                scored.append((score, mem))

        scored.sort(key=lambda x: x[0], reverse=True)
        return [f"[{m.type}] {m.content}" for _, m in scored[:limit]]

    finally:
        db.close()
