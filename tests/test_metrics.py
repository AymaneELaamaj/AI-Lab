import unittest
from pathlib import Path

from ai_lab.evaluation.dataset import load_cases
from ai_lab.evaluation.metrics import aggregate, differences, score
from ai_lab.extraction.schema import Order


def order(*lines: tuple[str, int | None]) -> Order:
    return {"lignes": [{"produit": name, "qte": quantity} for name, quantity in lines]}


class MetricsTests(unittest.TestCase):
    def test_quantity_must_match(self) -> None:
        predicted = order(("souris", 2), ("écran", 1))
        expected = order(("souris", 3), ("écran", 1))
        result = score(predicted, expected)
        self.assertEqual(result.precision, 0.5)
        self.assertEqual(result.recall, 0.5)
        self.assertFalse(result.exact)
        self.assertEqual(differences(predicted, expected),
                         {"manquants": [("souris", 3)], "en_trop": [("souris", 2)]})

    def test_order_case_and_duplicates(self) -> None:
        expected = order(("Souris", None), ("écran", 1))
        self.assertTrue(score(order(("écran", 1), (" souris ", None)), expected).exact)
        result = score(order(("souris", None), ("souris", None), ("écran", 1)), expected)
        self.assertAlmostEqual(result.precision, 2 / 3)
        self.assertEqual(result.recall, 1)
        self.assertFalse(result.exact)

    def test_empty_and_aggregate(self) -> None:
        empty = score(order(), order())
        missing = score(order(), order(("câble", 1)))
        extra = score(order(("câble", 1)), order())
        self.assertEqual((empty.precision, empty.recall, empty.exact), (1, 1, True))
        self.assertEqual((missing.precision, missing.recall), (0, 0))
        self.assertEqual((extra.precision, extra.recall), (0, 0))
        self.assertAlmostEqual(aggregate([empty, missing, extra])["exact_match"], 1 / 3)
        with self.assertRaises(ValueError):
            aggregate([])

    def test_datasets_are_separate(self) -> None:
        root = Path(__file__).resolve().parent.parent / "datasets"
        dev, _ = load_cases(root / "eval_dev.json")
        test, _ = load_cases(root / "eval_test.json")
        self.assertEqual((len(dev), len(test)), (5, 10))
        self.assertTrue({c["email"] for c in dev}.isdisjoint(c["email"] for c in test))
