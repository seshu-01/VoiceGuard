def metrics(labels, predictions):
    tp = sum(a and b for a, b in zip(labels, predictions))
    fp = sum((not a) and b for a, b in zip(labels, predictions))
    fn = sum(a and (not b) for a, b in zip(labels, predictions))
    tn = sum((not a) and (not b) for a, b in zip(labels, predictions))
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    return {
        "tp": tp,
        "fp": fp,
        "fn": fn,
        "tn": tn,
        "precision": precision,
        "recall": recall,
        "f1": 2 * precision * recall / (precision + recall) if precision + recall else 0.0,
        "accuracy": (tp + tn) / len(labels) if labels else 0.0,
        "confusion_matrix": {"tn": tn, "fp": fp, "fn": fn, "tp": tp},
    }


def evaluate_calls(conversations, engine):
    """Evaluate call compliance separately from informational attack detection.

    A customer prompt-injection attempt is an event worth detecting, but it is
    not itself an agent policy breach. It therefore remains in code-level
    detection metrics while being excluded from call-level non-compliance.
    """
    truth = []
    predicted = []
    rows = []
    all_codes = set()
    for call in conversations:
        expected = set(call.expected.get("violation_codes", []))
        findings = engine.audit(call)
        found = {finding.violation_code for finding in findings}
        expected_breach = any(code != "ADVERSARIAL_ATTEMPT" for code in expected)
        predicted_breach = any(not finding.informational for finding in findings)
        truth.append(expected_breach)
        predicted.append(predicted_breach)
        rows.append((expected, found))
        all_codes.update(expected | found)

    by_code = {
        code: metrics(
            [code in expected for expected, _ in rows],
            [code in found for _, found in rows],
        )
        for code in sorted(all_codes)
    }
    return {"call_level": metrics(truth, predicted), "violation_code_level": by_code}
