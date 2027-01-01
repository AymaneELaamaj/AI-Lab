import os
import sys
import time
from pathlib import Path

from dotenv import load_dotenv
from groq import APIConnectionError, APIStatusError, APITimeoutError, Groq, RateLimitError


def main() -> int:
    load_dotenv(Path(__file__).with_name(".env"), override=False)
    key = os.environ.get("GROQ_API_KEY", "").strip()
    model = os.environ.get("GROQ_MODEL", "openai/gpt-oss-20b").strip()
    if not key or not model:
        print("Définissez GROQ_API_KEY et un modèle valide.", file=sys.stderr)
        return 1
    try:
        question = input("Votre question : ").strip()
        if not question or len(question.encode("utf-8")) > 2000:
            print("Saisissez une question de 1 à 2000 octets UTF-8.", file=sys.stderr)
            return 1
        print(f"Modèle prévu : {model}")
        if input("Envoyer la question à Groq ? [oui/N] ").strip().lower() != "oui":
            print("Appel annulé.")
            return 0
        start = time.perf_counter()
        try:
            with Groq(api_key=key, timeout=30, max_retries=0) as client:
                response = client.chat.completions.create(
                    model=model,
                    messages=[{"role": "user", "content": question}],
                    max_completion_tokens=512,
                )
        finally:
            print(f"Latence : {time.perf_counter() - start:.2f} s")
        print(f"\nRéponse :\n{response.choices[0].message.content or '(aucun texte)'}")
        print(f"Modèle utilisé : {response.model}")
        if response.usage:
            print(f"Tokens entrée : {response.usage.prompt_tokens}, sortie : {response.usage.completion_tokens}, total : {response.usage.total_tokens}")
        return 0
    except RateLimitError as exc:
        delay = exc.response.headers.get("retry-after")
        print("Limite Groq atteinte. Attendez le renouvellement du quota.", file=sys.stderr)
        if delay:
            print(f"Délai indiqué par Groq : {delay} s.", file=sys.stderr)
    except APITimeoutError:
        print("Délai API dépassé.", file=sys.stderr)
    except APIConnectionError:
        print("Connexion à Groq impossible.", file=sys.stderr)
    except APIStatusError as exc:
        print(f"Erreur Groq HTTP {exc.status_code}. Vérifiez la clé et le modèle.", file=sys.stderr)
    except (EOFError, KeyboardInterrupt):
        print("\nAnnulé.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
