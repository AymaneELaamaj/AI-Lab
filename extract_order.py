import argparse
import json
import sys
from pathlib import Path

from groq import APIConnectionError, APIStatusError, APITimeoutError, RateLimitError

from ai_lab.config import load_config
from ai_lab.extraction.baseline import baseline_order
from ai_lab.extraction.service import extract_order


def main() -> int:
    parser = argparse.ArgumentParser(description="Extraire une commande depuis un email.")
    parser.add_argument("email", type=Path, help="Fichier texte UTF-8")
    parser.add_argument("--baseline", action="store_true", help="Regex locale sans API")
    args = parser.parse_args()
    try:
        email = args.email.read_text(encoding="utf-8")
        if args.baseline:
            order = baseline_order(email)
        else:
            config = load_config()
            if input("Envoyer cet email à Groq ? [oui/N] ").strip().lower() != "oui":
                return 0
            order, usage, elapsed = extract_order(config, email)
            print(f"Latence : {elapsed:.2f} s", file=sys.stderr)
            if usage:
                print(f"Tokens : {usage.total_tokens}", file=sys.stderr)
        print(json.dumps(order, ensure_ascii=False))
        return 0
    except RateLimitError:
        print("Quota Groq atteint.", file=sys.stderr)
    except APITimeoutError:
        print("Délai API dépassé.", file=sys.stderr)
    except APIConnectionError:
        print("Connexion à Groq impossible.", file=sys.stderr)
    except APIStatusError as exc:
        print(f"Erreur Groq HTTP {exc.status_code}.", file=sys.stderr)
    except (ValueError, OSError) as exc:
        print(f"Erreur locale : {exc}", file=sys.stderr)
    except (EOFError, KeyboardInterrupt):
        print("Annulé.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
