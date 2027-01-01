import sys
import time

from groq import APIConnectionError, APIStatusError, APITimeoutError, RateLimitError

from ai_lab.config import load_config
from ai_lab.llm_client import complete


def main() -> int:
    config = load_config()
    if not config.api_key or not config.model:
        print("Définissez GROQ_API_KEY et un modèle valide.", file=sys.stderr)
        return 1
    try:
        question = input("Votre question : ").strip()
        if not question or len(question.encode("utf-8")) > 2000:
            print("Saisissez une question de 1 à 2000 octets UTF-8.", file=sys.stderr)
            return 1
        print(f"Modèle prévu : {config.model}")
        if input("Envoyer la question à Groq ? [oui/N] ").strip().lower() != "oui":
            print("Appel annulé.")
            return 0
        start = time.perf_counter()
        try:
            response, _ = complete(config, [{"role": "user", "content": question}])
        finally:
            print(f"Latence : {time.perf_counter() - start:.2f} s")
        print(f"\nRéponse :\n{response.choices[0].message.content or '(aucun texte)'}")
        print(f"Modèle utilisé : {response.model}")
        if response.usage:
            print(f"Tokens entrée : {response.usage.prompt_tokens}, sortie : {response.usage.completion_tokens}, total : {response.usage.total_tokens}")
        return 0
    except RateLimitError as exc:
        print("Limite Groq atteinte. Attendez le renouvellement du quota.", file=sys.stderr)
        delay = exc.response.headers.get("retry-after")
        if delay:
            print(f"Délai indiqué : {delay} s.", file=sys.stderr)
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
