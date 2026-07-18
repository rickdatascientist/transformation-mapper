# Transformation Mapper

> Status: **validated public-alpha conformance prototype** — synthetic scoring behavior, not proof of transformation value.

An evidence-backed opportunity-selection workflow with transparent scoring and an explicit no-build option.

## Product decision

- **Primary buyer:** CIO / Transformation Officer
- **Core decision:** Which AI opportunities should we pursue, sequence, buy, build, partner on, or reject?
- **Platform foundation:** Gemini Enterprise, connectors, custom agents, and BigQuery where they add traceable value.
- **Distinct contribution:** Evidence citations, scoring transparency, sensitivity analysis, no-build choices, and transformation accountability.

## Public proof standard

This repository is public for transparent product development and review. It contains no confidential employer, customer, interviewee, or production data. Claims remain hypotheses until linked evidence exists in `evidence/`.

## Repository boundaries

- `docs/` — charter, roadmap, architecture decisions, and product decisions
- `evidence/` — public-source provenance, validation summaries, and claim limits
- `src/` — implementation owned by this product
- `tests/` — product-specific acceptance and evaluation tests

Shared contracts may be consumed as versioned dependencies later. Product code, evidence, and decisions must not be copied between repositories without provenance.

## Implemented slice

- strict evidence, claim, decision-context, and factor contracts;
- deterministic scoring with an explicit no-build option;
- evidence coverage and unsupported-claim gates;
- sensitivity ranges without an opaque recommendation model;
- 20 synthetic opportunities across four domains;
- accessible static demonstration, executable validation, tests, and CI.

## Run

```bash
python -m pip install -e ".[dev]"
python benchmarks/generate_suite.py
python -m transformation_mapper.cli score --input benchmarks/opportunities_v1.jsonl --output reports/portfolio.json --html demo/index.html
python -m transformation_mapper.cli validate-suite --input benchmarks/opportunities_v1.jsonl --output evidence/validation-report-v1.json
python -m pytest -q
```

The public suite validates scorer conformance only. Buyer demand, domain validity, and realized value remain unproven.

## Licensing

The repository is public for review, but no reuse license has been selected yet. Do not assume permission to reuse code or content.
