import os
import sys
import time
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI, APIConnectionError, APIStatusError, APITimeoutError


def main() -> int:
    load_dotenv(Path(__file__).with_name(".env"), override=False)
    key = os.environ.get("OPENAI_API_KEY", "").strip()
    if not key:
        print("Définissez OPENAI_API_KEY dans .env ou dans l’environnement.", file=sys.stderr)
        return 1
    try:
        question = input("Votre question : ").strip()
    except (EOFError, KeyboardInterrupt):
        print("\nAnnulé.")
        return 1
    if not question:
        print("La question est vide.", file=sys.stderr)
        return 1

    model = "gpt-4o-mini"
    # Tarif standard publié, en USD par million de tokens.
    input_rate, output_rate = 0.15, 0.60
    limit = 500
    # Borne prudente pour du texte UTF-8, avec marge de protocole.
    input_bound = len(question.encode("utf-8")) + 64
    estimate = (input_bound * input_rate + limit * output_rate) / 1_000_000
    print(f"Modèle prévu : {model}")
    print(f"Coût estimé prudent : {estimate:.6f} USD (tarifs à vérifier).")
    try:
        if input("Autoriser cet appel payant ? [oui/N] ").strip().lower() != "oui":
            print("Appel annulé.")
            return 0
        start = time.perf_counter()
        try:
            with OpenAI(api_key=key, timeout=30, max_retries=0) as client:
                response = client.responses.create(
                    model=model, input=question, max_output_tokens=limit
                )
        finally:
            print(f"Latence : {time.perf_counter() - start:.2f} s")
        print(f"\nRéponse :\n{response.output_text or '(aucun texte retourné)'}")
        print(f"Modèle utilisé : {response.model}")
        if response.usage:
            print(f"Tokens entrée : {response.usage.input_tokens}, sortie : {response.usage.output_tokens}, total : {response.usage.total_tokens}")
        return 0
    except APITimeoutError:
        print("Délai API dépassé.", file=sys.stderr)
    except APIConnectionError:
        print("Connexion à l’API impossible.", file=sys.stderr)
    except APIStatusError as exc:
        print(f"Erreur API HTTP {exc.status_code}. Vérifiez la clé, le quota et le modèle.", file=sys.stderr)
    except (EOFError, KeyboardInterrupt):
        print("\nAnnulé.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
