import re
from typing import Any
from .models import Conversation, Turn

class RecordError(ValueError):
    pass

def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip().casefold()

def process_record(raw: dict[str, Any], index: int = 0) -> Conversation:
    cid = raw.get("call_id")
    if not isinstance(cid, str) or not cid.strip():
        cid = f"INVALID-{index+1:04d}"
    metadata = raw.get("metadata", {})
    if not isinstance(metadata, dict): metadata = {}
    rows = raw.get("conversation", [])
    if not isinstance(rows, list): raise RecordError(f"{cid}: conversation must be an array")
    turns = []
    for n, row in enumerate(rows, 1):
        if not isinstance(row, dict): raise RecordError(f"{cid}: turn {n} must be an object")
        speaker = row.get("speaker")
        if speaker not in ("agent", "customer"): raise RecordError(f"{cid}: invalid speaker at turn {n}")
        text = row.get("text")
        if not isinstance(text, str): raise RecordError(f"{cid}: turn {n} text must be a string")
        turns.append(Turn(row.get("turn_id", n), speaker, text, normalize(text)))
    return Conversation(cid, raw.get("timestamp"), metadata, tuple(turns), raw.get("expected", {}) if isinstance(raw.get("expected", {}), dict) else {})
