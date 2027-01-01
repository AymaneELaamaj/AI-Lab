# Progression — AI Lab 01

## Révision du dataset de test

- Remplacement des 10 emails de test par des formulations naturelles variées.
- Couverture des quantités en lettres, multiples produits, quantités absentes
  ou ambiguës et messages sans commande.
- Annotations relues pour chaque email. Structure JSON, nombre de cas et
  absence de doublons avec le dataset de développement vérifiés localement.
- Aucun appel LLM effectué. Les 5 cas de développement restent inchangés.

## Évaluation

- Création de 5 cas de développement et 10 cas de test distincts avec annotations.
- Ajout des métriques Precision, Recall et Exact Match sur les paires produit–quantité.
- Ajout du rapport par email avec différences, latence et tokens.
- Évaluation locale par défaut. Envoi Groq conditionné à l’empreinte du dataset
  validé et à une confirmation explicite.
- Tests unitaires des métriques et de la séparation des datasets ajoutés.
- Aucun appel réel effectué. Exécution des tests à vérifier avec Python.

## Extraction des commandes

- Configuration et client Groq centralisés dans `ai_lab/`.
- Ajout du contrat JSON strict, du prompt d’extraction et de la baseline regex.
- Ajout de `extract_order.py`, des données de développement et des tests unitaires.
- Console existante conservée et README actualisé.
- Quantités absentes ou ambiguës représentées par null. Le schéma valide la forme, la fidélité doit être vérifiée sur des emails réels.
- Tests prévus pour commande simple, plusieurs produits, quantité absente et ambiguë, avec Groq simulé.
- Vérification des espaces avec git diff --check réussie. Exécution Python bloquée ici par les lanceurs Windows inaccessibles. Aucun appel API réel effectué.

## Tâches réalisées
- Console migrée vers le SDK officiel Groq.
- Configuration .env, exemple sans clé et documentation mis à jour.
- Mesure de la latence et des tokens conservée.

## Décisions techniques
- Modèle par défaut openai/gpt-oss-20b, configurable via GROQ_MODEL.
- Questions limitées à 2000 octets et sortie à 512 tokens.
- Une requête par lancement, sans relance automatique.
- Plan Free à vérifier dans la console Groq, les quotas sont appliqués côté service.

## Tests et résultats
- Documentation Groq vérifiée pour le SDK et les limites Free.
- Aucun appel API réel effectué.

## Problèmes rencontrés
- Python était inaccessible lors des vérifications précédentes dans cet environnement.
- La publication GitHub dépend de l’authentification Git.
