# Analyse fonctionnelle — statuts majeurs et effets volatils Gen9

## 1. Périmètre et sources

Cette documentation approfondit les statuts et effets temporaires du système de combat Gen9 choisi pour Pokémon Sunset Arise.

Source principale : snapshot Pokémon Showdown conservé dans le dépôt, révision amont épinglée `fffbaec21d70695badea6bdf6b6c2d2747c56954`.

Fichiers étudiés :
- `third_party/pokemon-showdown/snapshot/data/conditions.ts`
- `third_party/pokemon-showdown/snapshot/data/moves.ts`
- `third_party/pokemon-showdown/snapshot/sim/pokemon.ts`
- `third_party/pokemon-showdown/snapshot/sim/battle-actions.ts`

Ce document complète `docs/battle/GEN9_BATTLE_MECHANICS_REFERENCE.md` et `docs/battle/GEN9_ACCURACY_IMMUNITIES_PROTECT_REDIRECTION.md`.

Il s'agit d'une spécification issue d'une implémentation de référence, pas d'une reproduction certifiée du moteur Nintendo. Les effets marqués non standards ou historiques dans le snapshot doivent être filtrés avant de devenir du contenu jouable.

## 2. Deux familles de conditions

### Statuts majeurs

Un Pokémon ne peut avoir qu'un statut majeur à la fois. Dans le modèle du simulateur, il est stocké dans `pokemon.status` et possède un état associé dans `pokemon.statusState`.

Statuts majeurs documentés ici :
- brûlure (`brn`) ;
- paralysie (`par`) ;
- sommeil (`slp`) ;
- gel (`frz`) ;
- poison (`psn`) ;
- poison grave (`tox`).

L'application passe par `Pokemon.setStatus`. Le code vérifie notamment les PV, l'activité du Pokémon, l'existence d'un statut déjà présent, les immunités naturelles, les événements d'immunité et les événements `SetStatus`.

### Effets volatils

Un effet volatil est enregistré dans `pokemon.volatiles`. Il peut :
- durer un ou plusieurs tours ;
- bloquer ou modifier une action ;
- changer la précision, les dégâts ou les statistiques ;
- appliquer des dégâts ou des soins à la fin du tour ;
- immobiliser ou contraindre le Pokémon ;
- être lié à un autre Pokémon ou à un emplacement.

Plusieurs effets volatils peuvent coexister si leurs règles respectives l'autorisent. Ils ne remplacent pas le statut majeur.

L'ajout passe par `Pokemon.addVolatile`, qui vérifie les PV, les immunités, l'événement `TryAddVolatile` et les callbacks de démarrage. Si l'effet est déjà présent, son callback `Restart` peut soit le renouveler, soit refuser le renouvellement.

## 3. Statuts majeurs : règles précises

| Statut | Déclenchement principal | Effet en combat | Fin / particularités |
|---|---|---|---|
| Brûlure | Application d'un statut brûlure valide | Dégâts résiduels de 1/16 des PV max ; réduction des dégâts physiques selon le calcul Gen9 | Guérie par les effets de soin du statut, remplacement ou immunités appropriées |
| Paralysie | Application d'un statut paralysie valide | Vitesse divisée par 2 ; 25 % de chance de ne pas pouvoir agir à la tentative d'action | Pied Véloce empêche la réduction de Vitesse dans le callback observé, sans retirer la paralysie |
| Sommeil | Application d'un statut sommeil valide | Empêche normalement d'agir pendant 1 à 3 tentatives d'action | Réveil automatique après le compteur ; certains mouvements autorisés pendant le sommeil peuvent être utilisés |
| Gel | Application d'un statut gel valide | À chaque tentative d'action, 20 % de chance de dégeler ; sinon l'action est empêchée | Attaque avec drapeau `defrost`, attaque Feu qui inflige des dégâts, effet de dégel ou tirage de réveil |
| Poison | Application d'un statut poison valide | Dégâts résiduels de 1/8 des PV max | Guérison ou remplacement du statut |
| Poison grave | Application d'un statut poison grave valide | Dégâts résiduels croissants, par paliers de 1/16 des PV max | Le compteur de gravité est remis à zéro à la sortie du terrain dans ce snapshot |

Les dégâts résiduels sont calculés à partir des PV maximum de base (`baseMaxhp`) dans les callbacks étudiés. Les fonctions de dégâts du moteur appliquent ensuite leurs règles de troncature et de minimum.

### 3.1 Brûlure

- Le callback résiduel est ordonné à 10.
- À cette étape, le statut inflige `baseMaxhp / 16`.
- La réduction de dégâts physiques n'est pas dans le callback résiduel : elle est gérée directement dans la fonction de dégâts du simulateur.
- La réduction n'est donc pas un multiplicateur appliqué à toutes les catégories d'attaques.

### 3.2 Paralysie

- La modification de Vitesse s'exécute à une priorité basse afin de tenir compte des autres modifications de statistiques avant de diviser la valeur finale par deux.
- Pied Véloce (`Quick Feet`) désactive cette réduction dans le callback.
- Avant l'action, le code effectue un tirage de 1 chance sur 4.
- En cas d'échec, le Pokémon reçoit l'événement `cant` et l'action est interrompue.

### 3.3 Sommeil

- Le compteur initial est tiré aléatoirement dans la plage interne 2 à 4.
- Le compteur est décrémenté avant l'action.
- Si le compteur atteint zéro, le statut est guéri et le Pokémon peut agir.
- Sinon, l'action est empêchée, sauf si l'attaque utilisée possède `sleepUsable`.
- Matinal (`Early Bird`) décrémente une fois supplémentaire le compteur avant la vérification normale : le sommeil prend donc fin plus rapidement.
- L'application du sommeil retire l'effet volatil Cauchemar.

La durée annoncée « 1 à 3 tours » correspond aux tentatives d'action effectivement empêchées, pas à la valeur brute du compteur.

### 3.4 Gel

- À chaque tentative d'action, le Pokémon a 1 chance sur 5 de dégeler spontanément.
- Une attaque avec le drapeau `defrost` peut permettre d'agir et de retirer le gel selon le callback de modification du mouvement.
- Une attaque Feu infligeant des dégâts guérit également le gel après le coup.
- Les mouvements qui indiquent explicitement `thawsTarget` peuvent guérir leur cible.
- Le soleil empêche l'application du gel via le callback d'immunité observé.

### 3.5 Poison grave

- Le palier est initialisé à zéro à l'application.
- À chaque phase résiduelle, le palier augmente jusqu'à 15.
- Les dégâts sont calculés avec un multiplicateur de palier appliqué à une base de 1/16 des PV max.
- Le palier est réinitialisé à zéro lors du changement de Pokémon dans le snapshot.
- Il ne faut pas confondre poison normal et poison grave : leurs dégâts résiduels et leur progression sont différents.

## 4. Effets volatils qui modifient l'action

| Effet | Durée / renouvellement | Conséquence |
|---|---|---|
| Confusion | Compteur aléatoire correspondant à 1–4 tentatives d'action effectives | 33 % de chance de s'infliger des dégâts ; sinon l'action continue |
| Apeurement | Un tour / une tentative d'action | Empêche d'agir si l'effet est encore présent au contrôle préalable |
| Provoc | 3 tours, ajustement si la cible a déjà joué ce tour | Désactive les attaques de statut |
| Encore | 3 tours, avec ajustement selon la file d'actions | Force la répétition d'une attaque admissible récemment utilisée |
| Entrave | 5 tours dans le cas standard | Désactive la dernière attaque admissible de la cible |
| Attraction | Tant que l'effet est actif | 50 % de chance d'empêcher l'action ; exige une compatibilité de genre dans ce snapshot |
| Bâillement | 2 tours | À la fin de l'effet, tente d'appliquer le sommeil si la cible est toujours valide |
| Requiem | Décompte de 3 à 0 | Met K.O. les Pokémon affectés lorsque le compte arrive à zéro, sous réserve des règles de sortie et d'immunité |
| Recharge obligatoire | Une action de recharge | Empêche l'action suivante et retire l'effet |
| Verrouillage d'attaque | Durée variable selon l'attaque | Force la poursuite d'une attaque comme Mania ou Danse-Fleur ; peut conduire à la confusion à la fin |

### Confusion

- Le compteur interne est tiré dans une plage qui produit 1 à 4 tentatives d'action effectives.
- Il est décrémenté avant le tirage d'auto-blessure.
- Si le compteur atteint zéro, la confusion est retirée et l'action peut continuer.
- Sinon, le simulateur effectue un tirage de 33 sur 100.
- En cas d'auto-blessure, le calcul est effectué comme une attaque physique de puissance de référence 40, puis l'action normale est interrompue.

La valeur observée dans le code est exactement 33 %, pas une fraction mathématique exacte de 1/3.

### Apeurement

- L'effet a une durée de 1.
- Il est vérifié avant l'action.
- S'il est encore actif, le Pokémon ne peut pas agir.
- Il dépend donc de l'ordre de Vitesse et de priorité : si la cible a déjà agi, l'apeurement ne peut plus annuler rétroactivement son action.

### Provoc

- Durée standard de 3 tours.
- Désactive les mouvements de catégorie Statut.
- Le callback vérifie aussi le mouvement choisi juste avant son exécution.
- Les mouvements de statut ne sont donc pas seulement masqués dans l'interface : le contrôle d'action empêche aussi leur utilisation.

### Encore

- Durée standard de 3 tours.
- Enregistre la dernière attaque utilisée par la cible.
- L'effet échoue si la cible n'a pas d'attaque admissible, si l'attaque n'a plus de PP ou si elle appartient à une catégorie exclue.
- Le callback `OverrideAction` remplace le choix d'action par l'attaque enregistrée.
- Certaines attaques spéciales ou états comme Dynamax sont explicitement filtrés dans ce snapshot ; Dynamax lui-même n'est pas une mécanique à activer dans le jeu d'aventure Gen9.

### Entrave

- Durée standard de 5 tours.
- Enregistre l'attaque précédente de la cible.
- Refuse l'application si aucune attaque admissible n'a été utilisée.
- L'attaque est désactivée et son utilisation est refusée pendant l'effet.

### Attraction

- Ne fonctionne que si les genres de la cible et de la source sont opposés et compatibles dans le code.
- L'effet est refusé si le contrôle événementiel `Attract` échoue.
- L'effet peut être interrompu lorsque la source quitte le terrain.
- Les règles de compatibilité de genre sont une limite du modèle de données de ce snapshot ; elles ne doivent pas être transformées en règle narrative universelle.

### Bâillement

- Pose un effet volatil de durée 2.
- À la fin de sa durée, tente d'appliquer le sommeil à la cible.
- L'effet échoue dès le départ si la cible possède déjà un statut majeur ou est immunisée contre le sommeil.
- Le sommeil n'est donc pas appliqué immédiatement au moment où Bâillement touche.

### Requiem

- L'effet de côté est appliqué aux Pokémon actifs valides.
- Le compte commence à 3 et diminue pendant les phases résiduelles.
- À zéro, le Pokémon est mis K.O. par le callback de fin.
- Les Pokémon immunisés à l'effet ou sortis du terrain ne doivent pas être traités comme s'ils avaient simplement subi des dégâts ordinaires.

## 5. Effets volatils qui changent les PV ou la survie

| Effet | Déclenchement | Effet |
|---|---|---|
| Vampigraine | Attaque valide contre une cible non immunisée | Retire 1/8 des PV max à chaque phase résiduelle et soigne le Pokémon source de la quantité effectivement retirée |
| Clonage | Dépense initiale de 1/4 des PV max | Crée un substitut avec ses propres PV ; bloque certains effets et dégâts |
| Enracinement | Activation sur soi | Soigne 1/16 des PV max par phase résiduelle ; empêche le retrait forcé et rend le Pokémon au sol |
| Anneau Hydro | Activation sur soi | Soigne 1/16 des PV max par phase résiduelle |
| Ligotage / emprisonnement partiel | Attaque de liaison réussie | Dégâts résiduels pendant une durée variable et empêche normalement le changement volontaire |
| Malédiction (utilisateur Spectre) | Application sur la cible | Retire 1/4 des PV max de la cible à chaque phase résiduelle |
| Malédiction (utilisateur non Spectre) | Utilisation sur soi | Applique ses propres modifications de statistiques ; ce n'est pas le même effet volatil que la version Spectre |

### Vampigraine

- Les Pokémon Plante sont immunisés dans le callback `onTryImmunity`.
- Les dégâts résiduels sont basés sur 1/8 des PV max.
- Le soin de la source est égal aux dégâts réellement retirés.
- La source est retrouvée via son emplacement enregistré ; si elle n'est plus valide, aucun soin ne peut être attribué.
- La logique dépend de la source et du slot : ne pas remplacer cela par un simple soin automatique au lanceur actuel.

### Clonage

- La création coûte 1/4 des PV max.
- Le substitut reçoit un compteur de PV propre, initialisé à 1/4 des PV max.
- L'effet bloque certains effets ciblés et absorbe les dégâts jusqu'à épuisement de ses PV.
- Les attaques et effets qui portent `bypasssub` ou des règles dédiées peuvent passer outre.
- Les dégâts dirigés vers le substitut ne doivent pas être confondus avec les dégâts directs au Pokémon.

### Enracinement et Anneau Hydro

- Les deux effets sont persistants tant qu'ils ne sont pas retirés.
- Enracinement soigne 1/16 des PV max par phase résiduelle, empêche le retrait forcé et rend le Pokémon au sol.
- Anneau Hydro soigne également 1/16 des PV max par phase résiduelle, sans appliquer l'ancrage d'Enracinement.

### Ligotage

- La durée standard est de 5 tours ; le callback tire une durée aléatoire dans une plage pouvant produire jusqu'à 6 tours.
- Griffe Rasoir peut étendre la durée à 8 tours.
- Bandeau Étreinte change le diviseur des dégâts résiduels de 1/8 à 1/6.
- Les dégâts résiduels sont appliqués à chaque phase résiduelle.
- L'effet peut prendre fin si la source n'est plus active ou a été mise K.O., sous réserve des exceptions codées pour certaines attaques Dynamax historiques.

### Malédiction

- La version Spectre pose un effet sur la cible et inflige 1/4 des PV max à chaque phase résiduelle.
- La version non Spectre ne pose pas cet effet : elle réduit la Vitesse de l'utilisateur et augmente son Attaque et sa Défense.
- La branche est choisie selon le type Spectre de l'utilisateur au moment de l'utilisation.

## 6. Effets volatils de contrôle et de contraintes supplémentaires

| Effet | Durée observée | Conséquence |
|---|---:|---|
| Magnéto-Élévation | 5 tours | Rend le Pokémon immunisé aux attaques Sol selon le contrôle d'immunité |
| Télékinésie | 3 tours | Rend la cible plus facile à toucher et la soustrait au statut au sol ; effet marqué non standard dans le snapshot |
| Anti-Air | Persiste jusqu'au retrait | Met la cible au sol |
| Gravité | Effet de terrain à durée propre | Force les Pokémon à être au sol et interdit certains mouvements aériens |
| Verrouillage par objet Choix | Tant que les conditions de l'objet sont réunies | Empêche de choisir une autre attaque que celle enregistrée |
| Interdiction de soin | 5 tours dans le snapshot, mais marquée non standard | Désactive les mouvements de soin |
| Interdiction d'objet | 5 tours dans le snapshot, mais marquée non standard | Empêche l'utilisation des objets tenus |
| Coup Bas de gorge (Throat Chop) | 2 tours | Empêche l'utilisation des attaques sonores |
| Laser Focus | 2 tours, renouvelable | Garantit un coup critique lors de la prochaine attaque admissible selon le callback |
| Énergie Focalisée | Tant que l'effet reste actif | Augmente le rang de coup critique |

Cette table est un inventaire de comportements techniques observés, pas une décision de contenu. Les effets marqués `isNonstandard: Past` ou autrement exclus dans le snapshot ne doivent pas être réintroduits automatiquement dans Sunset Arise.

## 7. Effets de verrouillage et de préparation

### Verrouillage d'attaque

Les attaques comme Mania et Danse-Fleur appliquent `lockedmove` :
- l'attaque est enregistrée ;
- le Pokémon est forcé de la poursuivre ;
- la durée effective est déterminée par un compteur ;
- à la fin du verrouillage, le code peut appliquer la confusion ;
- si le Pokémon s'endort, le verrouillage est retiré dans le callback résiduel.

### Attaques en deux tours

`twoturnmove` est un état technique commun à des attaques en deux tours :
- il mémorise l'attaque et la cible initiale ;
- il conserve l'emplacement de cible avant certaines redirections ;
- il prépare les effets associés à la première phase ;
- il verrouille l'attaque à la phase suivante ;
- il est retiré si le mouvement est annulé.

L'état de charge et l'état d'invulnérabilité sont liés, mais ne sont pas interchangeables : une attaque en deux tours ne doit pas être supposée invulnérable sans consulter ses propres callbacks.

### Recharge obligatoire

- L'effet `mustrecharge` empêche l'action suivante.
- Il est retiré au moment où la recharge est consommée.
- L'action de recharge n'est pas une attaque ordinaire.
- La file d'actions doit conserver cette action forcée au lieu de laisser choisir un mouvement libre.

## 8. Durées, phases résiduelles et ordre

Les effets n'expirent pas tous au même moment :
- certains sont vérifiés avant l'action ;
- d'autres se terminent pendant la phase résiduelle ;
- d'autres déclenchent leurs dégâts ou soins pendant cette phase ;
- les effets de côté et de terrain ont leurs propres événements.

Les propriétés importantes sont :
- `duration` : durée configurée ;
- `durationCallback` : durée calculée lors de l'application ;
- `onBeforeMovePriority` : ordre des contrôles avant action ;
- `onResidualOrder` : ordre des effets résiduels ;
- `onEnd` : conséquences au retrait de l'effet ;
- `onRestart` : renouvellement éventuel si l'effet est déjà présent.

L'ordre résiduel est significatif. Par exemple, Anneau Hydro, Enracinement, Vampigraine, poison, poison grave, brûlure et Ligotage ont des ordres explicites différents. Il ne faut pas regrouper tous les effets en une seule opération de dégâts/soins sans conserver leurs priorités et leur ordre.

## 9. Changement de Pokémon et conservation des conditions

Le code `Pokemon.clearVolatile` remet à zéro :
- les rangs de statistiques et d'esquive/précision ;
- les attaques temporairement modifiées ;
- les effets volatils ;
- plusieurs informations temporaires relatives au tour et aux attaques.

Le statut majeur est stocké séparément dans `pokemon.status` et n'est pas supprimé par ce nettoyage générique des effets volatils. Un Pokémon conserve donc normalement brûlure, paralysie, sommeil, gel ou poison lorsqu'il sort du terrain, sauf effet spécial de guérison ou règle de capacité.

Exception importante : le poison grave réinitialise son palier de dégâts à la sortie du terrain dans le callback `onSwitchIn`.

Les effets liés entre Pokémon doivent être retirés proprement par `removeLinkedVolatiles`, afin de ne pas laisser une liaison orpheline.

## 10. Règles de données à conserver dans la future base Sunset Arise

Chaque statut ou effet volatil doit disposer au minimum des champs conceptuels suivants :

- identifiant stable ;
- nom anglais de référence et nom français ;
- famille : statut majeur, volatil Pokémon, condition de côté, condition de terrain ou état interne ;
- conditions d'application ;
- immunités et exceptions ;
- événement de démarrage ;
- durée fixe ou fonction de durée ;
- événement avant action et priorité ;
- événement résiduel et ordre ;
- effets sur PV, statistiques, précision, choix d'attaque, capacité à agir ou changement de Pokémon ;
- événement de fin et effets de nettoyage ;
- règles de persistance lors d'un changement de Pokémon ;
- source et références de code ;
- statut Gen9 : applicable, non standard, historique ou interne ;
- niveau de vérification.

Les callbacks ne doivent pas être réduits à un simple texte descriptif si leur ordre ou leur valeur de retour modifie le déroulement du combat.

## 11. Références de code inspectées

Chemins relatifs à `third_party/pokemon-showdown/snapshot/` :

| Sujet | Fichier | Repères |
|---|---|---:|
| Statuts majeurs et confusion | `data/conditions.ts` | 1–197 |
| Apeurement et ligotage | `data/conditions.ts` | 198–252 |
| Verrouillage et recharge | `data/conditions.ts` | 253–378 |
| Démarrage, durée et effets météo | `data/conditions.ts` | 478–755 |
| Ajout d'un statut majeur | `sim/pokemon.ts` | 1692–1773 |
| Nettoyage des effets volatils | `sim/pokemon.ts` | 1530–1583 |
| Ajout d'un effet volatil | `sim/pokemon.ts` | 1992–2049 |
| Retrait d'un effet volatil | `sim/pokemon.ts` | 2058–2081 |
| Vampigraine | `data/moves.ts` | 10209–10240 |
| Enracinement | `data/moves.ts` | 9614–9645 |
| Anneau Hydro | `data/moves.ts` | 466–489 |
| Provoc | `data/moves.ts` | 18981 et suivantes |
| Encore | `data/moves.ts` | 4730 et suivantes |
| Entrave | `data/moves.ts` | 3651 et suivantes |
| Bâillement | `data/moves.ts` | 21144–21175 |
| Requiem | `data/moves.ts` | 13238 et suivantes |
| Clonage | `data/moves.ts` | 18311 et suivantes |
| Malédiction | `data/moves.ts` | 3269 et suivantes |
| Magnéto-Élévation | `data/moves.ts` | 10860–10891 |
| Interdiction de soin | `data/moves.ts` | 8279 et suivantes |
| Interdiction d'objet | `data/moves.ts` | 4685–4712 |
| Coup Bas de gorge | `data/moves.ts` | 19396–19427 |
| Laser Focus | `data/moves.ts` | 10019–10050 |

## 12. Limites de l'audit

- Les exemples sont fondés sur les callbacks inspectés ; ce document n'est pas une extraction exhaustive de chaque effet volatil de toutes les attaques.
- Certains effets du fichier sont explicitement historiques ou non standards ; ils sont signalés et ne doivent pas être automatiquement ajoutés au contenu jouable.
- Les interactions avec toutes les capacités, tous les objets, toutes les formes et tous les mouvements ne sont pas encore testées exhaustivement.
- Aucune exécution de combat ni aucun test du futur moteur Sunset Arise n'a été réalisé dans cette étape.
- Aucun moteur de combat Sunset Arise n'a été codé ou intégré.
