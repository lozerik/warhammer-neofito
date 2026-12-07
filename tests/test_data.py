import json
from pathlib import Path
import pytest
DATA = Path(__file__).resolve().parent.parent / "data"
def load(name):
    path = DATA / name
    if not path.exists(): pytest.skip(f"{name} no existe")
    return json.loads(path.read_text(encoding="utf-8"))
def test_universes():
    data = load("universes.json")
    ids = [u["id"] for u in data["universes"]]
    assert {"40k","aos"} <= set(ids)
