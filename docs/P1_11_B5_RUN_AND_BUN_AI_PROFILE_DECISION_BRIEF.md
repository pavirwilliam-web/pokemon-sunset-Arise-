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
