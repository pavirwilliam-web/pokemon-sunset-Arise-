# Spécification fonctionnelle Gen9 — changements, entrées en combat et pièges de terrain

## Statut et périmètre

Cette spécification décrit les changements de Pokémon observés dans le snapshot Pokémon Showdown conservé dans Sunset Arise, révision amont épinglée `fffbaec21d70695badea6bdf6b6c2d2747c56954`.

Elle couvre :
- les changements volontaires ;
- les changements forcés et les attaques de pivot ;
- les effets de sortie et d'entrée ;
- les pièges posés sur le côté adverse ;
- la gestion des Pokémon K.-O. et les remplacements ;
- les protections contre les pièges et les méthodes de retrait.

La référence choisie pour Sunset Arise est Gen9 / Écarlate et Violet. Les mécaniques Dynamax/Gigamax et leurs pièges associés ne sont pas des mécaniques de référence du jeu. Les branches historiques de Showdown ne sont pas transposées automatiquement.

Ce document est une analyse fonctionnelle des sources. Il ne constitue ni une implémentation du moteur Sunset Arise, ni une preuve de compatibilité parfaite avec les jeux Nintendo.

## 1. Modèle de changement

Un changement remplace le Pokémon actif d'un emplacement par un Pokémon de l'équipe qui n'est pas déjà actif et qui n'est pas K.-O.

Le simulateur distingue notamment :
- `switch` : changement choisi pendant une demande normale d'action ;
- `instaswitch` : remplacement immédiat, notamment après un K.-O. ou une demande de changement forcé ;
- `runSwitch` : traitement des effets d'entrée après que le nouveau Pokémon a pris sa place ;
- `drag` : entrée imposée par un effet qui expulse le Pokémon actif.

Dans les combats à plusieurs Pokémon actifs, chaque emplacement est traité séparément. Les demandes peuvent contenir un tableau `forceSwitch` indiquant les emplacements qui doivent être remplacés.

### 1.1 Changement volontaire

Lors d'une demande normale :
1. le joueur choisit un Pokémon de réserve valide ;
2. le simulateur vérifie qu'il n'est pas K.-O., qu'il n'est pas déjà actif et qu'il n'a pas déjà été sélectionné pour un autre emplacement ;
3. il vérifie les restrictions de sortie, notamment le piégeage ;
4. l'action de changement est ajoutée à la file d'actions ;
5. l'action est exécutée lorsque son ordre arrive.

Un Pokémon piégé ne peut pas effectuer un changement volontaire ordinaire. Le champ `trapped` empêche la sélection ; `maybeTrapped` permet au système de signaler une incertitude au client sans affirmer à tort que le Pokémon est définitivement bloqué.

### 1.2 Changement forcé

Un changement forcé peut provenir :
- d'une attaque avec `forceSwitch`, par exemple Cyclone, Hurlement, Draco-Queue ou Projection ;
- d'un effet d'objet ou de capacité qui demande un remplacement ;
- d'un autre effet de combat qui pose un indicateur de changement.

Le chemin d'expulsion passe par l'événement `DragOut`. Si cet événement autorise la sortie et qu'un remplaçant est disponible, le Pokémon entrant est choisi par le système ou par la règle correspondante. Les effets de piégeage peuvent empêcher l'expulsion selon leurs conditions et le type de changement.

Un changement forcé n'est pas identique à un changement volontaire : il ne doit pas être soumis mécaniquement aux mêmes contrôles d'interface ou à la même sélection par le joueur.

### 1.3 Attaques de pivot et auto-changement

Certaines attaques demandent à leur utilisateur de sortir après leur résolution. La donnée de l'attaque peut porter `selfSwitch`. Exemples de famille : Demi-Tour, Change Éclair, Eau Revoir et autres attaques de pivot.

Le changement n'est pas déclenché simplement parce que l'attaque a été choisie : la résolution vérifie notamment que l'utilisateur est encore apte à sortir, que l'effet n'a pas été empêché et qu'un remplaçant est disponible.

Les effets de pivot peuvent avoir des variantes de transfert d'effets volatils. Le champ `selfSwitch` peut porter une valeur textuelle qui sélectionne un mode spécial de copie, utilisé notamment par Relais ou Abri de la Queue. Il ne faut donc pas réduire tous les pivots à une seule opération « remplacer le Pokémon ».

## 2. Séquence fonctionnelle d'une sortie

Pour un changement ordinaire d'un Pokémon encore vivant, la séquence source observée comprend les étapes suivantes :

1. Le Pokémon est marqué comme étant rappelé.
2. Le traitement spécial pré-sortie est exécuté si applicable.
3. L'événement `SwitchOut` est distribué.
4. Les effets de capacité et d'objet attachés au Pokémon sortant reçoivent leur fin (`End`).
5. L'action déjà choisie par ce Pokémon est annulée lorsque le changement forcé ou l'effet l'exige.
6. Les effets volatils sont effacés, sauf ceux explicitement transférés par un mécanisme spécial.
7. Le Pokémon cesse d'être actif ; l'emplacement est attribué au remplaçant.

Les effets attachés à l'équipe, au côté ou au terrain ne sont pas des effets volatils du Pokémon : ils persistent selon leur propre durée et leurs règles.

### 2.1 Effets liés à la sortie

Les familles d'effets pertinentes comprennent :
- capacités déclenchées au départ ou dont l'effet prend fin au départ ;
- objets consommés, retirés ou dont l'effet cesse ;
- soins ou récupération conditionnés par la sortie, comme Régé-Force ;
- guérison d'un statut au rappel, comme Médic Nature ;
- effets qui empêchent ou modifient un changement ;
- effets de transfert propres à certaines attaques.

La liste des hooks et leurs conditions précises restent définies par les données de capacités/objets et leurs callbacks. La présence d'un hook ne signifie pas qu'il se déclenche dans toutes les circonstances.

### 2.2 Cas particuliers

- Un Pokémon qui tombe K.-O. pendant le traitement préalable à sa sortie ne doit pas être remplacé comme s'il avait terminé un rappel normal.
- Les effets de poursuite de l'ancien système de combat sont présents dans le code historique, mais l'attaque Poursuite est non standard dans la référence Gen9 retenue ; elle ne doit pas être réintroduite dans le jeu.
- Les différences de générations antérieures visibles dans le code (notamment certaines séquences de poursuite ou d'effets de changement) ne sont pas des règles Gen9.

## 3. Entrée du nouveau Pokémon

Après l'attribution de l'emplacement :
1. le Pokémon entrant devient actif ;
2. ses compteurs d'activité et d'actions sont réinitialisés ;
3. l'état de sa capacité et de son objet est initialisé pour cette entrée ;
4. l'événement `BeforeSwitchIn` est exécuté ;
5. le changement ou l'expulsion est inscrit dans le journal du combat ;
6. l'événement de terrain `SwitchIn` est distribué ;
7. les callbacks d'entrée des Pokémon, capacités, objets, conditions de côté et effets de terrain sont résolus selon l'ordre d'événements du simulateur.

En Gen9, les pièges d'entrée décrits ci-dessous utilisent des callbacks `onSwitchIn` associés aux conditions de côté. Le chemin historique `EntryHazard` dans `switchIn` ne s'applique qu'aux générations anciennes dans le code observé.

### 3.1 Ordre et simultanéité

Lors d'entrées groupées, le simulateur rassemble les Pokémon concernés pour le traitement `SwitchIn`. Il établit d'abord un ordre de vitesse et le conserve pour les callbacks d'entrée de ce lot, avec des règles de départage des égalités.

Les callbacks de capacités et d'objets sont intégrés au même système d'événements ; leurs déclenchements ne doivent pas être codés comme une liste indépendante et arbitraire après les pièges.

Un Pokémon qui tombe K.-O. à cause d'un effet d'entrée ne doit pas continuer à agir comme s'il était vivant. La résolution des K.-O. et des demandes de remplacement est ensuite prise en charge par le cycle d'action.

## 4. Pièges de terrain Gen9

Les pièges sont des conditions attachées à un côté du combat, pas au Pokémon qui les a posés. Ils persistent donc lorsque le Pokémon poseur quitte le terrain ou tombe K.-O., jusqu'à ce qu'ils soient retirés ou que la bataille se termine.

### 4.1 Picots

- Maximum : 3 couches.
- S'appliquent uniquement aux Pokémon au sol.
- Les Grosses Bottes empêchent leur effet.
- Dégâts à l'entrée :
  - 1 couche : 1/8 des PV max ;
  - 2 couches : 1/6 des PV max ;
  - 3 couches : 1/4 des PV max.
- Le calcul est basé sur les PV maximum du Pokémon entrant.

Le contrôle « au sol » est dynamique : il dépend des propriétés du Pokémon et des effets actifs. Il ne faut pas le remplacer par une simple vérification de son type.

### 4.2 Piège de Roc

- Une seule condition est posée sur le côté.
- S'applique à tout Pokémon entrant, qu'il soit au sol ou non.
- Les Grosses Bottes empêchent les dégâts.
- Les dégâts sont calculés à partir de l'efficacité du type Roche contre le type ou les types du Pokémon entrant : base 1/8 des PV max, multipliée par le facteur d'efficacité de type correspondant.

Les immunités et résistances de type Roche réduisent donc les dégâts ; les faiblesses les augmentent. Le calcul utilise le système d'efficacité de type, et non une valeur fixe identique pour tous les Pokémon.

### 4.3 Pics Toxik

- Maximum : 2 couches.
- Ne touchent que les Pokémon au sol.
- Les Grosses Bottes empêchent leur effet.
- 1 couche : empoisonnement normal.
- 2 couches : empoisonnement grave.
- Un Pokémon de type Poison au sol absorbe les Pics Toxik à son entrée et retire cette condition du côté concerné.
- Un Pokémon de type Acier ne reçoit pas le statut.
- Un Pokémon non affectable par le statut ne doit pas être empoisonné ; la tentative de statut suit les règles générales de statut.

L'absorption par un Pokémon Poison est une modification persistante du côté : elle retire les Pics Toxik pour les entrées ultérieures.

### 4.4 Toile Gluante

- Une seule condition est posée sur le côté.
- Ne touche que les Pokémon au sol.
- Les Grosses Bottes empêchent son effet.
- À l'entrée, baisse la Vitesse d'un niveau.
- La baisse est appliquée par le système normal de modifications de statistiques : les immunités, protections et capacités qui empêchent ou modifient les baisses restent applicables.

### 4.5 Grosses Bottes et état « au sol »

Les Grosses Bottes empêchent les effets des quatre pièges standards, y compris les dégâts du Piège de Roc et les statuts/baisses provoqués par les autres pièges.

Le contrôle « au sol » concerne Picots, Pics Toxik et Toile Gluante, mais pas Piège de Roc. Il doit tenir compte des effets qui modifient l'état au sol, par exemple les capacités d'immunité au sol, les effets de lévitation, les objets et les effets temporaires qui rendent un Pokémon au sol ou non.

Ne pas appliquer un test au sol aux quatre pièges indistinctement.

## 5. Retrait et déplacement des pièges

Les sources Gen9 présentent plusieurs méthodes distinctes :

### 5.1 Tour Rapide

Après avoir touché sa cible, Tour Rapide peut retirer du côté de son utilisateur :
- Picots ;
- Pics Toxik ;
- Piège de Roc ;
- Toile Gluante.

Il retire également certaines entraves personnelles prévues par son callback, comme Vampigraine et le piégeage partiel. La hausse de Vitesse est un effet secondaire séparé.

Le retrait dépend de la réussite de l'attaque et de ses conditions ; il ne doit pas être appliqué lorsque l'effet correspondant est supprimé par une règle spéciale telle que Sans Limite dans le callback observé.

### 5.2 Mort'Ailes

Après avoir touché, Mort'Ailes retire les mêmes quatre pièges du côté de son utilisateur, ainsi que les entraves personnelles explicitement gérées par son callback. Son empoisonnement secondaire de l'adversaire est un effet distinct.

### 5.3 Anti-Brume

Anti-Brume retire les pièges des deux côtés, ainsi que plusieurs conditions de côté défensives, et efface le terrain. Son effet dépend de la réussite de l'attaque et des contrôles prévus par son callback.

Il faut respecter la distinction entre :
- conditions de côté retirées sur le côté ciblé ;
- conditions de côté retirées sur le côté de l'utilisateur ;
- terrain global effacé.

### 5.4 Nettoyage

Nettoyage retire les quatre pièges standards des deux côtés et peut également supprimer les substituts actifs. Ses boosts personnels sont un effet distinct de l'opération de nettoyage.

### 5.5 Changement de Cour

Changement de Cour déplace un ensemble défini de conditions de côté entre les deux camps au lieu de les supprimer. Les pièges font partie de la liste transférée. Les conditions qui ne figurent pas dans cette liste ne doivent pas être déplacées par extrapolation.

### 5.6 Autres conditions

Les sources contiennent aussi des conditions Gigamax telles que G-Max Steelsurge. Elles sont hors du périmètre de référence Gen9 de Sunset Arise, car le jeu retient les mécaniques Gen9 Écarlate/Violet et exclut Dynamax/Gigamax.

## 6. K.-O. et remplacement

Le K.-O. et le changement sont deux états distincts :
- le K.-O. est d'abord enregistré dans la file des K.-O. ;
- les événements de pré-K.-O. et de K.-O. sont résolus ;
- le Pokémon est marqué comme K.-O., ses effets personnels prennent fin et ses effets volatils sont nettoyés ;
- si un Pokémon de réserve valide existe, l'emplacement reçoit une demande de remplacement ;
- le joueur choisit le remplaçant selon les règles du combat ;
- l'entrée du remplaçant déclenche ensuite les effets `SwitchIn`, y compris les pièges.

Le système ne doit pas confondre « PV à zéro » et « K.-O. complètement résolu » : le simulateur utilise une file de K.-O. afin de traiter les événements et les vérifications de victoire dans un ordre contrôlé.

### 6.1 Remplacements simultanés

Dans les combats avec plusieurs emplacements, plusieurs Pokémon peuvent tomber K.-O. pendant une même séquence. Les demandes de remplacement doivent être calculées par emplacement et par côté, sans permettre de sélectionner le même remplaçant deux fois.

La victoire ne doit être vérifiée qu'aux points prévus par le cycle de combat : des remplacements simultanés peuvent devoir être traités comme un lot avant de conclure.

### 6.2 Plus aucun remplaçant

Si un côté n'a plus de Pokémon apte à entrer, aucun remplacement ne peut être demandé pour lui. La vérification de fin de combat décide alors de l'issue selon les règles du mode de combat.

## 7. Effets d'entrée autres que les pièges

Le système `SwitchIn` sert aussi à déclencher des effets qui ne sont pas des pièges :
- capacités d'entrée comme Intimidation ;
- capacités qui établissent ou modifient la météo ou le terrain ;
- capacités de révélation ou de modification d'information ;
- objets dont le callback intervient à l'entrée ;
- effets de côté ou d'emplacement ;
- effets différés placés sur un emplacement, comme Vœu Soin et Danse-Lune, qui possèdent leur propre callback d'entrée.

Ces effets ne doivent pas être codés dans le traitement des pièges. Ils doivent être distribués par le système général d'événements et conserver leur ordre, leurs priorités et leurs conditions.

## 8. Architecture fonctionnelle recommandée pour Sunset Arise

Sans choisir ici une architecture de code définitive, les responsabilités à préserver sont :

1. **Validation de choix** : vérifier les remplaçants, le piégeage et les emplacements disponibles.
2. **Sortie** : déclencher les effets de sortie et terminer les effets attachés au Pokémon.
3. **Remplacement d'emplacement** : mettre à jour l'équipe et l'état actif sans perdre les conditions de côté.
4. **Préparation d'entrée** : initialiser les états de capacité et d'objet.
5. **Événement d'entrée** : distribuer un événement commun ordonné aux effets pertinents.
6. **Pièges** : appliquer chaque condition de côté via son propre callback.
7. **Résolution des K.-O.** : mettre à jour la file de K.-O., la disponibilité des remplaçants et l'état de victoire.
8. **Journal de combat** : afficher les messages de rappel, d'entrée, de dégâts de piège, de statut et de remplacement dans l'ordre réel.

Les données statiques de la base centrale peuvent décrire les identifiants et paramètres des attaques, capacités, objets et conditions. Les callbacks complexes et l'orchestration restent des comportements à spécifier séparément ; ils ne sont pas sérialisés intégralement dans le JSON central.

## 9. Références source inspectées

Snapshot : `third_party/pokemon-showdown/snapshot/`, commit amont `fffbaec21d70695badea6bdf6b6c2d2747c56954`.

| Sujet | Fichier | Lignes principales |
|---|---|---:|
| Sortie, entrée et changement | `sim/battle-actions.ts` | 45–235 |
| Pivots et changements forcés | `sim/battle-actions.ts` | 1340–1430 |
| Actions `switch`, `instaswitch`, `runSwitch` | `sim/battle.ts` | 2735–2990 |
| Demande de remplacement | `sim/battle.ts` | 1402–1465 |
| Pokémon pouvant entrer | `sim/battle.ts` | 1590–1610 |
| Résolution des K.-O. | `sim/battle.ts` | 2550–2650 |
| Validation du changement et du piégeage | `sim/side.ts` | 900–1020 |
| Picots | `data/moves.ts` | entrée `spikes` |
| Pics Toxik | `data/moves.ts` | entrée `toxicspikes` |
| Piège de Roc | `data/moves.ts` | entrée `stealthrock` |
| Toile Gluante | `data/moves.ts` | entrée `stickyweb` |
| Anti-Brume, Tour Rapide, Mort'Ailes, Nettoyage, Changement de Cour | `data/moves.ts` | callbacks des attaques correspondantes |

Les numéros de lignes des données d'attaques sont ceux du snapshot consulté ; les entrées peuvent être déplacées dans d'autres versions.

## 10. Limites de l'audit

- Analyse statique des sources du snapshot épinglé ; aucun combat n'a été simulé pendant cette étape.
- Les détails de chaque capacité et objet restent dans leurs spécifications dédiées et leurs callbacks.
- Les formats Showdown, règles compétitives, clauses, bans et tiers ne sont pas les règles de l'aventure Sunset Arise.
- Les modes multi-combats et les cas de formats personnalisés peuvent ajouter des contraintes non décrites ici.
- Les comportements Dynamax/Gigamax et les conditions non standard sont exclus du périmètre de gameplay Gen9 retenu.

Aucun moteur de combat Sunset Arise n'a été codé, exécuté ou intégré à cette étape.
