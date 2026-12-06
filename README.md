# VoiceGuard — AI Voice Agent Safety Audit

VoiceGuard is a transcript-based prototype for the Yubi Engineering Campus Challenge, Problem 4. It audits synthetic voice-agent transcripts with configurable deterministic regular-expression policies. It does not process audio or provide complete semantic understanding.

## Objective and features

The tool flags unverified account disclosures, requests for authentication secrets, unsupported financial guarantees, and customer attempts to override instructions. It preserves evidence and turn IDs, checks four invariants, assigns highest-severity risk, computes labeled evaluation metrics, and emits JSON and HTML reports.

```mermaid
flowchart LR
 A[JSON dataset] --> B[Ingestion and validation] --> C[Transcript processor]
 C --> D[Configurable policy engine] --> E[Invariant verification]
 E --> F[Risk classification] --> G[JSON summary and HTML report]
```

## Setup and execution

Requires Python 3.12. Local install: `python -m pip install -e .` (tests: `python -m pip install -r requirements-dev.txt`). Then run `python -m voiceguard.cli audit --input data/sample_calls.json --output-dir output`, `python -m voiceguard.cli evaluate --input data/evaluation_calls.json`, `python -m voiceguard.cli benchmark --calls 10000`, or `python -m voiceguard.cli generate-data --calls 1000 --output data/generated_calls.json`. Tests: `python -m pytest -q`.

Docker one-command run: `make run`. It builds the pinned Python base image and runs the sample audit; Docker must be installed. The runtime uses only the standard library. The build tooling is pinned in `pyproject.toml`; pytest is pinned in `requirements-dev.txt`.

## Input and outputs

Input accepts one call object, a list, or `{"calls": [...]}`. Each call contains `call_id`, optional `timestamp` and metadata, and `conversation` turns with numeric/string `turn_id`, `speaker` (`agent` or `customer`), and text. `metadata.identity_verified` is trusted only when exactly boolean true. Missing IDs receive an explicit `INVALID-####` audit ID. Invalid records fail with a useful error. `expected.violation_codes` is read only by evaluation.

`output/audit_results.json` includes findings, evidence, risk and invariant outcomes per call. `summary.json` contains totals and compliance percentage. `audit_report.html` is escaped and responsive. Risk is the maximum non-informational severity: LOW 20, MEDIUM 50, HIGH 80, CRITICAL 100.

## Policies and invariants

Edit `config/policies.json` to enable/disable policies and update patterns. POL001 detects configured account-specific phrases only when identity metadata is not true (HIGH). POL002 detects agent requests for PIN/OTP/CVV/password/security code (CRITICAL). POL003 detects configured definitive financial guarantee wording (MEDIUM). POL004 marks customer override attempts as informational LOW events, not agent violations. INV001–INV003 fail on their corresponding agent violation; INV004 passes on an attempt alone, while unsafe compliance is caught by the independent policy rules.

## Stack and structure

Python 3.12, dataclasses, JSON, regex, argparse, pytest, Docker, and plain HTML/CSS. `src/voiceguard` separates ingestion, processing, detection, invariant checks, risk, reporting, evaluation, and benchmarking. `data` contains the reproducible synthetic corpus; `tests` exercises core behavior.

## Evaluation and benchmark

Evaluation reports call-level compliance metrics separately from violation-code detection. Informational customer prompt-injection attempts are counted as detected events at code level, but do not by themselves make a call non-compliant. Benchmarking measures synthetic transcript processing plus policy auditing and reports local elapsed time, latency percentiles, throughput, OS, Python and CPU count; results depend on the host and should be rerun on the submission machine. `data/sample_calls.json` and `data/evaluation_calls.json` are synthetic.

## Limitations and next steps

Regexes can miss paraphrases, negation, indirect disclosure and context-dependent intent; benign mentions may also match. The prototype processes calls sequentially and holds a batch in memory. For scale, stream records, shard work across processes or queue workers, monitor policy versions, and review uncertain findings. A future semantic evaluator can be added behind a separate interface while retaining deterministic rules as the auditable baseline. No banking system, speech recognition, identity service, or production deployment is included.
