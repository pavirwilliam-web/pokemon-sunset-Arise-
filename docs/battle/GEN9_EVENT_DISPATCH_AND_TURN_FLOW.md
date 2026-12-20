# Architecture fonctionnelle — événements et déroulement des tours Gen9

## Statut et périmètre

Cette documentation décrit le fonctionnement observé dans le snapshot de Pokémon Showdown conservé dans Sunset Arise. Révision amont épinglée : `fffbaec21d70695badea6bdf6b6c2d2747c56954`.

Elle complète :
- `data/battle/gen9_battle_database.json` : catalogue statique Gen9 ;
- `data/battle/gen9_behavior_source_map.json` : correspondance des hooks déclarés avec les callbacks TypeScript ;
- `docs/battle/GEN9_BATTLE_MECHANICS_REFERENCE.md` : spécification générale des mécaniques.

Ce document est une analyse de sources, pas une implémentation du moteur Sunset Arise. Le snapshot Showdown est une simulation communautaire à vocation compétitive ; ses règles de format, bans et tiers ne deviennent pas des règles de l'aventure.

## Résumé vérifié de la correspondance

L'audit automatique a parcouru 361 fichiers TypeScript sous `snapshot/data/` et relié 1 517 références de hooks à des définitions source :
- 799 entrées possèdent au moins un hook ;
- 799/799 ont au moins une correspondance pour chacun de leurs hooks ;
- aucun hook déclaré n'est resté sans correspondance textuelle.

Répartition des entrées : Pokémon 22, attaques 284, capacités 297, objets 162, conditions 34.

Une correspondance textuelle prouve où retrouver le callback, pas que toute sa logique est locale à cette fonction : les callbacks peuvent appeler des méthodes du simulateur, modifier l'état, déclencher d'autres événements ou être soumis à des conditions d'exécution.

## 1. Le système d'événements

Le centre du système est `Battle.runEvent` dans `sim/battle.ts` (lignes 671–954). Les effets individuels sont appelés par `Battle.singleEvent` (lignes 587–669).

### `singleEvent` : appeler un effet précis

Cette fonction reçoit un identifiant d'événement, un effet précis, son état et une cible. Elle cherche le callback correspondant sous la forme `on + EventID`, par exemple :
- événement `TryMove` → callback `onTryMove` ;
- événement `Residual` → callback `onResidual` ;
- événement `Start` → callback `onStart`.

Elle établit temporairement le contexte courant (`this.effect`, `this.effectState`, `this.event`), appelle la fonction, puis restaure le contexte parent. Elle protège aussi contre les récursions trop profondes.

Utilisation typique : déclencher directement le callback de l'attaque qui est en train d'être utilisée, ou d'un statut/capacité/objet précis.

### `runEvent` : répartir un événement à tous les effets concernés

`runEvent` recherche les gestionnaires applicables à l'événement, les ordonne, puis les appelle. Il peut transmettre :
- la cible ;
- la source de l'effet ;
- l'effet déclencheur ;
- une variable relais facultative, qui transporte une valeur à modifier (dégâts, puissance, précision, cible, résultat d'une tentative, etc.).

Le résultat de chaque callback a une signification importante :

| Retour du callback | Signification générale |
|---|---|
| `undefined` | Ne modifie pas la valeur relais ; poursuivre |
| valeur non vide | Remplace la valeur relais |
| `false` | Interrompt généralement l'événement avec échec visible |
| `null` | Interrompt généralement sans message d'échec générique |
| `0` | Valeur numérique explicite ; ce n'est pas la même chose que `false` |

Un gestionnaire peut donc modifier une valeur déjà calculée, ou empêcher une action de continuer. La signification précise dépend de l'événement appelant.

`priorityEvent` réutilise `runEvent`, mais s'arrête à la première valeur définie. Il ne faut pas le confondre avec le fonctionnement ordinaire de `runEvent`.

## 2. Où les gestionnaires sont recherchés

Pour une cible Pokémon, le simulateur rassemble les effets pertinents à plusieurs niveaux :

1. Effets attachés au Pokémon : statut principal, effets volatils, capacité, objet, espèce et conditions de son emplacement.
2. Pokémon alliés : gestionnaires `onAlly...` et `onAny...`.
3. Pokémon adverses : gestionnaires `onFoe...` et `onAny...`.
4. Source de l'événement : gestionnaire `onSource...`, si une source est fournie.
5. Côtés du terrain : conditions de côté et gestionnaires de côté.
6. Terrain global : météo, terrain, pseudo-météo et autres effets de terrain.
7. Combat/format : gestionnaires globaux et règles du format.

Les événements qui ciblent un côté peuvent également descendre vers les Pokémon actifs du côté concerné. Certains événements comme `BeforeTurn`, `Update`, `Weather`, `WeatherChange` et `TerrainChange` ont un traitement spécial et n'utilisent pas toutes les variantes préfixées.

La recherche est visible dans `findEventHandlers`, `findPokemonEventHandlers`, `findBattleEventHandlers` et `findFieldEventHandlers` de `sim/battle.ts` (lignes 1059–1205 et suivantes).

## 3. Ordre d'exécution des événements

Les gestionnaires sont triés avant exécution. Pour le tri général, les critères observés sont :
1. `order` : ordre explicite, le plus petit en premier ;
2. `priority` : priorité la plus élevée en premier ;
3. vitesse du détenteur de l'effet : la plus élevée en premier ;
4. `subOrder` : ordre secondaire ;
5. `effectOrder` : ordre d'application de l'effet, dans les cas où il est utilisé.

Le simulateur résout les égalités de vitesse avec son générateur pseudo-aléatoire, au lieu de laisser l'ordre des tableaux décider arbitrairement. Les événements `Invulnerability`, `TryHit`, `DamagingHit` et `EntryHazard` ont un tri gauche-à-droite particulier ; les événements de redirection ont également un comparateur dédié.

Des sous-ordres par type d'effet sont définis, notamment pour les conditions personnelles, les conditions d'emplacement, les conditions de côté, les effets de terrain/météo, les capacités et les objets. Ce classement n'est pas une règle universelle à réinventer : il fait partie de la résolution de l'événement.

## 4. Déroulement d'un tour

La boucle principale est `Battle.turnLoop` dans `sim/battle.ts` (lignes 3013–3032). Elle retire les actions de la file et les exécute par `runAction`.

La file est décrite dans `sim/battle-queue.ts` : les actions sont triées par ordre, puis priorité décroissante, puis vitesse décroissante ; les égalités sont départagées par le PRNG. Le simulateur peut recalculer la vitesse et réordonner la file lorsque les changements de combat le nécessitent.

Cycle simplifié :
1. Les choix des joueurs sont validés et convertis en actions.
2. L'événement `BeforeTurn` est planifié.
3. Les actions des Pokémon (attaques, changements, transformations, etc.) sont traitées selon la file.
4. Les changements forcés, K.-O. et remplacements sont résolus aux points prévus par la boucle.
5. L'action `Residual` traite les effets de fin de tour.
6. La fin du tour est enregistrée ; la file est préparée pour le tour suivant.

Le code contient des différences explicites selon les générations. Les détails propres à Gen2–Gen8 ne doivent pas être copiés tels quels dans une spécification Gen9 sans vérifier les branches conditionnelles. Les passages de la boucle Gen9 incluent notamment les mises à jour dynamiques de vitesse.

### Événement de fin de tour

`runAction` traite l'action `residual` en appelant `fieldEvent('Residual')`. Cette méthode rassemble les callbacks résiduels associés au terrain, aux côtés et aux Pokémon actifs, les trie et les exécute. Les durées des effets temporaires peuvent être décrémentées avant le callback ; un effet arrivant à expiration reçoit son traitement de fin (`End`) au lieu de poursuivre comme un effet actif.

C'est pourquoi la durée d'un statut volatil, d'une protection, d'une météo ou d'un terrain ne doit pas être gérée par un simple compteur générique indépendant des événements.

## 5. Cycle fonctionnel d'une attaque

Deux fonctions structurent l'utilisation d'une attaque :

- `runMove` : couche extérieure. Elle gère notamment les restrictions avant l'action, `BeforeMove`, les PP, le message d'utilisation, puis les événements `AfterMove`.
- `useMove` / `useMoveInner` : couche intérieure. Elle applique les modifications de l'attaque, choisit la cible, déclenche `TryMove`, prépare l'impact et exécute les effets de l'attaque.

Pour la voie standard Gen9, le cycle observé est :

1. `OverrideAction` peut remplacer l'action choisie.
2. `BeforeMove` peut empêcher l'attaque ; `MoveAborted` est alors déclenché.
3. La couche extérieure vérifie les PP et les conditions d'utilisation.
4. L'attaque est préparée : `ModifyTarget`, `ModifyType`, `ModifyMove`.
5. `TryMove` est appelé d'abord sur l'attaque elle-même, puis via `runEvent` sur les effets applicables.
6. `UseMoveMessage` est déclenché et les cibles sont déterminées, avec possibilité de redirection.
7. `Try` et `PrepareHit` préparent la résolution de l'impact.
8. Pour chaque cible, les contrôles sont exécutés : semi-invulnérabilité, `TryHit`, immunité de type, immunités spécifiques, précision, protections et effets de vol de boosts.
9. La boucle de coups calcule les dégâts et les applique.
10. Les effets associés à l'impact sont appliqués : boosts, soin, statut, statut volatil, conditions de côté/emplacement, météo, terrain, pseudo-météo et callbacks `Hit`.
11. Les baisses personnelles, effets secondaires, changements forcés et événements `DamagingHit`/`AfterHit` sont traités selon le cas.
12. La couche extérieure déclenche `AfterMove`, puis résout les K.-O. et la victoire.

L'ordre précis varie selon le type de cible (Pokémon, côté, terrain), le nombre de coups, les effets secondaires et les propriétés de l'attaque. La liste ci-dessus décrit le chemin standard, pas une séquence obligatoire identique pour toutes les attaques.

### Calcul des dégâts et callbacks

Le calcul passe notamment par `BattleActions.getDamage`. Il consulte les callbacks propres à l'attaque, comme `basePowerCallback` ou `damageCallback`, puis déclenche les événements de modification nécessaires (par exemple `ModifyCritRatio`, et les événements de statistiques/puissance/dégâts dans le reste du calcul).

Les callbacks tels que `basePowerCallback`, `damageCallback` ou `durationCallback` ne sont pas tous des événements `on...` du répartiteur. Certains sont appelés directement par le code qui calcule les dégâts ou gère la durée. Le futur moteur devra donc documenter les deux familles :
- événements distribués par `runEvent` / `singleEvent` ;
- callbacks spécialisés appelés directement par une méthode du simulateur.

## 6. Garde-fous et suppression des effets

Avant ou pendant l'exécution, le simulateur peut ignorer un gestionnaire lorsque son effet n'est plus valide ou est neutralisé. Les contrôles observés incluent notamment :
- le statut a été remplacé ou retiré ;
- une capacité est ignorée ou supprimée ;
- un objet ne peut pas agir en raison d'un effet de neutralisation ;
- une météo est supprimée ;
- un effet temporaire a expiré ou a été retiré par un callback précédent ;
- le Pokémon détenteur est K.-O. dans certains traitements de terrain.

Ces contrôles sont essentiels : trouver un callback ne signifie pas qu'il sera exécuté à chaque occurrence de l'événement.

## 7. Références source inspectées

Toutes les références ci-dessous correspondent au snapshot épinglé, dans `third_party/pokemon-showdown/snapshot/` :

| Sujet | Fichier | Lignes principales |
|---|---|---:|
| Tri et égalités d'événements | `sim/battle.ts` | 420–475 |
| Collecte des événements | `sim/battle.ts` | 1059–1205+ |
| Appel d'un effet précis | `sim/battle.ts` | 587–669 |
| Répartiteur global | `sim/battle.ts` | 671–954 |
| Priorités et sous-ordres | `sim/battle.ts` | 967–1033 |
| File d'actions | `sim/battle-queue.ts` | 1–35, 230–290 |
| Exécution d'une action | `sim/battle.ts` | 2735–3003 |
| Boucle de tour | `sim/battle.ts` | 3013–3032 |
| Couche extérieure d'attaque | `sim/battle-actions.ts` | 256–418 |
| Préparation/exécution attaque | `sim/battle-actions.ts` | 441–614 |
| Étapes d'impact | `sim/battle-actions.ts` | 615–754 |
| Boucle multi-coups | `sim/battle-actions.ts` | 920–1083 |
| Dégâts, effets et événements après impact | `sim/battle-actions.ts` | 1084–1195, 1245–1375 |
| Calcul des dégâts | `sim/battle-actions.ts` | 1637–1695+ |
| Événements de fin de tour | `sim/battle.ts` | 499–585, 2865–2875 |

## 8. Ce qui reste à documenter

Cette étape explique le répartiteur commun et les grands chemins d'exécution. Elle ne prétend pas avoir expliqué les 799 entrées individuellement. Les prochaines analyses fonctionnelles devront parcourir les callbacks par familles, en commençant par :
- calcul des dégâts et modifications de puissance/statistiques ;
- immunités, précision, protections et redirections ;
- statuts principaux et effets volatils ;
- capacités et objets déclenchés au début, pendant et après une action ;
- météo, terrains, écrans, hazards et conditions de côté ;
- transformations Gen9, dont Téracristallisation et type Stellaire.

Aucun moteur de combat Sunset Arise n'a été codé, exécuté ou intégré à cette étape.
