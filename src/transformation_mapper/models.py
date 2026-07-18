"""Strict public contracts for evidence-backed opportunities."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from decimal import Decimal, InvalidOperation
from typing import Any


class ContractError(ValueError):
    pass


def decimal_value(value: Any, field: str, low: str = "0", high: str = "5") -> Decimal:
    try:
        result = Decimal(str(value))
    except (InvalidOperation, ValueError) as error:
        raise ContractError(f"{field} must be numeric") from error
    if not result.is_finite() or not Decimal(low) <= result <= Decimal(high):
        raise ContractError(f"{field} must be finite and between {low} and {high}")
    return result


@dataclass(frozen=True)
class Evidence:
    evidence_id: str
    source: str
    observed_at: str
    statement: str

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Evidence":
        values = tuple(str(data.get(key, "")).strip() for key in ("evidence_id", "source", "observed_at", "statement"))
        if any(not value for value in values):
            raise ContractError("evidence requires id, source, observed_at, and statement")
        return cls(*values)


@dataclass(frozen=True)
class Claim:
    text: str
    evidence_ids: tuple[str, ...]

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Claim":
        text = str(data.get("text", "")).strip()
        evidence_ids = tuple(str(item).strip() for item in data.get("evidence_ids", []))
        if not text or len(set(evidence_ids)) != len(evidence_ids) or any(not item for item in evidence_ids):
            raise ContractError("claim requires text and unique evidence IDs")
        return cls(text, evidence_ids)


@dataclass(frozen=True)
class Opportunity:
    schema_version: str
    opportunity_id: str
    title: str
    pain: str
    kpi: str
    owner: str
    baseline: str
    evidence: tuple[Evidence, ...]
    required_evidence: tuple[str, ...]
    claims: tuple[Claim, ...]
    impact: Decimal
    feasibility: Decimal
    readiness: Decimal
    strategic_fit: Decimal
    risk: Decimal
    change_burden: Decimal

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Opportunity":
        if data.get("schema_version") != "1.0":
            raise ContractError("unsupported schema_version")
        fields = tuple(str(data.get(key, "")).strip() for key in ("opportunity_id", "title", "pain", "kpi", "owner", "baseline"))
        if any(not value for value in fields):
            raise ContractError("opportunity identity and decision context are required")
        evidence = tuple(Evidence.from_dict(item) for item in data.get("evidence", []))
        evidence_ids = {item.evidence_id for item in evidence}
        if not evidence or len(evidence_ids) != len(evidence):
            raise ContractError("evidence IDs must be unique")
        required = tuple(str(item).strip() for item in data.get("required_evidence", []))
        if not required or len(set(required)) != len(required) or any(not item for item in required):
            raise ContractError("required evidence IDs must be unique")
        claims = tuple(Claim.from_dict(item) for item in data.get("claims", []))
        if not claims:
            raise ContractError("at least one claim is required")
        return cls(
            "1.0", *fields, evidence, required, claims,
            *(decimal_value(data.get(key), key) for key in (
                "impact", "feasibility", "readiness", "strategic_fit", "risk", "change_burden"
            )),
        )

    @property
    def evidence_ids(self) -> frozenset[str]:
        return frozenset(item.evidence_id for item in self.evidence)


def primitive(value: Any) -> Any:
    if isinstance(value, Decimal):
        return str(value)
    if hasattr(value, "__dataclass_fields__"):
        return primitive(asdict(value))
    if isinstance(value, dict):
        return {key: primitive(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [primitive(item) for item in value]
    return value
