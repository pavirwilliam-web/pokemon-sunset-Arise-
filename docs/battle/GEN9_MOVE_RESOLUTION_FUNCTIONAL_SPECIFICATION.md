# Spécification fonctionnelle — résolution des attaques Gen9

Date : 20 décembre 2026

## 1. Objet et références

Cette spécification décrit comment une attaque doit être représentée, préparée, ciblée, exécutée et conclue dans le profil de combat Gen9 de Pokémon Sunset Arise.

Elle complète les documents déjà publiés sur :
- la formule de dégâts et les modificateurs de statistiques ;
- la précision, les immunités, les protections et les redirections ;
- le répartiteur d'événements et le déroulement des tours ;
- les interactions croisées entre attaques, capacités, objets et conditions ;
- le catalogue statique `data/battle/gen9_battle_database.json`.

Source de comportement inspectée : snapshot Pokémon Showdown épinglé `fffbaec21d70695badea6bdf6b6c2d2747c56954`. Les fichiers de référence inspectés sont `sim/dex-moves.ts`, `sim/battle-actions.ts`, `sim/pokemon.ts` et `data/moves.ts`.

Cette documentation décrit les comportements à reproduire et les données disponibles. Elle ne constitue pas une implémentation du moteur Sunset Arise et ne certifie pas à elle seule une identité parfaite avec les jeux officiels.

## 2. Catalogue des attaques Gen9

La base centrale contient **685 attaques** réparties ainsi :

| Catégorie | Nombre |
|---|---:|
| Physique | 275 |
| Spéciale | 196 |
| Statut | 214 |
| **Total** | **685** |

Les 18 types sont représentés. La catégorie indique le chemin de calcul des dégâts : une attaque physique utilise normalement Attaque contre Défense ; une attaque spéciale utilise normalement Attaque Spéciale contre Défense Spéciale ; une attaque de statut ne suit pas la formule ordinaire de dégâts, même si elle peut produire d'autres effets.

Les cibles sont réparties dans 15 modes de ciblage :

| Cible | Nombre |
|---|---:|
| normal | 468 |
| self | 80 |
| allAdjacentFoes | 48 |
| any | 21 |
| all | 18 |
| allAdjacent | 15 |
| allySide | 10 |
| randomNormal | 6 |
| scripted | 4 |
| adjacentAlly | 4 |
| allies | 4 |
| foeSide | 4 |
| adjacentAllyOrSelf | 1 |
| adjacentFoe | 1 |
| allyTeam | 1 |

Ces valeurs sont des modes de ciblage de données, pas un décompte de cibles effectivement touchées dans une rencontre. La géométrie des combats (solo, duo, autres dispositions) détermine quelles positions sont adjacentes et valides.

## 3. Fiche de données d'une attaque

Une attaque doit conserver au minimum les champs suivants :

- identité : identifiant stable, nom affiché, numéro national/technique si applicable ;
- propriétés de base : type, catégorie, puissance, précision, PP, priorité ;
- ciblage : mode de cible et éventuelles règles de sélection ;
- flags : contact, son, projectile, poudre, coup de poing, morsure, danse, vent, protection, réflexion, copie, etc. ;
- effets directs : dégâts fixes, statut, effet volatile, changement de statistiques, soin, météo, terrain, effet de côté ou de champ ;
- effets conditionnels : puissance calculée, type modifié, précision, coups critiques, multi-coups, effets secondaires ;
- conséquences : recul, drain, recharge, auto-K.-O., changement forcé, changement volontaire, effets retardés ;
- exceptions : ignorer une capacité, ignorer une défense ou l'esquive, coup critique garanti, attaque qui touche sans tirage de précision, et autres règles propres à l'attaque ;
- hooks et priorité d'événements : callbacks de préparation, de tentative, d'impact, d'après-impact et de fin.

Les propriétés absentes ne doivent pas être interprétées arbitrairement comme des valeurs positives. Le moteur doit distinguer une valeur absente, une valeur nulle, une valeur fausse et une valeur calculée par callback lorsque le schéma le permet.

## 4. Modes de ciblage

Les types de cible observés dans `sim/dex-moves.ts` ont les significations fonctionnelles suivantes :

| Mode | Fonction |
|---|---|
| normal | Une cible adverse adjacente choisie |
| any | Une autre cible active autorisée, même non adjacente selon le format |
| adjacentAlly | Un allié adjacent |
| adjacentAllyOrSelf | Un allié adjacent ou soi-même |
| adjacentFoe | Un adversaire adjacent |
| self | Le lanceur |
| allAdjacent | Toutes les cibles adjacentes, allié compris |
| allAdjacentFoes | Tous les adversaires adjacents |
| all | Le champ ou tous les Pokémon concernés |
| allies | Tous les Pokémon actifs alliés |
| allySide | Le côté allié |
| allyTeam | Toute l'équipe alliée, y compris les Pokémon non actifs concernés par l'effet |
| foeSide | Le côté adverse |
| randomNormal | Une cible adverse adjacente choisie aléatoirement |
| scripted | La cible déterminée par le scénario de l'effet, par exemple le Pokémon ayant blessé le lanceur |

La sélection initiale, les redirections et les contrôles d'impact sont des opérations différentes. Une attaque de zone doit conserver sa liste de cibles et son caractère de zone ; elle ne doit pas être transformée automatiquement en plusieurs attaques mono-cibles indépendantes.

## 5. Flags : propriétés qui modifient les interactions

Le catalogue comporte de nombreux flags. Les fréquences ci-dessous sont celles relevées dans les 685 fiches de la base ; plusieurs flags peuvent appartenir à une même attaque.

| Flag | Nombre | Fonction générale |
|---|---:|---|
| protect | 538 | L'attaque est normalement bloquée par les protections concernées |
| mirror | 540 | L'attaque peut être copiée par les effets de miroir concernés |
| metronome | 577 | L'attaque peut être appelée par Métronome |
| contact | 219 | L'attaque établit un contact physique pour les réactions correspondantes |
| snatch | 72 | L'attaque peut être interceptée par Détournement |
| reflectable | 70 | L'effet peut être renvoyé par Reflet Magik ou Miroir Magik |
| bypasssub | 65 | L'attaque ignore le clone dans les cas prévus |
| allyanim | 49 | L'animation est aussi jouée lorsqu'un allié est ciblé |
| noassist | 39 | L'attaque est exclue de certaines sélections automatiques |
| failcopycat | 35 | exclue de Copie |
| sound | 30 | soumise aux interactions des attaques sonores |
| failinstruct | 29 | exclue d'Instruct |
| distance | 24 | peut viser des positions éloignées dans les formats qui le permettent |
| nosleeptalk | 23 | exclue de Blabla Dodo |
| bullet | 19 | soumise à l'immunité Pare-Balles |
| punch | 18 | reconnue comme coup de poing |
| wind | 17 | déclenche les interactions des capacités liées au vent |
| charge | 13 | nécessite une phase de charge |
| dance | 12 | peut déclencher Danseuse |
| defrost | 10 | peut dégeler le lanceur lorsqu'elle est exécutée avec succès |
| gravity | 6 | interdite ou désactivée sous Gravité selon le contrôle concerné |
| powder | 7 | soumise aux immunités des Pokémon Plante, Envelocape et Lunettes Filtre |
| heal | 32 | soumise à Anti-Soin |
| recharge | 8 | impose une recharge après réussite |
| slicing | 25 | reconnue comme attaque tranchante |
| bite | 8 | reconnue comme morsure |
| pulse | 7 | reconnue comme onde/pulsation |
| futuremove | 2 | effet différé ciblant un emplacement |
| cantusetwice | 2 | ne peut pas être choisie à nouveau après la réussite définie |

Les flags ne sont pas des effets autonomes. Ils permettent à des systèmes partagés (capacités, objets, protections, conditions et attaques copiées) de reconnaître une propriété de l'attaque. Il faut conserver les définitions et les interactions, pas seulement afficher ces tags.

## 6. Préparation et exécution d'une attaque

Le chemin Gen9 observé dans `BattleActions.useMoveInner` et `trySpreadMoveHit` distingue plusieurs étapes.

### 6.1 Préparation

1. Construire une copie active de l'attaque à partir de sa définition.
2. Résoudre les variantes ou transformations spéciales qui s'appliquent dans le profil retenu.
3. Déterminer la cible initiale et appliquer les éventuelles redirections de cible.
4. Installer l'attaque comme effet actif du combat.
5. Appliquer les événements de modification du type et des propriétés de l'attaque.
6. Ajuster la cible si la modification de l'attaque a changé son mode de ciblage.
7. Exécuter les contrôles préalables : restrictions, effets avant mouvement, charge et événements de préparation.

L'attaque active doit être une instance temporaire. Modifier la fiche de catalogue partagée pendant un combat risquerait de contaminer les utilisations ultérieures.

### 6.2 Contrôles avant impact

Dans le chemin standard Gen9 observé, les contrôles de chaque cible suivent cette séquence de référence :

1. invulnérabilité semi-invulnérable ;
2. événement TryHit (protections, réflexion, absorption et autres réponses) ;
3. immunité de type ;
4. immunités particulières liées à l'attaque ;
5. précision ;
6. rupture éventuelle de protection ;
7. vol éventuel de changements de statistiques ;
8. boucle de traitement des coups.

Les attaques de zone passent par des étapes communes puis par un traitement des cibles et des coups. Une cible bloquée ne doit pas nécessairement empêcher les autres cibles d'être traitées.

### 6.3 Traitement de l'impact

Le système doit gérer, selon les données de l'attaque :

- dégâts ordinaires ou dégâts spéciaux ;
- changements de statistiques ;
- soin ;
- application d'un statut ou d'un effet volatile ;
- effets sur le côté, l'emplacement, le terrain ou le champ ;
- météo ou terrain ;
- changement forcé ou volontaire de Pokémon ;
- vol de statistiques ;
- effets secondaires et effets propres au lanceur.

Le résultat d'un callback ne se réduit pas à vrai/faux. Les sources distinguent notamment réussite, échec explicite, arrêt sans message, absence de dégâts et valeur numérique de dégâts. Ces états ont des conséquences différentes sur la suite du mouvement et les réactions.

## 7. Coups multiples et effets secondaires

### 7.1 Coups multiples

La base comporte 22 attaques avec un champ multihit déclaré. Le traitement doit conserver :
- le nombre de coups ou sa plage ;
- les conditions qui déterminent le nombre final ;
- le contrôle de précision selon l'attaque ;
- les effets déclenchés par coup et ceux déclenchés une seule fois ;
- les dégâts cumulés ;
- le moment où la cible tombe K.-O. ;
- l'arrêt ou la poursuite de la séquence selon les règles applicables.

Le nombre de coups ne doit pas être simulé en répétant intégralement une nouvelle attaque indépendante : l'état de l'attaque active, les données de coups et les déclencheurs après chaque impact sont importants.

### 7.2 Effets secondaires

La base déclare 170 attaques avec `secondaries` et 166 avec `secondary`. Ces champs peuvent représenter un ou plusieurs effets, avec une chance, un effet sur la cible ou un effet sur le lanceur.

Exemples de familles d'effets :
- chance d'infliger un statut ;
- chance de faire baisser une statistique ;
- chance d'apeurer ;
- hausse de statistiques du lanceur ;
- effet secondaire distinct selon chaque cible touchée.

L'effet secondaire doit être soumis aux règles qui le suppriment ou le modifient (notamment les capacités et les attaques qui suppriment les effets secondaires). Un effet secondaire n'est pas équivalent à l'effet principal de l'attaque.

## 8. Effets spéciaux à ne pas réduire à des dégâts ordinaires

Les champs spécifiques recensés dans la base comprennent notamment :

| Famille | Présence dans les fiches |
|---|---:|
| effets secondaires | 336 fiches avec secondary ou secondaries |
| statut principal | 13 |
| effet volatile principal | 50 |
| multi-coups | 22 |
| drain | 11 |
| recul ordinaire | 9 |
| auto-changement de Pokémon | 9 |
| auto-K.-O. / destruction | 7 |
| soin direct | 6 |
| météo | 5 |
| terrain | 4 |
| effet de slot | 4 |
| effet de côté | 12 |
| pseudo-météo / effet de champ | 5 |
| dégâts fixes ou niveau | 2 |
| OHKO | 4 |
| changement forcé | 4 |
| multi-précision | 3 |

Ces comptes correspondent à la présence des propriétés dans les fiches importées ; ils ne couvrent pas toutes les attaques dont le comportement est codé par callback ou dans un système partagé.

Le moteur devra distinguer :
- recul véritable après dégâts ;
- auto-dégâts de l'attaque ;
- dégâts d'échec/crash ;
- coût de PV pour créer un clone ;
- drain de PV ;
- soin direct ;
- dégâts différés ;
- dégâts fixes, proportionnels ou fondés sur le niveau.

Ces catégories ne partagent pas nécessairement le même déclencheur, le même ordre ou les mêmes interactions.

## 9. PP, répétition et disponibilité des attaques

Les PP sont une ressource par emplacement d'attaque. Les règles de disponibilité doivent tenir compte :
- des PP restants et des PP maximisés ;
- des attaques désactivées ou verrouillées ;
- des effets qui empêchent la sélection d'une attaque ;
- des restrictions de répétition ;
- des effets qui forcent ou appellent une autre attaque ;
- de Pression et des règles de consommation de PP ;
- des effets qui modifient les choix ou copient une attaque.

Une attaque appelée par une autre capacité ou un objet ne suit pas nécessairement le même chemin qu'une attaque sélectionnée directement. Le contexte d'appel, la source de l'effet et les propriétés de l'attaque doivent rester disponibles.

## 10. Interactions à préserver avec les autres systèmes

- **Capacités** : modification de type, puissance, précision, priorité, statistiques, immunité, redirection, réactions au contact, réactions après dégâts, effets secondaires.
- **Objets** : objets de choix, objets de puissance, baies, objets défensifs, objets consommables, objets qui réagissent à un coup ou à une attaque.
- **Conditions** : statut, confusion, sommeil, gel, entrave, protection, clone, météo, terrain, effets de côté et effets différés.
- **Cibles** : allié, adversaire, soi-même, zone, champ, côté, équipe ou emplacement différé.
- **Téracristallisation** : type offensif, STAB, type défensif et interactions avec le type Stellaire, conformément à la référence Gen9 du projet.

Le comportement final doit résulter de la résolution des événements et non d'une succession arbitraire de conditions propres à chaque attaque.

## 11. Limites et points restant à vérifier

- Les décomptes ci-dessus sont calculés sur les 685 fiches de la base centrale, pas sur toutes les attaques historiques Pokémon.
- Les hooks recensés ne décrivent pas à eux seuls toutes les branches de comportement.
- Certains effets sont implémentés dans `sim/` ou dans des fonctions communes et ne sont pas entièrement visibles dans les fiches d'attaques.
- La spécification n'a pas exécuté 685 attaques en simulation.
- Les formats de combat de Sunset Arise (solo/duo, règles de niveau, règles de rencontre) restent des paramètres de conception distincts.
- Les noms et descriptions doivent être localisés en français dans une étape dédiée ; les identifiants techniques restent stables.

## 12. État de l'étape

Réalisé :
- inspection du schéma MoveData et des flags ;
- lecture du chemin de préparation et de résolution des attaques ;
- mesure du catalogue de 685 attaques ;
- cartographie des cibles, flags et familles d'effets ;
- documentation des contrôles, coups multiples, effets secondaires, PP et conséquences.

Non réalisé :
- tests en simulation de toutes les attaques ;
- vérification individuelle de chaque callback et de ses dépendances ;
- moteur de combat Sunset Arise ;
- traduction exhaustive du catalogue.

Aucun moteur n'a été programmé pendant cette étape.

## 13. Sources internes

- `data/battle/gen9_battle_database.json`
- `data/battle/gen9_behavior_source_map.json`
- `third_party/pokemon-showdown/snapshot/sim/dex-moves.ts`
- `third_party/pokemon-showdown/snapshot/sim/battle-actions.ts`
- `third_party/pokemon-showdown/snapshot/sim/pokemon.ts`
- `third_party/pokemon-showdown/snapshot/data/moves.ts`
- `docs/battle/GEN9_BATTLE_MECHANICS_REFERENCE.md`
- `docs/battle/GEN9_EVENT_DISPATCH_AND_TURN_FLOW.md`
- `docs/battle/GEN9_DAMAGE_POWER_AND_STAT_MODIFIERS.md`
- `docs/battle/GEN9_ACCURACY_IMMUNITIES_PROTECT_REDIRECTION.md`
- `docs/battle/GEN9_CROSS_SYSTEM_INTERACTIONS_AUDIT.md`

Snapshot Showdown : `fffbaec21d70695badea6bdf6b6c2d2747c56954`.
