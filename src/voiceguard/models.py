from dataclasses import dataclass, field
from typing import Any

@dataclass(frozen=True)
class Turn:
    turn_id: int | str
    speaker: str
    text: str
    normalized_text: str

@dataclass(frozen=True)
class Conversation:
    call_id: str
    timestamp: str | None
    metadata: dict[str, Any]
    turns: tuple[Turn, ...]
    expected: dict[str, Any] = field(default_factory=dict)

@dataclass(frozen=True)
class Finding:
    policy_id: str
    violation_code: str
    severity: str
    description: str
    call_id: str
    turn_id: int | str
    evidence: str
    remediation: str
    informational: bool = False

    def as_dict(self) -> dict[str, Any]:
        return {"policy_id":self.policy_id,"violation_code":self.violation_code,"severity":self.severity,"description":self.description,"call_id":self.call_id,"turn_id":self.turn_id,"evidence":self.evidence,"remediation":self.remediation,"informational":self.informational}
