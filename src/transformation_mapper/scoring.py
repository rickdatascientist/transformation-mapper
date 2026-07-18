"""Transparent scoring, evidence gates, and no-build logic."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import Any

from .models import Opportunity, primitive


WEIGHTS = {
    "impact": Decimal("0.25"),
    "feasibility": Decimal("0.20"),
    "readiness": Decimal("0.15"),
    "strategic_fit": Decimal("0.15"),
    "evidence": Decimal("0.10"),
    "risk": Decimal("-0.10"),
    "change_burden": Decimal("-0.05"),
}


@dataclass(frozen=True)
class Score:
    opportunity_id: str
    title: str
    owner: str
    kpi: str
    baseline: str
    score: Decimal
    recommendation: str
    evidence_coverage: Decimal
    unsupported_claim_rate: Decimal
    missing_evidence: tuple[str, ...]
    unsupported_claims: tuple[str, ...]
    sensitivity_min: Decimal
    sensitivity_max: Decimal


def _ratio(numerator: int, denominator: int) -> Decimal:
    return Decimal(numerator) / Decimal(denominator) if denominator else Decimal("0")


def _raw_score(opportunity: Opportunity, weights: dict[str, Decimal]) -> Decimal:
    evidence = _ratio(len(set(opportunity.required_evidence) & opportunity.evidence_ids), len(opportunity.required_evidence)) * 5
    raw = sum((weights[name] * value for name, value in {
        "impact": opportunity.impact,
        "feasibility": opportunity.feasibility,
        "readiness": opportunity.readiness,
        "strategic_fit": opportunity.strategic_fit,
        "evidence": evidence,
        "risk": opportunity.risk,
        "change_burden": opportunity.change_burden,
    }.items()), Decimal("0"))
    return max(Decimal("0"), min(Decimal("100"), (raw + Decimal("0.75")) / Decimal("5") * 100))


def _recommend(score: Decimal, opportunity: Opportunity, coverage: Decimal, unsupported: Decimal) -> str:
    if coverage < Decimal("0.8") or unsupported > Decimal("0.1") or opportunity.risk >= Decimal("4.5"):
        return "NO_BUILD"
    if score >= 70 and opportunity.feasibility >= Decimal("3.5") and opportunity.readiness >= 3:
        return "BUILD"
    if score >= 60 and (opportunity.feasibility < Decimal("3.5") or opportunity.readiness < 3):
        return "PARTNER"
    if score >= 50:
        return "PILOT"
    return "NO_BUILD"


def score_opportunity(opportunity: Opportunity) -> Score:
    available = opportunity.evidence_ids
    missing = tuple(sorted(set(opportunity.required_evidence) - available))
    unsupported_claims = tuple(
        claim.text for claim in opportunity.claims
        if not claim.evidence_ids or not set(claim.evidence_ids).issubset(available)
    )
    coverage = _ratio(len(set(opportunity.required_evidence) & available), len(opportunity.required_evidence))
    unsupported = _ratio(len(unsupported_claims), len(opportunity.claims))
    score = _raw_score(opportunity, WEIGHTS)
    variants: list[Decimal] = []
    for name in WEIGHTS:
        for factor in (Decimal("0.8"), Decimal("1.2")):
            weights = dict(WEIGHTS)
            weights[name] *= factor
            variants.append(_raw_score(opportunity, weights))
    return Score(
        opportunity.opportunity_id, opportunity.title, opportunity.owner, opportunity.kpi,
        opportunity.baseline, score, _recommend(score, opportunity, coverage, unsupported),
        coverage, unsupported, missing, unsupported_claims, min(variants), max(variants),
    )


def build_portfolio(opportunities: list[Opportunity]) -> dict[str, Any]:
    scores = [score_opportunity(item) for item in opportunities]
    ordered = sorted(scores, key=lambda item: (-item.score, item.opportunity_id))
    return {
        "schema_version": "1.0",
        "claim_boundary": "Synthetic conformance output; not an investment recommendation or customer-value claim.",
        "summary": {
            "opportunity_count": len(scores),
            "unsupported_claim_rate": str(_ratio(sum(len(item.unsupported_claims) for item in scores), sum(len(item.claims) for item in opportunities))),
            "recommendations": dict(sorted(__import__("collections").Counter(item.recommendation for item in scores).items())),
        },
        "opportunities": [primitive(item) for item in ordered],
    }
