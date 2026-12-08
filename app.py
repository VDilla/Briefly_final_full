"""Streamlit Community Cloud entrypoint."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
for directory in (ROOT / "frontend", ROOT / "backend", ROOT / "ai"):
    value = str(directory)
    if value not in sys.path:
        sys.path.insert(0, value)

from frontend.app import main

if __name__ == "__main__":
    main()
