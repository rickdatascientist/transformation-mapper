"""Executable validation for the public synthetic conformance suite."""

from __future__ import annotations

import hashlib
import json
from dataclasses import replace
from decimal import Decimal
from typing import Any

from .models import Opportunity, primitive
from .scoring import build_portfolio, score_opportunity


def validate_suite(items: list[Opportunity]) -> dict[str, Any]:
    portfolio = build_portfolio(items)
    scores = [score_opportunity(item) for item in items]
    shifted = [replace(item, impact=min(Decimal("5"), item.impact + 1)) for item in items]
    shifted_scores = [score_opportunity(item) for item in shifted]
    no_build = [item for item in scores if item.recommendation == "NO_BUILD"]
    checks = [
        ("TM01", len(items) == 20 and len({item.opportunity_id for item in items}) == 20, {"count": len(items)}),
        ("TM02", all(e.source.startswith("synthetic://") for item in items for e in item.evidence), {}),
        ("TM03", Decimal(portfolio["summary"]["unsupported_claim_rate"]) <= Decimal("0.1"), portfolio["summary"]),
        ("TM04", bool(no_build), {"no_build_count": len(no_build)}),
        ("TM05", all(item.sensitivity_min <= item.score <= item.sensitivity_max for item in scores), {}),
        ("TM06", all(after.score >= before.score for before, after in zip(scores, shifted_scores)), {}),
        ("TM07", build_portfolio(list(reversed(items)))["summary"] == portfolio["summary"], {}),
        ("TM08", all(
            score.recommendation != "NO_BUILD"
            or score.evidence_coverage < Decimal("0.8")
            or score.unsupported_claim_rate > Decimal("0.1")
            or opportunity.risk >= Decimal("4.5")
            or score.score < 50
            for opportunity, score in zip(items, scores)
        ), {"no_build_is_explicit": True}),
    ]
    canonical = json.dumps(primitive(items), sort_keys=True, separators=(",", ":"))
    rendered = [
        {"check_id": check_id, "passed": passed, "evidence": evidence}
        for check_id, passed, evidence in checks
    ]
    return {
        "schema_version": "1.0",
        "validation_target": "transformation scoring conformance suite",
        "suite_sha256": hashlib.sha256(canonical.encode()).hexdigest(),
        "passed": all(item["passed"] for item in rendered),
        "checks": rendered,
        "claim_boundary": "Does not establish buyer demand, domain representativeness, or realized transformation value.",
    }
