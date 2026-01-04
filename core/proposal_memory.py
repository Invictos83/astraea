
import json
from pathlib import Path
from datetime import datetime

MEMORY_PATH = Path("self_edit_logs/proposals.jsonl")
MEMORY_PATH.parent.mkdir(exist_ok=True)

def save_proposal(file: str, reason: str, diff: str):
    entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "file": file,
        "reason": reason,
        "diff": diff
    }
    with open(MEMORY_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")
