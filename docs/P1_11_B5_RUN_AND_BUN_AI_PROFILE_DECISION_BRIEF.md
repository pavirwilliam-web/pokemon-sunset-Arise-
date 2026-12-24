# Brief d'arbitrage propriétaire — P1.11 / IA adverse B5 et référence Run & Bun 1.07

**Statut :** soumis à décision du propriétaire ; aucune option ci-dessous n'est considérée approuvée.  
**Responsabilité :** P1 décide les comportements fonctionnels. P2/IA2 assure la traçabilité, les contrats et la cohérence technique après arbitrage.  
**Sources :** `GEN9_ADVENTURE_OPPONENT_AI.md`, `B5_AI_TACTICAL_DECISION_MATRIX.md`, `B5_RUN_AND_BUN_COMPARATIVE_CALIBRATION.md`, `B5_RUN_AND_BUN_FIXTURE_CROSSWALK.md`, `B5_AI_INFORMATION_ACCESS_MATRIX.md`, `P1_OWNER_DECISION_REGISTER.md` P1-11-A/B.

## 1. Objet de la décision

Le propriétaire a demandé deux profils d'IA adverses :
- un profil moins difficile, inspiré des raisonnements et calculs de Run & Bun ;
- un profil visant une fidélité exacte à l'IA Run & Bun 1.07.

Cette demande ne doit pas être interprétée comme l'autorisation de copier des valeurs sans adaptation, d'utiliser des informations cachées, ni de reproduire des bugs signalés. Les deux profils doivent rester dans les règles de combat Gen 9 et dans les données/mécaniques réellement présentes dans Sunset Arise.

## 2. Neuf arbitrages fonctionnels à confirmer

| ID | Question | Options à arbitrer | État conservatoire |
|---|---|---|---|
| B5-DEC-01 | Quel est le sens exact du profil « inspiré Run & Bun » ? | A. Même architecture de scoring mais nombre réduit de critères ; B. mêmes critères, barème simplifié ; C. autre définition. | Aucun profil n'est encore spécifié numériquement. |
| B5-DEC-02 | Quel est le périmètre du profil « fidèle Run & Bun » ? | A. Reproduction des règles publiées applicables ; B. reproduction limitée aux mécaniques présentes dans Sunset Arise ; C. reproduction avec adaptations Gen 9 documentées. | Fidélité au guide publié ne signifie pas accès au code source ni reproduction des bugs. |
| B5-DEC-03 | Le barème offensif est-il repris ? | A. +6/+8 meilleur dégât, +9/+11 slow KO, +12/+14 fast KO ; B. adaptation chiffrée ; C. nouvelle échelle. | Valeurs externes non adoptées. |
| B5-DEC-04 | Comment traiter les actions non offensives ? | A. Base +6 et exceptions Run & Bun ; B. barème propre ; C. seulement les familles tactiques sans scores identiques. | Aucun score de base Sunset Arise approuvé. |
| B5-DEC-05 | Quel algorithme de remplacement après K.-O. retenir ? | A. Barème discret -1 à +5 et départage ordre d'équipe ; B. adaptation ; C. autre scoring. | Aucun algorithme fonctionnel choisi ; le moteur conserve la légalité. |
| B5-DEC-06 | Quels bonus spéciaux d'espèces appliquer ? | A. Ditto/Wynaut/Wobbuffet si présents ; B. autres bonus documentés ; C. aucun bonus spécial. | Roster régional et intention de design à confirmer ; pas de bonus présumé. |
| B5-DEC-07 | Quelle politique de switch volontaire ? | A. Conditions Run & Bun (actions ≤ -5, actif ≥50 % PV, chance 50 %) ; B. adaptation ; C. politique distincte. | Aucun seuil ni taux Sunset Arise approuvé. |
| B5-DEC-08 | Quelle politique en combat double ? | A. éviter le switch volontaire sauf exceptions ; B. évaluer les switches tactiquement ; C. autre politique. | Les couples action-cible doivent rester évalués conjointement ; politique de switch ouverte. |
| B5-DEC-09 | Quel départage et quelle reproductibilité ? | A. hasard parmi les actions de score égal ; B. ordre stable ; C. départage selon profil. | Toute variante doit utiliser un chemin RNG autoritatif contrôlé et testable ; aucune graine future exposée. |

## 3. P1-11-A / P1-11-B — frontière d'information

Les décisions déjà présentes dans `P1_OWNER_DECISION_REGISTER.md` restent distinctes des neuf décisions de scoring ci-dessus :

- **P1-11-A :** connaissance préalable de l'équipe complète du joueur : interdite, autorisée à certains profils, autorisée après scouting/événement, ou autre.
- **P1-11-B :** étendue du scouting : aucune, espèces seulement, équipe complète, ou champs précis définis par scénario.

**Par défaut :** informations visibles, révélées ou explicitement accessibles ; aucun scouting implicite ; aucun accès à la commande non résolue du joueur, aux statistiques privées, à la graine RNG ou aux résultats futurs. Le fait que Run & Bun connaisse l'équipe complète du joueur ne change pas cette règle par défaut.

## 4. Garde-fous non négociables de l'architecture

1. Le filtre de légalité précède le scoring et l'autorité de combat revalide toute commande.
2. Les scores d'action, le classement Post-KO et le filtre de switch volontaire restent trois mécanismes distincts.
3. Un profil ne modifie jamais dégâts, précision, PP, stats, priorités ou règles de combat.
4. Les paramètres sont versionnés et la décision doit pouvoir être expliquée/reproduite en environnement de test.
5. Les bugs rapportés dans la documentation Run & Bun ne sont pas reproduits.
6. Un score ou seuil n'est pas une décision approuvée simplement parce qu'il apparaît dans une source externe.

## 5. Après arbitrage

Lorsque le propriétaire répond, P1 met à jour la spécification fonctionnelle B5 et le registre de décisions. P2/IA2 :
- vérifie la cohérence avec B1/B2/B3/B7/B8 et la matrice d'accès ;
- traduit les choix en paramètres de profil versionnés et contrats ;
- met à jour le crosswalk et prépare des fixtures numériques ;
- marque explicitement les éléments documentés, non testés et restant à prouver.

Aucune modification des coefficients ou du comportement final ne doit être effectuée avant une décision propriétaire explicite.

## 6. Statut

**En attente d'arbitrage propriétaire.** Ce brief ne constitue pas une approbation de l'un des choix proposés et n'autorise ni code, ni POC, ni benchmark, ni test d'exécution.

## 7. Complément P2 — validation préparatoire

P2 a approfondi la couverture des 14 fixtures tactiques V1.16 sans en modifier les attentes. Le résultat est consigné dans :
- [Crosswalk tactique Run & Bun](architecture/B5_RUN_AND_BUN_FIXTURE_CROSSWALK.md), §6 : douze familles de cas candidats et leurs entrées minimales ;
- [Pack de fixtures CR-10](architecture/BATTLE_AUTHORITY_FIXTURE_PACK_V1.md), §25 : addendum V1.21 non normatif ;
- [Catalogue CR-10](architecture/BATTLE_AUTHORITY_CONFORMANCE_CASE_CATALOGUE.md), §12 : traçabilité de cette extension sans activation normative ;
- [Matrice tactique B5](architecture/B5_AI_TACTICAL_DECISION_MATRIX.md), §14 : contrat de comparaison des deux profils.

Ces documents ne ferment aucun arbitrage du présent brief. Le propriétaire doit toujours décider du sens du profil inspiré, du périmètre de fidélité, des barèmes offensifs/non offensifs, du Post-KO, des bonus d'espèces, du switch volontaire, du comportement double et du départage. P1-11-A/B restent également ouverts pour le scouting.

**Proposition P2 de méthode, non décision fonctionnelle :** après arbitrage, produire une paire de résultats pour chaque fixture retenue, avec mêmes entrées autorisées, versions de paramètres distinctes, calculs intermédiaires, motif du choix et statut de vérification des sources. Les écarts doivent être explicables ; les branches non vérifiables ne doivent pas être présentées comme fidèles.

## 8. Trace détaillée des calculs Run & Bun

P2 a ajouté [B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md](architecture/B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md), qui décompose les couches offensives, les exceptions de moves, les tirages probabilistes et le sous-algorithme « Should AI Recover ». Cette trace sert de référence technique préparatoire pour les fixtures après arbitrage. Elle ne modifie pas les décisions attendues de P1 et ne constitue pas une preuve d'exécution de l'IA originale.


## 9. Branches de moves spéciaux — revue P1 requise

P2 a détaillé dans [B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md](architecture/B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md) §8 les branches de Pursuit, Sucker Punch, Fell Stinger, Future Sight, Relic Song, Rollout, Counter/Mirror Coat, Shell Smash, Belly Drum et Coaching. Les distinctions « bonus additif », « score total spécial », « score fixe » et « pénalité probabiliste » sont explicitées pour prévenir les doubles additions.

Les points suivants nécessitent l'arbitrage fonctionnel P1 :
- quelles branches existent réellement dans le roster et les rencontres Sunset Arise ;
- quelles branches sont retenues dans le profil inspiré ;
- quelles branches sont requises pour le profil fidèle documenté ;
- comment adapter les règles dépendantes d'une forme, d'un talent, d'un objet ou d'un partenaire ;
- comment traiter les cumuls/ordres de tirage qui ne sont pas entièrement établis par la documentation.

Cette revue n'approuve aucune valeur et ne ferme aucun point du brief.



## 10. Complément P2 — actions non offensives

## 11. Complément P2 — branches move par move retrouvées

P2 a ajouté le §11 à [B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md](architecture/B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md). Le complément couvre notamment les attaques prioritaires, les réductions de statistiques, les moves sacrificiels, les écrans/terrains, Protect, les interactions doubles, Fake Out, Baton Pass, Substitute, Destiny Bond et plusieurs moves de soutien.

P1 devra arbitrer l'applicabilité de ces branches au roster, aux formats et aux règles de Sunset Arise avant toute intégration dans l'un des deux profils. La divergence Toxic entre les copies est désormais localisée ; elle ne doit pas être masquée par une fusion des formulations. Aucune valeur n'est approuvée par cette extension.


La trace [B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md](architecture/B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md), §9, détaille les hazards, Protect/King's Shield, Tailwind/Trick Room, statuts, Taunt, boosts, soutien et récupération. Cette extension prépare les fixtures et ne ferme aucun arbitrage.

P1 doit notamment décider :
- si le profil inspiré reprend seulement quelques familles non offensives ou un sous-ensemble de branches conditionnelles ;
- si le profil fidèle documentaire reprend les valeurs et probabilités publiées lorsqu'elles sont applicables au roster et aux règles Gen 9 ;
- quelles interactions de terrain, partenaires, objets, talents et immunités sont présentes dans Sunset Arise ;
- comment traiter les seuils exacts non spécifiés et les tirages probabilistes dont l'ordre/indépendance ne sont pas documentés ;
- si la récupération, les hazards et le contrôle de vitesse font partie du périmètre des deux profils.

Aucun score, seuil ou comportement n'est approuvé par ce complément P2. La frontière d'information P1-11-A/B reste inchangée ; aucun accès à des informations cachées n'est autorisé par cette analyse.


## 12. Complément P2 — recoupement par calculateur communautaire

P2 a inspecté statiquement `SynchEleven/rnb-calc-ultimate` (code AI TypeScript, logique Post-KO et README). Le détail, les extraits et les limites sont consignés dans [B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md](architecture/B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md), §12.

Points à soumettre à P1, sans arbitrage implicite :
- conserver ou non une distribution probabiliste de scores plutôt qu'une espérance moyenne ;
- séparer strictement les bonus K.-O. génériques des branches spéciales et des moves exclus du calcul standard ;
- vérifier les bornes du prédicat de récupération et le traitement des probabilités intermédiaires ;
- confirmer la politique de départage Post-KO et les cas spéciaux d'espèces ;
- décider du périmètre double, car le calculateur communautaire signale de nombreux TODO sur les interactions doubles.

**Limite de preuve :** le calculateur est une reconstruction communautaire, pas le runtime original. Il comporte des TODO et des bugs connus déclarés dans son README. Son code ne valide donc pas une reproduction parfaite de Run & Bun 1.07 et ne prouve pas la compatibilité Gen 9. Aucun coefficient ni seuil Sunset Arise n'est approuvé par ce complément ; les deux profils restent sous arbitrage P1.


## 13. Feuille d'arbitrage opérationnelle — scénarios CMP-01 à CMP-13

Cette feuille relie chaque décision propriétaire aux comparaisons documentaires du §8 de B5_RUN_AND_BUN_COMPARATIVE_CALIBRATION.md. Elle rend les arbitrages actionnables sans préremplir les réponses. Une réponse « à définir » laisse le point ouvert ; une option choisie peut être accompagnée d'une exception ou d'une source.

| Décision | Scénarios concernés | Réponse précise attendue du propriétaire | Conséquence si non tranchée |
|---|---|---|---|
| B5-DEC-01 — profil inspiré | CMP-OFF-01, CMP-KO-02/03, CMP-SP-05/07, CMP-REC-08, CMP-POSTKO-09, CMP-SWITCH-10, CMP-DBL-11 | Choisir A (architecture similaire, moins de critères), B (mêmes familles, barème simplifié) ou C (décrire la définition). Préciser les familles conservées et omises. | Profil accessible non spécifiable ; aucun poids ne peut être proposé comme approuvé. |
| B5-DEC-02 — périmètre fidèle | Tous, surtout CMP-SP-05/07, CMP-REC-08 et CMP-DBL-11 | Choisir reproduction des règles publiées applicables, limitation stricte aux mécaniques présentes, ou adaptation Gen 9 documentée. Lister exclusions acceptées. | Employer uniquement « cible fidèle à la documentation publiée pour branches applicables », jamais « copie exacte du runtime ». |
| B5-DEC-03 — scoring offensif | CMP-OFF-01, CMP-KO-02/03, CMP-TIE-04 | Confirmer +6/+8, +9/+11, +12/+14 ; demander adaptation chiffrée ; ou définir une échelle différente. Confirmer traitement des égalités vitesse/priorité. | Valeurs externes restent références, pas paramètres Sunset Arise. |
| B5-DEC-04 — non offensif | CMP-REC-08 et branches support/hazards du catalogue | Confirmer base +6 et exceptions publiées, choisir barème propre, ou retenir des familles sans reprendre les scores. Nommer les familles retenues. | Aucun score non offensif adopté ; soins/hazards/contrôle vitesse restent non calibrés. |
| B5-DEC-05 — Post-KO | CMP-POSTKO-09 | Confirmer la routine documentée -1 à +5 et départage associé, demander adaptation ou définir une autre routine. Confirmer la source secondaire à retenir. | Post-KO reste un sous-système distinct non arbitré. |
| B5-DEC-06 — bonus espèces | CMP-POSTKO-09 | Confirmer bonus d'espèces documentés si espèces présentes, fournir liste approuvée, ou confirmer aucun bonus spécial. | Aucun bonus espèce présumé ; roster requis. |
| B5-DEC-07 — switch volontaire | CMP-SWITCH-10 | Confirmer les conditions Run & Bun publiées, demander adaptation, ou choisir une politique distincte ; préciser seuils, fréquence et cas d'exclusion. | Aucun seuil de switch n'est codifiable. |
| B5-DEC-08 — doubles | CMP-DBL-11 | Choisir politique de switch volontaire en double ; confirmer l'évaluation conjointe des couples d'actions et les exceptions. | Évaluation tactique conjointe requise par architecture, mais politique de switch reste ouverte. |
| B5-DEC-09 — égalités/rejeu | CMP-TIE-04, CMP-REPLAY-13 | Choisir aléatoire, ordre stable ou règle différenciée par profil ; préciser reproductibilité attendue en test et comportement en production. | Pas de politique de départage finale ; RNG autoritatif reste obligatoire. |
| P1-11-A — connaissance équipe | CMP-INFO-12 | Choisir interdiction, autorisation par profil, autorisation conditionnée à un événement, ou autre règle explicite. | Frontière conservatoire : aucune connaissance préalable de l'équipe complète. |
| P1-11-B — scouting | CMP-INFO-12 | Définir champs exacts, source/événement déclencheur, durée de validité, portée de rencontre et révocation ; ou confirmer aucun scouting. | Aucun scouting implicite ; informations visibles/révélées seulement. |

### 13.1 Dépendances de contenu à fournir ou confirmer

Avant de rendre les lignes applicables, P1/P3 doit confirmer le roster, les formes, talents, attaques, objets et effets réellement présents ; les formats simples/doubles des rencontres ; la disponibilité des moves spéciaux ; les règles Gen 9 et exceptions Sunset Arise ; les équipes de dresseurs de fixtures ; et la provenance/version de chaque source. Un scénario sans préconditions dans le contenu du jeu est marqué NOT_APPLICABLE_CONTENT, jamais transformé en rencontre artificielle pour forcer un résultat.

### 13.2 États de réponse et règle de traçabilité

Pour chaque décision, enregistrer l'un des états : APPROVED, APPROVED_WITH_SCOPE, REJECTED, DEFERRED, NEEDS_SOURCE. Une décision APPROVED_WITH_SCOPE doit préciser son périmètre et ses exclusions. La réponse propriétaire doit être recopiée sans interprétation dans le registre P1, puis P1 met à jour la spécification fonctionnelle ; P2 ne traduit en paramètres/fixtures qu'après cette mise à jour.

Format de réponse textuelle possible : B5-DEC-03 = A ; B5-DEC-07 = B (conditions à préciser) ; P1-11-A = interdit ; P1-11-B = aucun scouting. Ce format est une aide à la saisie, pas une présélection ni une approbation par défaut.

**Statut :** feuille de décision publiée pour faciliter l'arbitrage ; aucune option n'est cochée, aucune décision propriétaire n'est présumée. Le brief demeure en attente d'arbitrage.

## 14. Revue IA2 des preuves publiques et définition opérationnelle proposée — 22 décembre 2026

### 14.1 Portée réelle de la preuve

IA2 a relu les deux publications Scribd du guide attribué à Croven, *Pokémon Run and Bun (1.07) AI document* : la copie consultable sous l'identifiant 704690038 et la copie de recoupement sous 904097426. Les deux pages reproduisent le même guide attribué au même auteur ; elles ne sont pas deux implémentations indépendantes. Le guide indique lui-même qu'il n'est pas exhaustif. Il décrit une méthode de scoring, des conditions et des valeurs publiées, mais ne fournit ni code source du runtime, ni ordre complet de tous les tirages, ni garantie d'exhaustivité.

**Conséquence de vocabulaire :** Sunset Arise peut viser une « fidélité à la documentation publiée de Run & Bun 1.07 » pour les branches confirmées et applicables. Il ne faut pas promettre une « reproduction exacte du runtime Run & Bun » tant que le code original et une méthode de comparaison d'exécution ne sont pas disponibles. Cette réserve n'affaiblit pas l'objectif du propriétaire ; elle délimite ce qui peut être prouvé.

### 14.2 Faits directement observables dans le guide

- Le guide décrit un classement des actions candidates par score, le choix d'un score maximal et un tirage aléatoire entre actions à score égal ; en double, les couples action-cible sont évalués.
- Le guide rapporte la connaissance préalable de l'équipe complète du joueur dans Run & Bun. Cette règle externe ne lève pas P1-11-A/B pour Sunset Arise : la politique d'information conservatoire du projet demeure applicable jusqu'à décision explicite.
- Les scores offensifs génériques rapportés sont +6 (80 %)/+8 (20 %) pour le meilleur dégât, +9/+11 pour un K.-O. lent et +12/+14 pour un K.-O. rapide. Le guide traite une égalité de vitesse comme favorable à l'IA dans cette règle. Ces distributions ne doivent pas être remplacées par leur espérance moyenne dans la décision d'une action.
- Les moves spéciaux peuvent ajouter des composantes au score générique, mais certaines branches ont un score total propre ou sont exclues du classement générique. La distinction entre cumul additif, remplacement du total et exclusion est donc nécessaire.
- Les actions non offensives ont des scores et filtres conditionnels ; un score observé ne signifie pas que le move est légal, disponible ou utile dans un état donné.

### 14.3 Divergences entre transcriptions à conserver séparément

| Sujet | Copie 704690038 | Copie 904097426 | Disposition P1 |
|---|---|---|---|
| Switch volontaire | Conditions générales, sans précision équivalente sur le format ni le bug | Précise « combats simples seulement », exceptions de niche en double et bug signalé dans le filtre des réserves | Source conditionnelle ; ne jamais reproduire le bug. L'applicabilité double reste à arbitrer. |
| Memento | Regroupé avec les attaques de sacrifice dans la table de seuils commune | Branche distincte avec scores propres plus élevés selon les seuils de PV | Ne pas fusionner les deux descriptions ; branche non fidèle tant que la source primaire n'est pas départagée. |
| Poison/Toxic | Toxic : bonus conditionnels mentionnant Hex, Venom Drench, Merciless et l'absence d'attaques offensives du joueur selon la formulation du guide | « Poisoning Moves » : condition différente, mention de Venoshock, absence d'attaques offensives et avertissement de checks omis à cause d'un bug | Divergence explicite ; aucun profil ne doit inventer une synthèse ou une version corrigée. Marquer SOURCE_UNRESOLVED. |
| Setup | Présente une catégorie générale et des règles de scoring | Décompose davantage les catégories offensives/défensives et mentionne des checks omis à cause de bugs | Couverture détaillée conditionnelle ; ne pas considérer les absences de la copie courte comme des zéros. |
| Non-offensif par défaut | Ne formule pas aussi explicitement une base universelle | Indique une base générale +6 pour les moves non offensifs | La base +6 ne doit pas être promue en règle universelle sans arbitrage de portée. |
| Moves additionnels | Couverture publiée mais non exhaustive | Ajoute des cas distincts (dont Acid Spray, Zap Cannon et des détails Memento/setup) | Applicabilité à vérifier ; la copie secondaire ne devient pas automatiquement normative. |

Les deux pages étant des transcriptions d'un même guide, l'accord entre elles augmente la confiance dans certains passages mais ne constitue pas une corroboration indépendante du runtime. La feuille Post-KO liée depuis l'index documentaire Run & Bun 1.07 a ensuite été ouverte en lecture et son tableau est visible dans le rendu texte de Google Sheets. Le lien est référencé par l'index Nuzlocke Atlas qui identifie cette feuille comme une source du jeu de documents Run & Bun de Dekzeh ; l'historique propriétaire de la feuille n'a pas été inspecté. Les valeurs du barème sont donc vérifiées au niveau de la transcription de la feuille liée, sans preuve d'exécution runtime.

### 14.4 Définition de travail proposée pour les deux profils — NON APPROUVÉE

**Profil 1 — Run&Bun-Inspired (moins difficile).** Proposition : conserver le même pipeline fondamental (information autorisée → candidats légaux → filtre d'inutilité → évaluation tactique → classement → départage), mais retenir un sous-ensemble explicitement choisi des familles tactiques et/ou des branches conditionnelles. Ne pas réduire arbitrairement tous les scores par un multiplicateur. Les familles incluses et exclues devront être nommées ; le profil ne doit pas obtenir de bonus caché ni d'informations supplémentaires. Cette proposition correspond le mieux à la demande d'un profil moins difficile mais calqué sur les raisonnements et calculs de Run & Bun.

**Profil 2 — Run&Bun-1.07-Documented-Fidelity.** Proposition : reproduire les règles, valeurs, probabilités, conditions et branches effectivement publiées pour les mécaniques présentes et compatibles avec Sunset Arise, sans extrapoler les éléments absents. Les divergences de transcription, branches inconnues et dépendances de contenu restent explicitement non résolues ou non applicables. Les bugs rapportés sont exclus. Ce profil peut être qualifié de fidèle au guide publié dans son périmètre prouvé, pas de copie exacte du runtime original.

Les deux profils partagent les règles de combat Gen 9 retenues par Sunset Arise, le filtre de légalité, l'autorité du moteur et la frontière d'information approuvée. Les deux restent distincts des règles de combat elles-mêmes. Aucun profil n'est activé par cette proposition.

### 14.5 Décisions et preuves encore nécessaires

1. Le propriétaire doit confirmer le périmètre du profil inspiré : familles conservées, familles omises et éventuel niveau de simplification des branches.
2. Le propriétaire doit confirmer si « fidèle » signifie fidélité au guide publié pour les branches applicables, ou s'il attend une preuve de fidélité au runtime original — cette seconde exigence nécessite un accès source/runtime actuellement absent.
3. Le propriétaire doit arbitrer les neuf décisions B5-DEC-01 à 09 et P1-11-B. P1-11-A a depuis été approuvée avec portée limitée au profil Run&Bun-1.07-Documented-Fidelity (voir §15) ; elle n'est donc plus en attente.
4. P3 doit confirmer les espèces, formes, moves, talents, objets et formats réellement présents avant de classer une branche comme applicable au contenu.
5. Les seuils exacts, opérateurs aux frontières, ordre/corrélation RNG, cas Post-KO et branches divergentes doivent rester sans oracle tant que la preuve requise manque.

**Statut IA2 :** revue de provenance et de cohérence des deux transcriptions effectuée ; définition de travail proposée, non approuvée. P1.11 reste ouverte et en attente des arbitrages du propriétaire. Aucun changement de B5, aucun coefficient adopté, aucun code, fixture de combat, benchmark ou test runtime créé/exécuté dans cette revue.

### 14.6 Barème Post-KO — feuille liée du jeu de documents 1.07

La feuille Google Sheets intitulée *Post-KO Switch-in AI* est accessible en lecture et affiche le tableau suivant :

| Score | Condition publiée |
|---:|---|
| +5 | Le Pokémon IA est plus rapide et met K.-O. le Pokémon joueur. |
| +4 | Il est plus lent, met K.-O. le Pokémon joueur et ne se fait pas mettre K.-O. |
| +3 | Il est plus rapide et inflige davantage de dégâts qu'il n'en reçoit, en pourcentage des PV et non en valeurs brutes. |
| +2 | Il est plus lent et inflige davantage de dégâts qu'il n'en reçoit, en pourcentage des PV. |
| +1 | Il est plus rapide. |
| 0 | Valeur par défaut. |
| -1 | Il est plus lent et se fait mettre K.-O. |

Cas spéciaux publiés : Ditto reçoit +2 ; Wynaut et Wobbuffet reçoivent +2 s'ils ne sont ni plus lents que le Pokémon joueur ni mis K.-O. Le meilleur score est retenu ; en cas d'égalité, le premier Pokémon dans l'ordre de l'équipe est choisi.

**Limites conservées :** cette feuille concerne le choix du remplaçant après K.-O. et ne définit pas à elle seule le filtre préalable de switch volontaire. Les seuils de dégâts en pourcentage, la méthode de calcul des dégâts entrants/sortants, les effets des doubles et les cas de roster non disponibles dans Sunset Arise ne sont pas suffisamment définis ici. Le barème est SOURCE_VERIFIED au niveau de la transcription de la feuille liée, mais reste à arbitrer pour son adoption dans les profils Sunset Arise.


## 15. Décision propriétaire — P1-11-A (22 décembre 2026)

**Réponse explicite du propriétaire : OUI.** Le deuxième profil, celui qui vise la fidélité à Run & Bun 1.07, doit connaître l'équipe complète du joueur dès le début du combat, comme Run & Bun.

**Décision enregistrée :** P1-11-A = APPROVED_WITH_SCOPE pour le profil « Run&Bun-1.07-Documented-Fidelity » uniquement. L'information complète de l'équipe du joueur est accessible à ce profil dès l'initialisation du combat. Cette autorisation ne s'étend pas au profil inspiré, qui conserve la frontière d'information courante/révélée/explicitement accessible tant qu'une décision distincte ne l'autorise pas.

**Limites inchangées :** cette décision porte sur la composition complète de l'équipe du joueur, pas sur les commandes futures, les choix non résolus, les tirages ou graines RNG, les résultats futurs, ni sur des données privées sans lien avec la composition de l'équipe. Elle ne modifie aucune règle de combat. P1-11-B (scouting additionnel/champs et événements) reste une décision distincte et ouverte. La règle doit être implémentée comme capacité d'information explicitement limitée au profil fidèle documentaire, avec traçabilité et tests d'absence de fuite vers le profil inspiré.

**Portée de fidélité :** la décision rapproche le profil fidèle de la règle d'information publiée dans le guide Run & Bun ; elle ne transforme pas le guide en preuve du runtime original et ne permet toujours pas de revendiquer une reproduction exacte de celui-ci.

P1.11 reste ouverte : les neuf arbitrages B5-DEC-01..09 et P1-11-B ne sont pas résolus par cette réponse. Aucun code, fixture de combat, benchmark ou test runtime n'est autorisé ou déclaré réalisé par cet enregistrement.


## 16. Matrice fonctionnelle P1 — couverture move par move (22 décembre 2026)

IA2 a créé `docs/battle/B5_RUN_AND_BUN_FUNCTIONAL_COVERAGE_MATRIX.md` comme livrable fonctionnel P1 complémentaire aux artefacts P2. La matrice relie les branches offensives et non offensives du guide 1.07 à leurs filtres d'éligibilité, scores, cumuls, interactions simples/doubles, dépendances de contenu et preuves manquantes. Elle couvre également Post-KO, départage et la frontière d'information désormais décidée pour P1-11-A.

La matrice ne duplique pas la trace de calcul ni le crosswalk P2 ; elle en consomme les résultats documentaires. Elle ne transforme aucune valeur en règle Sunset Arise. Les décisions B5-DEC-01..09 restent ouvertes ; P1-11-A est APPROVED_WITH_SCOPE pour le seul profil fidèle documentaire ; P1-11-B reste ouverte. Le roster/moves/talents/objets/formats de Sunset Arise n'étant pas confirmés par les sources de contenu, les branches restent CONTENT_PENDING jusqu'à preuve. Aucun code, fixture exécutable, benchmark ou test runtime n'a été créé/exécuté.


## 17. Complément IA2 — parcours de décision et calculs contrôlables (22 décembre 2026)

La matrice fonctionnelle P1 a été approfondie dans `docs/battle/B5_RUN_AND_BUN_FUNCTIONAL_COVERAGE_MATRIX.md` §§11.1–11.7. Le complément formalise le parcours observable du guide 1.07 : instantané d'information, énumération des actions et cibles, filtre de légalité/inutilité, calcul des branches offensives et non offensives, classement des scores, départage, switch volontaire et remplacement Post-KO.

Des exemples numériques permettent de contrôler la compréhension des cumuls publiés : meilleur dégât + K.-O. lent (+9/+11), meilleur dégât + K.-O. rapide (+12/+14), Relic Song + K.-O. lent (+13), Rollout (+7) et Fell Stinger (score total spécial +21/+23 ou +15/+17 selon vitesse). Le barème Post-KO est recoupé avec des transcriptions communautaires supplémentaires ; cela renforce la traçabilité de la documentation diffusée, mais ne constitue pas une preuve du code source original.

**Limites :** le guide se déclare non exhaustif ; l'ordre et l'indépendance des tirages RNG ne sont pas démontrés ; la moyenne des distributions ne remplace pas les tirages décrits ; l'applicabilité aux équipes Sunset Arise reste bloquée par l'absence des fiches d'équipes et movesets. Le périmètre du double décrit par le guide ne doit pas être confondu avec l'exigence Sunset Arise de coordination conjointe des alliés.

Une comparaison ciblée des copies Scribd 704690038 et 904097426 met en évidence quatre divergences qui ne doivent pas être fusionnées : switch volontaire (restriction simple/double et bug signalé), barème Memento, conditions/bonus Poison et présence de Zap Cannon dans la famille paralysie. Ces copies sont deux transcriptions du même guide attribué à Croven, pas deux implémentations indépendantes. La matrice §11.7 conserve les variantes, les sources et le statut SOURCE_CONFLICT.

Ce complément ne tranche aucun des arbitrages B5-DEC-01 à B5-DEC-09 ni P1-11-B, et ne définit pas encore les coefficients du profil inspiré. P1-11-A demeure APPROVED_WITH_SCOPE pour le seul profil fidèle documentaire. Aucun code, benchmark, test runtime ou contrat P2 n'a été modifié.


## 18. Complément IA2 — branches non offensives et conditions probabilistes détaillées (22 décembre 2026)

La matrice fonctionnelle P1 a été approfondie dans docs/battle/B5_RUN_AND_BUN_FUNCTIONAL_COVERAGE_MATRIX.md §11.8. Cette extraction couvre les hazards, Protect/King's Shield, le contrôle de vitesse, les soutiens doubles, les interactions avec le partenaire, terrains/écrans/Substitute, les statuts, le contrôle, les moves de contre/sacrifice, les branches de setup et le prédicat complet de récupération.

Les principales précisions désormais traçables sont :
- Hazards : distinguer premier tour de présence et tours ultérieurs ; Sticky Web conserve un barème propre ; la réduction de couche décrite vise les Spikes/Toxic Spikes correspondantes et ne doit pas être étendue automatiquement à Stealth Rock.
- Protect : base +6, modificateurs d'état, premier tour de présence hors double, dégâts résiduels, pénalité probabiliste après une utilisation et refus après deux tours consécutifs ; King's Shield est traité comme Protect dans la transcription, sous réserve des règles Gen 9 du moteur.
- Doubles : Helping Hand/Follow Me dépendent du choix du partenaire ; Coaching dépend de ses stages et de Contrary ; Fling, Role Play, attaques sur le partenaire et Earthquake/Magnitude ont des conditions ciblées et ne sont pas des bonus de soutien génériques.
- Statuts/contrôle : les branches paralysie, sommeil, brûlure, poison, Taunt et Encore ont des préconditions propres. Le détail de la branche Will-O-Wisp relu ne confirme pas la pénalité -1 à 50 % présente dans une synthèse antérieure ; elle reste non vérifiée.
- Setup : séparer setup offensif, défensif, boosts spéciaux, Shell Smash, Belly Drum et attaques Contrary ; le guide ne donne pas une formule unique applicable à tous les boosts.
- Récupération : le prédicat « Should AI Recover » est un arbre distinct du score de Recover/Rest, avec rendements projetés 50 %, ~67 % et 100 %, branches dépendant de vitesse, PV, dégâts reçus, Toxic et probabilités.

La relecture a également étendu le registre de différences entre les copies : branche dédiée de setup défensif et score de Final Gambit dans la copie 904097426 sans transcription équivalente dans la copie 704690038 ; différence de granularité sur les moves utilitaires ; précisions sur Protect en double. Ces écarts sont classés comme lacunes de couverture ou divergences de source selon leur nature, sans supposer une contradiction numérique lorsqu'il s'agit seulement d'une omission.

**Conséquences pour l'arbitrage :**
1. B5-DEC-04 (actions non offensives) ne peut pas être arbitré comme un unique « bonus +6 » : il doit choisir les familles et les sous-branches réellement retenues dans chacun des deux profils.
2. Le profil fidèle documentaire doit déclarer la transcription retenue et les exclusions de source ; les bugs et branches absentes ne sont pas comblés par intuition.
3. Le profil inspiré reste à définir par un sous-ensemble explicite ; aucun niveau de difficulté supplémentaire n'est introduit.
4. Les probabilités ne sont pas remplacées par leurs espérances ; l'ordre, l'indépendance et la corrélation des tirages RNG restent non prouvés.
5. Le roster/movesets/talents/objets/formes et les rencontres Sunset Arise ne permettent toujours pas de vérifier l'applicabilité move par move : CONTENT_PENDING demeure.

**Statut :** approfondissement documentaire P1 livré ; aucun B5-DEC-01..09 ni P1-11-B n'est résolu par cette passe ; P1-11-A demeure APPROVED_WITH_SCOPE pour le seul profil fidèle. Aucun fichier P2 n'a été modifié ; aucun code, fixture exécutable, benchmark ou test moteur n'a été créé/exécuté.


## 19. Complément IA2 — branches offensives et sémantique des couches (22 décembre 2026)

La matrice B5 §11.9 complète la couverture offensive avec les branches encore trop peu explicites dans le tableau initial : bonus de talents après K.-O. (Moxie/Beast Boost/Chilling Neigh/Grim Neigh), bonus probabiliste de critique super efficace, attaques prioritaires sous menace de K.-O., trapping moves, réductions de Vitesse et d'Attaque/Attaque Spéciale, Acid Spray, Meteor Beam, Fake Out, Focus Energy/Laser Focus, Sucker Punch et rappel des conditions Pursuit.

Le point méthodologique majeur est la sémantique des couches :
- ADDITIVE : bonus qui s'ajoute lorsqu'une règle le dit ;
- TOTAL_OVERRIDE : total spécial qui ne reçoit pas automatiquement les couches génériques ;
- STANDARD_REPLACEMENT : branche spécialisée qui remplace le meilleur dégât dans les conditions décrites ;
- EXCLUDED_FROM_STANDARD_ROLL : move hors jet standard mais doté d'une branche propre ;
- DISCOURAGED_OR_NOT_USED : score -20 / « never used », qui ne doit pas être assimilé automatiquement à une illégalité moteur.

Exemples importants : Acid Spray est documenté comme +6 additionnel ; les attaques de piégeage reçoivent leur propre distribution +6/+8 sans double comptage ; les baisses de stats spécialisées ont un barème conditionnel lorsque le move n'est pas le meilleur dégât ; Fell Stinger conserve un total spécial. Le bonus +11 des attaques prioritaires n'est décrit que sous menace précise de K.-O., et le +1 de talent après K.-O. ne concerne que les quatre talents nommés dans le guide.

Les lacunes restantes sont explicites : définition exhaustive des moves high-crit/trapping/analogues, multi-coups, critiques, priorités effectives, dégâts variables/arrondis, effets différés et ordre/corrélation RNG. Le calculateur communautaire consulté reconnaît lui-même des limites sur plusieurs de ces sujets ; il ne constitue pas un oracle runtime.

**Conséquence pour les profils :** B5-DEC-03 doit distinguer la règle offensive générique de ces branches spéciales et de leur sémantique. Le profil fidèle documentaire ne pourra viser que les branches publiées, applicables et arbitrées ; le profil inspiré devra choisir explicitement les familles retenues, sans simple multiplicateur global. Aucun troisième profil n'est introduit.

**Statut :** approfondissement documentaire P1 livré ; B5-DEC-01..09 restent ouverts ; P1-11-A garde sa portée approuvée et P1-11-B reste ouvert. Aucun fichier P2 modifié, aucun code/fixture exécutable/benchmark/test moteur.


## 20. Complément IA2 — doubles, choix de cible et synergies de partenaire (22 décembre 2026)

La matrice fonctionnelle B5 §11.10 documente les branches doubles qui manquaient encore à la synthèse P1 : évaluation de chaque couple move-cible et sélection du maximum ; bonus de zone limités à certaines familles de baisse de statistiques ; modificateurs d'Earthquake/Magnitude selon l'exposition du partenaire ; synergies Shadow Sneak/Aqua Jet/Ice Shard et Fling avec Weakness Policy ; Role Play et contraintes de compatibilité des choix Helping Hand/Follow Me.

Le point fonctionnel majeur est que l'évaluation double doit conserver séparément la cible adverse et le partenaire allié. Un modificateur lié aux dégâts alliés, à un stage ou au déclenchement d'un objet partenaire ne constitue pas un bonus générique du move et ne doit pas être appliqué à une cible erronée. Le guide ne donne pas la politique complète de résolution simultanée des deux choix ; aucune précédence de scheduler n'est déduite.

La revue a aussi isolé une divergence de portée sur le switch volontaire : la copie 904097426 annonce « Single Battles only » et mentionne une exception rare en double (Perish Song), tandis que la copie 704690038 ne porte pas la même restriction dans le passage correspondant. La branche reste SOURCE_CONFLICT ; le bug documenté dans la première copie n'est pas adopté comme comportement souhaité. Post-KO reste distinct du switch volontaire.

**Conséquences pour l'arbitrage :**
1. B5-DEC-03 doit préciser le traitement des couples move-cible, les égalités multi-cibles et les bonus propres aux familles de zone.
2. B5-DEC-04/B5-DEC-08 doivent distinguer l'éligibilité d'une action de soutien, la compatibilité avec le choix du partenaire et l'effet projeté sur l'allié.
3. Aucune formule générale pour toutes les attaques de zone, aucun scheduler double et aucune politique de switch double ne sont inférés des exemples publiés.
4. Les profils restent exactement au nombre de deux : Run&Bun-Inspired et Run&Bun-1.07-Documented-Fidelity. Les nouvelles branches sont documentées, pas approuvées ni activées.

**Statut :** §20 et matrice §11.10 documentés ; P1.11 reste ouverte. P1-11-B et B5-DEC-01..09 restent ouverts ; P1-11-A conserve sa portée APPROVED_WITH_SCOPE. Roster/movesets/objets/talents Sunset Arise restent CONTENT_PENDING. Aucun fichier P2 modifié, aucun code, fixture exécutable, benchmark ou test moteur créé/exécuté.


## 21. Complément IA2 — calcul des dégâts, critiques et multi-coups (22 décembre 2026)

La matrice B5 §11.11 sépare maintenant le calcul de dégâts candidat, le test de K.-O., le classement du meilleur dégât et les couches de score. Le guide 1.07 documente un tirage de dégâts par attaque et le score du meilleur dégât (+6/~80 %, +8/~20 %), avec bonus K.-O. séparé (+6 rapide/priorité compensatrice, +3 lent). Il ne précise pas le détail du calcul, la réutilisation des tirages, leur corrélation ou le fait que le test K.-O. utilise le même tirage que le classement.

Deux branches critiques sont documentées : +1 probabiliste à 50 % pour une attaque high-crit super efficace, et Focus Energy/Laser Focus (+7 avec les synergies critiques citées, sinon +6 ; refus contre Shell Armor/Battle Armor). Le guide ne démontre pas si les critiques sont intégrés au calcul du meilleur dégât ou du K.-O., ni comment le +1 et la branche Focus Energy se cumulent.

Le calculateur communautaire rnb-calc-ultimate constitue une piste de recherche secondaire, non un oracle : son README public liste explicitement le traitement des multi-coups (Pin Missile et similaires) comme lacune du scoring IA, le traitement des critiques IA comme question ouverte, et Triple Axel/Triple Kick parmi les calculs multi-coups fragiles. Il signale aussi des besoins de reprise pour les contrôles K.-O. d'Explosion, Final Gambit et Rollout. Ces TODO ne prouvent pas le comportement du runtime original ; ils confirment seulement que la reconstruction n'est pas complète.

**Conséquences pour l'arbitrage :**
1. B5-DEC-03 doit séparer le modèle de dégâts, le test K.-O. et le score de sélection.
2. Aucun nombre moyen de coups, taux critique, ordre RNG ou calcul de dégâts n'est déduit sans preuve.
3. Les multi-coups, les critiques inclus dans le K.-O. et les cumuls probabilistes restent des probes sans oracle.
4. Les deux profils restent inchangés ; aucune règle numérique n'est approuvée ou activée par cette extraction.

**Statut :** matrice §11.11 et brief §21 documentés ; P1.11 reste ouverte. P1-11-B et B5-DEC-01..09 restent ouverts ; P1-11-A conserve sa portée APPROVED_WITH_SCOPE. Contenu Sunset Arise toujours CONTENT_PENDING. Aucun fichier P2 modifié, aucun code, fixture exécutable, benchmark ou test moteur créé/exécuté.


## 22. Complément IA2 — priorité, menace de K.-O. et protection (22 décembre 2026)

La matrice B5 §11.12 sépare deux branches de priorité du guide 1.07 : (a) le bonus K.-O. générique +6 lorsque le move prioritaire compense une IA plus lente ; (b) le bonus additionnel +11 à toutes les attaques offensives prioritaires lorsque l'IA, plus lente, est menacée de K.-O. par le Pokémon joueur. Les prédicats sont distincts : le premier porte sur le K.-O. que le candidat inflige à sa cible, le second sur la menace subie par l'IA.

Le guide emploie « additional » pour le +11, mais ne donne pas d'exemple de cumul chiffré avec le +6 de K.-O., le +6/+8 de meilleur dégât, un bonus de talent ou un score spécial. Le cumul exact reste donc CUMUL_UNPROVEN ; aucun total combiné n'est adopté.

La portée en doubles reste partielle : l'évaluation se fait par couple move-cible, mais la source ne définit pas quel adversaire fonde la menace « AI is dead to player mon » lorsque deux adversaires sont présents. Les exemples d'immunité sont circonscrits (Boom contre cible immunisée ; Earthquake/Magnitude et exposition du partenaire) et ne justifient pas un filtre ou score universel. Les bonus spread restent limités aux familles précises déjà décrites en §11.10.

Protect / King's Shield conserve sa base +6, ses modificateurs d'état/historique et son refus lorsque les dégâts secondaires attendus mettent l'IA K.-O. Les interactions détaillées avec priorité adverse, attaques spread et protection du partenaire ne sont pas établies.

**Conséquences pour l'arbitrage :**
1. B5-DEC-03 doit distinguer la priorité du move candidat, la vitesse relative, le K.-O. infligé et la menace reçue.
2. B5-DEC-08 doit garder ouverts la menace multi-adversaire, le cumul zone/priorité et les effets sur le partenaire.
3. Ne pas imposer un bonus spread universel ni un -20 universel contre immunité.
4. Les deux profils restent inchangés ; aucune règle n'est activée ou approuvée par cette extraction.

**Statut :** matrice §11.12 et brief §22 documentés ; P1.11 reste ouverte. P1-11-B et B5-DEC-01..09 restent ouverts ; P1-11-A conserve sa portée APPROVED_WITH_SCOPE. Contenu Sunset Arise toujours CONTENT_PENDING. Aucun fichier P2 modifié, aucun code, fixture exécutable, benchmark ou test moteur créé/exécuté.


## 23. Complément IA2 — dépendance cible par cible (22 décembre 2026)

La matrice B5 §11.13 consolide les branches du guide 1.07 où l'applicabilité ou le score dépend de la cible : Fake Out (capacités défensives et premier tour de présence), Encore (dernier move réellement utilisé et vitesse), Taunt (moves connus et état du terrain), Imprison (move partagé), Counter/Mirror Coat (split du set, menace K.-O., Sturdy/Sash), statuts (éligibilité) et moves sacrificiels (immunité/dernier Pokémon).

La distinction essentielle est désormais explicite : (1) sélection légale d'une cible, (2) filtre d'utilité/applicabilité, (3) score tactique du couple move-cible. Un refus (« will not use »), un score -20 et un filtre d'inutilité ne sont pas interchangeables. Le guide ne publie pas l'algorithme complet de génération des cibles ni le départage d'un même move ayant un score égal contre plusieurs adversaires.

En double, la cible adverse et le partenaire allié sont deux dimensions indépendantes : Coaching, Helping Hand/Follow Me, Weakness Policy via attaque alliée/Fling et Earthquake/Magnitude illustrent des dépendances partenaires différentes. Le scheduler, les changements de cible après K.-O./redirection et les égalités multi-cibles restent inconnus.

**Conséquences pour l'arbitrage :**
1. B5-DEC-03 doit garder distinctes connaissance du set, historique de la cible et prédiction d'une commande future.
2. B5-DEC-08 doit préciser la portée de l'information disponible par profil et les dépendances alliées en double.
3. Ne pas inférer un algorithme de ciblage complet à partir du seul principe « chaque move sur chaque cible ».
4. P1-11-A reste limitée à la connaissance de l'équipe complète au début pour le profil fidèle ; elle ne donne pas connaissance des choix futurs. Le profil inspiré n'obtient pas cette connaissance complète.

**Statut :** matrice §11.13 et brief §23 documentés ; P1.11 reste ouverte. P1-11-B et B5-DEC-01..09 restent ouverts ; contenu Sunset Arise toujours CONTENT_PENDING. Aucun fichier P2 modifié, aucun code, fixture exécutable, benchmark ou test moteur créé/exécuté.



## 24. Complément IA2 — égalités de score et frontières de sélection (22 décembre 2026)

La matrice B5 §11.14 formalise la règle explicite du guide 1.07 : l'IA compare les scores, retient le maximum et choisit aléatoirement parmi les candidats ex æquo au maximum. En double, elle évalue les couples move-cible possibles et retient le couple au score maximal. Cette formulation ne donne ni la distribution du tirage, ni l'uniformité, ni le générateur/graine RNG, ni l'effet de l'ordre d'énumération.

La portée double doit rester limitée à ce qui est attesté : l'évaluation des couples move-cible. Le guide ne démontre pas une optimisation conjointe des actions de deux Pokémon alliés, leur ordre de réservation, la simultanéité des choix, ni la replanification après K.-O. ou redirection. Le choix du move et l'ordre d'exécution du tour sont deux opérations distinctes ; le texte ne documente pas le scheduler qui résout les actions.

Le départage Post-KO par ordre d'équipe appartient à la sélection d'un remplaçant et ne doit pas être réutilisé pour départager les moves. De même, aucune politique de départage déterministe n'est proposée pour Sunset Arise au titre de la fidélité documentaire sans preuve supplémentaire et arbitrage propriétaire.

**Conséquences pour l'arbitrage :**
1. B5-DEC-03 doit distinguer égalité entre moves, égalité entre cibles d'un même move et égalité entre couples move-cible.
2. B5-DEC-08 doit garder séparés le choix de chaque acteur allié, la coordination éventuelle et l'ordre d'exécution.
3. Ne pas présumer une distribution uniforme, un RNG partagé ou indépendant, un ordre de parcours, ni une replanification.
4. Les deux profils conservent leurs frontières d'information approuvées ; la connaissance de l'équipe complète par le profil fidèle ne donne accès ni aux commandes futures ni aux tirages cachés.

**Statut :** matrice §11.14 et brief §24 documentés ; principe de départage aléatoire SOURCE_VERIFIED au niveau de la transcription, détails RNG/scheduler UNKNOWN. P1.11 reste ouverte. P1-11-B et B5-DEC-01..09 restent ouverts ; P1-11-A conserve sa portée APPROVED_WITH_SCOPE. Contenu Sunset Arise toujours CONTENT_PENDING. Aucun fichier P2 modifié, aucun code, fixture exécutable, benchmark ou test moteur créé/exécuté.


## 25. Complément IA2 — contrôle croisé B2 et scheduler P2.10 (22 décembre 2026)

Le contrôle du document B2 `GEN9_ADVENTURE_BATTLE_FLOW_AND_SAVE_STATE.md` §9 confirme que « en cas d'égalité, le protagoniste est considéré comme perdant » concerne l'égalité de l'issue du combat. Le même paragraphe indique qu'un K.-O. simultané est possible. Aucun des deux énoncés ne définit une égalité de score IA, une égalité de vitesse ou l'ordre d'exécution des actions.

La revue en lecture seule de `BATTLE_AUTHORITY_B1_B8_INTEGRATION_MATRIX.md` §§9.2–9.4 et de `BATTLE_AUTHORITY_DETAILED_CONTRACT.md` confirme que le scheduler tactique B2 n'est pas spécifié en totalité. L'artefact B2 attendu doit couvrir les catégories d'actions, leurs précédences, les fenêtres et le verrouillage des choix par acteur/côté, la résolution simultanée, priorité/vitesse/égalité, consommation RNG, doubles, switch/entrée, réactions et précédence terminale.

**Conséquences pour l'arbitrage :**
1. Ne pas confondre égalité de résultat de combat, égalité de vitesse et égalité de score IA.
2. Ne pas déduire l'ordre d'action du cas de K.-O. simultané.
3. Garder la sélection IA B5 et le scheduler B2 comme deux responsabilités distinctes ; aucune règle standard de simulateur n'est importée.
4. Le contrôle P2 est strictement documentaire et en lecture seule ; aucun document P2 n'a été modifié.

**Statut :** matrice §11.14.6 et brief §25 documentés ; la cohérence B2/P2.10 confirme les limites de preuve déjà consignées. P1.11 reste ouverte ; P1-11-B et B5-DEC-01..09 restent ouverts. Aucun code, fixture, benchmark ou test moteur exécuté.


## 26. Complément IA2 — conservation de cible et switch-in Post-KO (22 décembre 2026)

Le guide IA 1.07 décrit la sélection initiale d'un move, et en double l'évaluation des couples move-cible possibles. Il ne décrit pas ce qui arrive à la cible sélectionnée si elle est mise K.-O. avant l'exécution, si une redirection intervient, si un remplaçant entre sur le slot, ou si un autre acteur allié modifie l'état du terrain. Le verrouillage, l'annulation, le retargeting et le recalcul restent donc UNKNOWN.

La feuille distincte « Post-KO Switch-in AI » décrit uniquement le choix du Pokémon IA qui entre après un K.-O. ou situation similaire : score de chaque Pokémon de l'équipe contre le Pokémon du joueur présent à ce moment ; meilleur score retenu ; premier Pokémon dans l'ordre de l'équipe en cas d'égalité. Barème : +5 (plus rapide et OHKO), +4 (plus lent, OHKO et survit), +3/+2 selon vitesse et dégâts relatifs en pourcentage, +1 (plus rapide), 0 par défaut, -1 (plus lent et OHKO), avec cas spéciaux Ditto et Wynaut/Wobbuffet.

Ce départage par ordre d'équipe est une règle Post-KO de sélection du remplaçant. Il ne décrit pas le sort d'une action déjà choisie ni une règle de retargeting. La formulation au singulier ne permet pas d'étendre le mécanisme à deux slots ou à un double simultané.

**Conséquences pour l'arbitrage :**
1. Maintenir trois sous-problèmes séparés : choix initial move-cible, validité/résolution de la cible après changement d'état, sélection du remplaçant Post-KO.
2. Ne pas attribuer à la feuille Post-KO une fonction de retargeting.
3. Ne pas importer le départage « premier dans l'ordre d'équipe » dans les égalités de moves.
4. Garder UNKNOWN la conservation de commande, l'annulation, le retargeting, la redirection et le recalcul jusqu'à preuve runtime/source faisant autorité.
5. Les doubles multi-slots restent à clarifier dans le cadre B2 ; aucun document P2 modifié.

**Statut :** matrice B5 §11.15 documentée ; brief §26 documenté. P1.11 reste ouverte ; P1-11-B et B5-DEC-01..09 restent ouverts ; P1-11-A conserve sa portée APPROVED_WITH_SCOPE. Aucune implémentation ni test moteur exécuté.


## 27. Complément IA2 — coordination des deux acteurs alliés en double (22 décembre 2026)

La relecture du guide Run & Bun 1.07 confirme la sélection du couple move-cible au score maximal en combat double. Elle ne démontre pas que les deux acteurs alliés sont évalués conjointement, ni que le second choix tient compte du premier pour éviter de concentrer inutilement les attaques sur une même cible. Aucun mécanisme de pénalité de double ciblage, d'allocation des K.-O. ou de maximisation conjointe n'est décrit.

Le guide documente toutefois plusieurs dépendances locales au partenaire : Helping Hand / Follow Me (+6, avec refus dans certaines configurations d'action du partenaire), Coaching selon les stages du partenaire, Tailwind / Trick Room selon les vitesses des deux alliés, modificateurs Earthquake / Magnitude liés à l'exposition alliée, et synergies Weakness Policy / Fling / Role Play. Ces branches prouvent que certains scores consultent l'état ou l'action du partenaire ; elles ne prouvent pas une coordination globale des deux décisions.

L'article Rebit consulté recommande aux joueurs de comparer concentration et répartition des attaques. Il ne décrit pas l'algorithme interne de l'IA et n'est donc pas retenu comme preuve de coordination Run & Bun.

**Conséquences pour les deux profils :**
1. Le profil fidèle ne doit pas recevoir une capacité d'optimisation conjointe ou d'évitement du double ciblage en l'absence de preuve supplémentaire ; « fidèle au guide documenté » signifie ici reproduire ce qui est documenté et laisser les inconnus explicitement ouverts.
2. Le profil inspiré peut faire l'objet d'une proposition de coordination plus stratégique, mais celle-ci doit être identifiée comme une différence de conception Sunset Arise et soumise à arbitrage propriétaire, pas présentée comme une caractéristique de Run & Bun.
3. Les filtres locaux de compatibilité et synergies partenaire doivent rester distincts d'un scheduler double et de la résolution effective des actions.
4. Les probes sur deux acteurs, deux cibles, K.-O., redirection, attaques de zone et ordre de réservation restent à définir/autoriser avant tout test moteur.

**Statut :** matrice B5 §11.16 documentée. Coordination conjointe / anti-double-ciblage UNKNOWN ; dépendances locales au partenaire SOURCE_VERIFIED dans la transcription 1.07 ; portée exacte du filtre Helping Hand / Follow Me SOURCE_PARTIAL. P1.11 reste ouverte ; P1-11-B et B5-DEC-01..09 restent ouverts ; P1-11-A conserve sa portée APPROVED_WITH_SCOPE. Aucun fichier P2 modifié ; aucun code, fixture, benchmark ou test moteur exécuté.

## 28. Complément IA2 — portée du maximum local en double (22 décembre 2026)

Le §11.17 de la matrice B5 examine si la règle Run & Bun « choisir le meilleur couple move-cible » implique une coordination indirecte. Conclusion : non. Elle établit un maximum dans l'espace des couples move-cible, mais ne dit pas si les choix des deux slots IA sont indépendants, séquentiels avec réservation, ou optimisés conjointement.

Trois modèles restent compatibles ou non réfutés par la documentation :
- **Choix indépendants :** les deux alliés peuvent converger sur la même cible si elle maximise leurs scores locaux.
- **Choix séquentiels :** le second choix peut tenir compte de la commande réservée par le premier ; aucun ordre ni mécanisme de réservation n'est décrit.
- **Optimisation conjointe :** les paires de commandes sont comparées selon un résultat combiné ; aucune fonction objectif de ce type n'est publiée.

Le choix de la même cible n'est pas nécessairement une erreur : la concentration peut sécuriser un K.-O. malgré les dégâts variables, les effets de survie ou l'incertitude sur l'ordre. Le vrai défaut éventuel est le doublon objectivement redondant lorsque le premier coup garantit déjà l'élimination et qu'une autre cible pertinente reste disponible. Le guide ne décrit pas de calcul comparant ces résultats combinés.

**Décision de prudence pour les profils :**
1. Run&Bun-1.07-Documented-Fidelity ne reçoit aucune règle anti-double-ciblage ou optimisation conjointe non prouvée.
2. Run&Bun-Inspired peut recevoir une coordination plus évoluée, mais seulement comme différentiel Sunset Arise soumis à arbitrage propriétaire.
3. Ne pas décider entre choix indépendants, séquentiels ou conjoints sans preuve supplémentaire ; ces trois modèles restent des hypothèses de travail, pas des comportements Run & Bun établis.
4. Les scénarios discriminants et métriques du §11.17 restent des propositions non exécutées. Toute expérience moteur requiert l'autorisation correspondante et un scheduler déterminé.

**Statut :** brief §28 et matrice §11.17 documentés. P1.11 reste ouverte ; P1-11-B et B5-DEC-01..09 restent ouverts ; P1-11-A conserve sa portée APPROVED_WITH_SCOPE. Aucun fichier P2 modifié, aucun code, fixture, benchmark ou test moteur exécuté.

## 29. Orientation propriétaire — reconstruction complète avant différenciation (22 décembre 2026)

Le propriétaire demande que la recherche IA2 couvre aussi largement que possible les descriptions Run & Bun 1.07, dans toutes les situations, avant de réduire la difficulté du profil 1. La méthode est donc inversée par rapport à une conception séparée : reconstruire d'abord la référence complète, puis définir le profil plus accessible comme un différentiel explicite.

- **Type 2 — Run&Bun-1.07-Documented-Fidelity :** appliquer aussi fidèlement que possible chaque règle, condition, probabilité et connaissance confirmée dans les sources documentées. Ne jamais transformer une lacune en comportement supposé.
- **Type 1 — Run&Bun-Inspired :** dériver du Type 2 en retirant ou atténuant certaines branches, informations, bonus ou exigences tactiques. Chaque simplification doit être listée et approuvée ; elle ne doit pas être choisie arbitrairement avant que la référence soit reconstruite.
- Aucun troisième niveau n'est prévu.
- La connaissance complète du roster du joueur au départ demeure propre au Type 2 selon P1-11-A APPROVED_WITH_SCOPE.

Le guide Croven 1.07 est très détaillé mais déclare explicitement ne pas être exhaustif. L'index Nuzlocke Atlas référence d'autres ressources (notamment Post-KO et feuilles de contenu). Le dépôt communautaire rnb-calc-ultimate annonce une reconstruction de l'IA dans ai.ts (~2 600 lignes) ; il constitue une piste d'audit secondaire, non une preuve du runtime original.

La matrice B5 §11.18 définit l'inventaire de couverture, la fiche atomique de chaque règle, la hiérarchie des sources et l'ordre de recherche. La complétude sera évaluée par domaines et par preuves, pas par impression générale. Les règles resteront SOURCE_VERIFIED, SOURCE_PARTIAL, SOURCE_CONFLICT, INFERENCE_ONLY, UNKNOWN ou NOT_APPLICABLE. Les probabilités discrètes, filtres, additions, overrides, exclusions, cibles, partenaires et formats doivent être conservés séparément.

**Engagement de méthode :** documenter chaque domaine immédiatement dans la matrice, le brief, l'audit P1.17 et le suivi de sous-phases. Le différentiel Type 1/Type 2 ne sera construit qu'après stabilisation suffisante de la référence et arbitrage du propriétaire. Recherche documentaire seulement à ce stade : aucun code, test moteur, benchmark ou fixture n'est autorisé par cette orientation.

## 30. Première passe d'audit du code rnb-calc-ultimate (22 décembre 2026)

IA2 a inspecté statiquement `SynchEleven/rnb-calc-ultimate/calc/src/ai.ts`, blob SHA `f60db1264b0a53b10f7e5c9ebec224ffc4bc5c28`, 2 621 lignes. Le README affiche la version 2.4.3, crédite Croven pour la documentation IA 1.07 et décrit ce moteur comme une reconstruction communautaire. Il ne s'agit pas du runtime original certifié ; aucune exécution ni aucun test n'a été réalisé.

**Constats de structure :**
- Le moteur calcule une distribution de scores par combinaison cartésienne des dégâts, marque le meilleur dégât puis convertit cette branche en +6 (80 %) ou +8 (20 %).
- Les bonus contextuels sont injectés dans la distribution selon leur taux ; le choix final porte sur le score maximal, avec partage égal entre moves ex æquo.
- Branches retrouvées : K.-O., priorité, trapping, réduction de vitesse/attaques, hazards, protection, Imprison, Tailwind/Trick Room, Fake Out, soutien, terrains/écrans, Substitute, statut, setup, soin et moves spéciaux.
- Le code est construit autour d'un défenseur joueur unique dans `generateMoveDist`; les TODO doubles sont nombreux.

**Limites majeures explicitement reconnues :** multi-hit à mettre à jour ; K.-O. Explosion/Final Gambit/Rollout à retravailler ; critiques non résolues ; Tail Glow à tester ; Flame Charge/Sleep Talk sans consensus ; Shore Up non implémenté ; thaw/Truant non traités ; environ quinze TODO doubles (spread, réduction spread, Protect, Tailwind, Helping Hand, Trick Room, Hex/sommeil, Coaching, sélection générale) ; Post-KO switch-in AI et switch percentage absents du calculateur.

**Comparaison au guide :** concordance de haut niveau sur plusieurs familles, mais aucune branche ne sera acceptée comme preuve du runtime par simple ressemblance. Le code communautaire sert à repérer les écarts et les cas limites. Ses bugs déclarés et TODO ne sont pas des règles de l'IA originale. Voir matrice B5 §11.19 pour le détail des branches, conditions et implications.

**Décision :** aucune simplification du Type 1 n'est choisie sur cette seule base. Type 2 reste lié aux règles documentées et corroborées ; Type 1 sera un différentiel ultérieur. P1.11 reste ouverte.

## 31. Index des sources de contenu et contrôle croisé des sets (22 décembre 2026)

La page Nuzlocke Atlas vérifiée contre Run & Bun 1.07 référence sept ressources : Trainer Battles, Pokémon Locations, Item Locations, Move Changes, guide IA Croven 1.07, Post-KO switch-in AI et Champion Hall of Fame. Elle signale une contradiction de version : titre du thread officiel v1.07, bloc d'information encore Current Version 1.06 ; Atlas retient 1.07 sans date de sortie unique.

Feuilles ouvertes : Trainer Battles contient espèces, niveaux, objets, talents, natures et attaques ; Pokémon Locations décrit lieux, taux et rencontres ; Item Locations expose notamment Heart Scale locations ; Move Changes consigne les modifications de moves ; Post-KO confirme la sélection par score maximal et le départage par ordre d'équipe. Hall of Fame indexé mais pas encore extrait.

Contrôle d'un exemple : le calculateur communautaire `src/js/data/sets/gen8.js` contient 1 626 fiches niveau (README : 1 626 sets individuels / environ 672 rencontres). Youngster Calvin : espèces, niveaux et attaques concordent avec Trainer Battles, mais Rookidee a Unnerve dans le code et Keen Eye dans la feuille. **DATA_CONFLICT** à résoudre, pas de choix arbitraire. Absorb : Move Changes indique 20 > 40 BP et le dex communautaire encode 40 BP.

Ces ressources sont des données de contenu, pas des preuves de scoring IA. L'indexation est partielle ; pas de validation exhaustive de toutes les équipes ni de tests moteur. Détail dans matrice §11.20. P1.11 reste ouverte.

### 31.1. Hall of Fame désormais consulté

La feuille Champion Hall of Fame a été ouverte après la première publication. Elle contient des runs/Nuzlocke, équipes gagnantes, dates, VOD E4, formats Singles/Doubles des membres du Conseil, statistiques et faits marquants ; mise à jour affichée : 8 décembre 2026. C'est du contexte empirique communautaire, pas une preuve de scoring IA ni un benchmark contrôlé.



### 32. Comparaison ciblée guide ↔ reconstruction (22 décembre 2026)

Lecture statique de SynchEleven/rnb-calc-ultimate/calc/src/ai.ts (blob f60db1264b0a53b10f7e5c9ebec224ffc4bc5c28) contre le guide Croven 1.07. Écarts confirmés dans la reconstruction : pénalité setup général -40 au lieu de -20 du guide ; branche Will-O-Wisp recherche Hex sur l'IA courante et non son partenaire ; branches sommeil/Hex ont la même limitation doubles ; branche poison ne reproduit pas l'ensemble des cas +1/+2 du guide ; Protect implémente un sous-ensemble des statuts et signale TODO doubles. La logique de soin solaire est explicitement provisoire (taux 100 % dans le code). Ces écarts caractérisent le calculateur communautaire, non le runtime Run & Bun. Le Type 2 suit le guide là où il est explicite ; les inconnues restent marquées. Aucune simplification Type 1 décidée. Détail et classification dans matrice §11.21. Aucun code exécuté, aucun test moteur ou benchmark.



### 33. Comparaison hazards et soutien doubles (22 décembre 2026)

Les scores de base hazards sont globalement concordants dans la reconstruction (Stealth Rock, Spikes/Toxic Spikes, Sticky Web) avec les taux 25/75 du guide, mais les filtres de couches et l'état déjà posé doivent être tracés séparément. Divergences doubles importantes : le code neutralise Coaching (-20), Helping Hand/Follow Me (-6), et calcule Tailwind/Trick Room sans examiner le partenaire ; le guide décrit des synergies partenaires pour ces moves, Fling, Role Play, Weakness Policy et Earthquake/Magnitude. Imprison, Baton Pass, Fake Out, écrans et Substitute présentent une concordance partielle à bonne, sous réserve de leurs filtres. Détail matrice §11.22. Reconstruction secondaire non-runtime ; aucun test exécuté.



### 34. Récupération, switching et contrôle (22 décembre 2026)

Comparaison guide Croven ↔ reconstruction : la fonction de récupération reproduit globalement les seuils de décision (Toxic, dégâts ≥ soin, branches vitesse, 40/50/66/70 % et probabilités), mais la troncature HP est propre au code et non spécifiée par le guide. Recovery standard et Rest concordent. Divergence solaire explicite : le guide utilise 67 % de récupération sous soleil, tandis que le code appelle provisoirement la fonction avec 100 % (TODO). Memento correspond aux seuils/distributions du guide. Taunt reproduit les deux incitations +9 ; Encore laisse non défini le cas IA rapide sans incitation, et le code reconnaît cette lacune. Le switch volontaire a un conflit de portée entre copies du guide concernant Singles/doubles ; le sélecteur hard-switch n'a pas été retrouvé dans ai.ts, sans conclure à son absence ailleurs. Détail matrice §11.23. Aucun test exécuté.



### 35. Ciblage, immunités et Counter/Mirror Coat (22 décembre 2026)

Le guide confirme l'évaluation des couples move-cible en doubles mais ne décrit pas l'algorithme complet de génération/revalidation des cibles. Écart significatif dans la reconstruction : Counter/Mirror Coat sont forcés à -20 dès que l'IA ne possède pas Sturdy/Focus Sash à 100 %, alors que le guide ne prévoit ce -20 que si le joueur peut mettre K.-O. l'IA sans Sturdy/Sash actif. Le code reconnaît Ghost/Dark comme immunités respectives, mais impose une définition stricte « tous les moves sont du split et BP>0 » dont l'équivalence avec le texte guide reste incertaine en présence de moves de statut. Le scoring phazing/retargeting reste UNKNOWN : aucune règle runtime n'est inférée de l'absence de branche dans ai.ts. Détail matrice §11.24.



### 36. Immunités, objets, statuts et dégâts résiduels (22 décembre 2026)

La reconstruction ai.ts contient un helper de létalité résiduelle pour Burn/Poison/Toxic et Sand/Hail, avec immunités météo ciblées ; Protect est refusé -20 si ce helper indique un K.-O. ou si Protect a été utilisé deux tours de suite. Ce helper n'inclut pas explicitement Leech Seed/Curse/Perish/Yawn, mais des booléens protectIncentive/protectDisincentive arrivent d'ailleurs : ne pas conclure à leur absence runtime. Le module applique aussi -50 Powder contre Grass/Overcoat/Safety Goggles, -40 aux status moves si cible déjà statusée, -20 Leech Seed contre Grass et -50 First Impression hors premier tour. Ce sont des filtres de reconstruction, pas des règles Type 2 confirmées. Priorité +11 et filtre Psychic Terrain -40 sont codés, avec différence de traitement pour Grassy Glide. Voir matrice §11.25 ; aucun test exécuté.



### 37. Dégâts, critiques, multi-coups et validation des tests (22 décembre 2026)

Le calculateur communautaire forme des combinaisons cartésiennes de jets de dégâts, tronque les dégâts aux PV cibles, puis transforme le meilleur jet en +6/+8 selon 80/20 ; les égalités de maximum sont réparties dans sa propre distribution. Les critiques restent explicitement unresolved dans le README : le code ajoute seulement +1/50 % aux moves high-crit super efficaces et contient un correctif approximatif des jets critiques entrants. Les multi-coups ordinaires sont multipliés par un nombre fixe (2 ou 3/5 Skill Link), tandis que Triple Axel est spécial ; le README reconnaît Pin Missile/multi-hit à corriger et Triple Axel/Triple Kick fragiles. Les tests unitaires existants contrôlent surtout la cohérence interne des distributions, pas la fidélité au jeu. Le harness utilise Generation 8 pour les dégâts ; cela ne prouve pas la génération du runtime. Voir matrice §11.26. Aucun test exécuté.


### 38. Effets de fin de tour et audit croisé du Battle Planner (22 décembre 2026)

La passe statique du snapshot communautaire `SynchEleven/rnb-calc-ultimate` (`830b4c1f807299f25f7d8d88ed6f393e099e236e`) révèle une divergence README/code : plusieurs effets marqués « missing » dans le README sont pourtant présents dans `battle_planner_logic.js` (Poison Heal, Rain Dish, Dry Skin, Ice Body, Leech Seed, Curse, Aqua Ring, Ingrain, Grassy Terrain, Flame Orb/Toxic Orb et pinch berries). Focus Band est modélisé comme survie systématique à 1 PV dans un helper « worst-case », pas avec sa probabilité réelle. Le helper d'effets de fin de tour applique une séquence spécifique statut → météo → capacités météo → objets passifs/baies/orbes → volatiles → terrain → décrément des durées ; Snow ne reçoit pas les dégâts de Hail, mais aucun bonus Défense Gen 9 n'est appliqué ici. Wish n'a pas été trouvé et Solar Power n'apparaît que dans un commentaire, pas dans le corps fonctionnel inspecté.

Ces fonctions appartiennent au simulateur d'état multi-tour, pas nécessairement au sélecteur de moves IA. Elles ne prouvent donc aucune branche de score supplémentaire dans Run & Bun. Le guide Croven donne en revanche des règles de scoring explicites pour Trick/Switcheroo selon les objets, Rest et ses synergies, Belly Drum/Sitrus Berry, Focus Energy/Laser Focus et diverses immunités. Type 2 doit suivre ces règles directement et maintenir les effets Gen 9, prédicats de survie et scores dans des couches séparées. Voir matrice §11.27. Aucun test exécuté.


### 39. Intégration effective du simulateur d'effets de fin de tour (22 décembre 2026)

Le code communautaire définit et exporte `applyEndOfTurnEffects` dans `battle_planner_logic.js`, et l'interface contient un wrapper relais. Toutefois, dans `battle_planner_ui.js`, aucune invocation du wrapper n'a été trouvée hors sa définition ; `battle_planner.js` n'a pas d'appel correspondant. Des fichiers de tests dédiés appellent directement la fonction, mais cela établit seulement TESTS_WRITTEN. Le LCOV livré affiche `FNDA:0` pour la fonction et `FNH:0` pour le module, en tension avec les tests visibles ; son origine/actualité n'est pas établie. Conclusion : code présent, tests écrits, intégration au parcours normal non démontrée, couverture artifact ambiguë. Aucun test exécuté. Voir matrice §11.28.

Cette fonction de simulation n'a pas de lien d'appel démontré avec `calc/src/ai.ts` : ses effets ne prouvent donc pas que l'IA les prend en compte dans ses scores. Type 2 reste fondé sur le guide Croven et les prédicats explicitement décrits ; aucune branche de scoring ne sera inférée du seul planner.


### 40. Différentiel objet/capacité : quatre règles prioritaires (22 décembre 2026)

Le comparatif guide Croven 1.07 ↔ snapshot communautaire `830b4c1f807299f25f7d8d88ed6f393e099e236e` établit quatre cas :
1. Trick/Switcheroo : le guide distingue Toxic Orb/Flame Orb/Black Sludge (+6 puis +1 à 50%), Iron Ball/Lagging Tail/Sticky Barb (+7), autres (+5). `calc/src/ai.ts` suit ce barème ; le Battle Planner met les six objets à +7 fixe.
2. Belly Drum : le guide exige de prendre Sitrus Berry en compte dans la survie après consommation de la moitié des PV. `ai.ts` ajoute le quart des PV max au HP post-Drum ; la branche planner n'intègre pas Sitrus.
3. Focus Energy/Laser Focus : guide +7 avec Super Luck/Sniper, Scope Lens ou move high-crit, sinon +6, refus contre Shell/Battle Armor. `ai.ts` ajoute refus si déjà Focus Energy ou si menacé de K.-O. ; son commentaire reconnaît que ce dernier contrôle n'est pas dans le guide. Le planner accepte aussi Razor Claw, non cité par le guide.
4. Rest : guide +5 si pas de récupération, +7 si récupération, +1 si synergie objet/capacité/move ; le test de récupération Rest emploie 100% de soin et des probabilités 50/75/100 selon les conditions. `ai.ts` représente ces taux ; le helper du planner les réduit à booléen et perd des branches probabilistes.

La reconstruction `ai.ts` est ici plus proche du guide que le Battle Planner, mais reste une reconstruction non runtime. Type 2 doit suivre le guide, conserver les distributions discrètes et séparer effet d'objet, prédicat de survie et score. Les refus Focus Energy additionnels de `ai.ts` ne sont pas promus en règle Type 2 sans source. Type 1 reste en attente. Voir matrice §11.29. Aucun test exécuté.


### 41. Synergies doubles et objets de soutien (22 décembre 2026)

Le guide 1.07 documente Fling (+12 ou +9 selon Salac-like speed boost, Weakness Policy du partenaire et super-efficacité), Role Play (+9 si le partenaire a Huge Power/Pure Power/Protean/Tough Claws et le lanceur aucune de ces capacités, sinon -20), et Shadow Sneak/Aqua Jet/Ice Shard (+12 si le partenaire tient Weakness Policy et est touché super efficacement). Les deux composants de scoring communautaires inspectés ne codent pas ces synergies : `ai.ts` les signale explicitement comme laissées de côté ; le planner n'a pas de blocs Fling/Role Play/Weakness Policy. C'est un gap de reconstruction, pas une preuve sur le runtime.

Light Screen/Reflect : le guide et `ai.ts` préservent +6, +1 Light Clay et +1 à 50% si le joueur possède un move du split correspondant ; le planner rend le bonus déterministe (+7 sans clay, +8 avec clay). Terrain Extender : guide +8/+9 et filtre terrain déjà actif ; `ai.ts` met -40 sur terrain actif, le planner n'a pas de contrôle dans le bloc local. Meteor Beam/Power Herb est un cas concordant +9/-20 dans les deux composants. Voir matrice §11.30. Aucun test exécuté.


### 42. Réconciliation de la couverture IA avec les sources de contenu Sunset Arise (22 décembre 2026)

La vérification croisée de la matrice B5 avec les sources P1.16 et les répertoires de données du dépôt confirme une limite importante : **la présence d'un catalogue générique de combat Gen 9 ne constitue pas un roster jouable Sunset Arise**.

**Sources effectivement contrôlées :**
- `docs/scenario/FAN_GAME_SCENARIO_BIBLE.md` : transcription propriétaire de 60 pages. Le tableau des combats des pages 55–59 identifie des adversaires et des identifiants (H1–H38, H2a, M1–M9, S1–S18, J1–J7), mais ne fournit pas les équipes détaillées, movesets, talents, objets tenus, natures ou EV/IV de chaque combat.
- `docs/P1_16_SCENARIO_POKEDEX_EXTRACTION_CHECKLIST.md` §§1, 6–8 : confirme que le Pokédex régional propriétaire et les catalogues détaillés, notamment les équipes des dresseurs, champions et Dominants, n'ont pas été retrouvés dans le dépôt et restent des entrées attendues.
- `data/battle/gen9_battle_database.json` et `docs/battle/GEN9_BATTLE_DATABASE_AUDIT.md` : base statique générique issue du snapshot Showdown épinglé, avec 911 Pokémon/formes, 685 moves, 310 capacités, 249 objets et 50 896 entrées de learnset. Le périmètre déclaré est la référence de mécanique/données Gen 9 ; il ne contient pas le roster régional ni les équipes des dresseurs Sunset Arise.
- `data/battle/` : les fichiers recensés sont la base de combat, la classification de présentation des moves et la correspondance des hooks de comportement ; aucun catalogue d'équipes de dresseurs n'y est répertorié.

**Conséquence pour la matrice B5 :**
1. Les 73 identifiants de combats recensés dans la checklist constituent un index de rencontres/scènes, pas 73 équipes complètes ni un inventaire exhaustif de Pokémon utilisables.
2. Les familles de scoring Run & Bun restent documentées au niveau de la source IA, mais leur applicabilité réelle au contenu Sunset Arise demeure `CONTENT_PENDING` tant que les équipes, espèces autorisées et sets ne sont pas fournis.
3. Il est impossible de déclarer une branche `NOT_APPLICABLE_CONTENT` sur la seule absence d'une espèce ou d'un move dans le tableau narratif.
4. La base Gen 9 peut servir à vérifier des propriétés de mécanique ou à préparer des contrôles de compatibilité une fois les équipes connues ; elle ne doit pas servir à inventer ou sélectionner les équipes.
5. L'autorisation P1-11-A (connaissance de la composition complète de l'équipe du joueur au début du combat pour le seul profil fidèle) reste une règle d'information approuvée ; elle ne signifie pas que le roster du joueur est actuellement disponible dans les sources du dépôt.

**État et action suivante :** réconciliation documentaire effectuée ; aucun set de dresseur n'a été inventé et aucun profil de scoring n'a été simplifié. Pour progresser au-delà de la couverture générique, il faut extraire toute donnée de combat effectivement présente dans les 60 pages, puis attendre les fichiers propriétaires de Pokédex régional et d'équipes détaillées pour les champs absents. P1.11 reste ouverte ; P1-11-B et B5-DEC-01 à 09 restent à arbitrer. Aucun code, test, benchmark ou fixture exécuté.


## 42. Registre adversaire par adversaire — première tranche des cartes Boss (22 décembre 2026)

IA2 a créé `docs/battle/B5_RUN_AND_BUN_ENCOUNTER_REGISTER.md` et rapproché quatre cartes Boss Atlas/Trainer Battles des branches B5 documentées : Team Aqua Grunt Petalburg Woods, Museum #1, Museum #2 et Leader Brawly. L'extraction conserve les espèces, niveaux, capacités, objets tenus, natures, attaques et ordre publiés.

Le résultat est un **mapping de couverture**, pas une observation du runtime : Aqua Jet/Fake Out/Pursuit/Mach Punch signalent des branches priorité ; Toxic/Venoshock/Merciless/Hex des interactions statut ; Protect/Baneful Bunker des protections ; Recover/Rest des soins ; Bullet Seed/Pin Missile/Double Kick des multi-coups ; Work Up/Power-Up Punch du setup ; Speed Boost et les objets tenus des états/effets à considérer. Aucune activation ni sélection n'est déduite du seul moveset.

Les fiches Atlas consultées n'indiquent pas explicitement le format pour ces quatre cartes : Singles/Doubles reste donc UNKNOWN. L'Eject Button de Lopunny est séparé du switch volontaire et du Post-KO ; les objets tenus sont séparés des stocks d'objets de sac. L'index Atlas annonce 436 noms, mais cette première tranche de quatre cartes ne représente pas l'extraction exhaustive.

**Prochaine passe :** poursuivre les cartes Boss dans l'ordre de la feuille, puis indexer les autres dresseurs avec uniquement les champs publiés. P1.11 reste ouverte ; P1-11-B et B5-DEC-01 à 09 restent ouverts ; P1-11-A conserve sa portée approuvée. Aucun code, test moteur, fixture ou benchmark exécuté.


## 43. Registre adversaire par adversaire — deuxième tranche (22 décembre 2026)

Le registre d'encounters a été étendu avec Roxanne, Trainer Chelle Daycare et Wattson (fiches RB-ENC-005 à RB-ENC-007). Cette tranche confirme l'intérêt de construire une matrice d'applicabilité move/capacité/objet :
- Roxanne : priorités, Icy Wind, Hypnosis, Morning Sun, Focus Sash et Weakness Policy ;
- Chelle : plusieurs sources potentielles de critique (Frost Breath, Air Cutter, Attack Order, Super Luck, Scope Lens), Dual Wingbeat, Fake Out, Last Resort, Stealth Rock et Slack Off ;
- Wattson : Explosion, Sturdy/Custap, Discharge, Thunder Wave, Will-O-Wisp/Hex, Coil, Rest/Sleep Talk et Ampharos-Mega.

Aucune interaction n'est déclarée activée sur la seule base du set. En particulier, le cumul des sources de critique, l'effet Quick Draw + Quick Claw, les conditions d'Explosion et le déclenchement de la Méga-Évolution restent à traiter selon leurs règles propres. Les trois cartes n'indiquent pas le format de combat ; aucune inférence Singles/Doubles n'est admise.

**Progression :** sept cartes Boss détaillées dans le registre ; l'index Atlas annonce 436 noms. L'extraction est donc encore partielle. P1.11 reste ouverte ; aucun profil Type 1 défini et aucune validation pratique exécutée.


## 44. Registre adversaire par adversaire — troisième tranche (22 décembre 2026)

Quatre cartes supplémentaires ont été extraites : Rival Cycling Road Sceptile, Blaziken et Swampert, puis Leader Norman (RB-ENC-008 à RB-ENC-011). Les trois variantes Rival sont maintenues séparées ; Atlas précise que la feuille les publie toutes sans identifier la branche rencontrée dans une partie donnée.

Cette tranche enrichit les cas de couverture : Psychic Surge/Expanding Force/Light Clay/écrans, Unburden/White Herb, Speed Boost/Overheat, Power Herb/Solar Beam, Dragon Dance/Bulk Up/Curse/Swords Dance, Earthquake, multi-coups (Scale Shot, Triple Axel, Icicle Spear), Destiny Bond, Recover/Thunder Wave, Huge Power, Aqua Jet/Quick Attack, Relic Song, Skill Link et Méga-Évolution.

Le registre atteint onze cartes Boss détaillées. Les formats, l'ordre d'activation, les interactions de terrain, le scheduler et les décisions runtime restent inconnus. Les trois branches Rival ne doivent pas être fusionnées en équipe hybride. P1.11 reste ouverte ; aucun profil Type 1 n'est conçu et aucune validation pratique n'a été effectuée.


## 45. Registre adversaire par adversaire — quatrième tranche (22 décembre 2026)

Trois cartes ajoutées au registre : Winstrate Vito (Fallarbor), Magma Leader Maxie (Mt. Chimney) et Leader Flannery (RB-ENC-012 à RB-ENC-014).

Vito ajoute priorité, Spore, setup, Technician/Bullet Seed, Gemmes et Aggron-Mega. Maxie ajoute Shadow Tag, Counter/Mirror Coat, Destiny Bond, Encore, hazards, Dragon Tail, U-turn, Red Card et Camerupt-Mega. Flannery porte les marqueurs explicites [Double] et [Boss] : elle est donc la première rencontre de ce registre dont le format Double est SOURCE_VERIFIED. Ses six sets permettent de couvrir Drought/Solar Beam, Heat Wave, Fake Out, Extreme Speed, Intimidate, Tailwind, Gale Wings, Endeavor, Detect et Bonemerang.

Le format des deux cartes Vito et Maxie n'est pas explicitement renseigné. Il est interdit d'inférer le format à partir des attaques spread, du split ou du nombre de Pokémon. Flannery ne permet pas non plus de généraliser Double à tous les combats du split. La coordination partenaire/cible, le scheduler et le runtime restent à reconstruire.

**Progression :** quatorze cartes Boss détaillées sur 436 noms de dresseurs indexés par Atlas ; extraction encore partielle. P1.11 reste ouverte ; aucun Type 1 ni validation pratique ; aucun code ou benchmark exécuté.


## 46. Registre adversaire par adversaire — cinquième tranche (22 décembre 2026)

Cinq cartes ajoutées : Aqua Admin Shelly Weather Institute, les trois variantes Rival Bridge Route 119 (Sceptile/Blaziken/Swampert) et Leader Winona (RB-ENC-015 à RB-ENC-019). Les équipes sont transcrites dans le registre avec leurs niveaux, capacités, objets, natures et attaques.

**Résultat vérifié sur les marqueurs source :** les trois variantes Rival Route 119 sont explicitement [Double] + [Boss], donc Double SOURCE_VERIFIED pour chacune. Shelly et Winona ne portent pas de marqueur de format et restent UNKNOWN. Les variantes starter restent des alternatives séparées, sans fusion en roster composite.

La couverture potentielle s'étend à Fake Out, Reversal/Focus Sash, Power Herb/Meteor Beam, hazards, Volt Switch, Helping Hand, Protect, attaques spread, priorité, météo/terrain, Storm Drain/Dry Skin/Swift Swim, Choice Scarf, Unburden/Flying Gem, U-turn, setup, Aromatherapy, soins et Méga-Évolution. Ces éléments indiquent des branches à auditer, pas les décisions effectivement prises par l'IA.

**Progression :** dix-neuf cartes Boss détaillées sur 436 noms indexés annoncés ; extraction partielle. P1.11 reste ouverte ; P1-11-B et B5-DEC-01 à 09 restent ouverts. Format, coordination double, scheduler, RNG et runtime demeurent inconnus hors marqueurs explicites. Aucun Type 1 défini, aucun code, test moteur, fixture ou benchmark exécuté.


## 47. Registre adversaire par adversaire — sixième tranche (22 décembre 2026)

Cinq fiches ajoutées (RB-ENC-020 à RB-ENC-024) : les trois variantes Rival Lilycove, Aqua Leader Archie Mt. Pyre et Trainer Chelle partenaire tag. Les variantes Rival restent distinctes et leurs formats sont UNKNOWN, faute de marqueur explicite.

La source étiquette Archie [Tag Battle] + [Boss] et Chelle [Tag Partner]. Le registre conserve la relation entre les deux lignes et les équipes distinctes. La source avertit que les colonnes ne sont pas ventilées par côté ; aucune distribution des Pokémon entre partenaires, aucune séquence d'actions et aucune politique de coordination ne sont inférées.

Nouveaux cas de couverture : Dual Chop/Double Iron Bash/Triple Axel/Surging Strikes, Ice Shard, hazards, setup, soin, écrans, Protect/Detect, Sleep Powder, capacités réactives et Méga-Évolution. Ces données étendent le mapping de couverture, sans révéler les décisions runtime.

**Progression :** vingt-quatre cartes Boss/partenaire détaillées sur 436 noms indexés annoncés ; extraction toujours partielle. P1.11 reste ouverte ; P1-11-B et B5-DEC-01 à 09 restent ouverts. Tag Battle et Tag Partner sont des étiquettes source vérifiées, mais scheduler, répartition des côtés, ciblage et runtime restent UNKNOWN. Aucun Type 1 défini, aucun code, test moteur, fixture ou benchmark exécuté.


## 48. Registre adversaire par adversaire — septième tranche (22 décembre 2026)

Six fiches ajoutées (RB-ENC-025 à RB-ENC-030) : Maxie Magma Hideout, Matt Aqua Hideout, Leader Tate, Leader Liza, Maxie & Tabitha Mossdeep Space Center et Steven partenaire tag.

Les formats individuels de Maxie, Matt, Tate et Liza restent UNKNOWN : aucun marqueur de format explicite sur leurs cartes individuelles. Le fait que Tate et Liza partagent le split ne permet pas de conclure qu'ils sont exécutés ensemble ou en Double.

Maxie & Tabitha porte [Tag Battle] + [Boss] ; Steven porte [Tag Partner]. Les fiches restent distinctes et liées. La source ne donne pas la répartition des Pokémon par côté. La ligne Boss liste Garchomp-Mega et Tyranitar-Mega simultanément : cette donnée est transcrite sans en déduire une règle générale de double Méga ni un comportement runtime.

Couverture potentielle : Drought/Chlorophyll/Solar Beam/Weather Ball, hazards, priorité, Choice Scarf/Fishious Rend, Future Sight, Explosion, Illusion, Pursuit, Psychic Terrain/Expanding Force, Trick Room, Protect/Detect, Taunt, Tailwind, Leech Seed, capacités réactives, Gemmes et Méga-Évolution.

**Progression :** trente fiches Boss/partenaire détaillées sur 436 noms indexés annoncés ; extraction partielle. P1.11 reste ouverte ; P1-11-B et B5-DEC-01 à 09 restent ouverts. Les données Tag Battle/Tag Partner sont vérifiées mais les côtés, le scheduler, le rôle runtime du partenaire et le ciblage restent inconnus. Aucun Type 1 défini, aucun code, test moteur, fixture ou benchmark exécuté.


## 49. Registre adversaire par adversaire — huitième tranche (22 décembre 2026)

Trois fiches ajoutées (RB-ENC-031 à RB-ENC-033) : Aqua Leader Archie Seafloor Cavern, Leader Juan et Winstrate Vito Victory Road.

**Format :** Juan porte explicitement [Double] + [Boss], donc Double SOURCE_VERIFIED. Archie Seafloor et Vito Victory Road restent UNKNOWN, faute de marqueur explicite sur leurs cartes.

**Couverture ajoutée :** Drizzle/Swift Swim/Weather Ball/Thunder, Origin Pulse, Contrary/Leaf Storm, King's Shield/Weakness Policy, Fake Out, Icy Wind, Tailwind, Coaching, Protect, Intimidate, Aqua Jet, Psychic Surge/Expanding Force, Future Sight, Sturdy/Custap/Metal Burst, Explosion, Shell Smash, Unburden/Psychic Seed, Beast Boost et Méga-Évolution.

**Niveaux et cap :** les niveaux de chaque Pokémon sont enregistrés tels que publiés, distinctement du cap de la rencontre. Juan est cap 91 avec un membre niveau 93 ; Vito est cap 95 avec un membre niveau 97. Ces écarts sont source-verified et ne doivent pas être corrigés ni masqués.

**Progression :** trente-trois fiches Boss/partenaire détaillées sur 436 noms indexés annoncés ; extraction partielle. P1.11 reste ouverte ; P1-11-B et B5-DEC-01 à 09 restent ouverts. Aucune conclusion runtime tirée des sets ; aucun Type 1 défini, aucun code, test moteur, fixture ou benchmark exécuté.


## 50. Elite Four — quatre membres, deux formats source (neuvième tranche, 22 décembre 2026)

Huit cartes ajoutées (RB-ENC-034 à RB-ENC-041) : Sidney, Phoebe, Glacia et Drake, chacun avec une carte standard et une carte explicitement [Double]. Les quatre cartes standard restent format UNKNOWN ; les quatre cartes Double sont SOURCE_VERIFIED. Elles ne sont pas fusionnées.

La Ligue utilise le cap 99 hérité de Wallace ; plusieurs Pokémon sont niveau 100. Ces valeurs sont conservées séparément. Couverture élargie : hazards, météo neige, Aurora Veil, Trick Room, Follow Me, Fake Out, Tailwind, écrans, Shadow Tag, Illusion, statuts, Dragon Darts, priorités, setup, attaques de zone, objets conditionnels et Méga-Évolution.

**Progression :** quarante-et-une fiches Boss/partenaire détaillées sur 436 noms indexés annoncés ; extraction partielle. Wallace reste à enregistrer. P1.11 reste ouverte ; P1-11-B et B5-DEC-01 à 09 restent ouverts. Aucun comportement runtime n'est inféré des sets ; aucun Type 1, code, test moteur, fixture ou benchmark exécuté.


## 51. Champion Wallace — dernière carte Boss de l'Atlas (22 décembre 2026)

Ajout de RB-ENC-042, Champion Wallace. Cap 99, six Pokémon niveau 100 : Kyogre-Primal, Barraskewda, Goodra-Hisui, Palkia, Manaphy et Swampert-Mega. Le format reste UNKNOWN ; aucun marqueur Double n'est indiqué.

Couverture ajoutée : Primordial Sea, Swift Swim, Hydration, attaques potentiellement multi-cibles, Choice Band/Flip Turn, Curse/Rest, Scope Lens/Focus Energy, Tail Glow, Méga-Évolution et interactions météo/vitesse.

**Bilan de registre :** quarante-deux fiches Boss/partenaire couvrent désormais les cartes Boss publiées dans l'Atlas, y compris les variantes Rival, les lignes Tag Partner, les cartes standard/Double du Conseil 4 et Wallace. Les 436 noms désignent l'index de tous les dresseurs/fights, pas 436 Boss. La couverture des cartes Boss est documentaire ; elle ne signifie pas que les formules, le scheduler, le RNG, les cibles, les priorités, les seuils ou le runtime sont reconstruits ou validés.

P1.11 reste ouverte : la phase d'analyse documentaire des cartes Boss est substantiellement complétée, mais P1-11-B et B5-DEC-01 à 09 ne sont pas clôturés. Aucun Type 1 défini, aucun code, test moteur, fixture ou benchmark exécuté.


## 52. Nouvelle réconciliation des sources IA Run & Bun — implications B5-DEC-01 à 09 (22 décembre 2026)

Deux sources complémentaires ont été retrouvées :
- Guide IA Run & Bun 1.07 : https://www.scribd.com/document/904097426/AI-Document-for-RnB-1-07
- Post-KO Switch-in AI : https://github.com/pranavmenonx/PokemonRunAndBunHelper/blob/main/Post-KO%20Switch-in%20AI.txt

**Résultats les plus importants :**
- B5-DEC-03 : +6 (80 %)/+8 (20 %) pour la meilleure attaque ; bonus KO lent +3, KO rapide +6 ; tie de vitesse considéré comme plus rapide ; capacités de snowball +1 ; critique à fort taux et super efficace +1 avec 50 % de probabilité.
- B5-DEC-04 : base +6 pour les capacités non offensives, avant exceptions et filtres d'inutilité.
- B5-DEC-05 : barème Post-KO discret +5/+4/+3/+2/+1/0/-1, plus bonus Ditto/Wynaut/Wobbuffet ; tie-break par ordre d'équipe.
- B5-DEC-06 : Ditto +2 ; Wynaut/Wobbuffet +2 sous condition de vitesse/survie.
- B5-DEC-07 : switch volontaire en simple sous conditions score ≤ -5, réserve répondant au test vitesse/survie, actif ≥50 % PV ; probabilité 50 %. Le guide signale un bug dans le test des réserves.
- B5-DEC-08 : le guide détaillé décrit l'absence de switch volontaire en double, sauf cas rares/particuliers (ex. Perish Song).
- B5-DEC-09 : égalités de score départagées aléatoirement.

**Important :** ces règles sont documentées pour Run & Bun, pas validées dans Sunset Arise. Elles renforcent les options de référence, mais ne ferment aucun arbitrage. Il faut séparer jets de dégâts, bonus de KO, score de capacité, filtre d'utilité, Post-KO et switch volontaire. Les exceptions d'attaques (Explosion, Final Gambit, Relic Song, Rollout, Meteor Beam, Future Sight, moves de piégeage) doivent être traitées à part ; les probabilités doivent rester explicites. Le bug de switch ne doit pas être reproduit par défaut.

**Bilan :** quarante-deux fiches Boss/partenaire transcrites ; couverture documentaire des cartes Boss consultées complétée. B5-DEC-01..09 restent ouverts pour Sunset Arise. P1.11 reste ouverte jusqu'à décision, mapping complet des exceptions, et validation des exigences de test. Aucun code ou test moteur exécuté.


## 53. Exceptions offensives : distinction entre score de base, bonus KO et handlers dédiés (22 décembre 2026)

La lecture complète du guide Run & Bun 1.07 précise le calcul standard :
- jet de dégâts aléatoire par attaque éligible ;
- meilleure attaque +6 (~80 %) / +8 (~20 %), et toutes les attaques létales sont ex aequo « meilleure attaque » ;
- bonus KO additif +6 si l'IA est plus rapide (ou priorité qui passe avant), +3 si plus lente ;
- total meilleure attaque + KO : +12/+14 rapide ou +9/+11 lent, avant autres bonus ;
- snowball +1 ; critique élevé + super efficace +1 avec 50 % ; priorité +11 dans la situation où l'IA plus lente est menacée de KO.

**Exceptions vérifiées dans le guide :**
- Explosion/Self-Destruct/Misty Explosion : handler dédié dépendant des PV ; aucun jet de dégâts standard, aucun bonus KO standard ; restrictions d'immunité et de dernier Pokémon.
- Final Gambit : +8/+7/+6 selon vitesse et comparaison des PV ; aucun bonus KO standard.
- Rollout : score fixe +7, sans bonus standard.
- Relic Song : +10 en forme Aria / -20 en forme Pirouette ; bonus KO standard cumulable.
- Meteor Beam : +9 avec Power Herb, sinon -20 ; bonus KO standard cumulable.
- Piégeage offensif : +6/+8 dédié ; bonus KO standard cumulable.
- Future Sight : +8 ou +6 selon vitesse/menace de KO, plus bonus KO standard s'il tue.
- Acid Spray : +6 additionnel ; Pursuit, Fell Stinger, Sucker Punch, Counter/Mirror Coat et Destiny Bond ont également des règles spécifiques.

**Conséquence :** les exceptions ne sont pas un groupe uniforme. Explosion, Final Gambit et Rollout ne reçoivent pas les bonus KO standard ; Relic Song, Meteor Beam, trapping et Future Sight les conservent. Le moteur doit exprimer explicitement l'éligibilité et l'addition des bonus, sans double-compter.

Ces données restent source-documented Run & Bun, non approuvées pour Sunset Arise. La source indique elle-même que le guide n'est pas exhaustif. B5-DEC-01..09 restent ouverts ; aucun code/test moteur exécuté.


## 54. Capacités non offensives : filtres et sous-systèmes documentés (22 décembre 2026)

Le guide 1.07 confirme +6 comme score de base général des capacités non offensives, mais ce score est soumis à un filtre d'inutilité séparé et à des handlers propres. Les familles examinées sont détaillées dans la matrice §11.44.

**Découvertes structurantes :**
- Hazards : scores dépendants du premier tour de présence et des couches déjà posées ; Sticky Web peut atteindre +12.
- Protect : base +6, pénalités liées aux statuts/dégâts résiduels, à l'entrée en jeu et à la répétition ; blocage après deux protections consécutives.
- Écrans : +6, avec bonus conditionnel lié au moveset adverse et à Light Clay.
- Tailwind / Trick Room : +9/+10 si l'un des membres IA est plus lent qu'un adversaire ; sinon +5 ; Trick Room actif interdit un nouvel usage.
- Follow Me / Helping Hand : +6, avec coordination de partenaire et interdiction si partenaire utilise une capacité de statut.
- Paralysie, sommeil, poison, brûlure et échange d'objet ont des règles distinctes, certaines probabilistes.
- Setup : filtre -20 contre menace de KO ou Unaware, mais exceptions par move ; classification offensive/défensive de Coil, Bulk Up, No Retreat, Calm Mind et Quiver Dance dépend des attaques connues de la cible.
- Soin : fonction « should recover » séparée du score +7/+5 ; seuils PV, vitesse, dégâts attendus, Toxic et rendement de récupération entrent dans la décision.

**Décision d'architecture recommandée pour étude, non encore arbitrée :** implémenter des handlers par famille et un filtre d'utilité préalable ; ne pas assimiler le score de base +6 à une décision d'utiliser le move. La source se déclare non exhaustive et signale des bugs ; ces règles restent source-documented Run & Bun, non approuvées pour Sunset Arise. B5-DEC-01..09 restent ouverts. Aucun code/test moteur exécuté.


## 55. Doubles : choix action-cible et coordination du partenaire (22 décembre 2026)

Le guide 1.07 décrit un score pour chaque couple capacité + cible possible, puis sélection du score maximal ; les égalités sont aléatoires. L'état de décision doit donc inclure le partenaire et ses immunités, pas seulement les adversaires.

Branches spéciales : Icy Wind/Electroweb (+1 en double hors branche meilleure attaque), attaques spread de réduction Atk/SpA (+1), Séisme/Magnitude (+2 si partenaire épargné, -10 ou -3 s'il est touché selon type, aucune pénalité si immunisé), Shadow Sneak/Aqua Jet/Ice Shard (+12 sur partenaire Weakness Policy si super efficace), Fling (+9/+12 selon activation Weakness Policy), Role Play (+9 ou -20 selon capacité partenaire), Helping Hand/Follow Me (coordination), Coaching (stages Atk/Def du partenaire), Tailwind/Trick Room (vitesse du terrain), Fake Out, Imprison et Baton Pass.

Confrontation des fiches : Juan Double (Fake Out, Icy Wind, Coaching, Tailwind, Muddy Water, Blizzard), Glacia Double (Trick Room ×3 et attaques spread), Drake Double (Tailwind ×3, Heat Wave, Hyper Voice, Snarl, Breaking Swipe), Phoebe Double (Follow Me/Fake Out/Protect). Les équipes montrent que ces branches sont utiles à couvrir, pas qu'elles s'activent réellement.

**Divergence switch :** une copie du guide présente les conditions génériques, une autre limite le switch normal aux simples, sauf exceptions rares en double. Statut SOURCE_CONFLICT ; ne pas figer une règle runtime sans clarification.

Conséquence : scorer les couples (acteur, move, cible) avec partenaire, immunités, effets spread, synergies et tie-break. Règles Run & Bun non approuvées pour Sunset Arise. B5-DEC-01..09 restent ouverts. Aucun code/test moteur exécuté.


## 56. Ciblage, spread et priorité : règles précises et inconnues (22 décembre 2026)

Le guide 1.07 confirme le scoring de chaque couple move + cible possible en double, avec choix du score maximal et égalités aléatoires. Il ne décrit pas l'algorithme général de génération des cibles, ni une addition de valeur pour toutes les cibles d'un move spread.

**Priorité :** deux bonus distincts doivent rester séparés. Si le move prioritaire met K.-O. une cible alors que l'IA est plus lente, le bonus de K.-O. est +6 au lieu de +3. Si l'IA est plus lente et serait elle-même mise K.-O., tous ses moves offensifs prioritaires reçoivent +11 additionnels. Un move prioritaire qui remplit les deux conditions et est également meilleur dégât pourrait donc atteindre +23/+25 avec la base meilleure attaque +6/+8, avant autres bonus. Ce total est un cas conditionnel, pas une valeur universelle.

**Zone / spread :** le +1 en double n'est explicite que pour certains handlers (Icy Wind/Electroweb et réductions garanties Atk/SpA), hors cas où le move est déjà meilleur dégât. Aucun bonus universel pour toutes les attaques spread n'est documenté.

**Ciblage allié / friendly fire :** Earthquake/Magnitude ont +2 si partenaire épargné, -10 ou -3 si touché selon type, sans pénalité si immunisé. Shadow Sneak/Aqua Jet/Ice Shard peuvent recevoir +12 total lorsqu'ils touchent super efficacement le partenaire Weakness Policy. Fling a des bonus de synergie partenaire (+9/+12). Protect tient compte des dégâts secondaires létaux et de répétition.

**Lacunes :** aucune règle spécifique Dragon Darts ; aucune méthode documentée d'agrégation spread ; aucune politique générique friendly fire ou de calcul des cibles légales. Les cartes Boss (Juan, Glacia, Drake Double) servent de cas de couverture, pas de preuve runtime. Ces règles restent source-documented Run & Bun, non approuvées pour Sunset Arise. B5-DEC-01..09 ouverts ; aucun code/test moteur exécuté.


## 57. Connaissance de l'équipe adverse et prédiction des dégâts / K.-O. (tranche 15, 22 décembre 2026)

Le guide Croven 1.07 affirme explicitement que l'IA connaît l'équipe complète du joueur dès le début du combat : **stats, moves et Abilities**. Cette connaissance dépasse donc l'observation du seul Pokémon actif. Le guide exploite notamment les moves adverses connus pour classer certains boosts comme setup offensif ou défensif (Coil/Bulk Up/No Retreat, Calm Mind/Quiver Dance), et les talents/immunités connus pour filtrer des moves de statut/setup. Il faut séparer ce savoir initial de l'état observé (PV, statuts, stages, dernier move joué, météo/terrain, partenaire).

**Arbitrage propriétaire à respecter :** P1-11-A a déjà approuvé cette connaissance complète uniquement pour le profil fidèle Type 2. Le profil inspiré Type 1 conserve la frontière d'information normale/scouting. Ce choix est distinct de la preuve documentaire Run & Bun : la source justifie le comportement de référence, et la décision propriétaire limite son application au Type 2. Cela ne donne pas accès aux commandes futures ni au RNG caché. P1-11-B reste ouverte.

**Prédiction offensive documentée :** jet de dégâts aléatoire pour chaque attaque éligible ; meilleure attaque +6 (~80 %)/+8 (~20 %) ; toutes les attaques létales sont ex aequo meilleures attaques ; bonus K.-O. additif +6 si l'IA agit avant la cible ou bénéficie de priorité, +3 si elle est plus lente ; autres bonus conditionnels (snowball, critique élevé + super efficace) distincts. Les attaques hors jet standard gardent leurs handlers propres et certaines conservent le check de K.-O. Le score final n'est donc ni un simple calcul de dégâts ni un classement brut des dégâts.

**Calculateur communautaire :** une extension du calculateur Run & Bun affiche les scores de priorité IA en préfixe des dégâts calculés. Cela montre un usage communautaire conjoint des deux estimations, mais ne prouve pas le fonctionnement du runtime et ne valide pas les chiffres.

**Inconnues à préserver :** sens exact de « stats » (valeurs finales vs bases), accès explicite aux natures/EV/IV, connaissance des objets tenus adverses dès le début, formule exacte et bornes RNG des dégâts, ordre des modificateurs, mécanisme de stockage/mise à jour, sets cachés/évolutifs, agrégation des dégâts multi-cibles. Ne pas supposer que la connaissance initiale inclut les objets : le guide ne les nomme pas dans sa phrase de connaissance complète.

**Conséquence d'architecture pour l'étude Sunset Arise :** séparer (1) données d'équipe connues, (2) état de combat observé, (3) estimation de dégâts et RNG, (4) détection du K.-O. et ordre d'action, (5) score de capacité et bonus, (6) décision de cible / partenaire et (7) Post-KO/switch. La matrice B5 §11.47 porte le détail et les exigences de tests futures.

**Statut :** SOURCE_DOCUMENTED pour Run & Bun uniquement ; aucune décision Sunset Arise approuvée, aucune B5-DEC clôturée. P1.11 reste ouverte ; aucun code/test/fixture/benchmark exécuté.


## 58. Confrontation au code du calculateur communautaire RnB (tranche 16, 22 décembre 2026)

Source secondaire examinée : dépôt `SynchEleven/rnb-calc-ultimate`, README version 2.4.3 et `calc/src/ai.ts` (blob consulté `f60db1264b0a53b10f7e5c9ebec224ffc4bc5c28`, 2 621 lignes). Le projet se présente comme un calculateur / battle planner communautaire et crédite le guide Croven ; ce n'est pas le code ROM ni une preuve runtime. Classification : SECONDARY_IMPLEMENTATION / COMMUNITY_TOOL.

**Ce que fait son prédicteur :** il consomme des résultats de dégâts déjà calculés ; sépare les attaques IA et joueur ; construit des distributions à partir de `damageRolls()` ; plafonne les dégâts à la valeur des PV actuels de la cible pour comparer les K.-O. ; énumère les combinaisons de jets ; détermine les maxima et les égalités létales ; injecte ensuite les bonus +6/+8 à 80/20 et calcule une distribution de probabilité finale. Il évalue aussi K.-O./2HKO/3HKO côté IA à partir du meilleur jet adverse et traite Sturdy/Focus Sash dans le K.-O. immédiat. Le tie aléatoire du guide est représenté dans l'outil par une répartition de probabilité entre les candidats ex æquo : ce n'est pas le RNG original.

Le code consomme l'état de combat (PV, boosts, statuts, météo, terrain, écrans, hazards, Tailwind/Trick Room, capacités, objets) et des options de contexte explicites. Cela ne prouve pas que le runtime original reçoit ou découvre ces données de la même manière. Il confirme surtout l'intérêt de séparer le moteur de dégâts (qui produit les jets/distributions) du moteur de décision (qui compare les résultats et applique les scores).

**Limites déclarées par ses auteurs :** moves multi-coups à compléter ; K.-O. à revoir pour Explosion/Final Gambit/Rollout ; certains moves de statut peuvent être mal scorés ; des baisses de stats/vitesse peuvent recevoir à tort des bonus K.-O. ; Tail Glow, Flame Charge, Sleep Talk, Shore Up, critiques, dégel et Truant incomplets ; environ quinze TODO doubles (spread, ciblage, Protect, Tailwind, Helping Hand, Trick Room, Coaching, sélection générale). Ce sont des défauts du calculateur, pas une preuve des défauts du jeu.

**Conclusion de preuve :** concordance partielle entre guide et code communautaire sur l'architecture « dégâts -> comparaison/KO -> scores -> distribution de choix », mais l'outil est explicitement incomplet et n'est pas le runtime. Le guide reste la source documentaire principale ; le code sert de contre-vérification et de générateur de cas limites. Aucune exécution/build/test du dépôt communautaire, aucun test moteur Run & Bun, aucune règle Sunset Arise adoptée. P1-11-A Type 2 seulement ; Type 1 conserve la frontière normale/scouting. B5-DEC-01..09 ouverts ; P1.11 reste ouverte.

## 59. Confrontation détaillée des handlers communautaires au guide 1.07 (tranche 17, 22 décembre 2026)

La tranche 17 approfondit plusieurs familles de calc/src/ai.ts. Le dépôt SynchEleven/rnb-calc-ultimate reste une implémentation secondaire communautaire, créditant Croven mais ne constituant ni le code ROM ni une validation runtime.

**Offensif / K.-O. / priorité.** Le prédicteur construit des distributions de dégâts, plafonne les jets aux PV actuels, exclut plusieurs exceptions du classement standard, puis ajoute les bonus K.-O. +6/+3 et des bonus conditionnels. Le +11 défensif des attaques prioritaires est un handler distinct. Le code traite l'égalité de vitesse avec >= comme « plus rapide », hypothèse qui ne remplace pas la règle descriptive du guide. Critiques et cas particuliers restent incomplets.

**Multi-coups / exceptions.** Dragon Darts est listé comme attaque à deux coups, et les familles deux/trois coups sont représentées par des listes fixes. Mais calculateHighestDamage reconnaît explicitement que le calcul des dégâts multi-coups doit être actualisé ; le README confirme cette lacune. Les checks K.-O. Explosion/Final Gambit/Rollout sont aussi déclarés à revoir. Un handler visible n'est pas une validation d'exactitude.

**Setup / statuts.** Le code classe certains boosts selon le moveset adverse et utilise des seuils K.-O. pour moduler les scores. Tail Glow porte un TODO de test malgré un handler ; Sleep Talk est hypothétique/incomplet ; Flame Charge est fondé sur une supposition ; le README signale un bug de statut et des bonus K.-O. erronés possibles sur certaines baisses de stats. Les règles exactes du guide priment sur les valeurs communautaires.

**Soin / météo / protection.** La fonction de récupération dépend des PV, du meilleur jet adverse, de la vitesse et du statut ; les handlers de soin ajoutent des scores probabilistes. Morning Sun/Synthesis/Moonlight utilisent encore une approximation de soin à 100 % sous soleil, reconnue erronée par le README. Protect possède des pénalités de répétition et de dégâts résiduels, mais le code laisse un TODO doubles. Tailwind, Trick Room, Helping Hand, Follow Me et Coaching sont simplifiés ou incomplets en doubles.

**Doubles / Post-KO.** Le README déclare environ quinze TODO doubles. Le prédicteur ne valide pas les règles génériques de ciblage, l'agrégation multi-cible, la coordination partenaire ni le scoring Post-KO / switch volontaire du guide. L'affichage de switch-in du Battle Planner ne prouve pas la reconstruction de la sélection Post-KO.

**Décision méthodologique.** Le guide demeure SOURCE_DOCUMENTED, le dépôt communautaire SECONDARY_IMPLEMENTATION, et les mécanismes non spécifiés UNKNOWN. Ne pas importer les défauts de l'outil dans le runtime, ni traiter ses handlers comme oracle. Architecture à maintenir séparée : dégâts, K.-O., score, probabilité/tie-break, statut/soin, ciblage/doubles, Post-KO/switch.

Aucun build/test/benchmark du calculateur, aucun test moteur Run & Bun, aucune règle Sunset Arise adoptée. P1.11 reste ouverte ; B5-DEC-01..09 restent ouverts ; aucun fichier P2 modifié.

## 60. Statuts, contrôle adverse et immunités : tranche 18

La tranche 18 confronte les handlers paralysie, brûlure, sommeil, poison, Taunt et Encore du calculateur communautaire au guide Croven 1.07. Le guide est SOURCE_DOCUMENTED mais explicitement non exhaustif ; le calculateur reste SECONDARY_IMPLEMENTATION et son README reconnaît des défauts.

- **Paralysie :** le guide décrit +7, +8 selon vitesse/synergie et tirages probabilistes. Le code reproduit un handler +7/+8 et un -1 à 50 %, avec refus -40 pour statut existant, Limber ou immunités électriques codées.
- **Brûlure :** +6, bonus probabilistes 37 % liés à cible physique et Hex ; code similaire, mais son test d'attaque physique s'appuie sur les dégâts calculés, pas simplement le moveset.
- **Sommeil :** base +6 et bonus probabilistes 25 % selon menace de K.-O., synergies, immunités de sommeil et terrains Electric/Misty. Le code a un TODO doubles et une liste de statuts incomplète.
- **Poison :** base +6 et branche 38 % conditionnelle ; Corrosion et types Poison/Steel sont codés. Le README reconnaît un défaut de score de statut sur cible déjà affectée ; la liste statusApplyingMoves est incomplète.
- **Taunt :** concordance visible des conditions +9 (Trick Room / Defog-Aurora Veil-vitesse) et +5 par défaut, avec -40 si cible déjà Taunted dans l'outil.
- **Encore :** +7 si IA plus rapide et move encouragé ; +5/+6 à 50/50 si plus lente ; refus au premier tour. Le code laisse explicitement une hypothèse pour le cas rapide non encouragé : score par défaut +6.
- **Immunités :** plusieurs cas sont codés (Limber, types, Insomnia, Vital Spirit, Sweet Veil, Corrosion, terrains, Overcoat, Safety Goggles, Infiltrator, etc.), mais aucune matrice exhaustive n'est démontrée. L'absence de handler visible n'est pas preuve d'absence runtime.

Décision d'architecture : séparer légalité mécanique, filtre d'utilité, score et bonus, puis override/filtre final. Ne pas fusionner toutes les immunités ou tous les statuts en un test global. Le filtre d'inutilité du guide est explicitement non exhaustif.

Aucun test moteur, build, benchmark ou validation runtime. P1.11 reste ouverte ; P1-11-B et B5-DEC-01..09 restent ouverts ; aucun code/P2 modifié.


## 61. Tranche 19 — Substitute, Imprison, Counter/Mirror Coat, confusion, protections et objets/talents

La comparaison guide 1.07 / calculateur communautaire confirme les branches suivantes :
- **Substitute :** +6, sommeil +2, Leech Seed +2 si IA plus rapide, moves sonores -8, variation -1 à 50 % ; refus documenté si IA ≤50 % ou cible Infiltrator. Le calculateur ajoute Substitute déjà présent et utilise -40, écart secondaire non validé runtime.
- **Imprison :** +9 si au moins un move est commun, sinon -20 ; le code ajoute un garde-fou si la cible est déjà emprisonnée.
- **Counter/Mirror Coat :** base +6 ; pénalité -20 si la cible met K.-O. l’IA sans Sturdy/Sash actif ; bonus +2 selon split correspondant et condition de K.-O./survie ; pénalités -1 probabilistes si IA plus rapide ou cible avec moves de statut. Divergence majeure : le calculateur exige Sturdy/Sash à 100 % PV pour ne pas refuser le move, même si la cible ne peut pas K.-O. l’IA ; le guide ne pose pas cette exigence générale.
- **Confusion :** facteur d’incitation de la cible pour la paralysie (+8 au lieu de +7 dans les conditions indiquées), pas de score générique de move de confusion établi.
- **Protections :** Protect/King’s Shield +6 avec modificateurs de statuts/dégâts secondaires et répétition ; code regroupe aussi Spiky Shield, Baneful Bunker et Detect sans handler secondaire propre. TODO doubles explicitement signalé.
- **Objets/talents :** groupes Rest (Lum/Chesto, Sleep Talk/Snore, Shed Skin/Early Bird/Hydration), Trick/Switcheroo (Orbs/Black Sludge, Iron Ball/Lagging Tail/Sticky Barb), Sturdy/Sash, Infiltrator et moves sonores ; inventaire non exhaustif.

Conclusion d’architecture : ne pas fusionner légalité, filtre d’utilité, score probabiliste et sélection. Guide = SOURCE_DOCUMENTED non exhaustif ; calculateur = SECONDARY_IMPLEMENTATION ; runtime = UNKNOWN. Aucune validation runtime, aucun test/build/benchmark, aucun code/P2 modifié. P1.11 et B5-DEC-01..09 restent ouverts.


## 62. Tranche 20 — Switch volontaire et Post-KO

Le guide 1.07 distingue le switch volontaire rare du remplacement après K.-O. Le switch volontaire exige : moves disponibles tous inefficaces (score ≤ -5), au moins un candidat de réserve plus rapide et non OHKO ou plus lent et non 2HKO, et Pokémon IA actif à au moins 50 % PV. Une fois les conditions réunies, switch à 50 %. Le choix suit la logique Post-KO, avec exclusion des candidats qui échouent au filtre de viabilité. En double, une copie du guide indique pas de switch sauf cas rares (ex. Perish Song).

Le document Post-KO donne les scores : +5 rapide + OHKO ; +4 lent + OHKO sans être OHKO ; +3 rapide et meilleur ratio de dégâts en % ; +2 lent et meilleur ratio ; +1 rapide ; 0 défaut ; -1 lent et OHKO. Ditto +2 ; Wynaut/Wobbuffet +2 si non plus lent et non OHKO. Le plus haut score gagne, égalité départagée par le premier Pokémon dans l’ordre d’équipe.

Le Battle Planner communautaire implémente cette hiérarchie dans `scoreAISwitchIn/predictAISwitchIn`, avec égalité générique de vitesse traitée comme non plus rapide (strict `>`), mais Wynaut/Wobbuffet utilisent `>=`. Le calculateur documente encore l’affichage du pourcentage de switch volontaire comme fonctionnalité manquante ; aucun handler de switch volontaire n’a été trouvé dans `calc/src/ai.ts`. La logique Post-KO reste secondaire et déterministe, pas une validation du runtime.

Architecture à conserver : déclencheur de switch volontaire, test d’éligibilité des réserves, seuil PV, probabilité 50 %, sélection Post-KO et filtre supplémentaire d’éligibilité sont des étapes distinctes. SOURCE_DOCUMENTED pour guide/Post-KO ; SECONDARY_IMPLEMENTATION pour Battle Planner ; runtime UNKNOWN. Aucune validation runtime, aucun test/build/benchmark, aucun code/P2 modifié. P1.11 et B5-DEC-01..09 restent ouverts.


## 63. Tranche 21 — Hazards et survie à l'entrée des remplaçants

Question : les hazards sont-ils intégrés au score Post-KO ? Le document Run & Bun Post-KO décrit vitesse, OHKO et ratio de dégâts en %, mais ne mentionne pas explicitement une simulation préalable des hazards. Le filtre de switch volontaire (plus rapide/non OHKO ou plus lent/non 2HKO) ne précise pas si les PV sont ajustés après hazards : UNKNOWN.

Confrontation au Battle Planner communautaire : `predictAISwitchIn` évalue les Pokémon vivants avec leurs PV actuels, vitesse et dégâts max dans les deux sens ; il n'appelle pas `applyEntryHazards` avant `scoreAISwitchIn`. En revanche, `performSwitch` applique les hazards après le choix. Ce simulateur classe donc avant hazards, puis applique Stealth Rock, Spikes (1/8, 1/6, 1/4), Toxic Spikes et Sticky Web à l'entrée. Magic Guard annule les hazards dans son handler ; les autres immunités sont simplifiées. Focus Sash est simulé dans une fonction distincte non appelée par le score Post-KO examiné ; Sturdy est utilisé ailleurs, mais non dans ce classement.

Conséquence : ne pas attribuer ce comportement au runtime Run & Bun. Architecture IA2 : garder score/viabilité de sélection et effets d'entrée en deux étapes ; ne pas ajouter de pénalité hazards au score Post-KO sans preuve primaire. Guide/Post-KO = SOURCE_DOCUMENTED mais silencieux sur hazards ; Battle Planner = SECONDARY_IMPLEMENTATION ; runtime = UNKNOWN. Aucun test/build/benchmark ni code/P2 modifié. P1.11 et B5-DEC-01..09 restent ouverts.

## 64. Tranche 22 — Capacités déclenchées à l'entrée et classement des remplaçants

Le guide Run & Bun 1.07 et le document Post-KO restent silencieux sur Intimidate, Trace, Download, capacités météo et capacités de terrain : leur intégration au score est UNKNOWN, sans conclure qu'elles sont absentes du runtime.

Dans le Battle Planner communautaire, `predictAISwitchIn` et `scoreAISwitchIn` classent les candidats selon vitesse, PV, OHKO et ratios de dégâts ; aucun champ ne projette les effets de capacités d'entrée, de météo ou de terrain. `performSwitch` charge le candidat, réinitialise ses boosts, puis applique `applyEntryHazards`. Cette séquence ne montre pas de handler Intimidate/Trace/Download ou météo/terrain. `applyEntryHazards` est un handler de hazards, pas un moteur générique de switch-in. La présence de noms de capacités dans les données d'espèces/calcul ne prouve pas leur exécution.

Décision de reconstruction : séparer classement du candidat, résolution mécanique des effets d'entrée, puis état après entrée. Ne pas ajouter de bonus/malus prédictif au score Post-KO sans source primaire. Heavy-Duty Boots et Air Balloon ne sont pas traités dans le handler hazards examiné, mais cette observation reste limitée au code secondaire.

Statuts : guide/Post-KO SOURCE_DOCUMENTED mais SILENT sur intégration switch-in ; Battle Planner SECONDARY_IMPLEMENTATION ; runtime UNKNOWN. Aucun test moteur/build/benchmark, aucun code/P2 modifié. P1.11 reste ouverte.


## 65. Tranche 51 — soutien allié, Friend Guard et Intimidate multi-cible

Le guide Croven 1.07 confirme Helping Hand et Follow Me à +6, avec un filtre lié à l'action du partenaire (même move / mouvement Status). Coaching est +6 de base, puis consulte les stages Atk/Def du partenaire si celui-ci n'a pas Contrary : bonus séparés 1 − stage sous +2 et +1 environ 80 % du temps ; refus -20 hors double ou avec Contrary. Friend Guard n'a pas de scoring primaire vérifiable dans le guide. Les interactions tactiques Intimidate déjà documentées (§11.57/§11.75) ne prouvent pas le séquencement runtime multi-adversaire ni un rescoring après riposte.

Pokémon Showdown Gen 9 épinglé `afbe26a9c78cc285ce394a07bd4b69607ef8b91b` fixe la mécanique de référence : Helping Hand cible un allié adjacent, priorité +5, effet d'un tour et multiplicateur de puissance ×1,5 ; Friend Guard applique ×0,75 aux dégâts reçus par un allié du porteur, jamais au porteur lui-même ; Intimidate tente -1 Atk sur chaque adversaire adjacent via le pipeline commun des boosts, avec blocages/réactions par cible.

Le calculateur communautaire épinglé `830b4c1f807299f25f7d8d88ed6f393e099e236e` contient les modificateurs Helping Hand/Friend Guard dans sa couche de dégâts et un check Intimidate pairwise, mais son scoring IA force Helping Hand/Follow Me à -6 et Coaching à -20 avec TODO doubles. Cela révèle une limite de la reconstruction secondaire, pas du runtime Run & Bun.

Contrat proposé : séparer éligibilité, compatibilité de l'action partenaire, utilité du soutien et modification des dégâts ; traiter Intimidate cible par cible et relier chaque baisse/riposte à sa source. Ne pas attribuer de score à Friend Guard ou à Intimidate sans preuve. Matrice B5 §11.83 publiée. Analyse statique uniquement ; aucun test/build/benchmark/runtime exécuté ; aucun code, asset, fixture ou P2 modifié. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts.


## 66. Tranche 52 — redirections élémentaires, absorptions et Telepathy

La transcription Run & Bun 1.07 contrôlée ne donne aucun score, filtre ou algorithme de sélection dédié à Storm Drain, Lightning Rod, Flash Fire, Sap Sipper, Water Absorb, Volt Absorb ou Telepathy. La présence d'une capacité dans un moveset de rencontre ne prouve ni son activation ni une politique de choix IA : UNKNOWN / SOURCE SILENT.

Le snapshot Pokémon Showdown Gen 9 épinglé `fffbaec21d70695badea6bdf6b6c2d2747c56954` distingue :
- Lightning Rod : redirection des attaques Électrik mono-cible admissibles, puis immunité et tentative +1 SpA si le porteur est touché.
- Storm Drain : même principe pour Water.
- Flash Fire : immunité Fire, puis état qui multiplie par 1,5 l'Atk ou la SpA effective pour les attaques Fire.
- Sap Sipper : immunité Grass et tentative +1 Atk.
- Water Absorb / Volt Absorb : immunité de type et soin tenté de 25 % des PV max.
- Telepathy : protège son porteur contre les attaques non-Status provenant d'un allié ; ne redirige pas et ne protège pas contre les attaques adverses.

La redirection se produit avant la finalisation de la cible ; elle n'est pas équivalente à une immunité. Les attaques de zone conservent leur sélection de cibles et se résolvent par cible. Les redirections élémentaires peuvent détourner des attaques alliées si les conditions du mouvement et la validité de cible le permettent.

Le Battle Planner épinglé `830b4c1f807299f25f7d8d88ed6f393e099e236e` modélise plusieurs immunités dans `gen789.ts` et Flash Fire dans la couche offensive, mais aucune branche dédiée n'a été trouvée dans le scoring IA ; redirection et Telepathy non établies. Contrat : séparer sélection de cible, redirection, immunité, dégâts, effets après réception et score IA ; respecter la frontière d'information P1-11-A/B. Matrice B5 §11.84 publiée. Analyse statique uniquement ; aucun test/build/benchmark/runtime exécuté ; aucun code, asset, fixture ou fichier P2 modifié. P1.11 et B5-DEC-01..09 restent ouverts.


## 67. Tranche 53 — redirections concurrentes, suivi de cible et retargeting

Run & Bun 1.07 ne documente pas de score, tie-break ni forecast adverse vérifiable pour Lightning Rod, Storm Drain, Follow Me et Rage Powder : UNKNOWN / SOURCE SILENT. Les bonus déjà transcrits de Follow Me ne prouvent pas que l'IA simule la concurrence des redirections.

Le snapshot Showdown Gen 9 épinglé fffbaec21d70695badea6bdf6b6c2d2747c56954 montre que Pokemon.getMoveTargets ne passe par RedirectTarget que pour les cibles ordinaires mono-cibles en double, lorsque le mouvement ne suit pas explicitement sa cible. Les mouvements spread construisent leur liste de cibles sans ce détour. Lightning Rod/Storm Drain filtrent les types Électrik/Eau et vérifient la validité de la cible ; Follow Me et Rage Powder ont priorité +2 et un effet d'un tour, mais Rage Powder exige en plus que l'attaquant ne soit pas immunisé aux poudres. Stalwart et Propeller Tail forcent le suivi de cible ; Snipe Shot porte directement tracksTarget: true. Une cible adverse déjà K.-O. peut être remplacée avant la redirection ; une cible alliée K.-O. suit des règles différentes. Le retargeting et la redirection ne sont donc pas une même opération.

La priorité de mouvement, la vitesse et la priorité des handlers d'événement sont trois notions distinctes. Le code consulté ne justifie pas de règle simpliste universelle pour tous les cas de redirections concurrentes ; l'ordre exact de certains conflits reste à sonder. Le Battle Planner secondaire ne démontre pas un pipeline complet sur ces interactions. Contrat Sunset Arise proposé : séparer ordre d'action, choix de cible, redirection, validité, résolution de coup et scoring, sans prédiction adverse non autorisée. Matrice B5 §11.85 publiée. Analyse statique uniquement ; aucun test/build/benchmark/runtime exécuté ; aucun code, asset, fixture ou fichier P2 modifié. P1.11 et B5-DEC-01..09 restent ouverts.


## 68. Tranche 54 — neutralisation et contournement des capacités ; précision sur l'ordre de redirection

Run & Bun 1.07 ne donne pas de scoring vérifiable pour Neutralizing Gas, Gastro Acid, Mold Breaker, Teravolt, Turboblaze, Mycelium Might ou Ability Shield : UNKNOWN / SOURCE SILENT. La couverture antérieure des boosts ignorés ne démontre pas une stratégie générale de suppression de capacités.

Showdown Gen 9 distingue la suppression globale des capacités actives par Neutralizing Gas, la suppression ciblée par Gastro Acid et l'ignorance ponctuelle d'une capacité dans le contexte d'un mouvement marqué ignoreAbility (Mold Breaker, Teravolt, Turboblaze ; Mycelium Might uniquement pour les mouvements Status, avec priorité fractionnaire -0,1). Ability Shield protège son porteur contre Neutralizing Gas, Gastro Acid et l'ignorance liée au mouvement. Les capacités cantsuppress et breakable modulent les cas ; l'ignorance ne doit pas être modélisée comme une mutation durable du talent.

**Précision importante apportée à §11.85 :** le comparateur RedirectTarget de Showdown trie les handlers par priorité d'événement décroissante, vitesse décroissante, puis effectOrder croissant. L'égalité parfaite sur ces champs ne reçoit pas de critère explicite dans ce comparateur. La tranche 53 avait laissé le tri plus indéterminé qu'il ne l'est : le critère principal est désormais établi, sans prétendre résoudre tous les cas d'égalité/concurrence. Contrat Sunset Arise proposé : séparer capacité active, suppression globale, ignorance contextuelle du coup et protection contre la suppression. Run & Bun scoring reste UNKNOWN ; aucun test/build/benchmark/runtime exécuté ; aucun code, asset, fixture ou P2 modifié. P1.11 et B5-DEC-01..09 restent ouverts.


## 69. Tranche 55 — hazards d'entrée et viabilité des remplaçants

Le guide Run & Bun 1.07/Post-KO ne précise pas si les hazards sont simulés avant le classement des remplaçants : UNKNOWN / SOURCE SILENT. Dans le Battle Planner secondaire examiné, `predictAISwitchIn`/`scoreAISwitchIn` évaluent les candidats sur leur état courant ; `performSwitch` applique les hazards ensuite. Ce comportement secondaire ne prouve pas le runtime Run & Bun.

Showdown Gen 9 épinglé `fffbaec21d70695badea6bdf6b6c2d2747c56954` : Stealth Rock inflige maxHP × 2^typeMod / 8 (typeMod borné) sauf Boots ; Spikes inflige 1/8, 1/6 ou 1/4 selon 1–3 couches si la cible est au sol et sans Boots ; Toxic Spikes empoisonne au sol (1 couche) ou gravement (2), mais un type Poison au sol absorbe les couches avant le test Boots ; Sticky Web tente -1 Vitesse au sol sauf Boots. `isGrounded` tient compte du type Vol, Levitate, Air Balloon, Gravity, Ingrain, Smack Down, Iron Ball, Magnet Rise et Telekinesis. Air Balloon/Levitate ne bloquent pas Stealth Rock. Magic Guard bloque les dégâts indirects, pas par extension les statuts ou baisses de stage. Les handlers `onSwitchIn` sont collectés et ordonnés par `speedSort`, avec regroupement des entrées simultanées.

Contrat proposé : séparer snapshot pré-entrée, score candidat, éligibilité, résolution hazards et état post-entrée. Pas de pénalité ou reclassement pré-hazard sans preuve primaire. Matrice B5 §11.87 publiée. Analyse statique uniquement ; aucun test/build/benchmark/runtime exécuté ; aucun code, asset, fixture ou P2 modifié. P1.11 et B5-DEC-01..09 restent ouverts.


## 70. Tranche 56 — statuts primaires, immunités et protections collectives

La tranche complète §11.50 sans réécrire les scores de statut Run & Bun déjà documentés : paralysie, brûlure, sommeil et poison conservent leurs scores connus, mais les règles exhaustives d'immunité, Safeguard, terrains et capacités de protection restent **UNKNOWN** côté guide. Les filtres du calculateur communautaire sont secondaires et incomplets.

Le snapshot Showdown Gen 9 épinglé `fffbaec21d70695badea6bdf6b6c2d2747c56954` établit un pipeline distinct entre immunité naturelle du type chart, événement SetStatus, immunités de capacités, protections collectives et volatiles. Électrik bloque paralysie, Feu brûlure, Glace gel, Poison/Acier poison/toxic ; Corrosion est une exception côté source. Limber, Water Veil, Immunity, Insomnia/Vital Spirit, Purifying Salt et Leaf Guard couvrent des statuts différents ; Pastel Veil, Sweet Veil et Flower Veil protègent aussi des alliés. Misty Terrain bloque les statuts sur les cibles au sol, Electric Terrain seulement sommeil/Yawn, et Safeguard agit comme side condition avec exception Infiltrator. Shield Dust/Covert Cloak filtrent les effets secondaires, tandis que Good as Gold bloque les mouvements Status ciblés.

Mold Breaker/Teravolt/Turboblaze et Mycelium Might peuvent ignorer certains handlers d'aptitudes `breakable`, mais pas les immunités naturelles du type chart, terrains ou side conditions. Comatose est marqué `cantsuppress`. Ability Shield protège uniquement son porteur contre l'ignorance d'aptitude. Contrat proposé : séparer statut primaire, volatile, secondaire, immunité naturelle, capacité, terrain, protection d'équipe et bypass. Aucun score ou comportement propriétaire adopté ; aucun test/build/benchmark/runtime exécuté ; aucun code, asset, fixture ou P2 modifié. P1.11 et B5-DEC-01..09 restent ouverts.


## 71. Tranche 57 — effets secondaires, Serene Grace, Sheer Force et effets d'aptitude à l'impact

Le guide Run & Bun 1.07 donne un prédicat ciblé pour Fake Out (+9 au premier tour de présence si la cible n'a ni Shield Dust ni Inner Focus), mais ne fournit pas de scoring général vérifiable pour Serene Grace, Sheer Force, Covert Cloak, King's Rock/Razor Fang, Poison Touch ou Toxic Chain. Le registre confirme que plusieurs de ces capacités/objets figurent dans des équipes publiées ; la présence dans un set ne prouve ni leur score ni leur simulation probabiliste. Valorisation générale : UNKNOWN / SOURCE SILENT.

Le snapshot Showdown Gen 9 épinglé fffbaec21d70695badea6bdf6b6c2d2747c56954 sépare les secondaires déclarés par le mouvement des handlers onSourceDamagingHit. Le pipeline standard applique ModifySecondaries avant un tirage indépendant par effet et par cible. Shield Dust et Covert Cloak retirent les effets visant la cible tout en préservant les effets personnels ; Serene Grace double les chances non nulles des secondaires et de move.self. Sheer Force supprime les secondaires et l'effet personnel correspondant, augmente la puissance d'environ 30 % et neutralise les hooks AfterMoveSecondary concernés, sans constituer une suppression générale de tous les événements déclenchés par les dégâts.

King's Rock et Razor Fang ajoutent un flinch à 10 % dans le tableau des secondaires. Poison Touch et Toxic Chain sont au contraire des handlers onSourceDamagingHit explicitement bloqués par Shield Dust/Covert Cloak : Poison Touch exige le contact ; les deux ont un tirage de 30 %, Toxic Chain visant le poison grave. Ils ne doivent pas être assimilés à des secondaires de mouvement ni recevoir automatiquement le multiplicateur de Serene Grace.

Contrat proposé : séparer définition du secondaire, filtre de cible, modification de chance, tirage/application et effets d'aptitude à l'impact ; tracer la provenance et la chance admissible par cible. Aucun score Run & Bun général n'est inventé. Matrice B5 §11.89 publiée. Analyse statique uniquement ; aucun test/build/benchmark/runtime exécuté ; aucun code, asset, fixture ou P2 modifié. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts.


## 72. Tranche 58 — contact, capacités réactives et objets déclenchés à l'impact

Complément de §11.70 et §11.89 : Showdown Gen 9 distingue le flag de contact du simple fait de subir un coup. `checkMoveMakesContact` consulte `move.flags.contact`, tandis que Protective Pads neutralise le contact pour les handlers qui passent par ce helper ; les handlers qui lisent directement le flag, tel Pickpocket, doivent être examinés séparément. Les capacités réactives incluent des statuts conditionnels au contact (Static, Flame Body, Poison Point, Effect Spore, Cute Charm), des baisses de Vitesse (Gooey/Tangling Hair), des changements/échanges de capacité (Mummy, Lingering Aroma, Wandering Spirit) et Perish Body. D'autres réactions à un coup n'exigent pas le contact (Cursed Body, Weak Armor, Justified, Thermal Exchange, Electromorphosis, Steam Engine, Toxic Debris, etc.).

Les objets réactifs couvrent plusieurs déclencheurs distincts : Rocky Helmet exige le contact ; Jaboca/Rowap dépendent de la catégorie Physique/Spéciale ; Absorb Bulb, Cell Battery, Luminous Moss et Snowball du type ; Weakness Policy de l'efficacité super efficace ; Air Balloon se perd sur un événement de dommage ; Sticky Barb utilise un chemin `onHit` avec contact. Le moteur émet `DamagingHit` après les effets de coup/secondaires pour les résultats numériques, y compris zéro dans certains cas ; priorités et sous-ordres doivent être respectés.

Run & Bun demande de tenir compte des dégâts de contact/contreparties, mais aucun barème vérifiable n'est trouvé pour ces capacités/objets spécifiques : UNKNOWN / SOURCE SILENT. Contrat proposé : distinguer classification du contact, suppression par Protective Pads, réaction de contact, réaction au coup, objet réactif et transfert `onHit`. Aucun test/build/benchmark/runtime exécuté ; aucun code, asset, fixture ou P2 modifié. Matrice B5 §11.90 publiée. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts.


## 73. Tranche 59 — chaînes de K.-O., sorties forcées et actions restantes

Le guide Run & Bun B5 demande d'évaluer les K.-O., l'ordre d'action, les conséquences des tours suivants et les remplacements. Aucune formule vérifiable n'a toutefois été trouvée pour les chaînes Aftermath/Innards Out, les boosts Moxie/Beast Boost/Soul-Heart/Fell Stinger, Destiny Bond/Grudge, Emergency Exit/Wimp Out, Eject Button/Pack, Red Card ou le phazing : UNKNOWN / SOURCE SILENT pour ces valorisations spécifiques. Les scores K.-O. déjà documentés ailleurs restent inchangés.

Le snapshot Showdown Gen 9 épinglé `fffbaec21d70695badea6bdf6b6c2d2747c56954` distingue les impacts de chaque coup, la résolution de la file des K.-O. après la boucle multi-coups, les hooks Faint/AfterFaint, le recul et les hooks post-mouvement. Aftermath et Innards Out exigent le K.-O. du porteur ; Aftermath exige aussi le contact. Moxie et Beast Boost ne boostent la source que si la cause est un mouvement ; Soul-Heart réagit via AnyFaint. Destiny Bond et Grudge vérifient une cause de type mouvement non future ; Fell Stinger applique son boost après le mouvement si la cible est K.-O. Emergency Exit/Wimp Out requièrent un franchissement du seuil de 50 % sans K.-O. Eject Button réagit après un coup dommageable si son porteur survit ; Eject Pack suit une baisse de statistiques ; Red Card tente de sortir l'attaquant. Roar, Whirlwind, Dragon Tail et Circle Throw ne phazent que si la cible reste vivante et que DragOut est autorisé.

Un switch effectif annule l'action restante de l'ancien actif ; le remplaçant ne récupère pas cette action. Une demande bloquée n'est pas une sortie. Contrat proposé : conserver source, cible, cause, étape de déclenchement, résultat K.-O. et résultat switch dans chaque chaîne, et vérifier à nouveau la légalité des actions encore possibles. Aucun scoring Run & Bun spécifique n'est extrapolé. Analyse statique uniquement ; aucun test/build/benchmark/runtime exécuté ; aucun code, asset, fixture ou P2 modifié. Matrice B5 §11.91 publiée. P1.11, P1-11-B et B5-DEC-01 à B5-DEC-09 restent ouverts.


## 74. Tranche 60 — frontière de fin de tour et reprise après remplacement

La tranche 60 complète §11.71 (pipeline des dégâts résiduels) et §11.91 (K.-O. et sorties forcées), sans recopier leurs règles. Dans le snapshot Pokémon Showdown Gen 9 épinglé `fffbaec21d70695badea6bdf6b6c2d2747c56954`, la file place `beforeTurn` avant les actions ordinaires et `residual` après celles-ci. Le tri structurel compare ordre, priorité, vitesse, sous-ordre et effectOrder. En Gen 8+, les vitesses et la file restante sont actualisées après une action lorsque le prochain élément est un mouvement/Dynamax.

Un K.-O. causé par un mouvement peut déclencher une demande de remplacement avant la reprise des actions restantes. `commitChoices` conserve alors la file non exécutée, trie les nouveaux choix de remplacement et les place avant cette file ; les actions alliées ne sont donc pas automatiquement rechoisies, et le remplaçant ne récupère pas l'attaque de l'ancien actif. Après le résiduel, le moteur traite phazing, K.-O., `checkFainted`, `Update` et le hook `EmergencyExit` évalué à partir des PV avant résiduel. Si un remplacement est requis, la demande suspend le tour ; après les choix, la file reprend sans rejouer le résiduel. `endTurn` n'incrémente le tour qu'une fois la file épuisée.

Le guide Run & Bun §3.2–3.5 demande de considérer l'ordre, les K.-O., les conséquences des tours suivants et les remplacements. Mais §11.71 ne prouve qu'une prise en compte partielle du risque résiduel dans Protect : le rescoring des actions alliées après remplacement, le choix exact du remplaçant post-résiduel et l'anticipation complète des K.-O. résiduels restent UNKNOWN / SOURCE SILENT. Contrat proposé : distinguer ActionQueue, ResidualResolution, FaintResolution, ReplacementRequest, QueueResume et TurnAdvance ; conserver l'identité de l'acteur pour les actions restantes et revalider leur légalité sans les transférer. Analyse statique uniquement ; aucun test/build/benchmark/runtime exécuté ; aucun code, asset, fixture ou P2 modifié. Matrice B5 §11.92 publiée ; P1.11, P1-11-B et B5-DEC-01 à B5-DEC-09 restent ouverts.
