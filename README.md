# AI Lab 01 — Groq

## Évaluation

Les fichiers `datasets/eval_dev.json` et `datasets/eval_test.json` contiennent
respectivement 5 et 10 emails distincts avec leurs résultats attendus.
Relisez les emails et les annotations avant toute évaluation distante.

    python evaluate.py datasets/eval_dev.json
    python evaluate.py datasets/eval_test.json
    python -m unittest discover -s tests

Ces commandes restent locales. Elles affichent notamment l’empreinte SHA256
du dataset. Après validation humaine du contenu, une comparaison avec Groq
peut être lancée avec l’empreinte affichée pour ce fichier

    python evaluate.py datasets/eval_test.json --llm --validated-sha256 EMPREINTE

Remplacez EMPREINTE par la valeur exacte. Une confirmation supplémentaire
est demandée avant l’envoi. Toute modification du fichier invalide l’empreinte.
Chaque email validé est envoyé à Groq une fois. Vérifiez votre plan Free.
Évitez d’ajuster le prompt sur les cas de test.

Les métriques comparent les paires produit–quantité, y compris null.
La casse, les espaces et l’ordre des lignes sont ignorés, les doublons comptent.
Precision et Recall sont agrégés sur les lignes. Exact Match est la proportion
d’emails dont toutes les paires correspondent. Les différences, la latence
et les tokens disponibles sont affichés par email. La baseline ne comprend
que les lignes simples décrites plus bas.

## Extraction de commandes

La console `python main.py` reste disponible. Pour extraire un email UTF-8
avec Groq, depuis le dossier du projet :

    python extract_order.py datasets/dev_orders.txt

Après confirmation, l’email est envoyé à Groq. La sortie standard contient
le JSON, par exemple `{"lignes":[{"produit":"claviers","qte":3}]}`.
Une quantité inconnue ou ambiguë vaut `null`. Les métriques sont affichées
sur la sortie d’erreur. Vérifiez le résultat avant tout usage métier.
Le schéma strict garantit la forme, pas l’exactitude des données extraites.
Le modèle configuré doit prendre en charge le mode strict de Groq.

Pour comparer avec la baseline locale, sans appel API :

    python extract_order.py --baseline datasets/dev_orders.txt

La regex suppose un produit par ligne, avec une quantité numérique éventuelle
en préfixe. Elle ne comprend pas les phrases libres ni les salutations.
Utilisez un fichier contenant uniquement les lignes de produits pour cette comparaison.

Tests hors ligne avec `python -m unittest discover -s tests`.
Les tests simulent Groq et ne nécessitent aucune clé.

La configuration est dans `ai_lab/config.py`, le client partagé dans
`ai_lab/llm_client.py`. Le contrat, le prompt et la baseline se trouvent
respectivement dans `ai_lab/extraction/schema.py`, `service.py` et `baseline.py`.
Les exemples de développement sont dans `datasets/` et les cas de test
indépendants dans `tests/`.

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
