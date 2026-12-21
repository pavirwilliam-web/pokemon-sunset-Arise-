# Pokémon Sunset Arise

Projet de fangame Pokémon indépendant de l'ancien projet Toryguite.

## Objectif

Préparer une aventure Pokémon classique jouable d'abord dans un navigateur, avec priorité à l'usage mobile, puis une application Android. Une version Windows reste optionnelle. La région, les cartes, le scénario, les personnages, les dialogues, les événements, les quêtes, l'exploration, les combats, les captures, la progression, les arènes et la Ligue sont définis dans les documents fonctionnels du projet.

Le dépôt est public. Les documents doivent distinguer les besoins établis, les propositions, les choix provisoires, les décisions du propriétaire, les éléments intégrés et les éléments réellement testés.

## Gouvernance actuelle

Le projet comporte exactement deux contributeurs IA internes :

- **ChatGPT — P2 :** architecture logique, contrats techniques, modèles de données, persistance, identité, synchronisation, sécurité, services et cohérence technique.
- **Lia numéro deux — P1 :** documentation fonctionnelle, règles du jeu, systèmes Pokémon, progression, économie, quêtes et cohérence fonctionnelle.

Le propriétaire conserve les décisions créatives, les arbitrages finaux et les autorisations explicites (« GO »).

**Il n'existe pas d'IA numéro un dans l'organisation actuelle.** Les fichiers racine AI_1_DIRECTOR_BRIEF.md et AI_2_DEVELOPER_INSTRUCTIONS.md décrivent une organisation historique et ne doivent pas être utilisés comme consignes actives. Voir docs/coordination/DUAL_AI_WORKING_AGREEMENT.md.

## Où commencer — sources de vérité

Lire dans cet ordre :

1. docs/PROJECT_MASTER_ROADMAP_AND_STATUS.md — source unique de l'état global et des phases P0–P12.
2. docs/PROJECT_P1_P2_SUBPHASES.md — détail des sous-étapes P1/P2 et de leurs critères.
3. docs/coordination/DUAL_AI_WORKING_AGREEMENT.md — responsabilités et méthode des deux IA.
4. docs/architecture/ARCHITECTURE_DECISION_REGISTER.md — décisions, orientations provisoires et arbitrages techniques.
5. docs/coordination/EXTERNAL_AI_TECHNICAL_AUDIT_BRIEF.md — dossier de contexte pour audit externe.
6. docs/audits/EXTERNAL_AUDIT_2026-12-21_REVIEW_AND_ACTION_REGISTER.md — constats de l'audit externe, contradictions à résoudre et solutions à vérifier.
7. Les spécifications fonctionnelles P1 et les contrats techniques P2 référencés par les deux registres.
8. docs/scenario/README.md — bible du scénario fournie par le propriétaire et registre des décisions narratives à arbitrer.

Les anciens rapports d'inventaire et d'audit moteur restent consultables comme sources historiques ou comparatives ; leur date et leur périmètre doivent être vérifiés avant de les traiter comme l'état actuel.

## État du projet

L'état officiel est tenu exclusivement dans docs/PROJECT_MASTER_ROADMAP_AND_STATUS.md et son registre détaillé P1/P2. Le projet reste en préparation documentaire et architecturale tant que ces documents n'annoncent pas explicitement le passage à une phase ultérieure.

**Aucun moteur définitif n'est adopté.** GDevelop, Nakama et Pokémon Showdown sont une référence technique provisoire documentée, non validée en pratique. DreamMist est un candidat de réutilisation à évaluer, pas un socle définitivement choisi.

La présence d'une spécification, d'un audit ou d'un contrat dans le dépôt ne signifie pas que le système est implémenté, intégré, exécuté ou testé.

## Autorisations

Aucun POC, test sur appareil, intégration, développement de jeu, déploiement, achat ou import de ressources n'est autorisé par la seule présence d'une proposition documentaire. Ces actions nécessitent le GO explicite du propriétaire dans le périmètre correspondant.

Aucune modification de l'ancien projet Toryguite depuis ce dépôt.