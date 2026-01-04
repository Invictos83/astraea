from sentence_transformers import SentenceTransformer
import json

_model = SentenceTransformer("all-MiniLM-L6-v2")

def embed_text(text: str):
    return _model.encode(text, normalize_embeddings=True).tolist()

def serialize(vec):
    return json.dumps(vec)

def deserialize(raw):
    return json.loads(raw)
