from collections import Counter
from dataclasses import dataclass

from ai_lab.extraction.schema import Order


def pairs(order: Order) -> Counter[tuple[str, int | None]]:
    # L’ordre des lignes est ignoré, les doublons sont conservés.
    return Counter((" ".join(line["produit"].casefold().split()), line["qte"])
                   for line in order["lignes"])


@dataclass(frozen=True)
class Scores:
    correct: int
    predicted: int
    expected: int
    exact: bool

    @property
    def precision(self) -> float:
        return self.correct / self.predicted if self.predicted else float(self.expected == 0)

    @property
    def recall(self) -> float:
        return self.correct / self.expected if self.expected else float(self.predicted == 0)


def score(prediction: Order, expected: Order) -> Scores:
    predicted, truth = pairs(prediction), pairs(expected)
    return Scores(sum((predicted & truth).values()), sum(predicted.values()),
                  sum(truth.values()), predicted == truth)


def differences(prediction: Order, expected: Order) -> dict[str, list]:
    predicted, truth = pairs(prediction), pairs(expected)
    return {"manquants": list((truth - predicted).elements()),
            "en_trop": list((predicted - truth).elements())}


def aggregate(scores: list[Scores]) -> dict[str, float]:
    if not scores:
        raise ValueError("Aucun cas à évaluer.")
    total = Scores(sum(s.correct for s in scores), sum(s.predicted for s in scores),
                   sum(s.expected for s in scores), all(s.exact for s in scores))
    return {"precision": total.precision, "recall": total.recall,
            "exact_match": sum(s.exact for s in scores) / len(scores)}
