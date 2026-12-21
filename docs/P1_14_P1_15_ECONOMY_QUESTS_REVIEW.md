# Revue fonctionnelle IA2 — P1.14 Économie et P1.15 Quêtes

**Projet :** Pokémon Sunset Arise  
**Date :** 21 décembre 2026  
**Responsable :** IA2 — P1  
**Portée :** revue documentaire et réconciliation fonctionnelle

## 1. Résumé

Les règles générales d'économie et de quêtes sont présentes dans la spécification exploration, B2 et B4. Les renvois ont été renforcés pour éviter les contradictions et clarifier les limites. P1.14 et P1.15 restent ouvertes, car plusieurs catalogues, règles commerciales, états de quête et données de campagne manquent ou dépendent du scénario du propriétaire.

## 2. P1.14 — Économie, inventaire et services

### Décisions déjà consignées
- Les Poképièces sont l'unique monnaie.
- Chaque ville possède un marché central proposant des catégories courantes d'objets de capture, de soin et d'exploration.
- Le bazar est distinct et propose des objets tirés aléatoirement d'une liste dédiée.
- Le Mew Caf conserve son circuit d'objets compétitifs ; B4 indique que les six objets Pouvoir y sont vendus.
- Les combats sauvages ne donnent pas de Poképièces ; les combats de dresseurs et les quêtes peuvent en donner.
- Les soins après défaite sont payants si le joueur a suffisamment de Poképièces, gratuits sinon.
- B3 distingue l'utilisation du sac en combat des objets clés, de quête et de progression.

### Réserves
- Catalogue, prix, disponibilité et stocks du marché.
- Règles d'achat/vente, limites, remboursement et renouvellement.
- Liste, fréquence et règles de tirage du bazar.
- Fabrication : les ressources sont évoquées, mais aucune recette, station, condition ou coût n'est spécifié.
- Aucun document Mew Caf dédié n'a été retrouvé dans l'arborescence `docs/` contrôlée ; le détail de ses services/catalogues ne peut donc pas être reconstitué sans source propriétaire.
- Inventaire général hors combat et circulation des objets à consolider.

**Statut proposé :** documenté en principes, non clôturé.

## 3. P1.15 — Quêtes et progression de campagne

### Décisions déjà consignées
- Une quête attribuée apparaît dans un onglet dédié ; le joueur choisit quand la réaliser.
- Les objectifs et conditions sont suivis.
- La validation peut être automatique, par retour au PNJ, ou spécifique à la quête.
- La récompense est attribuée après validation.
- Les quêtes donnent ressources, Poképièces et expérience au protagoniste, pas d'EXP directe aux Pokémon.
- Les états débloqué/en cours/terminé sont conservés dans l'état de campagne.
- La progression du protagoniste est distincte de la progression des Pokémon.

### Réserves
- Types d'objectifs et règles de progression/agrégation.
- Échec, abandon, répétition, expiration, suspension, objectifs cachés.
- Prérequis, chaînes de quêtes et nombre de quêtes simultanées.
- Seuils d'expérience et déblocages des niveaux du protagoniste.
- Services équipe/PC et règles de gestion Pokémon hors capture.
- Identités, dialogues, déclencheurs, récompenses et conséquences du scénario réel.

**Statut proposé :** partiellement documenté, non clôturé.

## 4. Fichiers contrôlés et mis à jour

- `docs/EXPLORATION_AND_OVERWORLD_SYSTEMS_SPECIFICATION.md`
- `docs/GENERAL_SYSTEMS_DOCUMENTATION_COMPLETENESS_AUDIT.md`
- `docs/PROJECT_P1_P2_SUBPHASES.md`
- `docs/battle/GEN9_ADVENTURE_REWARDS_AND_PROGRESSION.md`
- `docs/battle/GEN9_ADVENTURE_BATTLE_FLOW_AND_SAVE_STATE.md`
- `docs/battle/GEN9_ADVENTURE_BAG_AND_BATTLE_ITEM_USE.md`
- `docs/architecture/ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md`

## 5. Décisions et entrées attendues du propriétaire

1. Fournir ou désigner la documentation source du Mew Caf.
2. Confirmer si la fabrication est une mécanique jouable ou seulement un circuit d'obtention de ressources.
3. Arbitrer les règles commerciales qui ne sont pas déjà définies (vente, stocks, renouvellement, limites).
4. Fournir le scénario pour extraire les chaînes de quêtes, PNJ, conditions, dialogues et récompenses.
5. Définir les règles de cycle de vie de quête qui ne peuvent pas être déduites des décisions existantes.

## 6. Hors périmètre

Aucun prix, catalogue, recette, service Mew Caf, PNJ, dialogue, quête, récompense concrète ou règle de cycle de vie supplémentaire n'a été inventé. Aucun développement, test pratique, intégration ou choix technique n'a été effectué.
