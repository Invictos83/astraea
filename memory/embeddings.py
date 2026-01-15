from sentence_transformers import SentenceTransformer
import json
import os

# 🔒 Жёсткий офлайн
os.environ["HF_HUB_OFFLINE"] = "1"
os.environ["TRANSFORMERS_OFFLINE"] = "1"

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_ROOT = os.path.join(
    BASE_DIR,
    "models",
    "embeddings",
    "all-MiniLM-L6-v2"
)

SNAPSHOTS_DIR = os.path.join(MODEL_ROOT, "snapshots")

# 👉 берём первый (и единственный) snapshot
snapshot_folders = os.listdir(SNAPSHOTS_DIR)
if not snapshot_folders:
    raise RuntimeError("❌ Snapshot модели не найден")

MODEL_PATH = os.path.join(SNAPSHOTS_DIR, snapshot_folders[0])

_model = SentenceTransformer(
    MODEL_PATH,
    device="cpu",
    local_files_only=True
)

def embed_text(text: str):
    return _model.encode(
        text,
        normalize_embeddings=True
    ).tolist()

def serialize(vec):
    return json.dumps(vec)

def deserialize(raw):
    return json.loads(raw)
