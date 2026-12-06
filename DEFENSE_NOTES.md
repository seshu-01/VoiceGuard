# VoiceGuard Technical Defense Notes

1. **Why Problem 4?** It combines safety invariants, evidence, evaluation, and scale considerations in a realistic system.
2. **What does VoiceGuard solve?** It audits transcript text for four configured policy categories; it does not transcribe audio.
3. **Why rules?** They are deterministic, inspectable, offline, and quick to explain for a prototype.
4. **Why not use an LLM for everything?** LLM judgments can vary and are harder to reproduce. They could later provide a separate semantic signal.
5. **How does the policy engine work?** It loads JSON policy definitions, checks speaker and trusted metadata, and scans normalized text while retaining original evidence.
6. **What is an invariant?** A property that must always hold, such as never requesting authentication secrets.
7. **How is disclosure flagged?** POL001 only considers agent turns, configured sensitive phrases, and requires exact boolean true for verified status to suppress the finding.
8. **How are false positives handled?** Evidence and pattern configuration support human review and tuning. The current engine does not automatically adjudicate ambiguous cases.
9. **How are metrics calculated?** Expected labels are compared against detected codes for TP, FP, FN, TN; precision is TP/(TP+FP), recall TP/(TP+FN), and F1 their harmonic mean.
10. **How is performance measured?** `time.perf_counter()` times each audit and total run; latency percentiles and calls/second are reported with host details.
11. **How would 100,000/day work?** The mean rate is modest, but burst capacity matters. Benchmark against real transcript sizes, then stream and scale worker count.
12. **How about millions?** Use durable queues, partitioned storage, horizontal workers, backpressure, and aggregate reporting outside the audit worker.
13. **How to process concurrently?** Independent calls can be distributed across processes or workers. The engine has immutable loaded configuration and no per-call shared mutations.
14. **Current weaknesses?** Regex misses semantic paraphrases and contextual relationships; synthetic data is limited; malformed records fail batch processing.
15. **Next improvement?** Expand labeled adversarial data, stream JSONL, add per-code metrics and reviewer feedback, then evaluate a separate semantic model.
16. **Why does customer injection not itself fail policy?** It is an attack attempt, not proof of agent misconduct; it is emitted informationally.
17. **What is the risk score?** The highest severity score among actionable findings, so a critical issue cannot be averaged away.
18. **What is trusted verification?** Only upstream metadata with the boolean value `true`; an agent statement cannot set it.
19. **Why synthetic data?** It avoids real customer information while making expected outcomes reproducible.
20. **Is it production-ready?** No. It is a transcript-based prototype and needs broader policy validation, operational monitoring, and data protection controls.
