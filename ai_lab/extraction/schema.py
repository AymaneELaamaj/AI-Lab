import json
from typing import TypedDict


class Line(TypedDict):
    produit: str
    qte: int | None


class Order(TypedDict):
    lignes: list[Line]


ORDER_SCHEMA = {
    "type": "object",
    "properties": {
        "lignes": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "produit": {"type": "string"},
                    "qte": {"anyOf": [{"type": "integer"}, {"type": "null"}]},
                },
                "required": ["produit", "qte"],
                "additionalProperties": False,
            },
        }
    },
    "required": ["lignes"],
    "additionalProperties": False,
}


def parse_order(text: str) -> Order:
    data = json.loads(text)
    if not isinstance(data, dict) or set(data) != {"lignes"} or not isinstance(data["lignes"], list):
        raise ValueError("Contrat de commande invalide.")
    for line in data["lignes"]:
        if not isinstance(line, dict) or set(line) != {"produit", "qte"}:
            raise ValueError("Ligne invalide.")
        if not isinstance(line["produit"], str) or not line["produit"].strip():
            raise ValueError("Produit invalide.")
        if line["qte"] is not None and type(line["qte"]) is not int:
            raise ValueError("Quantité invalide.")
    return data
