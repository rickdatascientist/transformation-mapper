"""Generate 20 deterministic synthetic transformation opportunities."""

from __future__ import annotations

import json
from pathlib import Path


DOMAINS = ("finance", "service", "operations", "workforce")


def build() -> list[dict]:
    records = []
    for domain_index, domain in enumerate(DOMAINS):
        for index in range(1, 6):
            evidence = [
                {"evidence_id": f"{domain}-baseline-{index}", "source": f"synthetic://{domain}/{index}/baseline", "observed_at": "2026-06-30", "statement": f"Synthetic baseline signal {index}"},
                {"evidence_id": f"{domain}-process-{index}", "source": f"synthetic://{domain}/{index}/process", "observed_at": "2026-06-30", "statement": f"Synthetic process signal {index}"},
                {"evidence_id": f"{domain}-control-{index}", "source": f"synthetic://{domain}/{index}/control", "observed_at": "2026-06-30", "statement": f"Synthetic control signal {index}"},
            ]
            required = [item["evidence_id"] for item in evidence]
            high_risk = index == 5
            if index == 4:
                evidence = evidence[:2]
            records.append({
                "schema_version": "1.0",
                "opportunity_id": f"{domain.upper()}-{index:02d}",
                "title": f"{domain.title()} decision workflow {index}",
                "pain": f"Synthetic {domain} handoff creates delay and rework.",
                "kpi": f"{domain}_cycle_time",
                "owner": f"{domain.title()} Transformation Owner",
                "baseline": "Retain the current governed process",
                "evidence": evidence,
                "required_evidence": required,
                "claims": [
                    {"text": "The baseline contains a measurable delay.", "evidence_ids": [required[0]]},
                    {"text": "The process has a bounded automation candidate.", "evidence_ids": [required[1]]},
                ],
                "impact": str(min(5, 2.5 + index * 0.5)),
                "feasibility": str(4.5 - domain_index * 0.3 - (0.8 if index == 5 else 0)),
                "readiness": str(2.5 + (index % 3) * 0.7),
                "strategic_fit": str(3.0 + domain_index * 0.3),
                "risk": "4.8" if high_risk else str(1.5 + domain_index * 0.4),
                "change_burden": str(1.5 + index * 0.35),
            })
    return records


if __name__ == "__main__":
    target = Path(__file__).with_name("opportunities_v1.jsonl")
    target.write_text("".join(json.dumps(item, sort_keys=True, separators=(",", ":")) + "\n" for item in build()), encoding="utf-8")
    print(target)
