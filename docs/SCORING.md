# Transparent scoring contract

All factors are task-local synthetic ratings from zero to five. The weighted raw score uses impact 25%, feasibility 20%, readiness 15%, strategic fit 15%, evidence coverage 10%, risk -10%, and change burden -5%, then maps the bounded result to 0–100.

The recommendation is a rule, not an LLM judgment:

- `NO_BUILD` when evidence coverage is below 80%, unsupported claims exceed 10%, risk is at least 4.5, or the score is below 50;
- `BUILD` at 70+ with feasibility at least 3.5 and readiness at least 3;
- `PARTNER` at 60+ when feasibility or readiness is below the build gate;
- `PILOT` at 50+ otherwise.

Each result publishes missing evidence, unsupported claims, the unchanged baseline, and a one-factor-at-a-time ±20% sensitivity range. Scores must never be presented as ROI or realized value.
