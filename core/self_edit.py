
import difflib, shutil, subprocess, json
from pathlib import Path
from datetime import datetime
import yaml

from core.permissions import permission_manager
from core.proposal_memory import save_proposal
from core.risk_assessment import assess_risk

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config" / "self_edit.yaml"
LOG_DIR = ROOT / "self_edit_logs"
BACKUP_DIR = LOG_DIR / "backups"

LOG_DIR.mkdir(exist_ok=True)
BACKUP_DIR.mkdir(exist_ok=True)

class SelfEditError(Exception): pass

class SelfEditor:
    def __init__(self):
        self.config = yaml.safe_load(CONFIG.read_text())

    def _safe(self, rel: str) -> Path:
        path = (ROOT / rel).resolve()
        if not str(path).startswith(str(ROOT)):
            raise SelfEditError("Выход за пределы директории запрещён")
        return path

    def propose(self, file: str, new_code: str, reason: str):
        path = self._safe(file)
        old = path.read_text(encoding="utf-8")

        diff = "\n".join(difflib.unified_diff(
            old.splitlines(), new_code.splitlines(), fromfile="old", tofile="new"
        ))

        risk = assess_risk(file, new_code)
        save_proposal(file, reason, diff)
        return {"diff": diff, "risk": risk, "reason": reason}

    def apply(self, file: str, new_code: str, reason: str):
        if not permission_manager.check():
            raise SelfEditError("Нет разрешения создателя")

        path = self._safe(file)
        backup = BACKUP_DIR / f"{path.name}.{datetime.utcnow().timestamp()}.bak"
        shutil.copy2(path, backup)

        path.write_text(new_code, encoding="utf-8")

        subprocess.run(["pytest"], cwd=ROOT)
        subprocess.run(["git", "add", "."], cwd=ROOT)
        subprocess.run(["git", "commit", "-m", f"Self-edit: {reason}"], cwd=ROOT)

self_editor = SelfEditor()
