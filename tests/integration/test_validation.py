from dataclasses import replace

from transformation_mapper.validation import validate_suite


def test_full_validation_suite_passes(opportunities):
    report = validate_suite(opportunities)
    assert report["passed"] is True
    assert len(report["checks"]) == 8
    assert all(check["passed"] for check in report["checks"])


def test_bad_provenance_fails_validation(opportunities):
    first = opportunities[0]
    evidence = replace(first.evidence[0], source="https://unverified.example")
    opportunities[0] = replace(first, evidence=(evidence, *first.evidence[1:]))
    report = validate_suite(opportunities)
    assert report["passed"] is False
    assert next(item for item in report["checks"] if item["check_id"] == "TM02")["passed"] is False
