import argparse
import json
import sys
import time
from pathlib import Path

from groq import APIConnectionError, APIStatusError, APITimeoutError

from ai_lab.config import load_config
from ai_lab.evaluation.dataset import load_cases
from ai_lab.evaluation.metrics import aggregate, differences, score
from ai_lab.extraction.baseline import baseline_order
from ai_lab.extraction.service import extract_order


def main() -> int:
    parser = argparse.ArgumentParser(description="Évaluation des commandes")
    parser.add_argument("dataset", type=Path)
    parser.add_argument("--llm", action="store_true", help="Autoriser l’évaluation Groq")
    parser.add_argument("--validated-sha256", help="Empreinte du dataset validé manuellement")
    args = parser.parse_args()
    try:
        cases, digest = load_cases(args.dataset)
        print(f"Dataset : {len(cases)} cas, SHA256 : {digest}")
        if args.llm and args.validated_sha256 != digest:
            print("Validez les emails et résultats attendus avant de fournir cette empreinte.", file=sys.stderr)
            return 1
        config = load_config() if args.llm else None
        if config and (not config.api_key or not config.model):
            raise ValueError("Configuration Groq manquante.")
        if args.llm and input("Envoyer les emails validés à Groq ? [oui/N] ").strip().lower() != "oui":
            return 0
        results = {"baseline": []}
        if args.llm:
            results["llm"] = []
        for case in cases:
            start = time.perf_counter()
            baseline = baseline_order(case["email"])
            elapsed = time.perf_counter() - start
            predictions = [("baseline", baseline, elapsed, None)]
            if config:
                order, usage, elapsed = extract_order(config, case["email"])
                predictions.append(("llm", order, elapsed, usage.total_tokens if usage else None))
            for method, order, elapsed, tokens in predictions:
                result = score(order, case["expected"])
                results[method].append(result)
                report = {"id": case["id"], "email": case["email"], "méthode": method, "exact": result.exact,
                          "precision": result.precision, "recall": result.recall,
                          "latence_s": round(elapsed, 4), "tokens": tokens,
                          **differences(order, case["expected"])}
                print(json.dumps(report, ensure_ascii=False))
        for method, scores in results.items():
            print(json.dumps({"méthode": method, **aggregate(scores)}, ensure_ascii=False))
        return 0
    except (OSError, ValueError, EOFError, KeyboardInterrupt) as exc:
        print(f"Évaluation interrompue : {type(exc).__name__}.", file=sys.stderr)
    except (APITimeoutError, APIConnectionError):
        print("Connexion Groq impossible ou délai dépassé.", file=sys.stderr)
    except APIStatusError as exc:
        print(f"Groq HTTP {exc.status_code}. Évaluation arrêtée.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
