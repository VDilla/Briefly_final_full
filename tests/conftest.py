import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
for name in ("frontend","backend","ai"):
    value=str(ROOT/name)
    if value not in sys.path: sys.path.insert(0,value)
