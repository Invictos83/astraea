import numpy as np
from memory.database import SessionLocal
from memory.models import Memory
from memory.embeddings import embed_text, deserialize

def retrieve_memories(query: str, limit: int = 5, threshold: float = 0.35):
    q = np.array(embed_text(query))
    db = SessionLocal()
    scored = []
    for mem in db.query(Memory).all():
        v = np.array(deserialize(mem.embedding))
        score = float(np.dot(q, v))
        if score >= threshold:
            scored.append((score, mem))
    db.close()
    scored.sort(key=lambda x: x[0], reverse=True)
    return [f"[{m.type}] {m.content}" for _, m in scored[:limit]]
