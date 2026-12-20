# Analyse fonctionnelle — immunités, précision, protections et redirections Gen9

## Statut et périmètre

Cette analyse décrit les contrôles d'impact observés dans le snapshot Pokémon Showdown conservé dans Sunset Arise, révision amont épinglée `fffbaec21d70695badea6bdf6b6c2d2747c56954`.

Elle complète :
- `docs/battle/GEN9_EVENT_DISPATCH_AND_TURN_FLOW.md` — événements et déroulement d'une attaque ;
- `docs/battle/GEN9_DAMAGE_POWER_AND_STAT_MODIFIERS.md` — dégâts, puissance et statistiques ;
- `data/battle/gen9_behavior_source_map.json` — correspondance des hooks et callbacks.

Il s'agit d'une analyse des sources, pas d'un moteur de combat intégré à Sunset Arise. Les exemples et règles sont retenus dans le périmètre Gen9 choisi pour le projet. Les mécaniques de formats compétitifs et les règles propres à d'autres générations ne deviennent pas automatiquement des règles d'aventure.

## 1. Deux niveaux à distinguer : sélection de cible et contrôle de l'impact

Le simulateur traite séparément :

1. **La sélection de cible** : quelle cible le joueur a choisie, quelles cibles sont concernées par le type d'attaque, et si un effet détourne une attaque ciblée.
2. **Le contrôle de l'impact** : la cible peut-elle être atteinte ? L'attaque est-elle bloquée, immunisée, réfléchie ou ratée ?

La sélection et les redirections ont lieu avant la séquence de vérification de l'impact. Le cœur de cette logique se trouve dans `Pokemon.getMoveTargets` (`sim/pokemon.ts`, lignes 812–865) et `BattleActions.useMoveInner` (`sim/battle-actions.ts`, lignes 478–587).

Les attaques de zone ne sont pas simplement une attaque ciblée répétée sans distinction : le code construit la liste des cibles à partir de `move.target` (`allAdjacent`, `allAdjacentFoes`, `all`, côté allié/adverse, etc.), puis traite les résultats cible par cible. Une redirection de cible unique ne transforme pas une attaque de zone en attaque mono-cible.

## 2. Ordre de contrôle de l'impact en Gen9

Dans le chemin standard, après les événements `Try` et `PrepareHit`, le tableau d'étapes de `trySpreadMoveHit` (`sim/battle-actions.ts`, lignes 615–685) donne l'ordre suivant :

1. **Invulnerability** — vérifier les états semi-invulnérables.
2. **TryHit** — laisser les effets de cible et de côté bloquer, réfléchir ou neutraliser l'attaque (Protect, capacités, protections d'équipe, etc.).
3. **Immunité de type** — consulter le type de l'attaque et les immunités de la cible.
4. **TryImmunity** — contrôler les immunités spéciales liées à l'attaque, comme les poudres et Prankster contre les Pokémon Ténèbres.
5. **Accuracy** — calculer la précision finale et effectuer le tirage aléatoire.
6. **BreakProtect** — retirer les protections que l'attaque est explicitement capable de briser.
7. **StealBoosts** — appliquer le vol de boosts, par exemple Spectral Thief.
8. **MoveHitLoop** — résoudre le ou les coups et leurs effets.

Les cibles qui échouent à une étape sont retirées de la liste pour les étapes suivantes. Une attaque de zone peut donc toucher certaines cibles et échouer contre d'autres.

Cette liste est celle du chemin Gen9. Le code permute explicitement certaines étapes pour les générations antérieures ; ne pas appliquer ces permutations à la référence Gen9.

## 3. États semi-invulnérables

L'événement `Invulnerability` vérifie notamment les états créés par des attaques comme Vol, Rebond, Plongée, Tunnel, Force Cachée, Revenant et les situations de Chute Libre.

Le simulateur maintient ces états sur le Pokémon ; `Pokemon.isSemiInvulnerable` les reconnaît. Les attaques peuvent fournir un callback `onInvulnerability` pour toucher certains états, ou une capacité comme No Guard peut modifier le résultat de l'événement.

Points importants :
- une cible semi-invulnérable n'est pas la même chose qu'une immunité de type ;
- certains mouvements ont des exceptions dédiées ;
- les callbacks peuvent retourner une valeur particulière pour autoriser ou interdire l'impact ;
- Follow Me et Rage Powder ne redirigent pas vers un Pokémon qui est en Chute Libre dans les cas filtrés par leurs callbacks.

## 4. Immunités de type

### Fonctionnement général

`Pokemon.runImmunity` (`sim/pokemon.ts`, lignes 2258–2290) vérifie :
- si l'attaque possède `ignoreImmunity` pour ce type ;
- si le type de l'attaque est valide ;
- l'événement `NegateImmunity`, qui permet à certains effets de neutraliser une immunité ;
- la matrice d'immunité du type, ou le cas particulier du type Sol.

Pour les attaques Sol, le code appelle `isGrounded`, car l'immunité dépend de l'état aérien ou au sol. Cette fonction prend en compte notamment :
- Gravité, Enracinement, Anti-Air et Balle Fer ;
- le type Vol ;
- Lévitation ;
- Magnéto-Élévation et Télékinésie ;
- les objets ignorés ou actifs.

Une immunité peut donc venir du type, d'une capacité, d'un objet, d'un état temporaire ou d'une condition de terrain.

### Immunités de capacités

Exemples vérifiés dans `data/abilities.ts` :

| Capacité | Attaque neutralisée | Effet additionnel |
|---|---|---|
| Absorb Volt | Électrik | Restaure 1/4 des PV max. |
| Absorb Eau | Eau | Restaure 1/4 des PV max. |
| Torche | Feu | Active l'état Torche, qui renforce ensuite les attaques Feu. |
| Paratonnerre | Électrik | Augmente l'Attaque Spéciale d'un rang. |
| Lavabo | Eau | Augmente l'Attaque Spéciale d'un rang. |
| Herbivore | Plante | Augmente l'Attaque d'un rang. |
| Motorisé | Électrik | Augmente la Vitesse d'un rang. |
| Garde Mystik | Attaques offensives non super efficaces, selon les exceptions du callback | Bloque l'impact au contrôle `TryHit`. |

Les capacités de ce tableau ne se comportent pas toutes comme une simple immunité de type. Certaines restaurent des PV ou modifient les statistiques avant de renvoyer un résultat qui arrête l'attaque.

### Immunités spéciales d'attaque

`hitStepTryImmunity` gère également des cas qui ne sont pas la matrice des types :
- immunité naturelle aux attaques poudreuses, selon le type et l'immunité poudre ;
- immunité des Pokémon Ténèbres contre les attaques de statut renforcées par Farceur depuis la génération 7.

Ces vérifications sont distinctes de `runImmunity`.

## 5. Précision et esquive

### Valeur de départ et modifications

`hitStepAccuracy` (`sim/battle-actions.ts`, lignes 756–819) commence avec `move.accuracy`, puis applique les événements :

1. `ModifyAccuracy` : capacités, objets ou effets modifiant la valeur de précision ;
2. rang de précision de l'attaquant et rang d'esquive de la cible, sauf si l'attaque ignore le paramètre correspondant ;
3. `Accuracy` : contrôle final, qui peut notamment transformer la précision en réussite garantie ;
4. tirage aléatoire si le résultat n'est pas `true`.

Les rangs combinés sont bornés entre -6 et +6. Le simulateur utilise des fractions entières/troncatures pour ajuster la précision.

### Exemples de callbacks

| Effet | Hook | Résultat |
|---|---|---|
| Œil Composé | `onSourceModifyAccuracy` | Augmente la précision des attaques de son détenteur (facteur fixe proche de 1,3). |
| Agitation | `onSourceModifyAccuracy` | Réduit la précision des attaques physiques de son détenteur (facteur fixe proche de 0,8). |
| Rideau Neige | `onModifyAccuracy` | Réduit la précision des attaques visant le détenteur sous grêle/neige selon le code Gen9. |
| Voile Sable | `onModifyAccuracy` | Réduit la précision des attaques visant le détenteur sous tempête de sable. |
| Annule Garde | `onAnyAccuracy` et `onAnyInvulnerability` | Garantit la réussite et contourne les états semi-invulnérables lorsque le détenteur est attaquant ou cible. |
| Peau Miracle | `onModifyAccuracy` | Ramène à 50 la précision des attaques de statut ciblées, si la valeur est numérique. |

Les valeurs de précision garanties (`true`) ne sont pas des pourcentages. Les callbacks qui modifient la précision vérifient généralement ce type avant d'appliquer un multiplicateur.

### Attaques avec précision spéciale

- **Fatal-Foudre** : sa donnée de base indique 70 ; son `onModifyMove` rend la précision garantie sous pluie et la réduit à 50 sous soleil.
- **Blizzard** : sa donnée de base indique 70 ; son `onModifyMove` rend la précision garantie sous grêle/neige.
- **Abîme et autres attaques KO en un coup** : chemin spécifique, qui ne suit pas simplement les événements ordinaires de précision. Pour Abîme, le code de référence utilise une base de 30, ajustée par l'écart de niveau ; les attaques KO ont aussi leurs propres restrictions de type et d'état de cible.

### Conséquence d'un échec

Si le tirage échoue, la cible est retirée du traitement de l'attaque et le simulateur annonce un raté. Le code prévoit aussi l'activation de la Ceinture Échec si l'attaque rate et si ses conditions sont réunies.

## 6. Protections individuelles

Les protections individuelles sont des effets temporaires attachés au Pokémon. `Pokemon.isProtected` reconnaît notamment :
- Abri ;
- Détection ;
- Garde Max ;
- Bouclier Royal ;
- Bouclier Épine ;
- Bastion ;
- Blocage ;
- Piège de Soie ;
- Rempart Brûlant.

Le contrôle se fait principalement par `onTryHit` sur l'effet de protection. Abri, par exemple, a priorité d'événement 3 et interrompt l'attaque en renvoyant `NOT_FAIL` après avoir vérifié si l'attaque contourne la protection.

La protection n'est donc pas un simple bouclier qui réduit les dégâts à zéro : elle interrompt le chemin d'impact avant le calcul normal des dégâts.

### Attaques qui contournent ou brisent les protections

Le contrôle commun `Battle.checkMoveBypassesProtect` (`sim/battle.ts`, lignes 1324–1332) tient compte du drapeau `protect` de l'attaque et de l'événement `HitProtect`. Certaines attaques Z/Max ont également un traitement de contournement propre dans le snapshot ; ces mécanismes historiques ne doivent pas être considérés comme des transformations actives du jeu Sunset Arise.

Le drapeau `breaksProtect` est différent : l'étape `hitStepBreakProtect` retire explicitement les protections présentes, avant la boucle de coups. Exemples :
- **Feinte** ;
- **Furie Dimensionnelle**.

Une attaque qui brise une protection et une attaque qui la contourne n'utilisent donc pas nécessairement le même chemin.

Certaines protections infligent aussi une conséquence à l'attaquant. Bouclier Épine, par exemple, inflige des dégâts si l'attaque bloquée aurait établi le contact, en s'appuyant sur le drapeau `contact` et `checkMoveMakesContact`.

## 7. Protections de côté

Ces effets protègent le côté entier, pas seulement le Pokémon qui les a activés.

| Protection | Ce qu'elle bloque |
|---|---|
| Garde Large | Attaques de zone qui visent plusieurs Pokémon. |
| Prévention | Attaques de priorité positive, y compris priorité obtenue par certaines capacités. |
| Bouclier Malin (Crafty Shield) | Attaques de statut ciblées, avec exceptions codées. |
| Tatami Shield (Mat Block) | Attaques dirigées contre le côté, selon les conditions spécifiques de Tatami Shield. |

Le code Gen9 inspecté définit les callbacks `onTryHit` de ces conditions avec leur priorité. Elles renvoient un résultat qui arrête l'attaque et peuvent vérifier `checkMoveBypassesProtect`.

Précisions :
- Garde Large filtre selon le type de cible de l'attaque (`allAdjacent` ou `allAdjacentFoes`) ;
- Prévention filtre les attaques dont la priorité effective est supérieure à 0,1 ;
- Mat Block possède une condition d'activation liée au premier tour actif de l'utilisateur ;
- Bouclier Malin (Crafty Shield) et Tatami Shield sont signalés non standards dans ce snapshot Gen9 et ne doivent pas être inclus automatiquement dans le contenu d'aventure.

## 8. Redirections

### Ordre et point d'entrée

Dans les combats avec plusieurs Pokémon actifs par côté, `Pokemon.getMoveTargets` appelle `priorityEvent('RedirectTarget')` avant de finaliser la cible d'une attaque mono-cible qui ne suit pas une cible verrouillée (`tracksTarget`).

Le répartiteur trie les gestionnaires de redirection par priorité, vitesse et ordre de création en cas d'égalité pertinente. Le résultat de l'événement devient la nouvelle cible. Le système ne redirige pas indistinctement toutes les attaques de zone.

### Follow Me et Rage Powder

**Par Ici (Follow Me)** :
- pose un effet de côté Pokémon pour le tour ;
- utilise `onFoeRedirectTarget` ;
- redirige les attaques ennemies valides vers son utilisateur ;
- ne redirige pas si l'utilisateur est en Chute Libre ou si la cible n'est pas valide.

**Poudre Fureur (Rage Powder)** :
- même principe de redirection pour le tour ;
- exige que l'attaquant ait une immunité poudre valide ;
- ne redirige pas si son utilisateur est en Chute Libre ;
- les attaques poudreuses peuvent donc ne pas être détournées par cet effet.

### Capacités d'attraction élémentaire

**Paratonnerre** :
- intercepte les attaques Électrik compatibles par `onAnyRedirectTarget` ;
- attire la cible vers le détenteur si celui-ci est une cible valide ;
- possède aussi `onTryHit` pour neutraliser une attaque Électrik qui l'atteint et augmenter son Attaque Spéciale.

**Lavabo** :
- même architecture pour les attaques Eau ;
- intercepte via `onAnyRedirectTarget` ;
- neutralise via `onTryHit` et augmente l'Attaque Spéciale.

Une capacité peut donc à la fois attirer une attaque avant l'impact et prévoir un filet de sécurité si elle est elle-même la cible.

## 9. Réflexion des attaques de statut

**Miroir Magik** agit dans `onTryHit` :
- vérifie que la cible n'est pas l'utilisateur lui-même ;
- refuse de réfléchir une attaque déjà réfléchie ;
- exige le drapeau `reflectable` sur l'attaque ;
- ne réfléchit pas lorsque le Pokémon est semi-invulnérable ;
- crée une nouvelle attaque du même type exécutée par le détenteur de Miroir Magik contre l'attaquant initial ;
- renvoie ensuite un résultat qui interrompt l'attaque originale.

Le drapeau `reflectable` est essentiel : toutes les attaques de statut ne sont pas automatiquement réfléchissables. Le système utilise `hasBounced` pour éviter une boucle de réflexions.

## 10. Différence entre échec, immunité, raté et interruption silencieuse

Les callbacks n'emploient pas tous le même résultat :

| Résultat | Signification dans le chemin d'impact |
|---|---|
| `true` | Le contrôle est passé. |
| `false` | Échec ordinaire, souvent accompagné d'un message d'échec. |
| `null` | Interruption sans message d'échec générique ; le callback a souvent déjà annoncé l'immunité ou l'effet. |
| `NOT_FAIL` | L'action est neutralisée sans être traitée comme un échec ordinaire ; utilisé notamment par les protections. |
| `undefined` | Le callback ne prend pas de décision et laisse les autres gestionnaires poursuivre. |

Cette distinction est nécessaire pour éviter les doubles messages, les activations incorrectes et les effets secondaires qui se déclencheraient après une attaque déjà neutralisée.

## 11. Références source inspectées

Chemins relatifs à `third_party/pokemon-showdown/snapshot/` :

| Sujet | Fichier | Repères |
|---|---|---:|
| Ordre des contrôles d'impact | `sim/battle-actions.ts` | 615–685 |
| Semi-invulnérabilité | `sim/battle-actions.ts` | 687–708 |
| TryHit et immunité de type | `sim/battle-actions.ts` | 709–755 |
| Précision et esquive | `sim/battle-actions.ts` | 756–819 |
| Rupture des protections | `sim/battle-actions.ts` | 821–845 |
| Sélection et redirection de cible | `sim/pokemon.ts` | 812–865 |
| Terrain au sol / semi-invulnérabilité | `sim/pokemon.ts` | 2171–2187 |
| Immunité de type | `sim/pokemon.ts` | 2258–2290 |
| Protection individuelle | `data/moves.ts` | Protect, 13966–14010 |
| Protections de côté | `data/moves.ts` | Wide Guard, Quick Guard, Mat Block |
| Redirection Follow Me / Rage Powder | `data/moves.ts` | 6045–6075, 14603–14637 |
| Paratonnerre / Lavabo | `data/abilities.ts` | 2343–2366, 4646–4668 |
| Immunités de capacités | `data/abilities.ts` | Absorb Volt, Absorb Eau, Torche, Herbivore, Motorisé, Garde Mystik |
| Réflexion | `data/abilities.ts` | Miroir Magik, 2439–2463 |
| Contournement des protections | `sim/battle.ts` | 1324–1332 |

## 12. Limites de cette étape

Cette analyse documente les contrôles centraux et des exemples concrets, mais ne constitue pas encore :
- un inventaire individuel de chaque attaque et de chaque callback d'immunité ;
- une validation exhaustive de toutes les interactions en combat ;
- une preuve de reproduction parfaite des jeux Nintendo ;
- une implémentation du moteur Sunset Arise.

Aucun code du moteur de combat Sunset Arise n'a été écrit, exécuté ou intégré dans cette étape.
