from __future__ import annotations

import json
from pathlib import Path
from typing import Callable, TypeVar

from .models import ContractError, primitive

T = TypeVar("T")


def load_jsonl(path: Path, factory: Callable[[dict], T]) -> list[T]:
    records: list[T] = []
    seen: set[str] = set()
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            record = factory(json.loads(line))
        except (json.JSONDecodeError, ContractError, TypeError) as error:
            raise ValueError(f"{path}:{number}: {error}") from error
        record_id = getattr(record, "opportunity_id")
        if record_id in seen:
            raise ValueError(f"{path}:{number}: duplicate opportunity_id {record_id}")
        seen.add(record_id)
        records.append(record)
    if not records:
        raise ValueError(f"{path}: no records")
    return records


def write_json(path: Path, value: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(primitive(value), indent=2, sort_keys=True) + "\n", encoding="utf-8")
