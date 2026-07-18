# Executable validation protocol

The synthetic suite validates contract and scoring behavior, not buyer demand or transformation outcomes.

Eight CI-enforced checks cover corpus identity, synthetic provenance, unsupported-claim rate, explicit no-build cases, sensitivity bounds, monotonic impact behavior, order invariance, and explainable no-build decisions. The committed report is bound to the corpus SHA-256.

This follows NIST's iterative TEVV posture and keeps context and limitations visible. Gemini Enterprise is treated as a future permissions-aware evidence source and agent host, not as evidence that this product works. Official context: [NIST AI Resource Center](https://airc.nist.gov/) and [Gemini Enterprise overview](https://docs.cloud.google.com/gemini/enterprise/docs).

Real product validation later requires sealed realistic evidence packs, accountable buyer decisions, comparison with the current process, repeated use, and realized KPI follow-up. Volunteer review is useful but not a release gate for this conformance alpha.
