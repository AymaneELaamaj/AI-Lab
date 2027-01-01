# AI Lab 01

Console Python 3.14 utilisant le SDK officiel OpenAI et l’API Responses.

## Installation (PowerShell)

Installez CPython 3.14, puis dans ce dossier :

    py -3.14 -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\python.exe -c "import sys, openai; print(sys.version, openai.__version__)"

Le SDK officiel prend en charge Python 3.14 selon sa politique de versions :
https://github.com/openai/openai-python/blob/main/PYTHON_VERSION_POLICY.md
La commande ci-dessus vérifie les versions effectivement installées.

## Lancement

Copiez le modèle de configuration puis renseignez votre clé dans le fichier
`.env` créé à côté de `main.py`.

    Copy-Item .env.example .env

Le fichier doit contenir une ligne `OPENAI_API_KEY=` suivie de votre clé.
Le programme le charge avec python-dotenv. Une variable déjà définie dans
l’environnement reste prioritaire.

    .\.venv\Scripts\python.exe main.py

Ne partagez pas la clé et ne la commitez pas. `.env` est ignoré par Git.
Seul `.env.example`, sans clé, est versionné. Vous pouvez aussi définir
OPENAI_API_KEY dans la session PowerShell.

## Coût et consentement

Avant chaque appel, le programme affiche une estimation prudente et demande
la saisie de « oui ». Sans cette confirmation, aucun appel n’est envoyé.
Le tarif standard de référence de gpt-4o-mini est de 0,15 USD par million
de tokens d’entrée et 0,60 USD par million de tokens de sortie.
Vérifiez les tarifs actuels avant d’autoriser un appel :
https://developers.openai.com/api/docs/models/gpt-4o-mini
L’estimation utilise les octets UTF-8 de la question avec une marge de 64
et le plafond de 500 tokens de sortie. Elle reste indicative, sans taxes.
Les tarifs sont codés dans main.py et doivent être actualisés si nécessaire.

## Flux

1. Lecture de OPENAI_API_KEY et de la question, validation des entrées.
2. Calcul local du coût estimé et demande d’autorisation.
3. Envoi de la question au modèle via client.responses.create.
4. Mesure du temps écoulé avec une horloge monotone.
5. Affichage du texte, du modèle retourné et des tokens si disponibles.
6. En cas de panne réseau, délai ou erreur HTTP, affichage d’un message et
   sortie avec un code non nul. Les relances automatiques sont désactivées.

Aucun appel réel n’est nécessaire pour installer ou examiner le projet.
