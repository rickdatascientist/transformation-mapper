# Transformation Mapper

> Status: **pre-alpha** · 90-day target: **Demonstrable prototype target**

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

## Current gate

**Validation minimum:** Three transformation leaders, two repeat reviews, baseline comparison, and less than 10% unsupported output.

**Kill or narrow rule:** If results remain generic or weakly sourced, stop feature work and rebuild the evidence model.

## Licensing

The repository is public for review, but no reuse license has been selected yet. Do not assume permission to reuse code or content.
