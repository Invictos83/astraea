from datetime import datetime
from memory.database import SessionLocal
from memory.models import Memory
from memory.embeddings import embed_text, serialize

def save_memory(content: str, mem_type: str):
    db = SessionLocal()
    vec = embed_text(content)
    mem = Memory(type=mem_type, content=content, embedding=serialize(vec), created_at=datetime.utcnow())
    db.add(mem)
    db.commit()
    db.close()
