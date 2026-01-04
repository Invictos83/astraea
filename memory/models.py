from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime
from memory.database import Base

class Memory(Base):
    __tablename__ = "memory"
    id = Column(Integer, primary_key=True)
    type = Column(String)
    content = Column(Text)
    embedding = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
