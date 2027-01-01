import hashlib
import json
from pathlib import Path
from typing import TypedDict

from ai_lab.extraction.schema import Order, parse_order


class Case(TypedDict):
    id: str
    email: str
    expected: Order


def load_cases(path: Path) -> tuple[list[Case], str]:
    raw = path.read_bytes()
    data = json.loads(raw.decode("utf-8-sig"))
    if not isinstance(data, list) or not data:
        raise ValueError("Le dataset doit contenir une liste non vide.")
    cases: list[Case] = []
    ids: set[str] = set()
    for item in data:
        if not isinstance(item, dict) or set(item) != {"id", "email", "expected"}:
            raise ValueError("Cas invalide.")
        if not isinstance(item["id"], str) or not item["id"] or item["id"] in ids:
            raise ValueError("Identifiant invalide ou dupliqué.")
        if not isinstance(item["email"], str) or not item["email"].strip() or len(item["email"].encode("utf-8")) > 2000:
            raise ValueError("Email invalide.")
        expected = parse_order(json.dumps(item["expected"]))
        cases.append({"id": item["id"], "email": item["email"], "expected": expected})
        ids.add(item["id"])
    return cases, hashlib.sha256(raw).hexdigest()
