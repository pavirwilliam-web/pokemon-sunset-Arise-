# P1.17 — Audit consolidé de cohérence fonctionnelle

**Projet :** Pokémon Sunset Arise  
**Responsable :** IA2 — P1  
**Date du snapshot :** 21 décembre 2026  
**Version :** 0.1 — audit initial, non clôturé  
**Référence du statut :** `docs/PROJECT_P1_P2_SUBPHASES.md`

## 1. Verdict

**STATUT : EN COURS — NON CLÔTURÉ**

La documentation fonctionnelle P1 couvre les principales règles générales d'exploration, de combat, de capture, de progression et de transformation. Les revues et corrections récentes ont amélioré les liens entre systèmes, mais plusieurs sous-étapes restent incomplètes ou dépendent d'arbitrages et de sources du propriétaire.

Le décompte officiel reste **9/17 sous-étapes clôturées au niveau documentaire**. Ce nombre ne représente ni un pourcentage de développement, ni une validation pratique.

## 2. État consolidé P1.01–P1.17

| ID | État courant | Preuve principale / réserve |
|---|---|---|
| P1.01 | Terminé | Inventaire initial et index fonctionnel existants ; mises à jour ultérieures sans remise à zéro. |
| P1.02 | Terminé | `EXPLORATION_AND_OVERWORLD_SYSTEMS_SPECIFICATION.md` ; détails dépendants du moteur reportés à P2/P4/P5. |
| P1.03 | Terminé au niveau des règles générales | Audit de complétude §11.1 ; fréquences, zones et affectations par espèce restent des données P3. |
| P1.04 | Revue documentaire approfondie + extraction initiale, non clôturé | Spécification §§5.1–5.3, brief et `P1_04_SCENARIO_INTERACTION_EXTRACTION.md` : six familles, huit arbitrages A–H, neuf cas d'acceptation et huit interactions concrètes sourcées depuis la bible intégrée (Watson, échoppes, Cynthia, soigneur, Dominants, Mewcaf, Coliseum). Les règles générales restent à arbitrer ; la séquence retour/parler à Watson vs lettre à Mewcaf est à réconcilier. |
| P1.05 | Terminé au niveau des règles générales | B2/B6 réconciliés ; audit §11.3. Données régionales et tests restent P3/P5/P9. |
| P1.06 | Terminé pour les règles générales | B1 couvre les formats et règles de rencontre ; équipes et configurations concrètes restent P3. |
| P1.07 | Terminé au niveau documentaire général | Corpus Gen 9 et audit de complétude B1–B8 ; conformité d'exécution réservée aux validations ultérieures. |
| P1.08 | Terminé pour le flux fonctionnel général | B2 décrit les cycles et issues de combat ; données et tests restent P3/P5/P9. |
| P1.09 | Terminé pour les règles d'utilisation | B3 décrit les actions d'objet, restrictions et consommations ; sélection finale du catalogue/prix en P3/P1.14. |
| P1.10 | En cours | B4 §§2.2.1–2.2.3 : principe de distribution établi ; matrice de cas limites, vecteurs arithmétiques et séquence multi-K.-O. présents. La distinction P1-10-E entre absence de participation rétroactive et part de réserve éventuellement due à un Pokémon déjà membre/admissible au moment du K.-O. est explicitée comme proposition non approuvée. Quatre arbitrages numériques (arrondi/reliquat, s = 1, cas K.-O. sans auteur ou simultané, niveau 100) et P1-10-E restent ouverts ; P2.10 demeure cohérent sur le principe, sans modification de contrat. |
| P1.11 | Documenté, non clôturé — parcours décisionnel, branches doubles et analyse dégâts/critiques/multi-coups approfondis, arbitrage partiel | B5 §§1–11 et matrice B5_RUN_AND_BUN_FUNCTIONAL_COVERAGE_MATRIX.md §§1–11.11 : pipeline légal/filtre/scoring/sélection ; scoring offensif/spécial ; couples move-cible et synergies partenaire en double ; séparation calcul de dégâts, test K.-O., meilleur dégât et score ; branches critiques high-crit/Focus Energy documentées. Le guide 1.07 donne le tirage meilleur dégât +6/~80 % ou +8/~20 % et le bonus K.-O. distinct, mais ne définit pas la formule, l'ordre/corrélation RNG ni l'inclusion des critiques dans le K.-O. Les multi-coups ne disposent pas de règle explicite ; TODO du calculateur communautaire = lacune secondaire, pas preuve runtime. Switch volontaire double reste SOURCE_CONFLICT ; égalités multi-cibles/scheduler sans oracle. P1-11-A APPROVED_WITH_SCOPE pour le seul profil fidèle ; P1-11-B et B5-DEC-01..09 ouverts ; contenu CONTENT_PENDING ; aucun benchmark/test moteur. |
| P1.12 | Inventaire assets enrichi, non clôturé | B7 §9.1, catalogue objets §6.1 et audit sprites §11 : 93 entrées Z-A / 87 espèces vs 97 lignes techniques ; 57 × 4 GIF Showdown présents, 40 × 4 PNG EBDX externes contrôlés, 4 GIF pour chacune des 2 formes Primo. Icônes Méga : 47/92 historiques présentes, 45 Z-A absentes en normal/contour ; icônes des deux Orbes présentes. Aucun import EBDX ni cinématique dédiée. Droits/crédits, roster propriétaire, audit visuel/technique Primo, icônes manquantes et intégration restent ouverts. |
| P1.13 | Terminé au niveau des règles générales | B8 et matrice de compatibilité ; contenu final du Pokédex, assets et tests restent P3/P5/P9. |
| P1.14 | Documenté en principes, non clôturé | Marché, bazar et économie réconciliés B2/B3/B4 ; seule la vente des six objets Pouvoir est précisément attestée pour le Mew Caf ; catalogue/prix/stock, vente, fabrication et autres services Mew Caf restent sans source. |
| P1.15 | Partiellement documenté | Journal, objectifs, validation, récompenses et persistance réconciliés ; B4 fixe le niveau de Dresseur 1–5, mais ses seuils/récompenses/déblocages, le cycle de vie complet des quêtes et les données scénario restent ouverts. |
| P1.16 | Extraction documentaire partiellement possible — contenu incomplet | La bible propriétaire de 60 pages est désormais intégrée dans `docs/scenario/FAN_GAME_SCENARIO_BIBLE.md` et peut être extraite sans réécriture ; checklist mise à jour. Le Pokédex régional et les catalogues détaillés (équipes, rencontres, cartes, objets, etc.) restent absents. |
| P1.17 | En cours | Le présent audit constitue le premier snapshot consolidé ; les écarts doivent être résolus ou attribués avant clôture. |

## 3. Contrôles de cohérence inter-systèmes

### 3.1 Exploration, rencontres et capture — P1.02 à P1.05
- P1.04 : la note de décision détaille les huit arbitrages A–H, les options et impacts, une matrice par famille, neuf cas d'acceptation et les critères de clôture ; l'extraction initiale des interactions concrètes de la bible est dans `P1_04_SCENARIO_INTERACTION_EXTRACTION.md`. Aucun comportement général n'est approuvé implicitement.
- P1.04 distingue dialogue, service, objet/décor, passage, obstacle/capacité et rencontre spéciale ; huit interactions de contenu sont désormais extraites avec leurs preuves et champs manquants. La disponibilité, le déclencheur, les effets, la répétition et la persistance restent à compléter selon les sources et arbitrages.
- Les règles générales de priorité, sélection, activation, répétition, annulation et persistance restent explicitement ouvertes ; aucune règle n'est déduite de la seule référence Gen V.
- Les interactions concrètes avec les Pokémon visibles sont distinguées des rencontres en hautes herbes.
- B2 décrit les déclencheurs et restrictions ; B6 porte les formules de capture.
- La contradiction B2/B6 sur les formules de capture a été corrigée : B2 renvoie désormais à B6.
- Le stockage d'une capture rejoint l'équipe si une place existe, sinon le PC ; le remplacement choisi par le joueur envoie l'ancien membre au PC.
- Réserve : règles génériques d'interaction PNJ/objets et contenus régionaux encore manquants.

### 3.2 Combat, objets et progression — P1.06 à P1.10
- P1.10 distingue le principe Multi Exp établi des détails arithmétiques proposés : enveloppe `floor(0,60 × X)`, division entière et reliquat non distribué ne sont pas approuvés avant arbitrage propriétaire. B4 clarifie aussi P1-10-E : la participation et l'admissibilité à la réserve sont évaluées séparément au moment du K.-O. ; cette règle temporelle reste une proposition à confirmer.
- Les cas participants remplacés, participants K.-O., réservistes, niveau 100 et K.-O. sans auteur identifiable sont explicitement recensés dans B4 §§2.2.1–2.2.2 ; le contrat P2.10 ne fixe pas de politique de reliquat et reste aligné sur cette réserve.
- B1 fixe les formats et restrictions de rencontre.
- B2 fixe le flux, les issues, les récompenses personnalisées et la persistance.
- B3 fixe les objets utilisables pendant le combat et renvoie les objets de progression/hors combat vers l'inventaire général.
- B4 fixe EXP, EV, récompenses et progression du protagoniste ; les quêtes n'accordent pas directement d'EXP aux Pokémon.
- Réserve critique : la règle Multi Exp personnalisée est partiellement spécifiée ; les arrondis, reliquats et cas limites sont une proposition en attente d'approbation. P2.10 renvoie à B4 : toute décision propriétaire doit être répercutée de manière coordonnée.

### 3.3 IA adverse et transformations — P1.11 à P1.13
- P1.11 : P1-11-A est maintenant APPROVED_WITH_SCOPE pour le seul profil fidèle documentaire, conformément à B5 §1.4, au brief §15 et au registre propriétaire. P1-11-B et les neuf arbitrages de scoring restent ouverts.
- B5 exige des actions légales et une IA qui ne reçoit pas de bonus cachés.
- B5 renvoie désormais à B7 pour la décision Méga adverse, sans consommer l'attaque du tour.
- B7, la Primo-Résurgence et B8 distinguent les limites d'activation et la persistance après K.-O. ; aucune contradiction bloquante n'a été identifiée dans le périmètre relu.
- Réserves : niveau d'information de l'IA avancée à arbitrer ; profils concrets et roster final à fournir ; ressources et droits non validés.

### 3.4 Économie, quêtes et campagne — P1.14 à P1.16
- Les Poképièces constituent l'unique monnaie ; B2/B4 distinguent les sources de revenus et les coûts de soin après défaite.
- Le marché central, le bazar et le Mew Caf sont des circuits distincts. Seule la vente des six objets Pouvoir est précisément attestée pour le Mew Caf dans B4 ; aucun autre service/catalogue n'est présumé.
- Les quêtes sont journalisées, suivies et validées selon leur type ; les récompenses de quête incluent l'expérience du protagoniste et pas l'EXP directe des Pokémon.
- B2 et le modèle P2 identifient la conservation des quêtes dans l'état de campagne/profil.
- Réserves : catalogues commerciaux, règles de cycle de vie des quêtes et scénario/Pokédex manquants.

## 4. Registre des écarts et décisions ouvertes

| ID | Sujet | Impact | Responsable / entrée nécessaire | Condition de résolution |
|---|---|---|---|---|
| P1-INT-01 | Interactions génériques P1.04 | Les interactions PNJ/objets ne sont pas assez déterministes | IA2 + propriétaire pour les règles non présentes dans le scénario | Définir le contrat d'interaction général et sa hiérarchie de priorité (global/famille/scénario/invariants) à partir des règles approuvées ; ne pas inventer dialogues/PNJ |
| P1-INT-02 | Multi Exp P1.10 / P2.10 | Risque de divergence entre règle de récompense et contrat d'autorité de combat | Propriétaire pour les arbitrages B4 ; ChatGPT/P2 pour réconciliation contractuelle | Approuver ou remplacer la proposition B4 et reporter le résultat en P2.10 |
| P1-INT-03 | Scouting additionnel P1.11 | Étendue des données supplémentaires accessible à chaque profil non encore définie | Propriétaire | P1-11-A est résolue avec portée ; arbitrer P1-11-B (champs, source/événement, durée et portée) sans étendre l'accès du profil inspiré par défaut |
| P1-INT-04 | Roster Méga/Primo P1.12 | Impossible de déterminer les formes jouables sans Pokédex final | Propriétaire | Fournir le Pokédex régional et décider les formes retenues ; P1.13 (compatibilité générale des transformations/formes) est clôturée au niveau documentaire et ne doit pas être rouverte pour ce seul manque de données de roster. |
| P1-INT-05 | Économie, commerces et inventaire P1.14 | Catalogue/prix/stocks, ventes, règles du bazar, fabrication, détails Mew Caf et inventaire hors combat incomplets | Propriétaire | Répondre aux arbitrages A–F du brief P1.14 ou fournir les sources ; conserver les invariants monnaie unique et soins après défaite B2 |
| P1-INT-06 | Cycle de vie et sémantique des quêtes P1.15 | Agrégation des objectifs, états d'échec/abandon, répétition/expiration, prérequis, simultanéité et progression du protagoniste incomplets | Propriétaire/scénario | Répondre aux arbitrages A–G du brief P1.15 ou fournir les sources ; extraire les quêtes réelles sans réécrire le scénario |
| P1-INT-07 | Pokédex régional et catalogues détaillés P1.16 | L'extraction des données absentes reste bloquée, mais la bible narrative est disponible | Propriétaire | Exploiter la transcription intégrée pour les éléments explicites ; fournir le Pokédex régional, les équipes, rencontres et autres catalogues ; suivre `P1_16_SCENARIO_POKEDEX_EXTRACTION_CHECKLIST.md` |
| P1-INT-08 | Provenance/licences des assets Méga et contenu P3 | L'existence d'un asset ne prouve pas le droit de redistribution | Propriétaire / responsables de provenance P3 | Joindre preuves d'autorisation/licence et crédits à chaque lot ; distinguer les lots Showdown, EBDX, effets/sons et cinématique |

## 4.1 Registre consolidé des arbitrages propriétaire

Les décisions en attente sont détaillées dans P1_OWNER_DECISION_REGISTER.md : P1.04 interactions, P1.10 Multi Exp, P1.11 informations accessibles à l'IA, P1.12 roster et droits des assets, P1.14 économie/Mew Caf, P1.15 cycle des quêtes/progression et les sources attendues pour P1.16. Ce registre sépare les règles établies des propositions non approuvées ; l'absence de réponse ne vaut pas accord.

## 4.2 Revue croisée P1.10 / P2.10 — Multi Exp

La revue P1_10_MULTI_EXP_P2_10_CROSS_REVIEW.md confirme l'alignement documentaire des invariants B4 avec le contrat P2.10, sans modification P2. B4 §2.2.1 explicite maintenant P1-10-E comme proposition : l'absence d'EXP individuelle rétroactive après un K.-O. est distincte d'une part de réserve possible pour un membre de l'équipe déjà admissible à cet instant ; un membre ajouté après le K.-O. est exclu du calcul correspondant. Cette proposition attend l'approbation du propriétaire. P1.10 reste ouverte.

## 5. Dépendances et règles de non-régression

- Toute modification de B4 Multi Exp doit être coordonnée avec le contrat P2.10 ; aucune règle de gameplay ne doit être modifiée silencieusement par P2.
- Les données du Pokédex régional et du scénario restent la source de vérité pour les espèces, personnages, lieux, équipes, quêtes, rencontres et événements.
- Le snapshot PokéAPI est générique et ne remplace pas le Pokédex du propriétaire.
- Les catalogues officiels Méga ne signifient pas que toutes les formes sont jouables.
- Les audits d'assets n'établissent pas à eux seuls la licence, la qualité artistique finale ou la compatibilité runtime.
- Ne pas rouvrir P1.01, P1.02, P1.06–P1.09 ou P1.13 sans preuve d'un défaut substantiel.

## 6. Critères de sortie P1.17

L'audit final ne pourra être clôturé que lorsque :
1. chaque sous-étape P1.01–P1.17 possède un statut et une preuve vérifiables ;
2. les contradictions fonctionnelles connues sont corrigées ou explicitement arbitrées ;
3. les règles approuvées sont distinguées des propositions et paramètres ouverts ;
4. les liens entre exploration, rencontres, combats, capture, objets, progression, économie, quêtes et transformations sont cohérents ;
5. les entrées propriétaire nécessaires sont reçues ou leurs dépendances sont formellement acceptées pour une phase ultérieure ;
6. les références centrales et l'index sont à jour ;
7. aucune validation documentaire n'est présentée comme test pratique, implémentation ou validation d'assets.

**État actuel :** plusieurs critères ne sont pas encore satisfaits. P1.17 reste donc ouvert.

## 7. Limites de la présente revue

Cette consolidation est documentaire. Aucun code, POC, benchmark, test pratique, intégration, déploiement ou validation sur appareil n'a été effectué. Les sources absentes n'ont pas été reconstituées par recherche externe ou supposition. Le présent audit est un état de travail, pas une approbation finale du propriétaire.


### Mise à jour P1.12 — préparation des ressources
Le contrôle du catalogue et de MEGA_BATTLE_SPRITES_ASSET_AUDIT.md établit une couverture technique des sprites Méga et Primo plus précise : 57 formes Méga × 4 GIF Showdown, 40 lignes techniques × 4 PNG EBDX externes contrôlés, et 4 GIF présents pour chacune des formes Kyogre-Primo/Groudon-Primo. Les icônes des deux Orbes sont présentes ; sur 92 Méga-Gemmes, 47 icônes historiques sont présentes et 45 icônes Z-A manquent en versions normale/contour. Ce constat ne vaut ni autorisation juridique ni intégration. Aucun asset de cinématique dédié n'a été identifié ; l'audit technique/visuel des sprites Primo reste à faire. P1.12 reste ouvert.


### Mise à jour P1.14–P1.15 — précisions de source
Le Mew Caf ne doit pas être décrit comme disposant d'une documentation dédiée confirmée : seule la vente des six objets Pouvoir est précisément attestée par B4 dans le corpus contrôlé. Pour le protagoniste, le plafond de cinq niveaux est déjà fixé ; les seuils, récompenses et déblocages restent ouverts.


### Mise à jour P1.16 — distinction scénario existant / copie à intégrer

CHARTER.md et GLOBAL_INVENTORY_AND_ROADMAP.md confirment que le scénario principal est déjà préparé par le propriétaire et ne doit pas être réécrit. L'absence constatée dans GitHub concerne la copie de référence et ses annexes, pas l'existence du scénario côté propriétaire. Le Pokédex régional reste une source distincte à fournir ou désigner. La checklist P1.16 a été corrigée pour refléter cette distinction.


### Clarification de dépendance P1.12 / P1.13

Le roster propriétaire des formes Méga/Primo relève de P1.12. P1.13 couvre la compatibilité fonctionnelle générale des transformations et des formes ; cette sous-étape est déjà clôturée au niveau documentaire. L'absence du Pokédex régional laisse les données concrètes et la couverture du roster en attente, mais ne constitue pas à elle seule une lacune des règles générales P1.13. Ne rouvrir P1.13 que si une contradiction de compatibilité ou une nouvelle règle propriétaire est identifiée.


### P1.10 — complément des vecteurs Multi Exp

B4 §2.2.3 ajoute une table conditionnelle couvrant 1 à 5 réservistes pour X=1 000 et X=4 339, ainsi qu'une séquence illustrative sur deux K.-O. qui montre la réévaluation des réservistes à chaque K.-O. Les résultats restent conditionnels à l'approbation de floor, du reliquat et de s = 1 ; aucun résultat n'est présenté comme règle approuvée ou test moteur.


### Mise à jour P1.11 — harmonisation de B5 §8.2 avec le fixture d'observation

La vérification du fixture P2 `BA-FX-B5-OBSERVATION-DEFAULT-01` a mis au jour une phrase obsolète dans B5 §8.2. Elle a été remplacée pour confirmer que la connaissance complète préalable de l'équipe est inactive par défaut et nécessite un scouting explicitement autorisé par le propriétaire. Le fixture V1.2 est cohérent avec cette frontière par défaut, mais son manifeste cite l'ancien blob SHA B5 : le responsable P2 doit le rafraîchir après cette correction. P1.11 reste ouverte pour l'arbitrage de la politique avancée et les paramètres de profils.


### Revue P1/P2 des fixtures de transformation V1.3

Les fixtures P2 V1.3 B7/B8 ont été comparées aux spécifications fonctionnelles et à leurs blob SHA courants. Les cas Rayquaza, limite Méga par Dresseur, déclenchements Primo, coexistence, Floette Éternelle/Floette ordinaire, Zygarde Forme Parfaite et choix Charizard X/Y correspondent aux règles documentées. Les fixtures ne confondent pas compatibilité mécanique et disponibilité régionale/licence d'asset. Aucun écart matériel relevé ; P1.13 reste clôturée, P1.12 reste ouverte pour le contenu/les droits/les assets. Aucun test exécuté.


### Mise à jour P1.04 — hiérarchie des règles d'interaction

La revue croisée a isolé un arbitrage supplémentaire P1-04-H : la documentation permet des exceptions par famille et par scénario, sans fixer leur priorité relative face à la règle globale. Le brief et le registre propriétaire demandent maintenant une hiérarchie explicite. La hiérarchie candidate (invariant approuvé, exception explicite d'interaction, règle de famille, règle globale) reste une proposition non approuvée. B2 §1.4 demeure l'invariant de référence pour l'interaction directe avec un Dominant. P1.04 reste ouvert.


### Mise à jour P1.15 — brief du cycle de vie des quêtes

Le brief `P1_15_QUEST_LIFECYCLE_DECISION_BRIEF.md` a été publié. Il sépare les règles confirmées (journal, choix du moment, suivi des objectifs, modes de validation, récompense après validation, EXP protagoniste, niveaux 1–5, persistance des états débloqué/en cours/terminé) des inconnues et demandes au propriétaire. Sept arbitrages A–G et neuf cas fonctionnels futurs sont documentés. P1.15 reste ouverte ; aucune quête ou règle de cycle de vie n'a été inventée.


### Mise à jour P1.14 — brief économie et commerces

Le brief `P1_14_ECONOMY_AND_COMMERCE_DECISION_BRIEF.md` a été publié. Il sépare les invariants déjà établis (Poképièces uniques, revenus, soins après défaite, marché central par ville, bazar aléatoire distinct, Mew Caf et six objets Pouvoir) des lacunes sur catalogues, prix, stocks, crafting et inventaire hors combat. Six arbitrages A–F et neuf cas fonctionnels futurs sont documentés. P1.14 reste ouverte.


### Mise à jour P1.04 / P1.11 / P1.16 — disponibilité des sources et décisions — 22 décembre 2026

La bible propriétaire de 60 pages est désormais intégrée au dépôt. P1.04 dispose d'une extraction initiale de huit interactions concrètes dans `P1_04_SCENARIO_INTERACTION_EXTRACTION.md` ; les arbitrages généraux A–H restent ouverts et une séquence du Coliseum doit être clarifiée. Pour P1.11, P1-11-A est APPROVED_WITH_SCOPE pour le seul profil fidèle documentaire ; P1-11-B et B5-DEC-01..09 restent ouverts. Pour P1.16, l'extraction des passages transcrits peut commencer, mais le Pokédex régional et les catalogues détaillés restent à fournir. Aucun test moteur, benchmark ou validation pratique n'est revendiqué.


### Mise à jour P1.10 — clarification de la chronologie Multi Exp — 22 décembre 2026

B4 §2.2.1 et le registre propriétaire rendent désormais explicite la distinction P1-10-E entre (a) l'absence de participation rétroactive à un K.-O. et (b) l'éventuelle part de réserve due à un Pokémon qui était déjà membre de l'équipe et admissible à l'instant de ce K.-O. Un Pokémon ajouté après le K.-O. est exclu du calcul de réserve correspondant. Cette règle reste une proposition non approuvée. Les quatre arbitrages numériques et P1-10-E restent ouverts ; aucun contrat P2 n'a été modifié et aucun test moteur n'a été exécuté.


### Mise à jour P1.11 — parcours fonctionnel et calculs Run & Bun — 22 décembre 2026

La matrice B5 §§11.1–11.6 formalise désormais le parcours de décision décrit par le guide publié : instantané d'information, énumération des actions/cibles, légalité et filtre d'inutilité, calculs offensifs, branches spéciales/non offensives, sélection du maximum et égalités, switch volontaire distinct, puis remplacement Post-KO distinct. Des exemples vérifiables exposent notamment +9/+11 pour un K.-O. lent, +12/+14 pour un K.-O. rapide, Relic Song à +13 sur K.-O. lent (bonus spécial additif), Rollout à +7 et Fell Stinger à score total spécial.

Le barème Post-KO a été recoupé avec plusieurs transcriptions communautaires ; ces sources ne sont pas le runtime original. Les limites sont conservées : ordre et indépendance des tirages RNG non prouvés, guide explicitement non exhaustif, absence de code source original, applicabilité move par move bloquée par le roster et les movesets absents. B5-DEC-01..09 et P1-11-B restent ouverts ; P1-11-A demeure APPROVED_WITH_SCOPE. Aucun fichier P2 n'a été modifié, aucun benchmark ni test moteur n'a été exécuté.


### Mise à jour P1.11 — divergences entre transcriptions Run & Bun — 22 décembre 2026

La matrice §11.7 compare précisément les deux copies Scribd du guide attribué à Croven : (1) périmètre du switch volontaire en combat double et bug signalé ; (2) Memento séparé avec un barème propre dans une copie, regroupé avec Explosion dans l'autre ; (3) conditions et bonus de la branche Poison, avec divergence sur Venoshock ; (4) Zap Cannon présent dans une liste de paralysie mais absent de l'autre. Les deux copies sont traitées comme des transcriptions d'une même source, non comme des preuves indépendantes. Aucune fusion, sélection arbitraire ou adoption de valeur n'est faite. B5-DEC-01..09 et P1-11-B restent ouverts.


### Mise à jour P1.11 — extraction détaillée des branches non offensives — 22 décembre 2026

La matrice B5 §11.8 documente les conditions, scores et distributions des branches non offensives au-delà du résumé fonctionnel initial : hazards et couches, Protect/King's Shield, Tailwind/Trick Room, Fake Out, Helping Hand/Follow Me, Coaching, Fling/Role Play, attaques affectant le partenaire, Imprison/Baton Pass, terrains, écrans, Substitute, statuts, Trick/Switcheroo, Taunt/Encore, Counter/Mirror Coat, Destiny Bond, sacrifices, setup offensif/défensif, Contrary et récupération.

Le prédicat « Should AI Recover » est désormais restitué comme un arbre distinct du score du move : rendements projetés 50 % / ~67 % / 100 %, blocage Toxic et dégâts égaux ou supérieurs au soin, branches selon vitesse et seuils stricts sous 40/50/66/70 %, puis scores Recover/Rest et refus à PV max ou à partir de 85 %. Les valeurs exactes aux frontières restent sans oracle.

La relecture complète confirme aussi que la synthèse antérieure de Will-O-Wisp mentionnait une pénalité -1 à 50 % qui n'est pas présente dans les passages détaillés des deux transcriptions relues ; cette pénalité n'est donc plus présentée comme SOURCE_VERIFIED. La réduction de couche documentée pour Spikes/Toxic Spikes n'est pas étendue à Stealth Rock. Les écarts de couverture setup défensif et Final Gambit entre copies sont consignés sans prétendre à une contradiction de valeur si l'autre copie omet simplement la branche.

Les deux transcriptions restent un guide communautaire non exhaustif, attribué à Croven, et non le code runtime. B5-DEC-01..09 et P1-11-B restent ouverts ; P1-11-A conserve sa portée approuvée. Le contenu Sunset Arise ne permet toujours pas de confirmer les movesets/talents/objets/formes. Aucun fichier P2, code, fixture exécutable, benchmark ou test moteur n'a été modifié/exécuté.


### Mise à jour P1.11 — branches offensives et sémantique des couches — 22 décembre 2026

La matrice B5 §11.9 complète les branches offensives insuffisamment explicites : bonus des quatre talents de snowball nommés après K.-O., bonus critique probabiliste, attaques prioritaires sous menace, attaques de piégeage, baisses de Vitesse/Attaque/Attaque Spéciale, Acid Spray, Meteor Beam, Fake Out, Focus Energy/Laser Focus et Sucker Punch. Elle précise les préconditions et la sémantique des scores.

Le contrôle anti-double-addition distingue désormais les bonus additifs, totaux spéciaux, remplacements du scoring standard, moves exclus du jet standard mais évalués par branche propre et scores dissuasifs. Cette distinction est particulièrement importante pour Acid Spray (+6 additif), trapping (+6/+8 propre sans doublon), Fell Stinger (total spécial) et les branches de réduction de statistiques (barème spécialisé lorsque le move n'est pas le meilleur dégât).

Les lacunes de source restent ouvertes pour les multi-coups, critiques, définitions exhaustives high-crit/trapping, priorités effectives, dégâts variables/arrondis, effets différés et ordre/corrélation RNG. Le calculateur communautaire reste une reconstruction secondaire avec ses propres TODO, pas une preuve runtime.

Brief P1.11 §19 et suivi des sous-phases actualisés. Aucun fichier P2 modifié ; aucun code, fixture exécutable, benchmark ou test moteur créé/exécuté.


### Addendum P1.11 — doubles et évaluation des cibles (22 décembre 2026)

La matrice B5 §11.10 et le brief P1.11 §20 consignent désormais les branches doubles extraites des transcriptions Run & Bun 1.07. L'IA évalue les couples move-cible puis retient le score maximal ; les bonus spread documentés sont limités à des familles de baisse de statistiques. La copie 904097426 ajoute des ajustements Earthquake/Magnitude selon l'exposition du partenaire, des synergies Weakness Policy (Shadow Sneak/Aqua Jet/Ice Shard et Fling), Role Play et une portée « single battles only » pour le switch volontaire, avec exception double rare. La copie 704690038 ne reprend pas tous ces détails : les différences de couverture et la divergence de switch restent explicites, sans fusion ni adoption arbitraire.

Contrôle de cohérence : les modificateurs visant le partenaire allié sont séparés du score contre la cible adverse ; ils ne définissent pas l'ordre de résolution du scheduler. L'égalité entre plusieurs couples move-cible, la simultanéité des choix alliés, le timing des effets d'objet et la compatibilité Gen 9 restent sans oracle. B5-DEC-01..09 et P1-11-B restent ouverts ; P1-11-A conserve sa portée approuvée. Aucune donnée de roster Sunset Arise n'est inférée. Aucun fichier P2 modifié, aucun test/fixture/benchmark/runtime exécuté.


### Addendum P1.11 — dégâts, critiques et multi-coups (22 décembre 2026)

La matrice B5 §11.11 et le brief §21 distinguent maintenant le tirage de dégâts, le classement du meilleur dégât, le test K.-O. et les couches de score. Le guide 1.07 confirme la distribution +6/~80 % ou +8/~20 % pour le meilleur dégât, les bonus K.-O. séparés, le bonus probabiliste high-crit super efficace (+1 à 50 %) et Focus Energy/Laser Focus (+7 avec synergie, sinon +6). Il ne démontre pas si les critiques interviennent dans le calcul du meilleur dégât ou du K.-O.

Le README de rnb-calc-ultimate reconnaît des lacunes de sa reconstruction sur Pin Missile et autres multi-coups, sur le traitement des critiques dans l'IA et sur Triple Axel/Triple Kick. Ces TODO sont une preuve de limite de l'outil secondaire, non une preuve du runtime original. Aucune règle de nombre de coups, d'arrondi, de critique par coup ou de corrélation RNG n'est inventée. Aucun fichier P2 modifié ; aucun code/fixture/benchmark/test moteur.


### Addendum P1.11 — priorité, menace de K.-O. et protection (22 décembre 2026)

La matrice B5 §11.12 et le brief §22 séparent deux prédicats de priorité : le bonus K.-O. générique +6 lorsque la priorité compense une IA plus lente, et le bonus +11 accordé aux attaques offensives prioritaires lorsque l'IA plus lente est menacée de K.-O. par le joueur. Le guide emploie une formulation additive pour le +11, mais ne fournit pas de cas chiffré démontrant son cumul avec le bonus K.-O., le meilleur dégât ou les scores spéciaux ; aucun total composé n'est donc présenté comme vérifié.

La portée en double reste indéterminée lorsque deux adversaires peuvent menacer l'IA : la source ne dit pas quel adversaire fonde le prédicat de menace. Les exemples d'immunité (Boom contre cible immunisée ; partenaire immunisé à Earthquake) restent circonscrits et ne créent pas de filtre universel. Les bonus spread demeurent limités aux familles expressément citées. Protect / King's Shield conserve les conditions documentées de score et de survie aux dégâts secondaires, mais ses interactions avec priorité adverse, spread et protection du partenaire restent inconnues.

Contrôle de cohérence : ces inconnues n'altèrent pas les décisions déjà enregistrées sur les deux profils. P1-11-A conserve sa portée approuvée ; P1-11-B et B5-DEC-01..09 restent ouverts. Aucun roster/moveset Sunset Arise n'est inféré. Aucun document P2 modifié ; aucun code, fixture, benchmark ou test moteur exécuté.


### Addendum P1.11 — scoring conditionné par la cible (22 décembre 2026)

La matrice B5 §11.13 et le brief §23 distinguent maintenant la sélection légale de cible, le filtre d'utilité/applicabilité et le score tactique du couple move-cible. Cette séparation est nécessaire : le guide rapporte des refus « will not use », des scores -20 et des filtres de moves inutiles, qui ne représentent pas une seule opération.

Les branches cibles explicitement transcrites incluent Fake Out (Shield Dust/Inner Focus et premier tour de présence), Encore (dernier move observé et vitesse), Taunt (moves connus et terrain), Imprison (move partagé), Counter/Mirror Coat (split du set, menace K.-O. et Sturdy/Sash), statuts et moves sacrificiels. Elles ne justifient pas un filtre universel d'immunité ou de capacité.

En double, le contexte du partenaire allié reste distinct de la cible adverse. La transcription ne décrit ni le générateur complet de cibles, ni les égalités d'un même move contre plusieurs cibles, ni le scheduler allié, ni les changements de cible après K.-O./redirection. P1-11-A ne donne connaissance que de l'équipe complète au début pour le profil fidèle, pas des choix futurs ; le profil inspiré ne reçoit pas cette connaissance complète.

Contrôle de cohérence : aucun conflit avec la décision P1-11-A ni avec les règles déjà documentées en §11.10–11.12. P1.11 reste ouverte ; P1-11-B et B5-DEC-01..09 restent ouverts. Roster/movesets/objets/talents Sunset Arise toujours CONTENT_PENDING. Aucun fichier P2 modifié ; aucun code, fixture, benchmark ou test moteur exécuté.



### Addendum P1.11 — égalités de score et frontière sélection/exécution (22 décembre 2026)

La matrice B5 §11.14 et le brief P1.11 §24 consignent la règle publiée : retenir le score maximal et choisir aléatoirement parmi les candidats ex æquo au maximum ; en double, comparer les couples move-cible possibles. La preuve s'arrête à cette formulation. Elle ne démontre ni tirage uniforme, ni algorithme RNG, ni indépendance/corrélation avec les tirages de scoring, ni neutralité de l'ordre d'énumération.

Contrôle de cohérence : le départage Post-KO par ordre d'équipe est une règle distincte de sélection du remplaçant et ne doit pas être appliqué aux égalités de moves. L'évaluation de couples move-cible ne prouve pas une optimisation conjointe des choix de deux acteurs alliés. Le guide ne donne ni ordre de réservation des commandes, ni simultanéité, ni scheduler d'exécution, ni politique de recalcul après K.-O./redirection.

Les deux profils gardent leur frontière d'information approuvée : la connaissance de l'équipe complète du joueur au début est limitée au profil fidèle et n'autorise pas l'accès aux commandes futures ou au RNG caché. Aucun arbitrage de départage, modèle de simultanéité ou ordre d'exécution n'est proposé comme règle acquise.

P1.11 reste ouverte ; P1-11-B et B5-DEC-01..09 restent ouverts. Roster/movesets/objets/talents Sunset Arise toujours CONTENT_PENDING. Aucun fichier P2 modifié ; aucun code, fixture, benchmark ou test moteur exécuté.


### Addendum P1.11 — contrôle croisé B2 / Battle Authority sur les égalités (22 décembre 2026)

La lecture de B2 §9 confirme que l'égalité mentionnée comme défaite du protagoniste est une égalité d'issue du combat, non une égalité de score IA ou de vitesse. Le K.-O. simultané y est admis comme cas possible, sans que le document définisse la séquence d'actions qui le produit.

La lecture seule de P2.10 `BATTLE_AUTHORITY_B1_B8_INTEGRATION_MATRIX.md` §§9.2–9.4 confirme que la précédence des catégories d'actions, les fenêtres/choix simultanés, le scheduler doubles, les égalités de priorité/vitesse et les points de consommation RNG sont encore ouverts et qu'un artefact B2 versionné est requis. `BATTLE_AUTHORITY_DETAILED_CONTRACT.md` maintient le séquencement tactique B2 comme non réalisé.

Contrôle de frontière : B5 décrit le classement et la sélection de l'action IA ; B2 définit le cycle de vie fonctionnel du combat ; P2.10 décrit les exigences d'autorité et les lacunes du scheduler. Ces trois niveaux ne doivent pas être fusionnés. Aucun fichier P2 n'a été modifié et aucune règle d'ordre n'est ajoutée par analogie.


### Addendum P1.11 — conservation de cible et sélection Post-KO (22 décembre 2026)

La matrice B5 §11.15 sépare trois mécanismes que les sources ne permettent pas de fusionner :
1. sélection initiale du couple move-cible (guide IA 1.07 : score des moves et, en double, score des couples move-cible) ;
2. validité et résolution de la cible après K.-O., redirection ou entrée d'un remplaçant (non décrites par le guide) ;
3. sélection du remplaçant IA (feuille Post-KO : score contre le Pokémon du joueur présent à ce moment ; meilleur score ; premier Pokémon dans l'ordre d'équipe en cas d'égalité).

Le départage Post-KO par ordre d'équipe ne constitue pas une règle de retargeting et ne doit pas être transposé aux égalités de moves. La feuille Post-KO ne précise pas le cas de deux slots ou le scheduler double. Verrouillage de cible, annulation, retargeting, redirection, recalcul et coordination multi-slots restent UNKNOWN. Les sources sont des documents communautaires transcrits, non le runtime original.

Aucun arbitrage de comportement en cas de cible devenue indisponible n'est proposé comme règle Run & Bun acquise. Aucun document P2 modifié ; aucun code, fixture, benchmark ou test moteur exécuté.


### Addendum P1.11 — coordination des deux acteurs alliés en double (22 décembre 2026)

La matrice B5 §11.16 établit une distinction entre :
1. le scoring d'un couple move-cible, explicitement décrit par le guide 1.07 ;
2. des branches particulières qui consultent l'état ou l'action du partenaire (Helping Hand / Follow Me, Coaching, Tailwind / Trick Room, Earthquake / Magnitude, Weakness Policy, Fling, Role Play) ;
3. une éventuelle optimisation conjointe des commandes des deux acteurs alliés, qui n'est pas décrite par la source.

Les dépendances locales au partenaire ne démontrent ni évitement du double ciblage, ni allocation des attaques selon les K.-O. attendus, ni réservation séquentielle des commandes. L'article communautaire Rebit est un conseil destiné aux joueurs et ne constitue pas une preuve du runtime IA. Les deux copies Scribd du guide sont traitées comme une seule source non exhaustive.

**Statuts :** SOURCE_VERIFIED pour le scoring initial move-cible et les branches partenaire explicitement listées ; SOURCE_PARTIAL pour la portée du filtre Helping Hand / Follow Me ; UNKNOWN pour la coordination conjointe, l'anti-double-ciblage, l'ordre de calcul/réservation, le scheduler et la replanification. Aucun choix fonctionnel Sunset Arise n'est adopté par analogie. Aucun fichier P2 modifié ; aucun code, fixture, benchmark ou test moteur exécuté.

### Addendum P1.11 — portée du maximum local en double (22 décembre 2026)

La matrice B5 §11.17 précise qu'un maximum de score par couple move-cible ne suffit pas à déduire une coordination entre deux acteurs. Trois architectures restent ouvertes : choix indépendants, choix séquentiels avec réservation, optimisation conjointe. La source ne précise ni l'ordre de calcul des slots, ni le partage de l'action sélectionnée, ni une fonction d'évaluation du résultat combiné.

Un double ciblage peut être rationnel pour sécuriser un K.-O. sous dégâts variables, effets de survie ou incertitude d'ordre. Il ne devient redondant qu'au regard d'un état précis où le premier coup garantit l'élimination et où une cible alternative pertinente existe. Aucun mécanisme du guide ne compare explicitement ces résultats combinés.

**Statuts :** SOURCE_VERIFIED pour la sélection du meilleur couple move-cible ; UNKNOWN pour l'indépendance, la séquentialité, la réservation, l'optimisation conjointe et la replanification ; INFERENCE_LIMIT pour toute attribution d'une politique anti-double-ciblage au seul scoring local. Aucun profil Sunset Arise n'est arbitré par cet addendum. Aucun fichier P2 modifié ; aucun test ou benchmark exécuté.

### Addendum P1.11 — reconstruction exhaustive avant différenciation (22 décembre 2026)

L'orientation du propriétaire établit un ordre de conception : reconstruire d'abord la référence Run & Bun 1.07, puis dériver le profil moins difficile par retraits/atténuations explicites. Le Type 2 vise la fidélité documentaire maximale ; le Type 1 est un différentiel contrôlé ; aucun troisième profil.

Le guide Croven 1.07 avertit qu'il n'est pas exhaustif. L'index Atlas répertorie d'autres ressources, dont le Post-KO. Le dépôt communautaire rnb-calc-ultimate expose une reconstruction ai.ts (~2 600 lignes), utile comme source secondaire à comparer, mais non certifiée comme runtime original. Les sources doivent être hiérarchisées et les copies du même guide ne doivent pas être comptées comme corroborations indépendantes.

La matrice B5 §11.18 fixe les domaines à couvrir, le schéma de fiche atomique et les statuts de preuve. Toute lacune reste UNKNOWN ; toute déduction reste INFERENCE_ONLY ; les probabilités, filtres, additions, overrides, exclusions et portées simple/double doivent être distingués.

**Contrôle de cohérence :** aucune simplification Type 1 ne doit être choisie avant que la règle de référence correspondante soit documentée ; aucune règle non documentée ne doit être inventée pour le Type 2. Aucun fichier P2 modifié, aucune implémentation, fixture, benchmark ou test moteur effectué.

### Addendum P1.11 — audit statique de rnb-calc-ultimate (22 décembre 2026)

Inspection du fichier public `calc/src/ai.ts` (blob SHA `f60db1264b0a53b10f7e5c9ebec224ffc4bc5c28`, 2 621 lignes) et du README de `SynchEleven/rnb-calc-ultimate` (version affichée 2.4.3). Le README crédite Croven comme auteur de la documentation IA 1.07 et présente le moteur comme une reconstruction communautaire. Ce n'est pas le runtime original certifié.

Le code expose un pipeline de distributions : combinaisons de dégâts, repérage du meilleur dégât, issues +6/+8 (80/20), bonus contextuels probabilisés, puis sélection du maximum et partage égal des égalités. Des branches existent pour K.-O./priorité, trapping, baisse de stats, hazards, Protect, terrain/écrans, statut, setup, soin et moves spéciaux.

Les limites déclarées sont substantielles : multi-coups à corriger ; K.-O. Explosion/Final Gambit/Rollout à retravailler ; critiques non résolues ; plusieurs moves sans consensus ou non implémentés ; nombreux TODO doubles ; Post-KO switch-in AI et affichage de probabilité de switch absents. La signature de génération et les variables consultées sont centrées sur un défenseur joueur unique ; cette reconstruction ne peut donc pas confirmer une politique complète de ciblage/coordination double.

**Contrôle de cohérence :** concordance générale avec le guide Croven sur certaines familles, mais pas de validation de branche sans comparer préconditions, filtres, additivité/override, probabilités et cas limites. Les bugs/TODO du calculateur ne sont pas attribuables au runtime original. Aucun fichier P2 modifié ; aucune exécution, fixture, benchmark ou test moteur.

### Addendum P1.11 — ressources Atlas et contrôle de données (22 décembre 2026)

L'index Atlas 1.07 énumère Trainer Battles, Pokémon Locations, Item Locations, Move Changes, AI document Croven, Post-KO switch-in AI et Champion Hall of Fame. Métadonnées contradictoires conservées : titre du thread officiel v1.07, info block encore 1.06 ; Atlas retient 1.07 et indique dernière vérification 4 décembre 2026.

Contrôle d'un set : `src/js/data/sets/gen8.js` de rnb-calc-ultimate (SHA `4f0a949a7784d4c1fdf28fa8092acfb17542d906`) comprend 1 626 fiches (occurrences `level`). Les espèces/niveaux/moves de Youngster Calvin concordent avec Trainer Battles. Écart : Rookidee niveau 6, Wing Attack / Sand Attack / Swagger : Unnerve dans le calculateur contre Keen Eye dans la feuille. Classé DATA_CONFLICT, non résolu. Concordance de contenu Move Changes / dex : Absorb 20 > 40 BP, valeur 40 dans rbdex.

Les feuilles d'équipes et de modifications sont des sources de contenu, pas des preuves du moteur IA. L'indexation et les contrôles sont partiels ; Champion Hall of Fame non extrait, aucun audit exhaustif de tous les sets, aucun test moteur. P1.11 reste ouverte.

**Complément — Champion Hall of Fame :** feuille ouverte, dernière mise à jour affichée 8 décembre 2026. Elle collecte runs gagnants, équipes, VOD E4, formats Singles/Doubles, statistiques de runs et faits marquants. Utilisable comme contexte de parcours communautaires ; exclue comme preuve de l'algorithme IA ou benchmark contrôlé.



### Addendum P1.11 — comparaison conditionnelle Croven 1.07 / reconstruction (22 décembre 2026)

Contrôle statique de calc/src/ai.ts (SynchEleven/rnb-calc-ultimate, SHA f60db1264b0a53b10f7e5c9ebec224ffc4bc5c28) contre le guide Croven : la reconstruction applique -40 au refus de setup général alors que le guide donne -20 ; Will-O-Wisp et sommeil ne recherchent Hex que chez l'IA courante dans les branches examinées alors que le guide inclut le partenaire ; poison ne reproduit pas l'ensemble des cas +1/+2 du guide ; Protect ne couvre qu'un sous-ensemble des états mentionnés et conserve un TODO doubles ; soin solaire provisoire à 100 %. Ces constats ne sont pas des preuves sur le runtime original. Le guide Croven est la référence de Type 2 lorsqu'il est explicite ; la reconstruction sert de comparaison secondaire uniquement. Aucun test ni benchmark exécuté. Voir matrice §11.21.



### Addendum P1.11 — hazards et soutien doubles

La comparaison guide Croven / reconstruction confirme une bonne correspondance des distributions de base des hazards, mais révèle une couverture doubles faible dans le calculateur communautaire : Coaching, Helping Hand et Follow Me y sont neutralisés ; Tailwind/Trick Room ignorent le partenaire ; les synergies Fling, Role Play, Weakness Policy et Earthquake/Magnitude ne sont pas opérationnelles dans les blocs examinés. Ce constat décrit la reconstruction, pas le runtime. Les règles doubles explicitement écrites dans le guide restent la référence Type 2 ; coordination/scheduler demeure UNKNOWN. Voir matrice §11.22. Aucun test/benchmark.



### Addendum P1.11 — récupération et switching

La comparaison statique de ai.ts identifie une divergence solaire : code provisoire à 100 % contre 67 % dans le guide. La logique standard de récupération et Rest concordent globalement avec les seuils/probabilités du guide ; les arrondis entiers du code ne sont pas documentés comme comportement runtime. Memento concorde sur seuils et probabilités. Taunt est concordant sur ses deux conditions +9 ; Encore garde un cas non défini (IA plus rapide sans incitation). La restriction du switch volontaire aux Singles diverge entre copies du guide et reste SOURCE_CONFLICT. Voir matrice §11.23. Aucun test/benchmark.



### Addendum P1.11 — ciblage et Counter/Mirror Coat

La reconstruction communautaire applique un refus -20 à Counter/Mirror Coat dans davantage de cas que le guide Croven : elle exige Sturdy/Focus Sash à 100 % même lorsque le joueur ne peut pas mettre K.-O. l'IA, tandis que le guide donne alors le socle +6 et des bonus conditionnels. Le guide ne précise pas complètement le traitement des moves de statut dans le prédicat « only physical/special moves ». Le couple move-cible en doubles est documenté, mais l'algorithme de ciblage, phazing, retargeting et revalidation demeure inconnu. Voir matrice §11.24. Aucun test exécuté.



### Addendum P1.11 — immunités, statuts et dégâts résiduels

L'audit statique de ai.ts identifie des filtres spécifiques Powder/status/Leech Seed/First Impression, un helper de dégâts résiduels limité aux statuts Burn/Poison/Toxic et à Sand/Hail, ainsi que le refus Protect associé. Les entrées protectIncentive/protectDisincentive étant calculées ailleurs, l'absence d'un effet dans ce helper ne prouve pas son absence globale. Le module ajoute +11 aux attaques prioritaires sous menace de K.-O. et -40 sous Psychic Terrain pour priorité native, mais traite Grassy Glide séparément. Ces comportements décrivent la reconstruction et doivent être comparés au guide, non copiés tels quels dans Type 2. Voir matrice §11.25. Aucun test/benchmark.



### Addendum P1.11 — distribution dégâts, critiques et multi-coups

L'audit confirme que la reconstruction utilise une distribution cartésienne de jets, un meilleur dégât +6/+8 à 80/20, une répartition interne des égalités, une liste hardcodée de moves high-crit (+1/50 % super efficace), et des approximations multi-coups à multiplicateur fixe. Le README reconnaît critiques non résolues, Pin Missile/multi-coups à corriger, Triple Axel/Triple Kick fragiles, ainsi que des K.-O. d'Explosion/Final Gambit/Rollout à retravailler. Les tests existants vérifient principalement la cohérence de la distribution, pas la conformité au runtime. Le harness damage est Gen 8. Type 2 doit conserver des sous-couches distinctes dégâts/prédicats K.-O./score/tirage ; critiques et multi-coups restent partiels. Voir matrice §11.26. Aucun test exécuté.


### Addendum P1.11 — effets de fin de tour, objets et divergence documentaire communautaire

L'inspection du snapshot communautaire épinglé `830b4c1f807299f25f7d8d88ed6f393e099e236e` montre que le README et `battle_planner_logic.js` ne sont pas synchronisés : le README déclare plusieurs effets absents alors que le planner les code déjà ; Focus Band est seulement approximé comme déclenchement certain « worst-case ». Le planner traite statuts, météo, capacités météo, Leftovers/Black Sludge, baies, Flame/Toxic Orb, volatiles et Grassy Terrain dans un ordre défini par son code, mais ce simulateur ne constitue pas une preuve du scoring IA ni du runtime Run & Bun. Snow ne reproduit pas le bonus Défense Gen 9 dans la fonction inspectée ; Wish absent ; Solar Power mentionné en commentaire mais non traité dans le corps. Les règles IA directement prouvées par le guide pour Trick/Switcheroo, Rest, Belly Drum/Sitrus et Focus Energy restent à extraire comme scoring, sans importer les approximations du planner. Voir matrice §11.27. Lecture statique uniquement, aucun test/benchmark.


### Addendum P1.11 — graphe d'appels et preuve d'intégration du planner

Le snapshot communautaire définit/exporte `applyEndOfTurnEffects` et expose un wrapper dans `battle_planner_ui.js`, mais aucune invocation de ce wrapper n'a été trouvée dans le fichier UI au-delà de sa définition, et `battle_planner.js` ne contient pas d'appel correspondant. Les tests dédiés invoquent directement la fonction isolée. Le LCOV livré indique zéro appel pour la fonction et zéro fonction couverte dans le module, en conflit avec les appels visibles dans les tests ; l'artefact n'a pas de provenance suffisamment établie pour trancher. Statut : code présent, tests écrits, intégration du parcours normal non démontrée, couverture ambiguë. Aucun test exécuté. Cette logique ne prouve pas que le moteur IA la consomme. Voir matrice §11.28.


### Addendum P1.11 — différentiel scoring objet/capacité

Comparaison statique guide Croven 1.07 / `calc/src/ai.ts` / `battle_planner_logic.js` : Trick/Switcheroo, Belly Drum-Sitrus, Focus Energy/Laser Focus et Rest révèlent que le scorer `ai.ts` reproduit mieux plusieurs conditions/probabilités du guide, alors que le scorer du Battle Planner simplifie ou diverge (Trick fixe +7 pour six objets ; Belly Drum sans Sitrus ; Focus Energy avec Razor Claw et sans les deux refus additionnels ; Rest booléen au lieu de distributions). Le contrôle anti-K.-O. Focus Energy présent dans `ai.ts` est explicitement commenté comme non mentionné dans le guide et reste non confirmé. Ne pas assimiler une reconstruction à la source runtime. Voir matrice §11.29. Lecture statique, aucun test exécuté.


### Addendum P1.11 — synergies doubles et objets de soutien

Le guide 1.07 décrit des synergies doubles Fling/Weakness Policy/Salac, Role Play selon capacités du partenaire, et Shadow Sneak/Aqua Jet/Ice Shard selon Weakness Policy et super-efficacité. Les composants `ai.ts` et Battle Planner audités ne les implémentent pas dans leur scoring (le premier les marque explicitement laissées de côté). Light Clay/écrans : le planner supprime le tirage 50% et rend les incréments déterministes, contrairement au guide et à `ai.ts`. Terrain Extender : le planner ne montre pas de contrôle local de terrain déjà actif ; filtre global non démontré. Meteor Beam/Power Herb concorde. Voir matrice §11.30. Lecture statique, aucun test exécuté.

### Addendum P1.11 — barème Post-KO et audit du helper communautaire (22 décembre 2026)

Le snapshot `SynchEleven/rnb-calc-ultimate` épinglé au commit `830b4c1f807299f25f7d8d88ed6f393e099e236e` contient dans `src/js/battle_planner_logic.js` un helper distinct `scoreAISwitchIn` / `predictAISwitchIn`. Il reproduit les grandes catégories du barème Post-KO publié (+5 à -1), le bonus Ditto/Wynaut-Wobbuffet et le départage par premier candidat dans l'ordre d'équipe. Son prédicat de vitesse générique est strict (`candidateSpeed > playerSpeed`) : à égalité, le candidat est traité comme non plus rapide, alors que le guide général de scoring dit que les égalités favorisent l'IA. La feuille Post-KO ne précise pas suffisamment cet opérateur pour conclure à une contradiction du runtime. Le helper estime les dégâts par maximum de jet sur les moves offensifs, sans démontrer une simulation complète de précision, PP, hazards, résiduels, statut ou probabilités. Ce composant du Battle Planner ne doit pas être confondu avec `calc/src/ai.ts` ni avec le runtime original. Voir matrice B5 §11.31. Lecture statique uniquement ; aucun test/benchmark exécuté.


### Addendum P1.11 — disponibilité du contenu et applicabilité des branches (22 décembre 2026)

La confrontation de la matrice B5 aux sources du dépôt confirme que le contenu de combat propre à Sunset Arise n'est pas suffisamment détaillé pour valider l'applicabilité des branches par espèce/move/set. La bible propriétaire de 60 pages indexe les rencontres par identifiants et adversaires, mais ne fournit pas les équipes détaillées. La checklist P1.16 confirme que le Pokédex régional et les catalogues d'équipes/rencontres restent attendus. La base `data/battle/gen9_battle_database.json` est un référentiel générique de mécanique/données Gen9, pas un roster de jeu.

En conséquence, les lignes B5 concernées restent `CONTENT_PENDING`. L'absence d'un move ou d'une espèce dans la bible narrative ne suffit pas à classer une branche `NOT_APPLICABLE_CONTENT`. Les 73 identifiants recensés sont un index de rencontres/scènes et non 73 équipes complètes. Aucun set n'a été inventé ; aucune simplification Type 1, fixture, exécution ou clôture P1.11 n'est autorisée par ce constat. Voir brief P1.11 §42 et checklist P1.16 §§1, 6–8.


### Addendum P1.11 — registre de rencontres Run & Bun, première tranche (22 décembre 2026)

Le registre `docs/battle/B5_RUN_AND_BUN_ENCOUNTER_REGISTER.md` relie quatre cartes Boss Atlas/Trainer Battles (Petalburg Woods, Museum #1, Museum #2, Brawly) aux familles de scoring B5 potentiellement applicables. Les équipes publiées sont transcrites avec espèces, niveaux, capacités, objets tenus, natures, attaques et ordre. Les movesets identifient des cas de couverture (priorité, statut, protection, soin, setup, multi-coups, effets d'objets/capacités), mais ne prouvent pas la décision prise par le runtime.

Les formats n'étant pas explicitement indiqués sur les quatre cartes, ils restent UNKNOWN ; la taille d'équipe ou la présence d'une attaque de zone ne suffit pas à les inférer. Eject Button est distingué du switch volontaire et du Post-KO ; les objets tenus ne sont pas assimilés à un stock d'objets de sac. L'Atlas annonce 436 noms de dresseurs, mais quatre cartes détaillées seulement ont été extraites dans cette tranche.

**Statuts :** contenu d'équipe SOURCE_VERIFIED via Atlas/feuille Trainer Battles ; mapping des branches PARTIAL ; format, cumul, ordre, RNG et comportement runtime UNKNOWN. P1.11 reste ouverte ; aucun arbitrage Type 1 ni validation pratique revendiqué. Aucun fichier P2 modifié, aucun code, test, fixture ou benchmark exécuté.


### Addendum P1.11 — registre d'encounters, deuxième tranche (22 décembre 2026)

Le registre `B5_RUN_AND_BUN_ENCOUNTER_REGISTER.md` a été étendu de quatre à sept cartes Boss avec Roxanne, Chelle Daycare et Wattson. Les sets exposent des combinaisons utiles à la couverture : déclencheurs de critique (Frost Breath/Air Cutter/Attack Order, Super Luck, Scope Lens), multi-coups (Dual Wingbeat), statut et Hex (Will-O-Wisp/Hex), soin (Morning Sun/Slack Off/Rest), sacrifice (Explosion), survie (Sturdy/Focus Sash), setup (Coil), objets d'initiative (Custap Berry, Quick Claw) et Méga-Évolution.

Le contrôle de cohérence interdit de fusionner ces éléments en une règle unique : la présence simultanée d'un move high-crit, d'une capacité et d'un objet critique ne prouve pas leur cumul ; Quick Draw + Quick Claw et Sturdy + Custap + Explosion demandent leurs propres conditions ; Ampharos-Mega ne révèle pas le déclencheur/ordre d'activation. Les formats des trois cartes restent UNKNOWN.

**Statuts :** données des équipes SOURCE_VERIFIED via Atlas ; mapping des branches PARTIAL ; cumul, format, scheduler, RNG et runtime UNKNOWN. Sept cartes détaillées sur un index de 436 noms annoncé ; aucune complétude revendiquée. Aucun code/test/benchmark exécuté.


### Addendum P1.11 — variantes Rival et Norman, troisième tranche du registre (22 décembre 2026)

Le registre `B5_RUN_AND_BUN_ENCOUNTER_REGISTER.md` atteint onze cartes Boss détaillées avec trois variantes Rival Cycling Road (Sceptile/Blaziken/Swampert) et Leader Norman. Les variantes sont distinctes et ne sont pas fusionnées : la source Atlas indique qu'elle affiche les trois branches sans déterminer celle rencontrée dans une partie.

Contrôle de cohérence : le set commun Indeedee (Psychic Surge, Light Clay, Expanding Force, écrans) n'établit pas à lui seul un format double ; les attaques de zone ne suffisent pas non plus à l'inférer. Norman fournit des cas de couverture pour Skill Link et les multi-coups, Relic Song, priorités, Huge Power, objets de survie/soin et Pidgeot-Mega. Les interactions restent séparées : terrain/écrans, dégâts de zone, multi-coups, critiques, K.-O., sélection et transformation.

**Statuts :** données de sets SOURCE_VERIFIED via Atlas ; mapping PARTIAL ; branche Rival réellement rencontrée, format, cumul, ordre, scheduler et runtime UNKNOWN. Onze cartes détaillées sur 436 noms indexés annoncés ; extraction non exhaustive. Aucun code/test/benchmark exécuté.


### Addendum P1.11 — Vito, Maxie et premier format Double confirmé (quatrième tranche)

Le registre d'encounters passe à quatorze cartes Boss détaillées (RB-ENC-012 à RB-ENC-014). Winstrate Vito (Fallarbor) apporte priorité, Spore, setup, Technician/Bullet Seed, Gemmes et Aggron-Mega. Maxie (Mt. Chimney) apporte Shadow Tag, Counter/Mirror Coat, Destiny Bond/Encore, hazards, Dragon Tail, U-turn, Red Card, Substitute/Iron Defense et Camerupt-Mega.

**Correction méthodologique importante :** la carte Leader Flannery porte explicitement les marqueurs [Double] et [Boss] ; son format Double est donc SOURCE_VERIFIED. Elle devient un cas de référence pour l'analyse du choix de partenaire/cible, des attaques spread, de Fake Out, Tailwind, Drought/Solar Beam, des priorités et de la coordination. Vito et Maxie ne portent pas de marqueur de format dans les cartes consultées ; leur format reste UNKNOWN. Aucune propagation du format Double à d'autres combats du split.

**Statuts :** équipes SOURCE_VERIFIED via Atlas ; format Flannery SOURCE_VERIFIED ; mapping branches PARTIAL ; politique de coordination, scheduler, RNG et runtime UNKNOWN. Quatorze cartes détaillées sur 436 noms indexés annoncés ; registre non exhaustif. Aucun code/test/benchmark exécuté.


### Addendum P1.11 — Shelly, trois variantes Rival Route 119 et Winona (cinquième tranche)

Le registre d'encounters passe à dix-neuf cartes Boss détaillées (RB-ENC-015 à RB-ENC-019). Shelly (Weather Institute) ajoute Fake Out, Reversal/Focus Sash, Meteor Beam/Power Herb, hazards, Volt Switch, attaques potentiellement multi-cibles et Blastoise-Mega. Winona ajoute Choice Scarf, U-turn, Unburden/Flying Gem, setup, Aromatherapy, soins et Altaria-Mega.

**Confirmation documentaire du format :** les trois cartes Rival Bridge Route 119 (Sceptile, Blaziken, Swampert) portent chacune explicitement [Double] et [Boss]. Leur format Double est SOURCE_VERIFIED, séparément pour chaque variante. Cette preuve ne s'applique pas à Shelly ou Winona, qui ne portent pas de marqueur de format. Les trois variantes ne sont pas fusionnées ; les équipes publiées sont alternatives starter, et non une équipe combinée.

Le mapping des branches reste PARTIAL : Helping Hand, Fake Out, Protect, priorités, météo/terrain, attaques potentiellement multi-cibles et objets/capacités conditionnels sont des cas de couverture, pas des observations runtime. Les cibles, le scheduler, les synergies, les cumuls, le RNG et la politique IA restent UNKNOWN. Dix-neuf cartes sur 436 noms indexés annoncés ; extraction non exhaustive. Aucun code/test/benchmark exécuté.


### Addendum P1.11 — Rival Lilycove et combat tag Mt. Pyre (sixième tranche)

Le registre passe à vingt-quatre fiches détaillées (RB-ENC-020 à RB-ENC-024). Les trois variantes Rival Lilycove sont maintenues séparées ; aucune ne porte un marqueur explicite de format, donc leur format reste UNKNOWN.

Aqua Leader Archie est explicitement marqué [Tag Battle] + [Boss], et Trainer Chelle [Tag Partner]. La ligne Chelle suit celle d'Archie au même cap. Contrôle de cohérence : il faut conserver les deux fiches liées sans fusionner les sets ni inventer la répartition des colonnes entre côtés ; l'Atlas indique que la feuille ne nomme pas les côtés. La relation tag est SOURCE_VERIFIED, mais l'orchestration partenaire, le scheduler, les cibles, les priorités d'action et le runtime restent UNKNOWN.

La couverture potentielle inclut multi-coups, priorité, hazards, setup, protection, écrans, soin, statut sommeil, capacités réactives et Méga-Évolution. Vingt-quatre fiches sur 436 noms indexés annoncés ; registre non exhaustif. Aucun code/test/benchmark exécuté.


### Addendum P1.11 — Maxie/Matt, Tate/Liza et tag Mossdeep Space Center (septième tranche)

Le registre passe à trente fiches Boss/partenaire détaillées (RB-ENC-025 à RB-ENC-030). Maxie Magma Hideout, Matt Aqua Hideout, Tate et Liza sont ajoutés avec leurs équipes publiées ; leurs formats individuels restent UNKNOWN. Tate et Liza sont deux fiches distinctes, leur split commun ne prouvant pas un combat commun ou Double.

Maxie & Tabitha porte [Tag Battle] + [Boss], et Steven [Tag Partner]. Les deux lignes sont liées mais non fusionnées ; la source ne distribue pas les colonnes par côté. La présence simultanée de Garchomp-Mega et Tyranitar-Mega sur la ligne tag est relevée comme donnée à investiguer, sans inventer une règle de double Méga. Trick Room apparaît sur Dialga et Metagross de la ligne partenaire Steven ; le fonctionnement de cette coordination reste inconnu.

Les nouveaux cas de couverture comprennent météo, vitesse, hazards, priorité, Future Sight, Explosion, Illusion, Pursuit, Psychic Terrain, Trick Room, protections, Taunt, Tailwind, soin, capacités réactives et Méga. Mapping PARTIAL ; côtés, scheduler, rôle partenaire, ciblage, cumul et runtime UNKNOWN. Trente fiches sur 436 noms indexés annoncés ; extraction non exhaustive. Aucun code/test/benchmark exécuté.


### Addendum P1.11 — Archie Seafloor, Juan et Vito Victory Road (huitième tranche)

Le registre passe à trente-trois fiches détaillées (RB-ENC-031 à RB-ENC-033). Juan porte explicitement [Double] + [Boss] : Double SOURCE_VERIFIED. Archie Seafloor et Vito Victory Road restent format UNKNOWN.

Contrôle des caps : les niveaux individuels restent distincts des caps publiés. Juan est cap 91 avec Glalie-Mega niveau 93 ; Vito cap 95 avec Alakazam-Mega niveau 97. Il s'agit de données de source, pas d'erreurs à normaliser. Les fiches transcrivent également les capacités, objets, natures et attaques, sans inférer de choix runtime.

Couverture nouvelle : météo/pluie, Swift Swim, attaques de zone, Contrary, King's Shield, Weakness Policy, Fake Out, Icy Wind, Tailwind, Coaching, Protect, Intimidate, Aqua Jet, Psychic Terrain/Expanding Force, Future Sight, Sturdy/Custap/Metal Burst, Explosion, Shell Smash, Unburden/Psychic Seed et Méga-Évolution. Les cibles, l'ordre, le scheduler, le RNG, le cumul et le runtime restent UNKNOWN. Trente-trois fiches sur 436 noms indexés annoncés ; extraction partielle. Aucun code/test/benchmark exécuté.


### Addendum P1.11 — Elite Four Sidney, Phoebe, Glacia et Drake (neuvième tranche)

Huit cartes sont ajoutées (RB-ENC-034 à RB-ENC-041) : une carte standard et une carte Double pour chacun des quatre membres du Conseil 4. Les quatre marqueurs [Double] sont SOURCE_VERIFIED ; les quatre cartes standard restent UNKNOWN. Les paires ne sont ni fusionnées ni utilisées pour propager le format.

Le cap de Ligue est 99 ; des membres sont au niveau 100. Les niveaux individuels et le cap restent des champs distincts. Les cas de couverture incluent hazards, neige/météo, Trick Room, Follow Me, Fake Out, Tailwind, écrans, Shadow Tag, Illusion, statuts, multi-coups, priorité, setup, attaques de zone, objets conditionnels et Méga-Évolution.

La source indique que le Conseil 4 n'est pas une ligne indépendante de la liste des caps ; le cap appliqué est celui de Wallace (99). Quarante-et-une fiches sur 436 noms indexés annoncés ; extraction non exhaustive. Wallace reste à enregistrer. Aucun code/test/benchmark exécuté.


### Addendum P1.11 — Champion Wallace et périmètre du corpus Boss (clôture de la transcription des cartes)

Ajout de RB-ENC-042, Champion Wallace : cap 99 et six Pokémon niveau 100, format UNKNOWN. Les cas ajoutés concernent Primordial Sea, Swift Swim, Hydration, Choice Band/Flip Turn, Curse/Rest, Scope Lens/Focus Energy, Tail Glow, attaques potentiellement multi-cibles et Méga-Évolution.

**Clarification importante du dénominateur :** l'Atlas annonce 436 noms/fights dans l'index complet des dresseurs. Ce chiffre n'est pas le nombre de cartes Boss. Les 42 fiches de ce registre couvrent les cartes Boss et partenaires présentées dans les pages Atlas, en gardant séparées les variantes Rival, les partenaires tag et les cartes standard/Double du Conseil 4. Les combats ordinaires non-Boss ne sont pas tous transcrits dans ce registre.

La transcription documentaire des cartes Boss consultées est maintenant complétée. Cela ne clôt pas la reconstruction de l'IA : les règles de scoring, formules de dégâts, RNG, scheduler, cibles, priorités, seuils et cumuls restent à vérifier. Aucun test moteur/benchmark exécuté ; P1.11 reste ouverte.


### Addendum — preuves de scoring Run & Bun retrouvées après transcription du corpus Boss

Le guide IA Run & Bun 1.07 et la fiche Post-KO Switch-in AI apportent des éléments explicites aux B5-DEC-03 à 09 : scores +6/+8 pour meilleure attaque (80/20), bonus KO lent/rapide +3/+6, base +6 non offensive, barème Post-KO +5 à -1, bonus Ditto/Wynaut/Wobbuffet, conditions de switch volontaire en simple, absence de switch volontaire en double sauf exceptions et tie-break aléatoire.

Ces éléments sont maintenant SOURCE_DOCUMENTED pour Run & Bun. Ils ne sont pas des paramètres approuvés pour Sunset Arise. Le guide inclut des jets de dégâts aléatoires, des bonus additifs, des cas spéciaux non standards, plusieurs probabilités, et un bug signalé dans le test de vitesse des réserves. L'audit doit donc conserver les couches séparées : légalité, filtre d'utilité, calcul de dégâts, scoring de move, bonus conditionnels, choix de cible, Post-KO, switch volontaire et tie-break.

Aucune B5-DEC n'est fermée par cette seule découverte. Aucun code/test/benchmark exécuté.


### Addendum — handlers d'attaques spéciales et cumul des bonus (guide Run & Bun 1.07)

L'examen détaillé du guide corrige et précise le résumé antérieur : +3/+6 sont des bonus KO additifs, pas les scores finaux. Avec le score meilleure attaque +6/+8, le total est +9/+11 pour KO lent et +12/+14 pour KO rapide, avant autres modificateurs. Plusieurs attaques létales sont toutes considérées meilleures attaques. Une attaque prioritaire peut recevoir +11 si l'IA plus lente est menacée de KO.

La liste des attaques hors jet de dégâts standard est explicite : Explosion, Final Gambit, Relic Song, Rollout, Meteor Beam, attaques de piégeage offensives et Future Sight. Leurs traitements divergent :
- Explosion, Final Gambit et Rollout n'ont pas les bonus KO standard ;
- Relic Song, Meteor Beam, trapping et Future Sight gardent la vérification de KO et les bonus KO additifs ;
- chaque move possède un score spécifique, détaillé dans la matrice §11.43.
Acid Spray reçoit +6 additionnel ; Pursuit, Fell Stinger, Sucker Punch, Counter/Mirror Coat et Destiny Bond ont également des handlers spéciaux.

**Risque de cohérence identifié :** un moteur qui applique systématiquement le pipeline standard à chaque attaque compterait à tort les bonus KO pour trois attaques, ou manquerait les bonus dédiés des autres. Le modèle doit utiliser des familles d'éligibilité/handlers explicites et une agrégation déclarative. Les nombres et probabilités sont propres à la source Run & Bun ; aucune adoption Sunset Arise ni validation runtime. Source déclarée non exhaustive. B5-DEC-01..09 restent ouverts.


### Addendum — filtres des capacités non offensives et fonctions dédiées

Le guide Run & Bun 1.07 établit que +6 est seulement le score de base usuel des capacités non offensives. Le moteur décrit aussi un filtre d'inutilité distinct (effet déjà présent, statut non applicable, etc.), des pénalités -20, des règles de répétition et des handlers spécifiques par move.

L'audit identifie plusieurs risques de confusion :
- hazards : score selon tour de présence / couches existantes ;
- Protect : statut/dégâts résiduels, first-turn-out, répétition et blocage après deux usages ;
- status moves : probabilités propres à paralysie, sommeil, poison, brûlure, et checks omis pour cause de bug ;
- setup : distinction offensive/défensive conditionnée par le moveset adverse, avec interdictions et exceptions par move ;
- recovery : fonction booléenne « should recover » distincte du score de move, tenant compte de la vitesse, du rendement de soin, des dégâts adverses et de Toxic ;
- doubles : soutien, Tailwind, Trick Room et Coaching dépendent de l'état du partenaire.

**Risque d'implémentation :** un moteur qui classe toutes ces capacités à +6 et applique ensuite une heuristique générique perdrait les conditions d'utilité, les probabilités, les blocages et les interactions partenaire. À l'inverse, appliquer un filtre générique de setup à tous les boosts serait faux (exceptions listées par le guide). Aucun de ces détails n'est encore une décision Sunset Arise. Source non exhaustive / bugs signalés ; B5-DEC-01..09 restent OPEN ; pas de validation runtime.


### Addendum — cohérence des branches doubles et choix action-cible

Le guide 1.07 et sa synthèse Atlas établissent une évaluation par couple capacité + cible possible. Un état de score cohérent doit inclure acteur, cible, partenaire, adversaires, immunités, objets et effets de terrain.

Points de vigilance :
- les attaques de zone ne reçoivent pas toutes un bonus générique ; le +1 vise certains handlers précis (Icy Wind/Electroweb et attaques spread de réduction Atk/SpA) ;
- Séisme/Magnitude ont des ajustements selon l'effet sur le partenaire, avec exclusion si celui-ci est immunisé ;
- Fling et certaines priorités peuvent être évalués selon une synergie avec l'objet du partenaire ;
- Follow Me/Helping Hand et Coaching intègrent une coordination partenaire ;
- Tailwind/Trick Room évaluent les vitesses sur le terrain entier ;
- les égalités entre couples action-cible sont aléatoires selon le guide.

La règle de switch double est en conflit entre deux copies : l'une expose les conditions génériques, l'autre limite le switch normal aux simples, sauf rares exceptions. Maintenir SOURCE_CONFLICT / UNKNOWN plutôt que d'arbitrer sans code.

**Risque d'architecture :** choisir d'abord un move puis une cible ne reproduit pas nécessairement le scoring de tous les couples move-cible. Les synergies partenaire et immunités changent le classement. Aucun test runtime ni validation Sunset Arise ; B5-DEC-01..09 restent ouverts.


### Addendum — séparation priorité / K.-O., ciblage allié et spread

Le guide 1.07 formule deux règles prioritaires distinctes : +6 de bonus de K.-O. si l'attaque prioritaire tue alors que l'IA est plus lente ; +11 additionnels sur tous les moves offensifs prioritaires si l'IA est plus lente et menacée de K.-O. par la cible. Un score calculé doit donc conserver les deux motifs séparément, sans les fusionner ni les oublier. Si le move est aussi le meilleur dégât, la base +6/+8 peut s'ajouter ; le maximum conditionnel des trois couches est +23/+25 avant autres bonus.

Le +1 en double pour attaque spread n'est pas générique : il est décrit pour Icy Wind/Electroweb et certaines réductions garanties Atk/SpA, seulement hors branche meilleure attaque. Earthquake/Magnitude et les priorités + Weakness Policy montrent des cas de ciblage/impact partenaire, mais ne constituent pas une politique globale de friendly fire.

Le guide ne précise pas Dragon Darts, l'agrégation de valeur multi-cible, la représentation interne des moves spread ni la génération des cibles légales. Ne pas supposer qu'un move spread reçoit un score additionné sur les cibles touchées. Maintenir ces points UNKNOWN.

**Risque de cohérence :** un moteur qui fusionne les deux bonus priorité/K.-O. ou généralise le bonus spread à toutes les attaques produirait des écarts ; un moteur qui ne distingue pas cible alliée et cible adverse manquerait les synergies Weakness Policy et les pénalités Earthquake. Pas de validation runtime ; B5-DEC-01..09 restent ouverts.


### Addendum — connaissance initiale de l'équipe adverse et prédiction dégâts / K.-O. (P1.11 tranche 15)

Le guide Run & Bun 1.07 déclare que l'IA connaît dès le début du combat l'équipe complète du joueur, avec ses stats, moves et Abilities. C'est une preuve de connaissance initiale du set, pas la preuve d'une connaissance universelle des objets adverses ou de toutes les données cachées. Le guide montre une exploitation effective du moveset adverse pour classifier des boosts (physique/spécial) et des talents pour les filtres d'utilité/immunité. Il distingue aussi le moveset connu de l'historique d'action (ex. dernière capacité utilisée pour Encore) et de l'état de combat courant.

La prédiction offensive repose sur des jets de dégâts aléatoires par attaque éligible ; la meilleure attaque reçoit +6/+8 (80/20), toutes les attaques létales sont ex aequo, puis les bonus de K.-O. (+6 si action avant la cible / priorité, +3 si plus lent) et autres bonus conditionnels sont ajoutés. Les attaques exclues du jet standard utilisent leurs handlers ; certaines conservent néanmoins le check de K.-O. Il est donc incohérent de réduire la décision à « choisir le move qui fait le plus de dégâts ».

La documentation ne révèle pas la formule du jet, ses bornes RNG, l'ordre complet des modificateurs, la nature exacte des statistiques connues, l'accès initial aux objets adverses, ni la mise à jour des informations cachées. L'extension communautaire du calculateur juxtapose dégâts et scores IA, mais ne valide pas le runtime. Ces lacunes sont inscrites UNKNOWN dans la matrice §11.47.

**Risque de cohérence :** mélanger données connues et état courant, considérer les objets adverses comme connus sans preuve, ou fusionner dégâts / KO / score final fausserait les décisions. Prévoir ces couches distinctes pour l'étude Sunset Arise ; aucune validation runtime, aucune B5-DEC clôturée, aucun code ou test moteur exécuté.


### Addendum — code communautaire de prédiction IA : confrontation et limites (P1.11 tranche 16)

Le dépôt `SynchEleven/rnb-calc-ultimate` contient un prédicteur communautaire `calc/src/ai.ts` (2 621 lignes, blob consulté `f60db1264b0a53b10f7e5c9ebec224ffc4bc5c28`). Son README le présente comme calculateur / battle planner qui crédite le guide Croven ; ce n'est pas le code source du jeu. Le classer SECONDARY_IMPLEMENTATION, jamais SOURCE_RUNTIME.

Le code consomme des résultats de calcul de dégâts et leur `damageRolls()`, construit des distributions, plafonne les dégâts aux PV courants de la cible, énumère les combinaisons de jets et détermine les meilleurs dégâts / égalités létales. Il ajoute ensuite des bonus probabilistes et déduit des checks K.-O./2HKO/3HKO depuis les meilleurs jets adverses. Il utilise aussi l'état courant et des options de contexte. Il représente les égalités finales par distribution de probabilité, ce qui modélise le tirage aléatoire décrit par le guide sans reproduire le générateur RNG du jeu.

Le README reconnaît des limites : défauts sur certains statuts et bonus K.-O. de moves de baisse, multi-coups à compléter, checks Explosion/Final Gambit/Rollout à revoir, plusieurs moves incomplets, et couverture doubles largement TODO. Ces défauts ne doivent pas être attribués au runtime original. Une implémentation secondaire n'est ni une preuve d'exécution ni un oracle fiable sur les branches non finies.

**Risque de cohérence évité :** confondre le modèle probabiliste d'un calculateur avec le comportement RNG du jeu ; considérer les résultats de dégâts pré-calculés comme une preuve de la formule runtime ; ou généraliser ses bugs à Run & Bun. Matrice B5 §11.48 et brief §58 séparent désormais preuve descriptive, implémentation secondaire et runtime inconnu. Aucun test/build/benchmark de ce dépôt ni test moteur exécuté ; P1.11 et les neuf décisions B5 restent ouvertes ; aucun code ou fichier P2 modifié.

### Addendum — confrontation détaillée des handlers IA communautaires (P1.11 tranche 17)

La lecture statique de calc/src/ai.ts approfondit le constat de la tranche 16. Le prédicteur communautaire construit des distributions de dégâts et applique des handlers de K.-O., priorité, setup, statut, soin et protection, mais plusieurs branches sont explicitement incomplètes ou hypothétiques.

Points de cohérence :
- **K.-O. / priorité :** les bonus +6/+3 et le +11 défensif sont codés dans des chemins séparés ; le code assimile toutefois une égalité de vitesse à « IA plus rapide » (>=). Ne pas substituer cette hypothèse à la règle du guide.
- **Multi-coups :** Dragon Darts est répertorié comme deux coups, mais le calculateur signale lui-même que les dégâts multi-coups nécessitent une mise à jour. Les listes fixes ne démontrent pas la distribution runtime.
- **Exceptions :** les K.-O. Explosion/Final Gambit/Rollout sont explicitement déclarés à revoir. Un handler Final Gambit ne résout pas le problème général.
- **Setup / statut :** Tail Glow porte un TODO de test ; Sleep Talk est supposé/incomplet ; Flame Charge est une hypothèse ; le README déclare un défaut de scoring des statuts et des bonus K.-O. erronés possibles sur certaines baisses de stats.
- **Soin / météo :** Morning Sun/Synthesis/Moonlight utilisent encore une approximation 100 % en soleil ; README confirme que la fraction est erronée.
- **Protection / doubles :** Protect porte un TODO doubles ; Tailwind, Trick Room, Helping Hand, Follow Me et Coaching sont simplifiés, pénalisés ou non implémentés en double. Le README compte environ quinze TODO doubles.
- **Post-KO :** le prédicteur n'établit pas la logique Post-KO/switch volontaire documentée ; l'affichage déterministe du Battle Planner ne doit pas être confondu avec le score de switch.

Le guide 1.07 demeure la source descriptive de premier rang. Le dépôt communautaire est une implémentation secondaire utile pour produire des cas limites, non un oracle. Les divergences de copies du guide et les zones sans règle explicite restent ouvertes. Aucun test/build/benchmark ni test moteur n'a été exécuté ; aucune règle Sunset Arise adoptée ; P1.11 et B5-DEC-01..09 restent ouverts ; aucun code/P2 modifié.

### Addendum — statuts, contrôle adverse et immunités (P1.11 tranche 18)

La comparaison statique des branches statut et contrôle adverse confirme une concordance partielle entre le guide 1.07 et le calculateur, mais révèle des limites propres à l'outil secondaire.

- Paralysie : handler +7/+8 et pénalité probabiliste -1 à 50 % ; filtres codés pour statut déjà présent, Limber et types Ground/Electric selon le move.
- Brûlure : base +6, bonus à 37 % selon move physique côté joueur et Hex ; le code utilise les dégâts calculés comme proxy du moveset.
- Sommeil : base +6, bonus probabiliste 25 %, refus pour certaines capacités d'immunité, statut existant et terrains Electric/Misty ; TODO doubles et liste de statusApplyingMoves incomplète.
- Poison : base +6 et branche à 38 % ; Corrosion et types Poison/Steel codés. Le README reconnaît un bug de scoring sur cible déjà affectée.
- Taunt : conditions +9 et score par défaut +5 concordent avec le guide ; le calculateur ajoute -40 si l'option cible déjà Taunted est active.
- Encore : +7 rapide/encouragé ; +5 avec bonus +1 à 50 % si plus lent ; refus premier tour. Le code suppose +6 par défaut lorsque l'IA est rapide sans encouragement, cas que le guide ne détaille pas.
- Immunités : les contrôles visibles sont spécifiques aux moves et ne constituent pas une matrice exhaustive. Magic Bounce, Safeguard et autres interactions ne peuvent être déclarés absents du runtime sur la seule base de cette lecture.

Le guide reste SOURCE_DOCUMENTED et non exhaustif ; calculateur SECONDARY_IMPLEMENTATION ; runtime UNKNOWN. Séparer légalité, filtre d'utilité, score/bonus et filtre final. Aucun test/build/benchmark, aucune validation runtime, aucune modification du code ou de P2 ; P1.11 et B5-DEC-01..09 ouverts.


## Addendum — Tranche 19 : protections, contre-attaques et interactions

La confrontation guide 1.07 / calculateur communautaire met en évidence une divergence importante sur Counter/Mirror Coat : le guide ne pénalise -20 que si l’IA serait mise K.-O. sans Sturdy/Focus Sash actif, tandis que le calculateur secondaire exige Sturdy ou Focus Sash à 100 % PV comme condition générale pour éviter -20. Cette divergence ne permet pas de conclure au comportement runtime.

Substitute et Imprison présentent une correspondance générale des scores documentés, avec des garde-fous supplémentaires dans le calculateur (Substitute déjà actif, cible déjà emprisonnée) et des valeurs de refus différentes (-40 secondaire contre -20 guide pour Substitute). La confusion est documentée comme facteur d’incitation pour la paralysie, sans score universel identifié pour les moves qui infligent confusion.

Les protections sont regroupées dans le calculateur (Protect, King’s Shield, Spiky Shield, Baneful Bunker, Detect), mais les effets secondaires propres à chaque move ne sont pas modélisés séparément dans ce handler ; le guide assimile explicitement King’s Shield à Protect et décrit les statuts/dégâts résiduels, les répétitions et le cas du premier tour. Le code signale un TODO doubles.

Les objets/talents visibles sont des conditions contextuelles, non une matrice complète : Rest (Lum/Chesto et talents/synergies), Trick/Switcheroo (Toxic Orb, Flame Orb, Black Sludge, Iron Ball, Lagging Tail, Sticky Barb), Sturdy/Focus Sash pour Counter, Infiltrator et moves sonores pour Substitute, ainsi que plusieurs talents anti-baisse/setup. Les absences du calculateur ne prouvent pas une absence dans le runtime.

Statut probatoire : guide = SOURCE_DOCUMENTED non exhaustif ; calculateur = SECONDARY_IMPLEMENTATION ; runtime = UNKNOWN. Aucune exécution de tests, build, benchmark ou validation runtime ; aucun code du jeu ni fichier P2 modifié. P1.11 reste ouverte.


## Addendum — Tranche 20 : séparation switch volontaire / Post-KO

Le switch volontaire est une branche rare et probabiliste documentée séparément du remplacement après K.-O. Déclenchement documenté : tous les moves disponibles sont inefficaces (score ≤ -5), au moins un Pokémon de réserve satisfait la condition de vitesse/survie (plus rapide et non OHKO, ou plus lent et non 2HKO), et l’actif IA n’est pas sous 50 % PV ; switch à 50 %. La sélection du candidat suit le classement Post-KO, avec un filtre d’éligibilité additionnel. Une copie de la documentation limite le switch normal aux combats simples, sauf exceptions rares en doubles.

Le classement Post-KO est documenté par scores +5/+4/+3/+2/+1/0/-1, avec Ditto +2 et Wynaut/Wobbuffet +2 sous condition, et tie-break au premier de l’ordre d’équipe. Le Battle Planner secondaire reproduit ces scores et la règle d’ordre, mais son égalité de vitesse générique utilise strictement `>`, contrairement au traitement Wynaut/Wobbuffet en `>=`. Le README du calculateur déclare le pourcentage de switch comme encore manquant ; `calc/src/ai.ts` ne fournit pas de handler de switch volontaire identifié.

Une autre transcription signale un bug possible dans le test de viabilité des réserves (un candidat rapide ferait considérer à tort les suivants comme rapides). Ce point est conservé comme anomalie documentaire à vérifier, non comme vérité runtime.

Conclusion : modéliser en étapes distinctes le déclencheur volontaire, la viabilité des réserves, le seuil PV, la probabilité, le classement Post-KO et le filtre final. Guide et document Post-KO = SOURCE_DOCUMENTED ; Battle Planner = SECONDARY_IMPLEMENTATION ; runtime = UNKNOWN. Aucun test moteur/build/benchmark ou validation runtime ; aucun code du jeu ni P2 modifié. P1.11 reste ouverte.


## Addendum — Tranche 21 : sélection Post-KO vs effets d'entrée

Le document Post-KO Run & Bun donne un score fondé sur vitesse, OHKO et comparaison des dégâts en pourcentage, sans indiquer explicitement que les hazards d'entrée sont simulés dans le classement. Le filtre de switch volontaire ne précise pas non plus si sa vérification OHKO/2HKO utilise les PV après hazards : ce point reste UNKNOWN.

Dans le Battle Planner communautaire, `predictAISwitchIn` calcule les scores avant hazards. `performSwitch` applique ensuite `applyEntryHazards` au Pokémon choisi. Le simulateur implémente Stealth Rock, Spikes, Toxic Spikes et Sticky Web, avec Magic Guard comme immunité globale dans ce handler ; les autres conditions sont simplifiées. Focus Sash est géré dans une fonction de simulation de dégâts distincte, non appelée par le score Post-KO observé. Sturdy n'est pas intégré à ce score.

Ce constat décrit uniquement l'outil secondaire. Il ne permet pas de conclure que Run & Bun sélectionne ses remplaçants sans anticiper les hazards. Recommandation de modélisation : séparer sélection/score du candidat et simulation des effets d'entrée, en laissant l'intégration prédictive des hazards en attente de preuve primaire.

SOURCE_DOCUMENTED pour les scores ; documentation silencieuse sur l'intégration hazards ; SECONDARY_IMPLEMENTATION pour le Battle Planner ; runtime UNKNOWN. Aucun test runtime/build/benchmark ; aucun code du jeu ni P2 modifié.

## Addendum — Tranche 22 : capacités switch-in et prédiction Post-KO

Le guide 1.07 et le document Post-KO ne donnent pas de règle reliant Intimidate, Trace, Download, météo ou terrains d'entrée au score du remplaçant. La bonne qualification est SILENT / UNKNOWN, et non « non utilisé ».

Le Battle Planner secondaire calcule les scores à partir des vitesses, PV et dégâts du snapshot. Le chemin `predictAISwitchIn` → `scoreAISwitchIn` n'expose pas de projection des capacités d'entrée, de météo ou de terrain. Le chemin `performSwitch` charge le candidat, réinitialise ses boosts et appelle `applyEntryHazards`; ce dernier ne gère que les hazards et quelques exceptions, pas un ensemble complet d'effets switch-in. Les données d'espèces/capacités ne prouvent pas le déclenchement de ces effets dans le simulateur.

Pour l'architecture, conserver classement, effets d'entrée et état post-entrée comme couches distinctes. Aucune conclusion runtime ne peut être tirée de l'absence de handler dans l'outil communautaire. Heavy-Duty Boots et Air Balloon ne figurent pas dans le handler hazards inspecté ; portée limitée à ce fichier. Aucun test moteur/build/benchmark, aucun code du jeu ni P2 modifié.
