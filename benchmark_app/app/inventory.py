import json
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data" / "inventory.json"

def load_inventory(path: Path = DATA) -> dict:
    rows = json.loads(path.read_text(encoding="utf-8"))
    return {row["sku"]: row for row in rows}

def get_item(sku: str, inventory: dict) -> dict:
    if sku not in inventory:
        raise KeyError(f"unknown sku: {sku}")
    return inventory[sku]
