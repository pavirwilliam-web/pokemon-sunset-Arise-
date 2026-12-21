# Revue fonctionnelle IA2 — P1.11 et P1.12

**Projet :** Pokémon Sunset Arise  
**Date :** 21 décembre 2026  
**Responsable :** IA2 — P1  
**Portée :** revue documentaire fonctionnelle uniquement

## 1. Résumé exécutif

La revue confirme une couverture générale solide des règles B5 (IA des adversaires) et B7/B8 (Méga-Évolution, Primo-Résurgence et compatibilité des formes). Deux réserves empêchent de proposer une clôture complète : la politique de connaissance de l'équipe du joueur par les profils d'IA avancés, et les données de contenu/ressources nécessaires pour instancier les règles de transformation.

Aucun benchmark, test pratique, test d'animation, import d'assets ou validation de licence n'a été réalisé.

## 2. P1.11 — B5, IA des adversaires

### Points couverts
- actions légales et vérification par les règles normales du combat ;
- notation tactique des attaques et effets ;
- choix de remplaçant, changement volontaire, objets en quantité finie ;
- coordination des actions en combat double ;
- profils configurables, hasard de départage et exigences d'équité ;
- objectif Run & Bun clairement qualifié de cible à démontrer, non de résultat acquis.

### Correction publiée
B5 §8.1 précise la liaison fonctionnelle avec B7 : l'IA peut évaluer la Méga-Évolution comme une décision distincte de l'attaque du tour, seulement lorsque toutes les conditions B7 sont réunies. L'attaque reste sélectionnée et exécutée normalement au même tour ; les limites et règles Z-A ne sont pas importées.

### Réserve P1.11-01 — Informations connues par l'IA
B5 §1.4 autorisait les profils avancés à exploiter les données de l'équipe du joueur (Pokémon, statistiques, attaques, talents), alors que §10 exclut les informations cachées/non révélées. B5 §8.2 encadre désormais cette connaissance comme option non activée par défaut et demande un arbitrage propriétaire sur le renseignement complet préalable ou la seule information observée/révélée.

**Décision requise :** déterminer quelles informations les profils avancés peuvent connaître avant de les rencontrer en combat, et si cette connaissance doit être explicitement attribuée par scénario/scouting.

### Réserves non bloquantes pour la règle générale
Profils des personnages, pondérations et seuils numériques, seuils de soin/changement/objets, sélection précise des attaques sauvages. Ces données dépendent des rencontres et des équipes P3 ou d'une calibration P5/P9.

**Statut proposé :** documenté, mais non clôturé ; la politique d'information et la configuration des profils restent à préciser.

## 3. P1.12 — B7, Primo-Résurgence et B8

### Points couverts
- éligibilité, Gemme Sésame, Méga-Anneau, Méga-Gemmes, exception Rayquaza ;
- une activation Méga par Dresseur et par combat, sans remplacer l'attaque du tour ;
- application immédiate des statistiques, types et talents de la forme ;
- persistance au rappel et retour normal à la fin du combat ou au K.-O. ;
- Primo-Résurgence automatique, objets requis, indépendance du compteur Méga et persistance distincte après K.-O. ;
- coexistence Méga/Primo et remplacement mutuel des météos extrêmes ;
- exclusions explicites des mécaniques Téracristal, Dynamax/Gigamax et de la jauge/durée Z-A.

### Cohérence documentaire
Aucune contradiction bloquante n'a été trouvée entre B7, la spécification Primo et B8 dans le périmètre relu. Le catalogue des formes Z-A est distingué de l'adoption des règles de combat Z-A ; les formes restent des candidates de contenu.

### Réserves P1.12-01 — Données et ressources
Le roster réel, les Méga-Gemmes disponibles, les dispositifs des adversaires, les quêtes/emplacements/récompenses et les autorisations de rencontre dépendent du scénario et du Pokédex du propriétaire. Les audits de sprites n'établissent pas la licence d'utilisation ni la validation artistique finale.

**Décision/entrée requise :** fournir les sources P3 (scénario/Pokédex) et arbitrer les formes réellement disponibles ; les assets doivent ensuite disposer de preuves de provenance/licence.

**Statut proposé :** règles générales documentées et cohérentes ; non clôturé pour les dépendances de contenu, droits et validations.

## 4. Fichiers contrôlés

- `docs/battle/GEN9_ADVENTURE_OPPONENT_AI.md`
- `docs/battle/GEN9_MEGA_EVOLUTION_FUNCTIONAL_SPECIFICATION.md`
- `docs/battle/PRIMAL_REVERSION_FUNCTIONAL_SPECIFICATION.md`
- `docs/battle/FORME_TRANSFORMATION_COMPATIBILITY_MATRIX.md`
- `docs/battle/MEGA_EVOLUTION_OFFICIAL_FORMS_CATALOG.md`
- `docs/battle/MEGA_STONES_AND_PRIMAL_ORBS_CATALOG.md`
- `docs/battle/MEGA_BATTLE_SPRITES_ASSET_AUDIT.md`
- `docs/battle/GEN9_BATTLE_DOCUMENTATION_COMPLETENESS_AUDIT.md`
- `docs/PROJECT_P1_P2_SUBPHASES.md`

## 5. Hors périmètre

Aucun code, POC, benchmark, test pratique, import ou modification d'assets, vérification de licence externe ou validation d'animation n'a été effectué. Aucun roster, équipe, profil de personnage ou paramètre numérique n'a été inventé.


## 7. Harmonisation B5 §1.4 / §8.2 — connaissance de l'équipe du joueur

La revue a identifié une ambiguïté de formulation : l'ancien §1.4 disait que Sunset Arise « adopte » la connaissance de l'équipe complète inspirée de Run & Bun, alors que §8.2 la décrivait comme une option avancée non activée par défaut et soumise au propriétaire.

**Correction documentaire :** B5 §1.4 présente désormais la connaissance complète préalable comme une option proposée, inactive par défaut. En attendant l'arbitrage, l'IA n'utilise que l'état courant et les informations effectivement révélées ou explicitement accessibles. B5 §8.2 et §10 restent la référence sur cette limite.

**Décision propriétaire toujours requise :** autoriser ou refuser la connaissance complète préalable pour certains profils avancés, et préciser si elle doit être gagnée par scénario/scouting ou accordée autrement. Aucun profil ne l'active automatiquement.

Cette harmonisation supprime la contradiction rédactionnelle, mais ne clôt pas P1.11 : la politique d'information reste un choix de conception du propriétaire ; les profils, poids et seuils tactiques restent à définir/calibrer.

## 8. Revue de préparation des ressources — P1.12

La lecture croisée du catalogue Méga et de MEGA_BATTLE_SPRITES_ASSET_AUDIT.md précise l'état réel des ressources :
- Le catalogue de référence compte 93 entrées Z-A / Mega Dimension pour 87 espèces uniques ; le snapshot PokeAPI contient 97 lignes techniques is_mega. Ce sont deux unités différentes, et la ligne Meowstic femelle est identifiée comme doublon technique/non-forme officielle distincte.
- 57 formes techniques disposent de quatre GIF dans le dépôt Showdown local.
- Les 40 autres lignes techniques ont une correspondance EBDX externe de quatre PNG chacune (160 PNG) au commit source audité. Les 160 fichiers ont été contrôlés au niveau de l'intégrité PNG, de la transparence, de la grille et des métadonnées EBDX ; les particularités Pyroar, Golurk, Barbaracle, Absol, Darkrai et Meowstic doivent rester tracées.
- Le runtime EBDX et ses métadonnées ne sont pas directement compatibles avec Sunset Arise. Aucun PNG n'a été importé ; aucune conversion ni validation dans le moteur final n'a eu lieu.
- La présence de fichiers et la déclaration du propriétaire quant aux autorisations ne remplacent pas les preuves écrites et les crédits par artiste/fichier. Les droits des sprites, des effets/sons et de la cinématique sont des périmètres séparés.
- Aucun audit équivalent de sprites Primo ni preuve de disponibilité des assets de cinématique n'a été retrouvé dans le corpus contrôlé.

**Décisions/entrées toujours requises :** roster réel depuis le Pokédex propriétaire ; validation des données officielles manquantes du catalogue ; confirmation traçable des autorisations/attributions pour chaque lot ; stratégie de création/acquisition des animations Primo et de la cinématique Méga.

**Statut P1.12 :** la préparation documentaire et l'inventaire des sprites Méga sont plus avancés que ne le laissait entendre le résumé initial, mais les droits, le roster, les ressources Primo/cinématiques et l'intégration restent non résolus. P1.12 reste ouvert.