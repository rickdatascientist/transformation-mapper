from dataclasses import replace
from decimal import Decimal

from transformation_mapper.models import Claim
from transformation_mapper.scoring import score_opportunity


def test_supported_opportunity_has_zero_unsupported_claims(opportunities):
    score = score_opportunity(opportunities[0])
    assert score.evidence_coverage == Decimal("1")
    assert score.unsupported_claim_rate == Decimal("0")
    assert score.sensitivity_min <= score.score <= score.sensitivity_max


def test_missing_evidence_forces_no_build(opportunities):
    item = opportunities[3]
    score = score_opportunity(item)
    assert score.evidence_coverage == Decimal("0.6666666666666666666666666667")
    assert score.recommendation == "NO_BUILD"


def test_high_risk_forces_no_build(opportunities):
    assert score_opportunity(opportunities[4]).recommendation == "NO_BUILD"


def test_unsupported_claim_forces_no_build(opportunities):
    item = opportunities[0]
    claims = (*item.claims, Claim("Unsupported assertion", ("missing",)))
    score = score_opportunity(replace(item, claims=claims))
    assert score.unsupported_claim_rate > Decimal("0.1")
    assert score.recommendation == "NO_BUILD"


def test_more_impact_never_reduces_score(opportunities):
    item = opportunities[0]
    improved = replace(item, impact=min(Decimal("5"), item.impact + 1))
    assert score_opportunity(improved).score >= score_opportunity(item).score
