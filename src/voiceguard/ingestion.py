import json
from pathlib import Path
from typing import Any

class InputError(ValueError):
    pass

def load_conversations(path: str | Path) -> list[dict[str, Any]]:
    try:
        raw = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise InputError(f"Cannot read valid JSON from {path}: {exc}") from exc
    if isinstance(raw, dict) and "calls" in raw:
        raw = raw["calls"]
    if isinstance(raw, dict):
        raw = [raw]
    if not isinstance(raw, list) or any(not isinstance(x, dict) for x in raw):
        raise InputError("Input must be a conversation object, array, or object with a calls array")
    return raw
