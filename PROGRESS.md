# Progression — AI Lab 01

## Mise à jour .env
- Ajout de python-dotenv et du chargement de .env à côté de main.py.
- Les variables d’environnement existantes restent prioritaires.
- Ajout de .env.example sans clé et exception Git pour cet exemple.
- README mis à jour.
- Vérification Git de l’exclusion de .env et de l’inclusion possible de .env.example réussie.
- Exécution Python non vérifiée, interpréteur précédemment inaccessible.

## Tâches réalisées
- Création de la console OpenAI et du README.
- Lecture de la clé depuis OPENAI_API_KEY.
- Ajout du contrôle de coût, de la latence et de la gestion des erreurs.

## Décisions techniques
- Python 3.14, SDK officiel OpenAI et API Responses.
- Aucun framework. Confirmation avant chaque appel payant.
- Tarif de référence codé localement pour gpt-4o-mini, signalé comme déprécié par la documentation. Vérifier sa disponibilité et ses tarifs avant utilisation.

## Tests et résultats
- Vérification documentaire de la compatibilité Python 3.14 du SDK.
- Exécution locale non vérifiée. Les commandes python et py sont inaccessibles dans cet environnement.
- Aucun appel API réel effectué.

## Problèmes rencontrés
- Lanceurs Python Windows inaccessibles.
- Résolution DNS GitHub indisponible depuis le terminal. Publication via le connecteur GitHub si disponible.
- Publication tentée. Le connecteur a refusé l’écriture (403) et Git n’a pas pu obtenir les identifiants dans cet environnement.
