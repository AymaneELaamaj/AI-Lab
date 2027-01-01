# Progression — AI Lab 01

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
