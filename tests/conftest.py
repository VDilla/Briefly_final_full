import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
root_value = str(ROOT)
if root_value in sys.path:
    sys.path.remove(root_value)
sys.path.insert(0, root_value)

# Keep these folders available for the top-level imports used by Streamlit.
# They come after ROOT so packages named backend and ai resolve correctly.
for name in ("frontend", "backend", "ai"):
    value = str(ROOT / name)
    if value not in sys.path:
        sys.path.append(value)
