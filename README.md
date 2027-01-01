# AI Lab 01 — Groq

Console Python 3.14 utilisant le SDK officiel Groq et Chat Completions.

## Installation dans PowerShell

Dans le dossier du projet, avec Python 3.14 installé :

    py -3.14 -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\python.exe -c "import sys, groq; print(sys.version, groq.__version__)"

## Configuration

Créez une clé sur https://console.groq.com/keys . Vérifiez que votre compte
est sur le plan Free dans les paramètres de facturation. Ne passez pas au
plan Developer si vous souhaitez rester sur l’offre gratuite.

Si vous n’avez pas encore de fichier .env :

    Copy-Item .env.example .env

Renseignez GROQ_API_KEY dans .env. GROQ_MODEL permet de choisir un modèle
disponible sur votre plan. La valeur par défaut est openai/gpt-oss-20b.
Les variables du processus sont prioritaires. Ne partagez jamais votre clé.
Git ignore .env, mais conserve le modèle vide .env.example.

## Lancement

    .\.venv\Scripts\python.exe main.py

Saisissez une question, puis confirmez avec oui pour l’envoyer à Groq.
Le programme affiche la réponse, le modèle, la latence et les tokens disponibles.
Il limite chaque question à 2000 octets UTF-8 et la sortie à 512 tokens.
Une exécution envoie au maximum une requête, sans relance automatique.

## Offre gratuite et limites

Les limites sont appliquées par Groq au niveau de l’organisation. La documentation
indique pour openai/gpt-oss-20b sur Free 10 requêtes/minute, 100/jour,
8 000 tokens/minute et 200 000/jour. Vérifiez les limites de votre compte :
https://console.groq.com/docs/rate-limits
https://console.groq.com/settings/limits

Le programme ne change pas votre abonnement et ne peut pas vérifier votre
plan. Restez sur Free pour éviter la facturation. En cas de 429, attendez
le renouvellement du quota ou le délai indiqué par Groq. Vérifiez aussi
la clé, le modèle et votre connexion en cas d’autres erreurs.

## Flux

1. Chargement de .env et validation de la question.
2. Confirmation puis envoi via le SDK Groq.
3. Mesure du temps écoulé et lecture de la réponse et des tokens.
4. Affichage des erreurs réseau, HTTP ou de quota si nécessaire.

Documentation du SDK https://console.groq.com/docs/libraries
