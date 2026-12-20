# Spécification fonctionnelle Gen9 — effets de côté, protections d'équipe et effets globaux

## 1. Portée et sources

Ce document complète les spécifications déjà publiées sur les conditions individuelles, les terrains, les pièges d'entrée et le cycle des tours.

Il se concentre sur les effets qui s'attachent :
- à un côté du combat (conditions d'équipe) ;
- au terrain global (pseudo-météos et effets globaux) ;
- à un emplacement précis de l'équipe (effets différés de type Vœu).

Référence fonctionnelle : Pokémon Écarlate et Violet / Gen9. Source technique : snapshot Pokémon Showdown épinglé `fffbaec21d70695badea6bdf6b6c2d2747c56954`, conservé sous `third_party/pokemon-showdown/snapshot/`.

Les pièges d'entrée Picots, Piège de Roc, Pics Toxik et Toile Gluante sont traités dans `GEN9_SWITCHING_ENTRY_HAZARDS_AND_FAINT_REPLACEMENT.md`. Les quatre terrains sont traités dans `GEN9_TERRAINS_FUNCTIONAL_SPECIFICATION.md`. Les météos sont traitées dans `GEN9_CONDITIONS_FUNCTIONAL_SPECIFICATION.md`.

Ce document est une analyse statique des sources et non une implémentation ou une simulation.

## 2. Modèle des effets

Trois portées ne doivent pas être confondues :

| Portée | Stockage fonctionnel | Exemples |
|---|---|---|
| Côté d'équipe | Condition de côté, avec durée et état propres | Protection Éclair, Mur Lumière, Vent Arrière |
| Terrain global | Pseudo-météo active sur le terrain | Distorsion, Zone Étrange, Zone Magique, Gravité |
| Emplacement | Condition attachée à une place précise de l'équipe | Vœu, Vœu Soin, Danse-Lune |

Un effet de côté persiste lorsque le Pokémon qui l'a déclenché quitte le terrain. Il prend fin à l'expiration de sa durée ou lorsqu'un effet le retire. Un effet global affecte les deux camps, sauf indication contraire dans son callback. Un effet d'emplacement peut s'activer au moment où un Pokémon occupe la place concernée.

Le système doit conserver séparément :
- l'identifiant de l'effet ;
- sa portée ;
- sa durée restante ;
- son compteur éventuel ;
- sa source ;
- ses callbacks de début, de fonctionnement, de résidu et de fin.

## 3. Écrans défensifs

### 3.1 Protection Éclair (Reflect)

- Cible : côté allié.
- Durée : 5 tours ; 8 tours si le lanceur tient Lumargile.
- Réduit les dégâts des attaques physiques reçues par les alliés.
- En combat simple, le modificateur observé est ×0,5.
- En combat double ou multi, le modificateur observé est 2732/4096, soit environ 2/3.
- Ne réduit pas les dégâts d'un coup critique.
- Ne réduit pas les dégâts d'une attaque qui ignore les écrans, notamment via Infiltration.
- L'effet est attaché au côté, pas au lanceur.

### 3.2 Mur Lumière (Light Screen)

- Cible : côté allié.
- Durée : 5 tours ; 8 avec Lumargile.
- Même logique de durée et de portée que Protection Éclair.
- Réduit les dégâts des attaques spéciales.
- En simple : ×0,5 ; en double/multi : 2732/4096.
- Les coups critiques et les attaques qui ignorent les écrans contournent la réduction.

### 3.3 Voile Aurore (Aurora Veil)

- Cible : côté allié.
- Ne peut être installé que lorsque la météo est Neige dans la référence Gen9.
- Durée : 5 tours ; 8 avec Lumargile.
- Réduit les dégâts physiques et spéciaux.
- Même distinction simple (×0,5) / double ou multi (2732/4096).
- Les coups critiques et les attaques qui ignorent les écrans contournent l'effet.
- Si Protection Éclair ou Mur Lumière couvre déjà la catégorie de dégâts concernée, Voile Aurore ne s'applique pas une seconde fois à cette catégorie.

### 3.4 Cumul et renouvellement

Les écrans ne doivent pas être empilés en multipliant leurs réductions. Voile Aurore, Protection Éclair et Mur Lumière ont des interactions de priorité propres : l'écran correspondant à la catégorie de dégâts est pris en compte, et Voile Aurore sert de protection complémentaire pour la catégorie qui n'est pas déjà couverte.

Une nouvelle tentative d'installation d'une condition déjà active suit la règle de redémarrage de cette condition ; elle ne doit pas créer une seconde instance indépendante.

## 4. Effets de soutien d'équipe

### 4.1 Vent Arrière (Tailwind)

- Cible : côté allié.
- Durée : 4 tours ; 6 tours avec l'effet de capacité Persistance présent dans le snapshot.
- Double la Vitesse des Pokémon concernés.
- Le multiplicateur est appliqué dans le calcul de Vitesse, avant la comparaison de l'ordre d'action.
- Ne modifie pas la priorité des attaques.
- Persiste après le changement du lanceur.

### 4.2 Rune Protect (Safeguard)

- Cible : côté allié.
- Durée : 5 tours ; 7 avec Persistance.
- Empêche les statuts majeurs infligés par l'adversaire et certains états volatils comme Confusion et Prélude.
- Ne bloque pas les effets auto-infligés par le Pokémon lui-même.
- Les attaques qui traversent les protections d'équipe via Infiltration peuvent contourner l'effet selon le contrôle du callback.
- Le cas de Prélude possède une exception explicite dans le callback ; ne pas le traiter comme un statut ordinaire sans vérifier sa provenance.

### 4.3 Brume (Mist)

- Cible : côté allié.
- Durée : 5 tours.
- Empêche les baisses de statistiques provoquées par l'adversaire.
- Ne protège pas contre les baisses auto-infligées.
- Les attaques qui ignorent les protections via Infiltration peuvent contourner l'effet.
- N'empêche pas les statuts majeurs : cette fonction appartient à Rune Protect, pas à Brume.

### 4.4 Chant Canon (Lucky Chant)

Le callback existe dans le snapshot mais l'attaque est marquée non standard « Past ». Il ne fait donc pas partie du contenu Gen9 retenu sans décision explicite ultérieure. Le comportement source bloque les coups critiques contre le côté protégé pendant 5 tours.

## 5. Protections d'équipe à durée d'un tour

Ces conditions sont différentes des écrans persistants. Elles s'appliquent pendant une fenêtre de combat très courte, généralement jusqu'à la fin du tour.

### 5.1 Abri (Quick Guard)

- Cible : côté allié.
- Durée : 1 tour.
- Bloque les attaques ayant une priorité positive.
- Les attaques qui contournent les protections peuvent passer.
- Les effets de priorité modifiée par des capacités sont pris en compte dans la priorité finale de l'attaque.
- N'est pas un bouclier général contre toutes les attaques.

### 5.2 Garde Large (Wide Guard)

- Cible : côté allié.
- Durée : 1 tour.
- Bloque les attaques de zone correspondant aux cibles `allAdjacent` et `allAdjacentFoes`.
- Ne bloque pas une attaque qui ne cible qu'un seul Pokémon.
- Les attaques qui contournent les protections suivent le contrôle commun de contournement.

### 5.3 Exclusions et protections historiques

- **Bouclier Royal de type Crafty Shield** : marqué non standard « Past » dans le snapshot ; exclu de la référence Gen9 retenue.
- **Prévention de type Mat Block** : marqué non standard « Past » ; exclue.
- Les protections individuelles comme Abri, Détection, Bouclier Royal, Pico-Défense et leurs variantes sont des états volatils individuels et sont spécifiées dans le document précision/protections. Elles ne doivent pas être confondues avec les conditions de côté ci-dessus.

## 6. Effets globaux du terrain

### 6.1 Distorsion (Trick Room)

- Portée : terrain global, deux côtés.
- Durée : 5 tours ; 7 avec Persistance.
- Inverse l'ordre de Vitesse entre les Pokémon de même priorité : les vitesses effectives les plus basses agissent avant les plus élevées.
- Ne renverse pas la hiérarchie de priorité des attaques.
- Les règles de départage des égalités restent nécessaires.
- Une nouvelle activation lorsque Distorsion est déjà active la désactive dans le callback observé.
- Le calcul de Vitesse et l'ordre des actions sont gérés dans le système de file d'actions, pas uniquement par le callback de l'attaque.

### 6.2 Zone Étrange (Wonder Room)

- Portée : terrain global.
- Durée : 5 tours ; 7 avec Persistance.
- Inverse l'utilisation des Défenses physique et spéciale dans le calcul des dégâts.
- Les statistiques de base ne sont pas réécrites : c'est le choix de la statistique défensive utilisée qui change.
- Les attaques qui utilisent exceptionnellement une statistique défensive comme statistique offensive ont également une adaptation explicite dans le callback.
- Une nouvelle activation lorsqu'elle est déjà active la désactive.

### 6.3 Zone Magique (Magic Room)

- Portée : terrain global.
- Durée : 5 tours ; 7 avec Persistance.
- Neutralise les effets des objets tenus pendant sa durée.
- Ne retire pas les objets de l'inventaire du Pokémon : il s'agit d'une suppression temporaire de leur fonctionnement.
- Les objets reprennent leur fonctionnement à la fin de l'effet si aucune autre règle ne les neutralise.
- Les callbacks de fin d'objet sont déclenchés lors de l'installation de Zone Magique dans le snapshot.
- Une nouvelle activation lorsqu'elle est déjà active la désactive.

### 6.4 Gravité (Gravity)

- Portée : terrain global.
- Durée : 5 tours ; 7 avec Persistance.
- Augmente la précision des attaques qui utilisent une valeur numérique selon le modificateur source 6840/4096.
- Rend les Pokémon au sol selon le système central de détermination de l'état au sol.
- Empêche l'utilisation des attaques portant le marqueur `gravity`.
- Interrompt certains états d'invulnérabilité aérienne : Vol, Rebond, Chute Libre, Lévikinésie et Magnéto-Élévation, selon les cas prévus par le callback.
- Les attaques et états interrompus peuvent être retirés de la file d'actions.
- Ne doit pas être codée comme une simple hausse de précision : son effet sur l'état au sol et les attaques interdites est essentiel.
- Une nouvelle activation lorsqu'elle est déjà active la désactive.

### 6.5 Verrouillage Féerique (Fairy Lock)

- Portée : terrain global.
- Durée : 2 tours dans le snapshot.
- Déclenche un contrôle de piégeage pour les Pokémon actifs concernés.
- N'est pas un piège d'entrée et ne pose pas de condition permanente sur un côté.
- Le système de piégeage décide ensuite si chaque Pokémon peut effectivement sortir, en appliquant ses exceptions normales.

### 6.6 Effets globaux non retenus

Les pseudo-météos suivantes apparaissent dans le snapshot mais sont marquées non standard « Past » et ne sont pas incluses dans la référence Gen9 retenue :
- Déluge Ionique (Ion Deluge) ;
- Tourniquet (Mud Sport) ;
- Voile Aqueux (Water Sport).

Elles ne doivent pas être activées simplement parce que leur callback est présent dans le dépôt source.

## 7. Combinaison des trois attaques Serment

Les attaques Serment Feu, Serment Eau et Serment Plante possèdent un mécanisme de combinaison en combat multi :

- deux alliés doivent utiliser des attaques Serment compatibles pendant le même cycle de sélection ;
- le moteur coordonne l'ordre et peut faire attendre la première attaque jusqu'à la seconde ;
- l'attaque combinée a une puissance de 150 dans le callback observé ;
- le type final, le STAB et l'effet de côté dépendent de la combinaison précise.

Effets de côté observés :
- **Serment Eau** : pendant 4 tours, les chances de déclenchement des effets secondaires des attaques du côté concerné sont doublées, sous réserve des exceptions codées ;
- **Serment Feu** : pendant 4 tours, les Pokémon non Feu du côté affecté subissent des dégâts résiduels de 1/8 des PV de base ;
- **Serment Plante** : pendant 4 tours, la Vitesse du côté affecté est multipliée par 0,25.

Les conditions de combinaison sont liées à l'ordre des actions et à la source de la seconde attaque. Ne pas les implémenter comme trois attaques indépendantes qui poseraient toujours un effet de côté.

## 8. Effets différés attachés à un emplacement

### 8.1 Vœu (Wish)

- Condition attachée à un emplacement de combat.
- Conserve la quantité de soin calculée à partir des PV max du lanceur au moment où Vœu est posé : la moitié des PV max.
- Se résout pendant la phase résiduelle prévue après le tour suivant.
- Le soin est appliqué au Pokémon qui occupe l'emplacement au moment de la résolution, pas nécessairement au lanceur initial.
- Si le Pokémon est K.-O. ou si la place n'a pas de cible valide, le soin ne se réalise pas.
- Un second Vœu sur la même place suit la règle de redémarrage et ne crée pas deux soins indépendants.

### 8.2 Vœu Soin (Healing Wish)

- Le lanceur se sacrifie après que l'effet est accepté.
- L'effet est attaché à son emplacement.
- Le prochain Pokémon qui occupe cet emplacement reçoit le soin complet et la guérison de son statut majeur selon les conditions du callback.
- La condition est ensuite retirée.

### 8.3 Danse-Lune (Lunar Dance)

- Même principe de sacrifice et d'effet différé attaché à l'emplacement.
- Le prochain Pokémon éligible reçoit le soin complet, la guérison du statut majeur et la restauration des PP de ses attaques.
- La condition est retirée après application.

### 8.4 Bénédiction Revitalisante (Revival Blessing)

Cette attaque réanime un Pokémon K.-O. dans l'équipe selon ses propres règles de sélection et de restauration. Elle n'est pas une condition persistante de côté ni un effet de terrain global. Le traitement de réanimation doit rester distinct du remplacement ordinaire après K.-O.

## 9. Durées, résidus et ordre d'expiration

Les conditions de côté ont des ordres et sous-ordres de résidu distincts. Le moteur ne doit pas les faire expirer dans un ordre arbitraire ni les décrémenter au moment de leur installation.

Principes à préserver :
1. l'effet commence après la réussite de l'attaque qui l'installe ;
2. la durée est calculée à partir du lanceur et de ses objets/capacités au moment prévu par le callback ;
3. les effets de résidu de Pokémon et les expirations de côté/terrain sont ordonnés par leurs priorités ;
4. les événements de fin sont exécutés lorsque la durée arrive à expiration ;
5. la sortie du lanceur ne retire pas une condition de côté ou globale ;
6. les conditions d'un tour ne restent pas actives au-delà de leur fenêtre.

La capacité Persistance modifie la durée de plusieurs effets explicitement prévus par leur `durationCallback`. Il ne faut pas appliquer un bonus générique à toutes les durées.

## 10. Architecture fonctionnelle à préserver

- **Gestion de portée** : séparer Pokémon, emplacement, côté et terrain global.
- **Gestion de durée** : stocker les tours restants et les ordres de résidu.
- **Résolution de dégâts** : appliquer les écrans dans le pipeline des dégâts, en respectant catégorie, critique, Infiltration et format simple/double.
- **Résolution des statistiques** : appliquer Vent Arrière et Serment Plante au calcul de Vitesse, Zone Étrange aux statistiques défensives et Distorsion à l'ordre des actions.
- **Résolution des objets** : faire vérifier Zone Magique par le système central de suppression des objets.
- **Piégeage** : faire passer Verrouillage Féerique par le contrôle commun de piégeage.
- **Effets différés** : conserver les données sur l'emplacement, pas uniquement sur le Pokémon utilisateur.
- **Journal** : annoncer début, activation, expiration et effets bloqués dans l'ordre réel.

La base centrale JSON peut décrire les attaques et leurs métadonnées, mais les callbacks complexes ne sont pas intégralement sérialisés. Les comportements doivent rester explicitement documentés avant toute implémentation.

## 11. Sources examinées

Snapshot amont : `fffbaec21d70695badea6bdf6b6c2d2747c56954`.

| Sujet | Fichier source |
|---|---|
| Écrans, protections de côté et Serments | `third_party/pokemon-showdown/snapshot/data/moves.ts` |
| Distorsion, Zone Étrange, Zone Magique, Gravité, Verrouillage Féerique | `third_party/pokemon-showdown/snapshot/data/moves.ts` |
| Durées et dispatch des événements | `third_party/pokemon-showdown/snapshot/sim/battle.ts`, `sim/field.ts`, `sim/side.ts` |
| Calcul de Vitesse et Distorsion | `third_party/pokemon-showdown/snapshot/sim/pokemon.ts` |
| Suppression des objets | `third_party/pokemon-showdown/snapshot/sim/pokemon.ts` |
| Référence des statuts, météos et terrains | `docs/battle/GEN9_CONDITIONS_FUNCTIONAL_SPECIFICATION.md`, `GEN9_TERRAINS_FUNCTIONAL_SPECIFICATION.md` |

Les entrées de `moves.ts` inspectées comprennent `reflect`, `lightscreen`, `auroraveil`, `tailwind`, `safeguard`, `mist`, `quickguard`, `wideguard`, `waterpledge`, `firepledge`, `grasspledge`, `trickroom`, `wonderroom`, `magicroom`, `gravity`, `fairylock`, `wish`, `healingwish` et `lunardance`.

## 12. Limites de l'audit

- Analyse statique du snapshot épinglé ; aucun combat n'a été simulé pour cette étape.
- Les interactions détaillées avec les capacités et objets sont décrites dans leurs documents dédiés et doivent être rapprochées lors de la future implémentation.
- Les comportements marqués non standard « Past » sont exclus, même si le callback existe.
- Les règles compétitives, formats personnalisés, clauses et bans Showdown ne sont pas des règles d'aventure.
- Les règles multi-combats sont décrites au niveau nécessaire aux effets d'équipe ; elles ne constituent pas une spécification exhaustive de tous les formats multi.

Aucun moteur de combat Sunset Arise n'a été codé, exécuté ou intégré à cette étape.
