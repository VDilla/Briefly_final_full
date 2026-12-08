from pathlib import Path
import hashlib
PROMPT_VERSION="v1"
ROOT=Path(__file__).parent
def load_prompt(name): return (ROOT/name).read_text(encoding="utf-8")
def content_cache_key(*parts): return hashlib.sha256("\n".join(str(x) for x in parts).encode()).hexdigest()
