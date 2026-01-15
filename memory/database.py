from core.config import assert_memory_usage_allowed

# ⛔ ARCHITECTURAL LOCK
# Any attempt to touch memory must fail if memory is archived
assert_memory_usage_allowed()

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
    "sqlite:///./astraea_memory.db",
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


def init_db():
    from memory import models
    Base.metadata.create_all(bind=engine)
