# Journal d'implémentation — moteur de combat

## État de départ vérifié

- Branche de travail : `projet-x/combat-engine-v2`.
- Le prototype navigateur est dans `projet-x/web/`.
- Aucun dossier `shared/`, `battle/` ou `tests/` du moteur n'existe à la racine de `projet-x/`.
- Aucun fichier V1 correspondant aux modules référencés par la Phase 3 n'a été trouvé dans le dépôt.
- Les sources du prototype navigateur sont hors périmètre et ne doivent pas être modifiées.

## Première livraison technique

- Création de l'espace autonome `projet-x/combat-engine/`.
- Ajout de `shared/constants-v2.js` : table Complicité 0–9, seuils, bonus de Séquence, Relais -2 Tension, marques Brume et Écho.
- Le module expose `applyTo(v1Constants)` : il ajoute les règles V2 sans muter l'objet V1 reçu.
- `COMPLICITE_PAR_VICTOIRE` est fixé à 1, conformément à la section V2 du README fourni (bonus de victoire +1).
- Ajout de `battle/battle-state.js`, `battle/battle-actions.js`, `battle/battle-v2.js`, de leurs suites de tests, et d'une commande `npm test`.
- Vérification locale avec Node.js v22.16.0 : **60 assertions réussies** (12 règles V2, 13 état d'équipe/Complicité, 11 actions, 24 helpers V2).

## Dépendances V1 à reconstruire avant d'intégrer V2 au moteur

1. Contrat d'entrée d'une rencontre et validation stricte des équipes.
2. Registre V1 complet des constantes, tags, capacités, marques et terrains.
3. Calculs de dégâts, conditions, effets et vitesses.
4. Ordonnancement des entités et résolution des tours.
5. État du combat, actions du dresseur et moteur déterministe.
6. Construction du résultat final et tests V1.

## Points V2 à traiter dans le moteur

- `forcedTag` doit être propagé jusqu'au tag effectif réellement utilisé par la capacité et par la séquence.
- La Complicité et les points de progression doivent rester attachés à l'identifiant de chaque créature, même après Relais ou auto-switch.
- Le changement d'actif après KO doit être cohérent avec la file d'entités du tour : une créature appelée en remplacement ne doit pas obtenir implicitement une seconde action.
- Les actions Relais et Directive doivent être validées côté moteur, pas seulement masquées/affichées par l'interface.
- Les cas de victoire doivent être évalués après chaque action, sans permettre à une équipe entièrement KO de continuer à agir.
- Les tests de Séquence doivent vérifier le bonus concret, pas seulement la présence d'un journal non vide.

## Critères de validation finale

- Les tests V1 d'origine passent inchangés, si les sources originales sont récupérées.
- Les tests V2 couvrent réellement les assertions annoncées (en particulier Séquence, Confiance, auto-switch et non-régression).
- Des tests supplémentaires couvrent les entrées invalides, les limites d'équipe, le Relais vers un KO, les verrous épuisés, les marques à durée 1 et les deux équipes éliminées.
- `node tests/run.js` passe depuis ce dossier.
- Aucun changement à `projet-x/web/game.js` n'est nécessaire pour tester le moteur.

## Revue du paquet de tests V3 fourni

- Vérification des chemins sur la branche : `shared/battle-result.js`, `battle/battle-engine.js` et `tests/v3-tests.js` sont absents. Le runner actuel ne charge que les quatre suites V2 isolées.
- Les six suites annoncées (contrats basiques/complets, moteur V1, intégration V1, V2 et V3) ne sont donc pas présentes dans cette branche. Il serait incorrect d'annoncer leur exécution ou le résultat « 6 passed ».
- Correctif applicable au code existant : `State.makeSide` conserve maintenant `dresseur.hasMegaItem`, initialise `dresseur.usedMegaThisCombat`, `side.usedMegaThisCombat` et `side._lockedCapacityId`.
- La suite `battle-state.test.js` vérifie désormais la conservation de l'objet Méga et les états initiaux associés (17 assertions annoncées).
- Les correctifs B à D ne peuvent pas être appliqués sans reconstruire d'abord le module de résultat et le moteur V1 manquants. Le correctif E ne peut pas être appliqué car le fichier `v3-tests.js` n'existe pas dans la branche.
- Aucun résultat d'exécution Node n'est revendiqué pour cette mise à jour. La validation locale de la syntaxe et des tests reste à effectuer une fois les sources nécessaires réunies.

## Deuxième lot — contrat, résultats et revue V3

- Ajout de `shared/constants.js` comme registre de base explicitement provisoire. Les valeurs V1 non récupérées (matrice de dégâts, capacités, progression XP, limite de tours) ne sont pas inventées ; les tables numériques restent à compléter.
- Ajout de `shared/encounter-contract.js` selon le schéma connu : `contractVersion/encounterId/encounterType/player/opponent/context`, équipes de 1 à 5 créatures, programmes de 1 à 3 capacités et dresseur requis pour les côtés concernés.
- Ajout de `shared/battle-result.js`. Une capture est désormais distinguée d'une défaite de l'adversaire (`captured: true`, `defeated: false`). Les gains XP restent à zéro tant que la formule V1 exacte n'est pas récupérée.
- Ajout des suites ciblées `contract-tests.js` et `battle-result.test.js`, puis intégration au runner.
- Correctif capture V2 : `checkVictory` respecte désormais un résultat terminal déjà défini ; `victoryReason` conserve la raison `capture`.
- La suite V2 ajoute deux assertions pour empêcher l'écrasement d'un résultat de capture.
- Ajout de `.github/workflows/projet-x-combat-engine.yml` pour exécuter syntaxe et runner sur les futurs pushs de la branche.
- Les assertions écrites dans les suites présentes sont : contrat 17, résultat 9, constantes V2 12, état 17, actions 11, helpers V2 26. **Ce sont des assertions définies, pas encore un résultat d'exécution.** Aucun passage Node/GitHub Actions n'est revendiqué à cette étape.
- Les modules `battle-calculations.js`, `battle-turn-manager.js`, `battle-engine.js`, les systèmes items/talents/Méga et les suites V1/V3 intégrées restent à construire.

## Troisième lot — talents, objets, Méga et ordonnancement

- Ajout de `shared/items.js` : registre extensible et primitives de présence/consommation d'objets (aucune table d'objets de jeu n'est inventée).
- Ajout de `shared/talents.js` et `battle/battle-hooks.js` : définition de Fermeté et hook `beforeDamage`. Fermeté ne s'active qu'une fois, seulement à PV maximum, et laisse 1 Vitalité si le coup aurait mis K.O.
- Ajout de `battle/battle-calculations.js` : évaluateur de conditions minimal et application des dégâts à travers les hooks. Les conditions et formules V1 complètes restent à rétablir.
- Ajout de `shared/mega-profiles.js` : registre extensible, vérification de l'objet Méga et activation unique par combat.
- `battle/battle-actions.js` propose maintenant l'action Méga seulement si le profil de la créature est enregistré et que l'objet est disponible. Le profil peut être référencé par `megaProfileId` ou `megaId`.
- Ajout de `battle/battle-turn-manager.js` pour collecter les entités actives et produire un ordre déterministe par vitesse. La priorité exacte V1 et les règles de départage originales restent à confirmer.
- Le runner exécute chaque fichier de test dans un processus Node isolé pour éviter que les suites qui réinitialisent `global.ProjetX` se perturbent.
- Les suites présentes déclarent actuellement 124 assertions ciblées. Des exécutions GitHub Actions ont été déclenchées, mais leur statut doit être lu avant de parler de tests réussis.
- Le moteur principal `battle-engine.js` n'est toujours pas intégré ; les tests de combat de bout en bout et les 16 scénarios V3 n'existent pas encore.

## Première exécution CI réussie

- GitHub Actions : workflow `Projet X combat engine tests`, run **#34**, commit testé `66cb73e`.
- Résultat : **success**, syntax checks réussis et `node tests/run.js` terminé avec code 0.
- Sortie vérifiée :
  - Contract tests : 19 assertions
  - Battle result : 9
  - Items and Mega profiles : 13
  - Mega actions : 3
  - Talent hooks : 9
  - V2 rules : 16
  - Battle state : 17
  - Battle actions : 11
  - Battle V2 helpers : 26
  - Turn manager : 4
- Total : **127 assertions réussies** dans les suites ciblées actuellement présentes.
- Deux régressions découvertes par CI ont été corrigées avant cette exécution verte : portée de la variable `team` dans le validateur et détection de capture qui lisait à tort `state.resultReason` pour un résultat de défaite ultérieur.
- Cette validation ne couvre toujours pas le moteur complet : les suites V1 de combat/intégration et les 16 scénarios V3 annoncés ne sont pas encore implémentés. Le moteur `battle-engine.js` reste à construire.

## Quatrième lot — orchestrateur de combat autonome

- Ajout de `battle/battle-engine.js` avec `create`, `advance`, `pause`, `resume`, `abort` et `getState`.
- `advance(null)` expose le prompt initial ; les étapes retournent `awaitingInput`, `inputPrompt`, `finished`, `result`, `paused`, `aborted` et `newLog`.
- L'orchestrateur valide les actions proposées, ordonne les entités, traite les actions de dresseur et les capacités créatures, vérifie la victoire après chaque action et finalise les captures sans écraser leur raison.
- L'action Capture est désormais proposée pour une rencontre sauvage. L'action Méga est proposée uniquement si un profil existe et si l'objet Méga est disponible.
- Le test de cycle de vie couvre prompt, pause/reprise, capture, fuite réussie/échouée, abort et action invalide.
- GitHub Actions run **#43** sur le commit `7244122` : **success**. Syntaxe et `node tests/run.js` réussis.
- Sortie : 19 contrat + 9 résultat + 13 objets/Méga + 3 options Méga + 9 talents/hooks + 16 constantes V2 + 17 état + 11 actions + 26 helpers V2 + 4 ordonnanceur + 21 cycle de vie = **148 assertions réussies**.

### Limites actuelles du moteur

- Le cycle de vie et l'orchestration existent, mais les formules V1 exactes de dégâts, relations de tags, conversions, effets détaillés, IA et fuite ne sont pas toutes rétablies.
- Le registre `CAPACITIES` reste vide par défaut ; les capacités doivent être définies avec leurs données avant d'avoir un combat complet.
- Le module de calcul actuel ne gère qu'un petit sous-ensemble de conditions et les dégâts déclarés directement sur une capacité.
- Le registre d'objets et les profils Méga sont extensibles mais ne contiennent pas encore le catalogue complet des objets/profils du jeu.
- Fermeté est branchée au hook de dégâts ; les autres talents ne sont pas implémentés.
- Les 8 tests V1 complets, les 12 scénarios d'intégration V1, les 12 scénarios V2 intégrés et les 16 scénarios V3 annoncés restent à reconstruire/valider. Les 148 assertions actuelles ne remplacent pas ces suites.

## Cinquième lot — non-régression du moteur

- Le test de cycle de vie a été étendu pour couvrir l'activation Méga réelle via l'orchestrateur (profil, transformation de forme, usage unique), la portée de Calme sur un seul round et la conservation d'une capture même après une action ennemie antérieure.
- Le fallback de fuite fondé sur la vitesse est explicitement marqué provisoire ; la formule V1 exacte devra remplacer ce fallback quand la source d'origine sera rétablie.
- Calme ne modifie plus arbitrairement la Tension : son effet documenté dans le code disponible est de suspendre l'action de la créature pour le round courant. Les drapeaux Calme/Rupture sont réinitialisés en fin de round.
- GitHub Actions run **#49** sur le commit `336ff5f` : **success**, avec **156 assertions réussies** (dont 29 pour le cycle de vie).

## Sixième lot — durée des marques et capture terminale

- Correction du cycle des marques : seules les marques présentes au début du round perdent une unité de durée à la fin de ce round. Une marque de durée 1 posée pendant le round reste donc active jusqu'au round suivant.
- Ajout d'une régression de Séquence Eau : vérifie la pose de Voile, sa durée restante de 1 et les 3 points de Complicité.
- GitHub Actions run **#53** sur le commit `f652683` : **success**.
- Résultat global des suites présentes : **160 assertions réussies**. Le cycle de vie compte maintenant 33 assertions.

## Septième lot — scénarios V1 reconstruits

- Ajout de `engine-v1-reconstruction.test.js` : victoire par Frappe/K.O., combat de dresseur sans fuite, victoire par perte de Lien et défaite par K.O. de l'équipe joueur.
- Ces scénarios sont des tests reconstruits à partir des règles récupérables ; ils ne sont pas présentés comme les tests V1 originaux inchangés.
- GitHub Actions run **#58** sur le commit `cf85f46` : **success**.
- Total vérifié : **173 assertions réussies** sur toutes les suites actuellement présentes.
