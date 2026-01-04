
import shutil, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def create_sandbox() -> Path:
    sandbox = Path(tempfile.mkdtemp(prefix="astraea_sandbox_"))
    shutil.copytree(ROOT, sandbox / "project", dirs_exist_ok=True)
    return sandbox / "project"
