# Spécification fonctionnelle — conditions de combat Gen 9

Date : 20 décembre 2026

## 1. Portée et sources

Cette spécification couvre les **35 conditions** présentes dans la base centrale `data/battle/gen9_battle_database.json`. Les définitions exécutables ont été retrouvées dans `third_party/pokemon-showdown/snapshot/data/conditions.ts` pour les 35 identifiants.

Sources principales :
- Base de données filtrée Gen9 : `data/battle/gen9_battle_database.json`.
- Callbacks de conditions : `third_party/pokemon-showdown/snapshot/data/conditions.ts`.
- Contrats d’événements : `third_party/pokemon-showdown/snapshot/sim/dex-conditions.ts`.
- Cycle de combat et dégâts : `third_party/pokemon-showdown/snapshot/sim/battle.ts` et `battle-actions.ts`.
- États Pokémon : `third_party/pokemon-showdown/snapshot/sim/pokemon.ts`.
- État météo/terrain : `third_party/pokemon-showdown/snapshot/sim/field.ts`.

Snapshot source : `fffbaec21d70695badea6bdf6b6c2d2747c56954` (licence MIT).

Ce document décrit les comportements visibles dans le code de référence, mais ne certifie pas une équivalence parfaite avec les jeux Nintendo. Le simulateur est une source technique de comparaison, pas un moteur officiel.

## 2. Résultat de l’audit

| Mesure | Résultat |
|---|---:|
| Conditions dans la base | 35 |
| Définitions retrouvées dans `conditions.ts` | 35 / 35 |
| Conditions classées « major-status » | 6 |
| Conditions classées « weather » | 8 |
| Conditions volatiles / internes | 17 |
| États de forme / capacité | 4 |
| Exclusions explicites de la référence Gen9 | 2 |
| Conditions restantes à valider en contexte aventure | 33 |

Les deux exclusions sont `dynamax` et `hail`. « À examiner / référence » signifie que la condition est présente dans le snapshot et candidate à notre référentiel ; cela ne signifie pas que chaque détail compétitif sera automatiquement adopté.

## 3. Catalogue exhaustif des 35 conditions

| ID | Nom source | Catégorie | Statut Gen9 | Fonction constatée |
|---|---|---|---|---|
| `arceus` | Arceus | form-or-ability-state | À examiner / référence | État de calcul du type d’Arceus via Multi-Type et Plaque ; neutralisé par les règles de transformation et les conditions de génération. |
| `brn` | brn | major-status | À examiner / référence | Brûlure : dégâts résiduels 1/16 des PV max et réduction des dégâts physiques gérée dans le calcul des dégâts. |
| `choicelock` | choicelock | volatile-or-engine-internal | À examiner / référence | Verrou interne des objets Choix : mémorise l’attaque choisie et désactive les autres tant que l’objet agit. |
| `commanded` | Commanded | volatile-or-engine-internal | À examiner / référence | État interne lié à la mécanique de Dondozo/Tatsugiri : boosts +2 aux cinq stats et empêche le retrait. |
| `commanding` | Commanding | volatile-or-engine-internal | À examiner / référence | État interne de Tatsugiri commandant Dondozo : annule son action et empêche son retrait ; invulnérabilité traitée par les actions. |
| `confusion` | confusion | volatile-or-engine-internal | À examiner / référence | État volatil temporaire : décrémente son compteur avant l’action ; chance de 33 % de se blesser et d’annuler l’action. |
| `deltastream` | DeltaStream | weather | À examiner / référence | Météo spéciale de Vent Arrière Primordial : neutralise les faiblesses super efficaces du type Vol ; durée permanente tant que maintenue par capacité. |
| `desolateland` | DesolateLand | weather | À examiner / référence | Terre Finale : bloque les attaques Eau offensives, renforce Feu de 50 %, empêche le gel ; météo spéciale persistante. |
| `dynamax` | Dynamax | volatile-or-engine-internal | Exclue | État Dynamax ; exclu de la référence Gen9 retenue. |
| `flinch` | flinch | volatile-or-engine-internal | À examiner / référence | Apeurement : annule l’action du tour où il s’applique ; priorité de contrôle élevée. |
| `frz` | frz | major-status | À examiner / référence | Gel : empêche l’action, avec chance de dégel au contrôle ; attaques de dégel et attaques Feu peuvent guérir. |
| `futuremove` | futuremove | volatile-or-engine-internal | À examiner / référence | Condition de place/cible pour une attaque différée (Prescience / Coupe Psycho selon source) ; conserve cible, source et données de l’attaque jusqu’à résolution. |
| `gem` | gem | volatile-or-engine-internal | À examiner / référence | État temporaire appliqué par une Gemme : multiplie la puissance de la prochaine attaque concernée par 5325/4096. |
| `hail` | Hail | weather | Exclue | Grêle : ancienne météo de dégâts résiduels ; exclue de la référence Gen9, remplacée par Neige. |
| `healreplacement` | healreplacement | volatile-or-engine-internal | À examiner / référence | Condition de place : soigne intégralement le Pokémon entrant au prochain switch-in. |
| `lockedmove` | lockedmove | volatile-or-engine-internal | À examiner / référence | Verrouillage d’une attaque multi-tour (ex. Colère) ; suit durée interne, puis confusion selon règles source. |
| `mustrecharge` | mustrecharge | volatile-or-engine-internal | À examiner / référence | Recharge obligatoire : annule la prochaine action, puis retire l’état. |
| `par` | par | major-status | À examiner / référence | Paralysie : Vitesse divisée par 2 (hors Pied Véloce) et 25 % de chance d’être immobilisé. |
| `partiallytrapped` | partiallytrapped | volatile-or-engine-internal | À examiner / référence | Entrave partielle : dégâts résiduels 1/8 PV max (1/6 avec Bandeau), durée variable ou 8 tours avec Accro Griffe ; bloque le switch tant que l’utilisateur reste actif. |
| `primordialsea` | PrimordialSea | weather | À examiner / référence | Mer Primaire : bloque les attaques Feu offensives et renforce Eau de 50 % ; météo spéciale persistante. |
| `psn` | psn | major-status | À examiner / référence | Poison : dégâts résiduels 1/8 des PV max. |
| `raindance` | RainDance | weather | À examiner / référence | Pluie : Eau ×1,5, Feu ×0,5 ; 5 tours, 8 avec Roche Humide. |
| `rolloutstorage` | rolloutstorage | volatile-or-engine-internal | À examiner / référence | Stockage interne de Roulade : puissance doublée à chaque coup consécutif ; Défense Roulée double encore la puissance. |
| `sandstorm` | Sandstorm | weather | À examiner / référence | Tempête de sable : dégâts résiduels 1/16 aux Pokémon non immunisés ; Défense Spéciale des types Roche ×1,5 ; 5 ou 8 tours avec Roche Lisse. |
| `silvally` | Silvally | form-or-ability-state | À examiner / référence | État de calcul du type de Silvallié via Système Alpha et ROM ; géré par les règles de génération/transformation. |
| `slp` | slp | major-status | À examiner / référence | Sommeil : compteur interne, empêche généralement l’action jusqu’au réveil ; certaines attaques utilisables en sommeil restent autorisées. |
| `snowscape` | Snowscape | weather | À examiner / référence | Neige : Défense des types Glace ×1,5 ; 5 tours, 8 avec Roche Glace ; pas de dégâts résiduels. |
| `stall` | stall | volatile-or-engine-internal | À examiner / référence | Compteur interne de répétition des protections : chance de succès divisée par trois à chaque répétition, avec plafond. |
| `sunnyday` | SunnyDay | weather | À examiner / référence | Soleil : Feu ×1,5, Eau ×0,5, gèle empêché ; Hydro Steam reçoit son interaction spéciale ; 5 ou 8 tours avec Roche Chaude. |
| `tox` | tox | major-status | À examiner / référence | Poison grave : dégâts progressifs par palier, réinitialisés à l’entrée sur le terrain dans cette implémentation. |
| `trapped` | trapped | volatile-or-engine-internal | À examiner / référence | État de piégeage empêchant le changement volontaire selon les règles de l’événement TrapPokemon. |
| `trapper` | trapper | volatile-or-engine-internal | À examiner / référence | Marqueur interne sans callback propre ; sert de signal au système de piégeage. |
| `twoturnmove` | twoturnmove | volatile-or-engine-internal | À examiner / référence | État de déplacement en deux tours : mémorise l’attaque et la cible/position pour le tour de charge et le tour de frappe. |
| `zacian` | Zacian | form-or-ability-state | À examiner / référence | Initialisation de Zacian avec Épée Rouillée : forme Épée Suprême et remplacement d’Excalibur par Lame Indomptable. |
| `zamazenta` | Zamazenta | form-or-ability-state | À examiner / référence | Initialisation de Zamazenta avec Bouclier Rouillé : forme Bouclier Suprême et remplacement d’Excalibur par Aegis Maxima. |

## 4. Statuts majeurs

Les six conditions majeures sont Brûlure (`brn`), Paralysie (`par`), Gel (`frz`), Sommeil (`slp`), Poison (`psn`) et Poison grave (`tox`). Le slot de statut majeur est distinct des états volatils : un Pokémon ne peut pas empiler librement plusieurs statuts majeurs, mais peut avoir certains effets volatils en plus.

### 4.1 Brûlure
- À l’application : le statut est annoncé avec sa source (attaque, capacité ou Orbe Flamme).
- À la phase résiduelle : perte de 1/16 des PV max.
- La réduction des dégâts physiques est explicitement gérée dans la fonction de dégâts du simulateur, pas dans le callback de condition.
- Les immunités et effets de soin sont gérés par d’autres événements/capacités/objets.
- À ne pas confondre avec un simple dégât résiduel : le modificateur de dégâts physiques doit aussi être appliqué au bon stade du pipeline.

### 4.2 Paralysie
- À l’application : état de statut et provenance.
- Vitesse divisée par 2 après les autres modificateurs de Vitesse ; Pied Véloce évite cette réduction.
- Avant l’action : 1 chance sur 4 d’être immobilisé.
- L’ordre d’application est important : la réduction de Vitesse intervient avec une priorité dédiée, et l’immobilisation est contrôlée avant l’action.

### 4.3 Gel
- Avant l’action : 1 chance sur 5 de guérir spontanément ; sinon l’action est empêchée.
- Les attaques portant le marqueur de dégel peuvent guérir le statut selon leurs règles.
- Une attaque offensive de type Feu reçue guérit le gel, sous réserve de l’exception explicite de l’attaque Polar Flare dans ce snapshot.
- Le soleil et Terre Finale empêchent l’immunité au gel via leurs événements.
- Les changements de forme de Shaymin sont une interaction de compatibilité spécifique du code source, pas une règle générale du gel.

### 4.4 Sommeil
- Le compteur est initialisé avec une valeur aléatoire de 2 à 4 (borne haute exclusive du générateur source), puis décrémenté au contrôle de l’action.
- Le Pokémon empêche normalement son action tant que le compteur reste positif : cela donne de 1 à 3 actions empêchées dans ce chemin.
- Early Bird décrémente une fois supplémentaire.
- Les attaques marquées utilisables pendant le sommeil peuvent continuer leur résolution.
- Le sommeil retire Nightmare à l’application.
- Ne pas coder un nombre fixe de tours ni décrémenter au mauvais moment du tour.

### 4.5 Poison
- Dégâts résiduels : 1/8 des PV max par phase résiduelle.
- Le callback ne porte pas de compteur croissant.

### 4.6 Poison grave
- Le palier est initialisé à 0.
- À chaque phase résiduelle, il augmente jusqu’à 15.
- Les dégâts sont le plancher minimal de 1 PV de (PV max / 16) multiplié par le palier courant.
- Le code réinitialise le palier à l’entrée sur le terrain (`onSwitchIn`) dans ce snapshot.
- Cette réinitialisation de changement de terrain doit être reproduite selon le comportement du jeu ciblé, et non supposée identique dans toutes les générations.

## 5. Conditions volatiles et états internes

Une condition volatile est attachée au Pokémon, au côté ou à une place de combat, et non au slot de statut majeur. Plusieurs peuvent coexister, sous réserve des règles de chaque effet. Les conditions internes ne doivent pas nécessairement être affichées comme un statut visible au joueur.

### 5.1 Action empêchée ou contrôlée
- **Apeurement (`flinch`)** : bloque l’action au tour où l’effet est actif ; le contrôle intervient tôt dans la séquence d’action.
- **Confusion (`confusion`)** : compteur initial de 2 à 5 ; le code décrémente avant l’action, retire l’état si le compteur atteint zéro, sinon effectue le contrôle de confusion. Le risque de blessure est de 33 % ; les dégâts sont calculés par une routine distincte avec puissance de référence 40. Une blessure annule l’action.
- **Recharge (`mustrecharge`)** : annule la prochaine action, puis supprime la condition et le marqueur Truant associé ; le verrou d’action est « recharge ».
- **Verrouillage (`lockedmove`)** : conserve l’attaque de départ et une durée interne aléatoire ; à la fin, ajoute Confusion selon les conditions du callback. Le sommeil peut interrompre ce verrou.
- **Attaque en deux tours (`twoturnmove`)** : mémorise l’attaque et la position ciblée ; la condition coordonne charge, invulnérabilité, reprise et résolution au tour suivant.
- **Stockage de Roulade (`rolloutstorage`)** : mémorise le nombre de coups consécutifs ; chaque coup double la puissance, Défense Roulée applique un doublement supplémentaire, puis le stockage est retiré lors du calcul.

### 5.2 Piégeage et changement
- **Piégé (`trapped`)** : demande au Pokémon de vérifier les règles de piégeage ; ne remplace pas la logique qui détermine quelles sources empêchent réellement le switch.
- **Entrave partielle (`partiallytrapped`)** : durée variable de 5 à 6 tours, ou 8 avec Accro Griffe ; dégâts résiduels de 1/8 PV max, ou 1/6 avec Bandeau ; empêche le changement tant que la source reste active, sauf exceptions de certaines attaques Gigamax présentes dans le source snapshot. Les dégâts cessent si la source n’est plus active ou est K.-O.
- **Marqueur Trapper (`trapper`)** : aucun callback propre ; c’est un état technique de coordination, pas un effet autonome à présenter au joueur.
- **Commanded / Commanding** : états spéciaux de la mécanique Dondozo/Tatsugiri ; ils bloquent le retrait. Commanded applique +2 à Attaque, Défense, Attaque Spéciale, Défense Spéciale et Vitesse ; Commanding annule l’action du Pokémon commandant et intervient dans l’invulnérabilité. Ce ne sont pas des statuts génériques.

### 5.3 Conditions de place / côté
- **Futuremove** : condition de place qui mémorise la cible, la source et les données de l’attaque différée. Elle se résout à la phase résiduelle planifiée, si la cible est encore valide. Ne pas la stocker comme un statut du Pokémon utilisateur.
- **Healreplacement** : condition de place ; au prochain switch-in, soigne le Pokémon entrant au maximum de ses PV, puis se retire.
- **Choicelock** : état interne de verrouillage d’attaque. Il dépend du fait que l’objet Choix soit effectivement actif ; il se retire lorsque l’objet n’est plus applicable ou lorsque l’attaque mémorisée n’est plus disponible.
- **Stall** : compteur interne pour les attaques de protection répétées. Le compteur démarre à 3 et est multiplié par 3 à chaque répétition, jusqu’au plafond défini ; la chance de réussite devient 1 / compteur. Un échec retire l’état.
- **Gem** : marqueur d’un tour créé par les Gemmes ; multiplie la puissance par 5325/4096 dans ce snapshot. Les Gemmes ne font pas partie des objets standards retenus en Gen9, donc cette condition est surtout une dépendance héritée à ne pas activer sans validation du contenu.

## 6. Météos

Les météos sont des états du terrain, pas des statuts individuels. Elles ont un cycle de démarrage, de durée, de résidu et de fin. Les terrains (Champ Électrifié, Champ Herbu, Champ Brumeux, Champ Psychique) sont stockés dans une propriété distincte du terrain et ne figurent pas dans ces 35 conditions.

### 6.1 Pluie (`raindance`)
- Durée standard : 5 tours ; 8 avec Roche Humide.
- Eau : dégâts ×1,5 ; Feu : dégâts ×0,5.
- Aucun dégât résiduel intrinsèque.
- L’événement météo est déclenché pendant la phase résiduelle.

### 6.2 Soleil (`sunnyday`)
- Durée standard : 5 tours ; 8 avec Roche Chaude.
- Feu : dégâts ×1,5 ; Eau : dégâts ×0,5.
- Hydro Steam conserve son interaction spécifique : il est renforcé sous soleil dans le code source.
- Empêche le gel via l’événement d’immunité.
- Aucun dégât résiduel intrinsèque.

### 6.3 Tempête de sable (`sandstorm`)
- Durée standard : 5 tours ; 8 avec Roche Lisse.
- Dégâts résiduels de 1/16 des PV max aux Pokémon non immunisés par les règles de type/capacité.
- Défense Spéciale des Pokémon de type Roche multipliée par 1,5.
- Le modificateur de Défense Spéciale est appliqué avec priorité dédiée avant les autres chaînes de modificateurs.

### 6.4 Neige (`snowscape`)
- Durée standard : 5 tours ; 8 avec Roche Glace.
- Défense des Pokémon de type Glace multipliée par 1,5.
- Aucun dégât résiduel intrinsèque.
- La Neige est la météo Gen9 de référence à utiliser, pas la Grêle.

### 6.5 Météos spéciales des capacités
- **Terre Finale (`desolateland`)** : durée 0 (persistante tant que maintenue par sa capacité/source), bloque les attaques Eau offensives, renforce Feu ×1,5 et empêche le gel.
- **Mer Primaire (`primordialsea`)** : durée 0, bloque les attaques Feu offensives et renforce Eau ×1,5.
- **Vent Arrière Primordial (`deltastream`)** : durée 0 ; neutralise les faiblesses super efficaces du type Vol (ramène le modificateur positif à neutre dans le callback).
- Ces états ne doivent pas être traités comme des météos à cinq tours ; ils sont liés à leurs capacités sources et se terminent lorsque la source/effet est supprimé selon le moteur.

### 6.6 Exclusion de la Grêle
`hail` est présente dans le code de référence, mais la base la classe `excluded-from-gen9-reference`. Elle inflige des dégâts résiduels dans les anciennes mécaniques et ne doit pas être activée comme météo Gen9. Ne pas confondre avec Neige : celle-ci augmente la Défense des Pokémon Glace et n’inflige pas de dégâts généraux.

## 7. États liés aux formes et capacités

- **Arceus (`arceus`)** : calcule son type via Multi-Type et la Plaque correspondante. En Gen8+ le code ne force pas ce calcul si la capacité n’est pas Multi-Type ; la transformation est aussi prise en compte.
- **Silvallié (`silvally`)** : calcule son type via Système Alpha et la ROM correspondante, avec règles analogues de transformation et génération.
- **Zacian (`zacian`)** : au début du combat, Épée Rouillée déclenche la forme Épée Suprême et remplace Excalibur par Lame Indomptable si l’attaque est présente.
- **Zamazenta (`zamazenta`)** : au début du combat, Bouclier Rouillé déclenche la forme Bouclier Suprême et remplace Excalibur par Aegis Maxima si l’attaque est présente.

Ces conditions sont des règles de forme/initialisation et non des statuts temporaires. Leur gestion doit être raccordée au système de formes, aux objets et à la préparation du combat.

## 8. Hooks observés dans les 35 conditions

Comptage des déclarations de hooks dans la base ; une condition peut contribuer à plusieurs lignes.

| Hook | Conditions |
|---|---:|
| `onStart` | 18 |
| `onFieldEnd` | 8 |
| `onFieldResidual` | 8 |
| `onFieldStart` | 8 |
| `onResidual` | 7 |
| `onBeforeMove` | 7 |
| `onEnd` | 6 |
| `durationCallback` | 6 |
| `onTrapPokemon` | 4 |
| `onWeatherModifyDamage` | 4 |
| `onDragOut` | 3 |
| `onRestart` | 3 |
| `onType` | 2 |
| `onImmunity` | 2 |
| `onTryMove` | 2 |
| `onBasePower` | 2 |
| `onWeather` | 2 |
| `onSwitchIn` | 2 |
| `onLockMove` | 2 |
| `onBattleStart` | 2 |
| `onDisableMove` | 1 |
| `onBeforeTurn` | 1 |
| `onEffectiveness` | 1 |
| `onBeforeSwitchOut` | 1 |
| `onSourceModifyDamage` | 1 |
| `onTryAddVolatile` | 1 |
| `onAfterMoveSecondary` | 1 |
| `onDamagingHit` | 1 |
| `onModifyMove` | 1 |
| `onAfterMove` | 1 |
| `onModifySpe` | 1 |
| `onModifySpD` | 1 |
| `onModifyDef` | 1 |
| `onStallMove` | 1 |
| `onMoveAborted` | 1 |

Les hooks déclarés ne suffisent pas à reconstituer seuls les conditions. Exemple : la réduction des dégâts physiques de la brûlure est implémentée directement dans la fonction de dégâts ; le gel interagit avec des attaques portant un flag ; la météo s’appuie sur le dispatcher terrain et les événements résiduels.

## 9. Architecture cible recommandée

1. **Séparer quatre espaces d’état** : statut majeur du Pokémon, conditions volatiles du Pokémon, conditions de place/côté, et états globaux du terrain (météo/terrain).
2. Chaque condition doit avoir un identifiant stable, un état d’effet propre, une source, une durée/compteur si nécessaire et des événements de début/fin.
3. Ne pas déduire la durée uniquement du champ `duration` : certains états utilisent `durationCallback`, des compteurs internes, ou une durée persistante (`0`) pilotée par une capacité.
4. Déclencher les événements au bon moment : avant action, après impact, après changement, phase résiduelle, changement météo/terrain, début de combat.
5. Les conditions de place doivent rester attachées à la place/côté et survivre correctement aux changements de Pokémon concernés.
6. Distinguer « empêcher l’action », « empêcher le switch », « rendre invulnérable », « modifier les dégâts » et « modifier les stats » : ce sont des contrôles distincts.
7. Conserver les sources des effets pour les messages, les interactions, les durées et les exceptions.
8. Les météos et terrains doivent être des systèmes séparés ; la météo ne doit pas être stockée dans les statuts individuels.
9. Exclure Dynamax et Grêle du gameplay Gen9 de référence.
10. Les mécaniques compétitives internes (staleness, clauses, compteurs de format) ne doivent pas être importées comme règles d’aventure sans décision explicite.

## 10. Limites et validation restante

- Les 35 définitions ont été retrouvées et lues statiquement ; aucun test individuel en simulation n’a été exécuté dans cette étape.
- Certaines conditions sont des détails de compatibilité ou d’implémentation du simulateur, et non des mécaniques directement visibles au joueur.
- Les noms français proposés sont des libellés descriptifs ; ils ne constituent pas une localisation officielle certifiée.
- Le comportement des terrains est documenté ailleurs dans la base ; ce document ne remplace pas leur spécification dédiée.
- Les interactions complètes avec chaque attaque, capacité et objet devront être validées par des tests de moteur lorsque le développement sera autorisé.
- Aucun moteur n’a été programmé ou modifié dans cette étape.

## 11. Références du dépôt

- `data/battle/gen9_battle_database.json`
- `third_party/pokemon-showdown/snapshot/data/conditions.ts`
- `third_party/pokemon-showdown/snapshot/sim/dex-conditions.ts`
- `third_party/pokemon-showdown/snapshot/sim/battle.ts`
- `third_party/pokemon-showdown/snapshot/sim/battle-actions.ts`
- `third_party/pokemon-showdown/snapshot/sim/pokemon.ts`
- `third_party/pokemon-showdown/snapshot/sim/field.ts`
- Snapshot : https://github.com/smogon/pokemon-showdown/commit/fffbaec21d70695badea6bdf6b6c2d2747c56954
- Licence : MIT ; voir `docs/third-party/pokemon-showdown/LICENSE.md`.
