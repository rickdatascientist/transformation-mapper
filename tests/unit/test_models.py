from copy import deepcopy

import pytest

from transformation_mapper.models import ContractError, Opportunity, primitive


def test_contract_round_trip(opportunities):
    assert Opportunity.from_dict(primitive(opportunities[0])) == opportunities[0]


@pytest.mark.parametrize("value", ["NaN", "Infinity", "-1", "5.1"])
def test_factor_bounds_fail_closed(opportunities, value):
    data = primitive(opportunities[0])
    data["impact"] = value
    with pytest.raises(ContractError, match="finite and between"):
        Opportunity.from_dict(data)


def test_duplicate_evidence_fails_closed(opportunities):
    data = primitive(opportunities[0])
    data["evidence"].append(deepcopy(data["evidence"][0]))
    with pytest.raises(ContractError, match="unique"):
        Opportunity.from_dict(data)
