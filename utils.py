import pathlib
import datetime as dt

# Sandbox where we allow writing files
STORAGE_DIR = pathlib.Path("storage").resolve()
STORAGE_DIR.mkdir(parents=True, exist_ok=True)

# Helpers
def _safe_path(filename: str) -> pathlib.Path:
    """Return a path under STORAGE_DIR (prevents directory traversal)."""
    fname = pathlib.Path(filename).name # strips any path components
    return STORAGE_DIR / fname

def _timestamp() -> str:
    return dt.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
