# B5 — Crosswalk des fixtures tactiques avec Run & Bun 1.07

**Responsable :** P2 / ChatGPT  
**Date :** 21 décembre 2026  
**Statut :** revue de couverture documentaire ; aucune fixture exécutée et aucun coefficient Sunset Arise approuvé.

## Objet

Relier les mécanismes Run & Bun 1.07 extraits dans `B5_RUN_AND_BUN_COMPARATIVE_CALIBRATION.md` aux fixtures B5 déjà présentes dans `BATTLE_AUTHORITY_FIXTURE_PACK_V1.md`. L'objectif est d'identifier les garanties déjà représentées, les assertions encore trop génériques et les cas à ajouter seulement après arbitrage P1.

## Étape 1 — Inventaire des fixtures B5 existantes

La version V1.16 du pack contient les fixtures tactiques suivantes :

| Fixture existante | Couverture documentaire |
|---|---|
| `BA-FX-B5-LEGAL-ACTION-FILTER-01` | Filtrage avant scoring des actions illégales/indisponibles. |
| `BA-FX-B5-KO-VS-DAMAGE-01` | Arbitrage qualitatif K.-O. contre dégâts et ordre. |
| `BA-FX-B5-ACCURACY-RISK-01` | Risque de précision comparé à la puissance. |
| `BA-FX-B5-STATUS-IMMUNITY-01` | Immunité et effet de statut impossible. |
| `BA-FX-B5-SETUP-SURVIVAL-01` | Setup contre risque de K.-O. avant bénéfice. |
| `BA-FX-B5-HEAL-VS-ATTACK-01` | Soin/objet contre attaque et coût d'action. |
| `BA-FX-B5-VOLUNTARY-SWITCH-COST-01` | Valeur du switch contre tour cédé et hazards d'entrée. |
| `BA-FX-B5-SWITCH-LOOP-GUARD-01` | Prévention de cycles de switch stériles. |
| `BA-FX-B5-ITEM-STOCK-AND-ACTION-01` | Stock fini et consommation de l'action par objet. |
| `BA-FX-B5-DOUBLE-JOINT-OPTIMIZATION-01` | Évaluation conjointe des actions/cibles en double. |
| `BA-FX-B5-MEGA-OPTION-COMPARE-01` | Comparaison Méga + attaque contre alternatives, sous règles B7. |
| `BA-FX-B5-WILD-PROFILE-SCOPE-01` | Profondeur tactique selon profil de rencontre déclaré. |
| `BA-FX-B5-TIEBREAK-RNG-ISOLATION-01` | Départage RNG reproductible et isolé. |
| `BA-FX-B5-SCORE-NO-CHEAT-01` | Absence de bonus cachés aux règles de combat. |

Les 12 fixtures de frontière d'information de V1.15 restent complémentaires ; elles ne prouvent pas le scoring tactique.

## Étape 2 — Correspondance avec les mécanismes Run & Bun

| Mécanisme Run & Bun | Fixture B5 existante | Couverture | Limite précise |
|---|---|---|---|
| Meilleur dégât vs K.-O. lent/rapide | `KO-VS-DAMAGE` | Partielle | Aucun calcul numérique, ordre de vitesse, priorité ou probabilité chiffrée n'est asserté. |
| Bonus de K.-O. selon vitesse | `KO-VS-DAMAGE` | Partielle | Les catégories fast/slow kill Run & Bun ne sont pas reproduites comme règles Sunset Arise. |
| Précision/risque d'échec | `ACCURACY-RISK` | Générique | Aucun barème de précision ni calcul d'espérance validé. |
| Immunités/statuts déjà présents | `STATUS-IMMUNITY` | Partielle | Pas de couverture item/move par move ni des probabilités propres à Run & Bun. |
| Pièges, boosts et setup | `SETUP-SURVIVAL` | Partielle | Pas de fixtures dédiées à chaque règle spécifique (Stealth Rock, Sticky Web, Belly Drum, Agility…). |
| Soins / Rest | `HEAL-VS-ATTACK` | Générique | Pas de test du sous-algorithme « Should AI Recover », ni des seuils 85 %/PV max documentés. |
| Protect / King's Shield / répétition | Aucune fixture spécifique | Non couvert explicitement | La fixture setup/survie ne prouve pas la pénalité de répétition ou les conditions de protection. |
| Tailwind / Trick Room / Fake Out | `DOUBLE-JOINT-OPTIMIZATION` | Partielle | Pas de comparaison explicite des vitesses ni de score par effet de terrain. |
| Attaques de contrôle (Taunt, Counter/Mirror Coat, statuts) | `STATUS-IMMUNITY` | Partielle | Les conditions de cible, dégâts attendus et risques de contre ne sont pas détaillés. |
| Remplacement Post-KO -1 à +5 | Aucune fixture dédiée | Non couvert explicitement | B5 mentionne les critères, mais aucun cas n'assert les sept catégories ni le départage par ordre de party. |
| Bonus Ditto / Wynaut / Wobbuffet | Aucune fixture dédiée | Non couvert explicitement | Espèces et pertinence pour le roster Sunset Arise non confirmées. |
| Filtre de switch volontaire (≤ -5, actif ≥50 %, 50 %) | `VOLUNTARY-SWITCH-COST`, `SWITCH-LOOP-GUARD` | Partielle | Les seuils Run & Bun ne sont pas approuvés et ne doivent pas être codés comme attentes B5. |
| Égalités d'action | `TIEBREAK-RNG-ISOLATION` | Générique | Run & Bun rapporte un tirage parmi les scores égaux ; B5 n'a pas encore choisi ce comportement. |
| Évaluation double action-cible | `DOUBLE-JOINT-OPTIMIZATION` | Structurelle | Le scoring exact Run & Bun en double n'est pas reproduit ni benchmarké. |
| Connaissance préalable équipe complète | Fixtures d'observation V1.15 | Couverture de la frontière | Run & Bun connaît l'équipe complète selon son guide ; Sunset Arise garde le scouting bloqué sans P1-11-A/B. |

## Étape 3 — Assertions que P2 peut préparer sans arbitrage fonctionnel

Les assertions suivantes sont des invariants d'architecture et de test, non des choix de poids :

1. **Légalité avant score :** une action à 0 PP, bloquée, sans cible ou interdite n'entre jamais dans la compétition de scores.
2. **Séparation des sous-systèmes :** le score d'action et le score Post-KO ne sont pas comparés sur une même échelle.
3. **Séparation switch volontaire :** le filtre d'éligibilité au switch, le classement du remplaçant et la revalidation par le moteur sont trois étapes distinctes.
4. **Entrées d'observation autorisées :** un profil tactique n'obtient pas les statistiques, moves, talents ou objets cachés par simple niveau de difficulté.
5. **RNG :** les tirages tactiques, s'ils sont retenus par P1, doivent être identifiables et reproductibles en test ; la graine et les résultats futurs ne sont pas visibles dans l'observation.
6. **Pas de triche :** aucun score ne modifie les dégâts, la précision, les PP, les stats, l'ordre réel ou la légalité du moteur.
7. **Traçabilité :** une décision de test doit pouvoir exposer critères, versions de paramètres, candidats légaux, scores et motif de départage, sans divulguer de données privées au joueur.

## Étape 4 — Cas tactiques à préparer après décision P1

| Cas candidat | Dépendance P1 | Précondition pour devenir une fixture normative |
|---|---|---|
| Fast kill vs slow kill avec valeurs Run & Bun | P1.11 profil(s) et échelle | P1 décide si les catégories et valeurs sont reprises ou adaptées. |
| Score +6/+8 probabiliste du meilleur dégât | P1.11 scoring offensif | Probabilités, tirage et sens exact du score confirmés. |
| Pièges/Protect/boosts/soins avec scores spécifiques | P1.11 catalogue de tactiques | Périmètre de moves et effets réellement présents dans Sunset Arise confirmé. |
| Barème Post-KO -1 à +5 | P1.11 sélection des remplaçants | Définition de dégâts projetés, vitesse, priorité, hazards et égalité arbitrée. |
| Bonus espèces | P1.11 + roster P1.12/P1.16 | Espèces présentes et pertinence de design confirmées. |
| Switch volontaire et seuils | P1.11 fréquence et filtre | Conditions et politique simple/double arbitrées. |
| Deux profils de fidélité | P1.11 profils | Capacité exacte de chaque profil, connaissance autorisée et critères d'acceptation définis. |

Aucun de ces cas ne doit être ajouté comme résultat attendu exact tant que les valeurs restent non approuvées.

## Étape 5 — Recommandation de clôture documentaire

Le corpus actuel couvre les invariants structurels (légalité, observation, équité, action double, switch sans boucle et départage isolé), mais pas la reproduction chiffrée de Run & Bun. Le manque n'est pas un défaut de traçabilité : il dépend principalement de décisions P1 et de la disponibilité des données de rencontre/roster.

**Recommandation P2 :** garder les fixtures V1.15/V1.16 comme socle d'invariants ; ne pas dupliquer leurs cas génériques. Une fois P1-11 arbitrée, créer un addendum de fixtures chiffrées versionné, séparant profil « référence inspirée » et profil « reproduction Run & Bun », avec paramètres attendus explicitement approuvés.

**État :** audit documentaire seulement. Aucune fixture exécutée ; aucun score Sunset Arise, seuil, probabilité ou profil adopté. P1 conserve l'autorité fonctionnelle.

## Étape 6 — Spécification des lacunes de couverture

L'audit des 14 fixtures V1.16 montre qu'elles sont volontairement qualitatives. Pour rendre les deux profils comparables sans préjuger des arbitrages P1, les cas ci-dessous définissent les entrées et assertions à rendre observables, mais aucun score attendu Sunset Arise. Ils complètent les fixtures existantes sans les remplacer.

### 6.1 Offensif : dégâts, K.-O. et risque

| Cas candidat | Entrées minimales à figer | Assertions neutres de profil | Décision P1 encore requise |
|---|---|---|---|
| B5-CAND-OFF-DAMAGE-VS-SLOW-KO | candidats légaux, dégâts projetés, vitesse/priorité, PV et séquence de résolution | distinguer K.-O. avant action adverse, K.-O. après action adverse et dégâts sans K.-O. ; aucun candidat illégal ne participe | barème et bonus de vitesse |
| B5-CAND-OFF-ACCURACY-EXPECTED-VALUE | puissance, précision, immunité, modificateurs autorisés, conséquences d'un échec | séparer dégâts conditionnels et risque d'échec ; ne pas traiter une attaque immunisée comme dégâts possibles | formule d'espérance et poids de précision |
| B5-CAND-OFF-PRIORITY-REVERSAL | priorité, vitesse effective, effets de terrain/statut et ordre Gen 9 | l'ordre projeté respecte le moteur ; la priorité peut modifier la classe fast/slow sans modifier les règles | définition des catégories de K.-O. et bonus |

### 6.2 Non offensif : effets à valeur conditionnelle

| Cas candidat | Entrées minimales à figer | Assertions neutres de profil | Décision P1 encore requise |
|---|---|---|---|
| B5-CAND-SETUP-HAZARD-LAYERS | couches déjà posées, côté visé, immunités/vol, réserves connues légalement | valeur marginale dépend des couches existantes et des cibles réellement accessibles à l'observation | barèmes distincts Stealth Rock/Spikes/Toxic Spikes/Sticky Web |
| B5-CAND-PROTECT-REPEAT | historique d'utilisation, protection active, menace adverse, tour actif | distinguer première utilisation, répétition et absence d'effet utile | pénalité exacte et probabilités |
| B5-CAND-SPEED-CONTROL | vitesses des actifs visibles, Tailwind/Trick Room actif, durée et partenaires | évaluer l'effet sur l'ordre réel des actions, pas sur une comparaison abstraite | seuils et scores Tailwind/Trick Room |
| B5-CAND-RECOVERY-PREDICATE | PV actuels/max, montant de soin, dégâts entrants projetés, poison/météo et état de sommeil | séparer utilité du soin, capacité à survivre et coût d'action ; ne pas créditer un soin empêché/inutile | prédicat Should AI Recover, seuils PV et Rest |
| B5-CAND-COUNTER-CONTROL | type de dégâts entrant, dégâts projetés, Sturdy/Sash si connus à l'IA, statut et immunité | Counter/Mirror Coat/Provoc/statuts ne reçoivent de valeur que si leur condition réelle peut se produire | poids et branches spécifiques par action |

### 6.3 Remplacement Post-KO et switch volontaire

| Cas candidat | Entrées minimales à figer | Assertions neutres de profil | Décision P1 encore requise |
|---|---|---|---|
| B5-CAND-POSTKO-ALL-CATEGORIES | réserves légales, vitesse, K.-O. projeté, pourcentages de dégâts infligés/reçus | le classement Post-KO est un sous-système distinct du score d'action ; une catégorie doit être déterminée par des conditions explicites | adoption/adaptation du barème documenté -1 à +5 |
| B5-CAND-POSTKO-TIE-PARTY-ORDER | deux réserves ex æquo, ordre de party stable | le départage suit exclusivement la politique approuvée et reste reproductible | ordre de party ou autre départage |
| B5-CAND-POSTKO-SPECIAL-SPECIES | espèce et conditions d'éligibilité issues du roster approuvé | aucun bonus d'espèce ne s'applique à une espèce absente/non éligible | pertinence des bonus Ditto/Wynaut/Wobbuffet |
| B5-CAND-VOLUNTARY-SWITCH-GATES | scores d'actions légales, PV actif, viabilité de chaque réserve, hazards, format | filtre d'éligibilité → éventuel tirage → classement réserve → revalidation moteur ; aucune étape ne se substitue à une autre | seuils, taux, cas doubles et exceptions |

### 6.4 Deux profils : matrice de comparaison sans valeur présumée

Pour chaque cas candidat, la future fixture devra enregistrer deux résultats séparés :
- Profil inspiré : paramètres propres au profil simplifié, définis et approuvés par P1 ; les différences de décision doivent être intentionnelles et explicables.
- Profil fidèle à Run & Bun 1.07 : seulement les branches documentées et applicables aux mécaniques réellement présentes ; les incertitudes de source, les adaptations Gen 9 et les exclusions de bugs doivent être explicites.

Un résultat de profil ne peut être déclaré fidèle que si chaque branche comparée porte une provenance, une règle de correspondance et une limite connue. Les éléments absents ou ambigus dans la documentation externe doivent rester marqués non vérifiés, pas être complétés par intuition.

### 6.5 Schéma minimal de fixture numérique après arbitrage

Chaque futur cas chiffré devra conserver : identifiant de fixture, règle source, identifiant de profil, version des paramètres, état de combat initial, observation réellement autorisée, candidats légaux, calculs intermédiaires, score final, éventuel tirage RNG avec seed de test contrôlée hors observation IA, résultat attendu, raison du résultat et statut de validation.

Les scores, probabilités, seuils et valeurs attendus sont volontairement absents de ce crosswalk tant que P1 n'a pas arbitré les profils. Les données d'équipe/scénario ne doivent pas être fabriquées.

## Étape 7 — Champs de trace de calcul

La source détaillée des couches est [B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md](B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md). Les douze familles de cas candidats du §6 doivent, lorsqu'elles seront instanciées après arbitrage, conserver les champs de trace suivants :
- filtre d'utilité et ensemble des actions/cibles légales ;
- dégâts projetés par candidat et jet de dégâts utilisé ;
- indicateur meilleure attaque ;
- test K.-O. et ordre vitesse/priorité ;
- bonus génériques et modificateurs spécifiques, dans des champs séparés ;
- branches probabilistes, résultat de chaque tirage et identifiant de trace RNG de test ;
- score final, rang, égalité éventuelle et choix retenu ;
- version du profil et provenance de chaque règle.

Pour les fixtures de récupération, enregistrer aussi le rendement de soin utilisé, les dégâts entrants projetés, les conditions bloquantes, le chemin de décision du prédicat « Should AI Recover » et le score final de Recover/Rest. Les seuils aux bornes non spécifiées dans la source ne doivent pas être transformés en attentes numériques.

Ce schéma rend les calculs auditables sans présumer des valeurs des deux profils. Il n'autorise pas l'utilisation d'informations cachées du joueur.

## Étape 8 — Couverture des moves spéciaux

Le catalogue détaillé est dans [B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md](B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md), §8. Il permet de préciser les cas candidats suivants, à instancier seulement si le contenu Sunset Arise les rend applicables :

| Famille | Règle source à vérifier | Risque de mauvaise interprétation |
|---|---|---|
| Pursuit | seuils PV, K.-O., vitesse et cumul | omettre le +3 vitesse ou doubler le bonus K.-O. |
| Sucker Punch | utilisation au tour précédent et pénalité 50 % | dépendre à tort de la réussite/échec précédente |
| Fell Stinger | stage Attaque, K.-O., vitesse, score total | ajouter deux fois le score générique |
| Future Sight | état de vitesse/survie et bonus spécial | confondre K.-O. différé et K.-O. immédiat |
| Relic Song | forme Meloetta et bonus K.-O. | ignorer la forme ou le cumul |
| Rollout | score fixe +7 | lui appliquer le calcul standard de dégâts/K.-O. |
| Counter/Mirror Coat | split pur, survie, Sturdy/Sash, statuts | traiter une cible mixte comme mono-split |
| Shell Smash | survie après baisse, White Herb, stages | calculer uniquement sur l'état initial |
| Belly Drum | incapacité cible, survie, Sitrus Berry | ignorer le soin d'objet |
| Coaching | partenaire, stages, Contrary, double | évaluer le move sans son partenaire |

Les tests devront enregistrer score spécial et score générique dans des champs séparés et marquer chaque règle comme additive, total spécial, fixe ou pénalité. Les scores attendus restent soumis à P1.


## Étape 9 — Couverture candidate des actions non offensives

La trace détaillée des règles et de leurs ambiguïtés figure dans [B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md](B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md), §9. Les cas suivants complètent le crosswalk et restent non normatifs jusqu'à arbitrage P1.

| ID candidat | Entrées minimales | Assertions de traçabilité | Décision P1 requise |
|---|---|---|---|
| B5-CAND-HAZARD-FIRST-VS-LATER | hazard choisi, premier tour ou non, couches présentes, immunités et réserves observables | différencier le barème de premier tour, tours suivants et Sticky Web ; conserver la valeur marginale | scores, réduction par couches et périmètre du profil inspiré |
| B5-CAND-PROTECT-HISTORY | Protect/King's Shield, historique, présence, statut, menace bloquée | première utilisation et répétition doivent être des branches distinctes ; tirage isolé | pénalités exactes et politique RNG |
| B5-CAND-TAILWIND-TRICKROOM | vitesses effectives, priorité, actifs/partenaires, terrain et durée | résultat fondé sur l'ordre réel Gen 9 ; état déjà actif empêche une pose redondante | barèmes et règles de durée |
| B5-CAND-STATUS-UTILITY | statut, immunité, PV cible, attaques visibles, synergies, terrain | distinguer admissibilité, base, bonus, pénalité et probabilité | quelles synergies/mécaniques intégrer à chaque profil |
| B5-CAND-TAUNT-SETUP | move, cible, capacité de la cible à agir, Trick Room/écrans/Defog, vitesses | bonus Taunt seulement si effet tactiquement pertinent ; setup vérifié après boost | conditions et poids |
| B5-CAND-RECOVERY-BOUNDARIES | PV exacts, soin projeté, dégâts entrants, statut, météo, vitesse | prédicat de soin et score d'action séparés ; tester les valeurs juste sous/au-dessus des seuils connus sans présumer les égalités | choix des frontières non documentées et adaptation du prédicat |
| B5-CAND-DOUBLE-SUPPORT-PAIR | partenaire, stages, Contrary, actions combinées, cibles | l'action de soutien doit être évaluée dans le contexte du partenaire et des couples action-cible | sous-ensemble double de chaque profil |

Les fixtures devront inclure les valeurs aux frontières (par exemple 40/50/66/70/85 %) uniquement comme cas d'observation ; les résultats attendus aux égalités ne seront définis qu'après source complémentaire ou décision P1. Aucun score attendu n'est attribué ici.


## Étape 10 — Recoupement par calculateur communautaire

Le §12 de [B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md](B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md) documente l'inspection statique de `SynchEleven/rnb-calc-ultimate`. Ce calculateur recoupe la distribution +6/+8 (80/20), le calcul du meilleur dégât, les bonus de K.-O., une partie du prédicat de récupération et le classement Post-KO. Il reconnaît cependant des limites explicites sur les moves de sacrifice, les multi-coups, les critiques et de nombreuses branches doubles.

**Conséquence pour les fixtures :** ajouter, après arbitrage P1, des cas qui vérifient la conservation des distributions de scores (pas seulement leur moyenne), la séparation entre K.-O. générique et moves spéciaux, les bornes du prédicat de récupération, et les égalités Post-KO. Le calculateur reste une reconstruction communautaire : il ne constitue ni un oracle runtime Run & Bun, ni une validation Gen 9, ni une source d'autorité pour les paramètres Sunset Arise.

Aucun résultat attendu chiffré n'est ajouté ici. Les fixtures restent candidates et non exécutées.


## Étape 11 — Recoupement documentaire des branches non offensives

Le registre de preuve et les familles de règles non offensives sont détaillés dans [B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md §17](B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md). Les familles couvertes comprennent protection, hazards, Sticky Web, Tailwind/Trick Room, Helping Hand/Follow Me, Coaching, statuts, Toxic, setup, Taunt, Encore, Counter/Mirror Coat, sacrifice, Destiny Bond, récupération et switch volontaire.

**Règle de construction des fixtures :** chaque cas devra séparer éligibilité/exclusion, branche, score de base, modificateurs conditionnels, distribution, classement et choix final. Les probes de seuil (40/50/66/70/85 %, 10/33/66 %, 20 %) restent sans oracle aux frontières tant que les opérateurs et arrondis ne sont pas confirmés. Les cas doubles attendent l'état partenaire/cible et le scheduler B2. Les moves/talents/objets doivent être confirmés dans le contenu Sunset Arise avant CONTENT_VERIFIED.

Le guide 1.07 est explicitement non exhaustif ; les deux pages Scribd consultées sont des copies du même document et ne constituent pas deux sources indépendantes. SOURCE_VERIFIED décrit uniquement la transcription documentaire. Aucun arbitrage P1, fixture exécutable, test, benchmark ou validation runtime n'est revendiqué.
