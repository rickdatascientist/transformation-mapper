from pathlib import Path

import pytest

from transformation_mapper.io import load_jsonl
from transformation_mapper.models import Opportunity


ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def opportunities():
    return load_jsonl(ROOT / "benchmarks" / "opportunities_v1.jsonl", Opportunity.from_dict)
