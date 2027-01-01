import re

from ai_lab.extraction.schema import Line, Order

# Format volontairement limité à une ligne de produit par élément.
PREFIX = re.compile(r"^\s*(?:[-*•]\s*)?(?:(\d+)\s*[x×]?\s+)?(.+?)\s*$")
AMBIGUOUS = re.compile(r"\d\s*(?:ou|à|/|-)\s*\d", re.IGNORECASE)


def baseline_order(email: str) -> Order:
    lines: list[Line] = []
    for raw in email.splitlines():
        if not raw.strip():
            continue
        match = PREFIX.fullmatch(raw)
        if not match:
            continue
        quantity, product = match.groups()
        if AMBIGUOUS.search(raw):
            product = re.sub(r"^\s*(?:[-*•]\s*)?\d+\s*(?:ou|à|/|-)\s*\d+\s*", "", raw, flags=re.I)
            quantity = None
        if product.strip():
            lines.append({"produit": product.strip(), "qte": int(quantity) if quantity else None})
    return {"lignes": lines}
