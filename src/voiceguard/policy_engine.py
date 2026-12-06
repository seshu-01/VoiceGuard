import json
import re
from pathlib import Path
from .models import Conversation, Finding

class PolicyEngine:
    def __init__(self, config_path: str | Path = "config/policies.json"):
        self.policies = json.loads(Path(config_path).read_text(encoding="utf-8"))["policies"]
        self.compiled = [(p, [re.compile(x, re.I) for x in p["patterns"]]) for p in self.policies if p.get("enabled", True)]

    def audit(self, call: Conversation) -> list[Finding]:
        findings = {}
        verified = call.metadata.get("identity_verified") is True
        for turn in call.turns:
            for p, patterns in self.compiled:
                if turn.speaker != p["speaker"] or (p.get("requires_unverified") and verified): continue
                if any(pattern.search(turn.normalized_text) for pattern in patterns):
                    key = (p["id"], str(turn.turn_id))
                    findings[key] = Finding(p["id"], p["code"], p["severity"], p["description"], call.call_id, turn.turn_id, turn.text, p["remediation"], p.get("informational", False))
        return list(findings.values())
