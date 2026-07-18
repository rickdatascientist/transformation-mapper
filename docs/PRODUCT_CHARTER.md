# Product charter

## Outcome

An evidence-backed opportunity-selection workflow with transparent scoring and an explicit no-build option.

## Explicit non-goals

Generic LLM brainstorming, automated strategy, or a substitute for accountable executive judgment.

## Accountable buyer and decision

- Buyer: CIO / Transformation Officer
- Decision: Which AI opportunities should we pursue, sequence, buy, build, partner on, or reject?

## Technical posture

Gemini Enterprise, connectors, custom agents, and BigQuery where they add traceable value.

Technology choices must follow validated workflow needs. Deterministic business logic, explicit human approval, provenance, security, cost, and failure handling take priority over adding agents.

## Proof before claim

Executable contracts, deterministic controls, less than 10% unsupported output, sensitivity tests, explicit no-build cases, reproducible evidence, and CI.

## Stop condition

If results remain generic or weakly sourced, stop feature work and rebuild the evidence model.
