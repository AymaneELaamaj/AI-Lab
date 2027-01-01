import json
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from ai_lab.config import Config
from ai_lab.extraction.baseline import baseline_order
from ai_lab.extraction.schema import ORDER_SCHEMA, parse_order
from ai_lab.extraction.service import extract_order


CASES = [
    ("3 claviers", [{"produit": "claviers", "qte": 3}]),
    ("3 claviers\n2 souris", [{"produit": "claviers", "qte": 3}, {"produit": "souris", "qte": 2}]),
    ("claviers", [{"produit": "claviers", "qte": None}]),
    ("3 ou 4 claviers", [{"produit": "claviers", "qte": None}]),
]


class ExtractionTests(unittest.TestCase):
    def test_baseline_cases(self) -> None:
        for email, expected in CASES:
            with self.subTest(email=email):
                self.assertEqual(baseline_order(email), {"lignes": expected})

    @patch("ai_lab.extraction.service.complete")
    def test_structured_service_contract(self, complete) -> None:
        for email, expected in CASES:
            with self.subTest(email=email):
                content = json.dumps({"lignes": expected})
                choice = SimpleNamespace(finish_reason="stop", message=SimpleNamespace(content=content))
                complete.return_value = (SimpleNamespace(choices=[choice], usage=None), 0.1)
                result, _, _ = extract_order(Config("test", "test-model"), email)
                self.assertEqual(result, {"lignes": expected})
                options = complete.call_args.kwargs["response_format"]["json_schema"]
                self.assertTrue(options["strict"])
                self.assertEqual(options["schema"], ORDER_SCHEMA)

    def test_invalid_output(self) -> None:
        for content in ('{"lignes":[{"produit":"x","qte":true}]}', '{"lignes":[],"extra":1}', 'not json'):
            with self.subTest(content=content), self.assertRaises(ValueError):
                parse_order(content)

    @patch("ai_lab.extraction.service.complete")
    def test_truncated_output(self, complete) -> None:
        complete.return_value = (SimpleNamespace(choices=[SimpleNamespace(finish_reason="length")]), 0)
        with self.assertRaises(ValueError):
            extract_order(Config("test", "test-model"), "3 claviers")


if __name__ == "__main__":
    unittest.main()
