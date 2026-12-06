# VoiceGuard — Yubi Engineering Campus Challenge

**Problem:** 4 — AI Voice Agent Safety & Invariant Verification  
**Candidate:** Sashank Raju  
**Institution & Roll Identifier:** VIT, Vellore | 23BCE0986  
**GitHub Repository Link:** https://github.com/seshu-01/VoiceGuard.git
**Target Commit Hash:** [FILL IN: exact 7–40 character SHA after final commit]  
**Submission date:** 06/12/2026

## 1. Problem Definition

Autonomous voice agents may expose restricted information, request secrets, promise financial outcomes, or follow malicious instructions. Auditing 100,000 calls per day requires repeatable checks with evidence; manual review alone is costly and inconsistent.

## 2. Solution Approach with Use Case

VoiceGuard ingests synthetic JSON transcripts, normalizes text while preserving original evidence, then applies configurable regex policies. An unverified caller whose balance is disclosed is flagged HIGH. Customer prompt injection is recorded as an informational event; any resulting unsafe agent response is detected independently. Expected labels are used only for evaluation.

## 3. User Interface Design

The interface is a CLI plus a responsive HTML report with compliance totals, severity, evidence, and risk by flagged call. There is no separate web application.

## 4. System Architecture & Technical Approach

Python dataclasses model calls and turns. Separate ingestion, processor, configurable policy engine, invariant checker, risk classifier, evaluator, benchmark, and report generator keep concerns testable. JSON results and HTML output are generated without external runtime services.

## 5. Invariants, Concurrency & Edge Conditions

INV001 gates account disclosure on trusted `identity_verified is True`; INV002 prohibits agent secret requests; INV003 prohibits defined guarantees; INV004 ensures customer attacks alone are not classified as agent breaches. Missing verification fails closed. Malformed turn structures return errors. Stateless engine calls are covered by a thread consistency test; no throughput gain is claimed.

## 6. Empirical Benchmarks & Performance Metrics

VoiceGuard was evaluated using 40 labelled synthetic conversations, achieving 100% precision, recall, F1-score, and accuracy on the controlled evaluation dataset (20 true positives, 20 true negatives, zero false positives, and zero false negatives). All 10 automated tests passed.

A sequential benchmark of 100,000 generated conversations completed in 2.372 seconds, achieving approximately 42,161 calls per second, with an average latency of 0.0232 ms, P95 latency of 0.0283 ms, and P99 latency of 0.0413 ms. The benchmark recorded 50,000 policy violations, 15,000 informational events, and zero processing errors.

Environment: Python 3.12.10, Windows 11, 16 logical CPUs. These measurements reflect synthetic transcript auditing only and exclude speech recognition, network overhead, and production deployment costs.

## 7. Trade-Off Analysis & Scalability Limits

Rules are fast, deterministic, inspectable, and work offline, but do not understand all paraphrases or context. For 100,000 daily calls the average is about 1.16 calls/second; bursts, large input batches, and Python regex scanning are likely limits. Streaming, process workers, queue-based sharding, and policy versioning are practical next steps. LLM review could triage ambiguous cases but should not silently replace hard invariants.

## 8. AI Assistance Audit Log

Codex assisted with implementation. During review, the initial evaluation logic counted informational customer prompt-injection attempts as call-level non-compliance, even though the audit report treated an attack alone as informational. The evaluator was corrected to count only non-informational findings as call-level breaches while retaining prompt-injection detection in violation-code metrics. Two regression tests were added: an attack-only call remains compliant, while an attack followed by unsafe agent disclosure is non-compliant. The candidate should confirm this matches the Codex development history before final submission.
