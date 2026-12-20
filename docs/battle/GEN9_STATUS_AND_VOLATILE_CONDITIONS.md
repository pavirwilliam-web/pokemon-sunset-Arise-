# Statuts et états volatils — spécification détaillée Gen 9

## Statut du document

Référence fonctionnelle pour Pokémon Sunset Arise, fondée sur le snapshot Pokémon Showdown conservé dans le dépôt, révision amont `fffbaec21d70695badea6bdf6b6c2d2747c56954` (licence MIT). Le document complète `GEN9_BATTLE_MECHANICS_REFERENCE.md` et `GEN9_EVENT_DISPATCH_AND_TURN_FLOW.md`.

Ce document analyse les règles et les callbacks du simulateur de référence. Il ne constitue ni une implémentation de Sunset Arise, ni une validation officielle du moteur Nintendo. Les effets compétitifs propres à un format Showdown ne deviennent pas automatiquement des règles de l'aventure.

## 1. Modèle d'état à retenir

Le jeu doit séparer au minimum quatre catégories, car leur durée de vie et leur propriétaire ne sont pas les mêmes :

1. **Statut non volatil (status)** : un seul statut principal à la fois sur un Pokémon. Il persiste normalement lors d'un changement de Pokémon.
2. **État volatil du Pokémon (volatile condition)** : plusieurs effets peuvent coexister. La plupart disparaissent quand le Pokémon quitte le terrain, mais chaque effet doit définir ses exceptions.
3. **Condition de côté (side condition)** : effet appliqué à un camp ou à ses emplacements, par exemple les protections collectives et certains pièges.
4. **Condition du terrain (field condition)** : effet global, par exemple météo ou terrain.

Il ne faut pas représenter tous ces états par un simple champ « statut » ou un compteur de tours universel. Chaque condition possède son propre état, ses événements, son ordre de résolution, ses conditions de retrait et parfois une source.

### Données minimales par condition

- identifiant stable, catégorie et cible/propriétaire ;
- source (Pokémon, attaque, capacité ou objet) lorsque nécessaire ;
- instant de début et durée/compteur, si l'effet est limité ;
- événement(s) déclencheur(s) et priorité(s) ;
- effet mécanique et éventuel effet de dégâts/soin ;
- règles de renouvellement ou de remplacement ;
- conditions de retrait, de changement de Pokémon et de K.-O. ;
- interactions et exceptions ;
- état sérialisable pour sauvegarde/reprise du combat.

La durée ne doit pas être déduite uniquement de la valeur affichée : certains compteurs sont décrémentés au moment de l'action, d'autres à la fin du tour.

## 2. Statuts non volatils

Un Pokémon ne peut normalement porter qu'un seul statut principal parmi brûlure, paralysie, sommeil, gel, poison et empoisonnement grave. Une nouvelle tentative d'infliger un statut doit passer par une vérification commune : type, capacité, objet, terrain, météo, état actuel, source de l'effet et immunités particulières.

| ID de référence | Statut | Règle Gen 9 observée |
|---|---|---|
| `brn` | Brûlure | Dégâts résiduels de 1/16 des PV max à la fin du tour. Réduit normalement de moitié les dégâts physiques infligés par le Pokémon brûlé. |
| `par` | Paralysie | Réduit normalement la Vitesse à 50 % après les autres modificateurs de Vitesse ; 1/4 de chance d'être incapable d'agir à la tentative d'action. Pied Véloce modifie le calcul de Vitesse. |
| `slp` | Sommeil | Le compteur est tiré à l'application. Le Pokémon perd normalement de 1 à 3 tentatives d'action ; il se réveille au contrôle où le compteur atteint zéro et peut alors agir. Early Bird accélère le décompte. |
| `frz` | Gel | À chaque tentative d'action, 1/5 de chance de dégeler ; sinon l'action est empêchée. Les attaques qui dégèlent leur utilisateur et les attaques Feu qui touchent la cible suivent des chemins spécifiques. |
| `psn` | Poison | Dégâts résiduels de 1/8 des PV max à la fin du tour. |
| `tox` | Empoisonnement grave | Le palier augmente à chaque résolution résiduelle : 1/16, 2/16, etc., jusqu'au palier 15/16. Le palier est réinitialisé à l'entrée sur le terrain. |

### Détails de compteurs vérifiés

- Sommeil : le callback initialise le compteur avec un tirage entier dans l'intervalle 2–4. Le contrôle avant action le décrémente ; lorsque le compteur arrive à zéro, le statut est guéri et l'action n'est pas bloquée. Le nombre de tentatives effectivement empêchées est donc de 1 à 3.
- Confusion : voir la section des états volatils. Ne pas confondre son compteur d'actions avec une durée en tours de terrain.
- Empoisonnement grave : le compteur commence à zéro, augmente d'un palier à chaque événement résiduel et est plafonné à 15. À l'entrée sur le terrain, il revient à zéro.
- Paralysie : le tirage d'immobilisation est de 1 sur 4 au contrôle `BeforeMove`. Le ralentissement de Vitesse est appliqué après les autres modificateurs de Vitesse, sauf interaction telle que Pied Véloce.

### Immunités de statut

Les immunités de type habituelles doivent être vérifiées séparément des immunités aux attaques :

- Feu : normalement immunisé à la brûlure.
- Électrik : normalement immunisé à la paralysie.
- Glace : normalement immunisé au gel.
- Poison et Acier : normalement immunisés au poison.
- Corrosion peut permettre d'empoisonner une cible normalement immunisée par son type.

Les capacités et effets protecteurs (par exemple Immunité, Ignifu-Voile, Armumagma, Insomnia, Esprit Vital, Feuille Garde dans ses conditions d'application) doivent participer à la même procédure d'application du statut. Garde Magik empêche les dégâts indirects, mais ne signifie pas à elle seule que le statut ne peut pas être appliqué. Cran et Pied Véloce changent certaines conséquences d'un statut plutôt que de l'empêcher.

## 3. États volatils du Pokémon

Les états volatils ne remplacent pas le statut principal et plusieurs peuvent coexister. Leur gestion doit être individualisée.

| ID de référence | État | Déclenchement / effet | Durée et retrait |
|---|---|---|---|
| `confusion` | Confusion | Contrôle avant l'action ; 1/3 de chance de s'infliger des dégâts au lieu d'agir. Les dégâts utilisent le calcul interne de confusion, puissance 40. | 1 à 4 tentatives d'action effectives dans le cas ordinaire ; le compteur diminue à chaque contrôle avant action. |
| `flinch` | Apeurement | Empêche d'agir si le contrôle intervient avant l'action du Pokémon. | Durée 1 ; effet bref, généralement perdu à la fin du tour courant. |
| `trapped` | Piégé | Le callback de piégeage demande au Pokémon de vérifier s'il peut quitter le terrain. | Persiste tant que la source/condition de piégeage s'applique ; ne pas traiter comme des dégâts résiduels. |
| `partiallytrapped` | Entrave partielle | Inflige des dégâts résiduels et empêche normalement le changement de Pokémon. | Durée aléatoire ordinaire de 5 à 6 tours selon le compteur inclusif du moteur ; 8 avec Bandeau Étreinte. Dégâts de 1/8 des PV max, ou 1/6 avec Bandeau Étreinte. L'effet peut cesser si sa source quitte le terrain ou est mise K.-O. |
| `lockedmove` | Verrouillage sur une attaque | Force la répétition d'une attaque, comme Colère ou Mania. | Compteur interne de 2 à 4 ; à la fin du verrouillage, confusion appliquée selon le callback. Le sommeil peut interrompre le verrouillage. |
| `mustrecharge` | Recharge obligatoire | Empêche la prochaine action et affiche l'état de recharge. | Une seule action perdue ; l'état est ensuite retiré. |
| `twoturnmove` | Attaque en deux tours | Conserve l'attaque et la cible/position visée pour le tour suivant ; certains effets de préparation sont déclenchés au démarrage. | État de deux tours, retiré à la fin ou si l'action est interrompue selon les règles de l'attaque. |
| `choicelock` | Verrouillage objet Choix | Empêche de sélectionner une autre attaque que celle verrouillée, sauf exceptions. | Tant que l'objet Choix est actif et que le verrouillage est valide ; disparaît si l'objet n'est plus applicable. |

**Précisions importantes sur les durées :**

- Confusion : le code tire un compteur de 2 à 5 inclus, puis le décrémente avant le tirage d'auto-blessure. Lorsque le compteur atteint zéro, l'état est retiré sans nouveau tirage. Cela donne de 1 à 4 contrôles réellement soumis à la confusion, et non 2 à 5 tours garantis.
- Entrave partielle : le compteur interne et le nombre de phases résiduelles ne doivent pas être confondus. Le code utilise une durée de base 5, un tirage de 5 à 6 sans objet, ou 8 avec Bandeau Étreinte ; les dégâts sont calculés à partir des PV max de base.
- Verrouillage : le compteur interne et le moment où l'attaque est répétée sont gérés par des callbacks distincts (`Residual`, `AfterMove`, `LockMove`). Il faut reproduire l'ordre des événements, pas seulement décrémenter une durée en fin de tour.
- Recharge : le callback renvoie une interruption silencieuse après avoir retiré l'état ; le résultat n'est pas identique à un simple retour `false` dans tous les événements.

## 4. Effets de contrôle des attaques et des choix

Les effets ci-dessous sont des états ou des contraintes distincts. Ils ne doivent pas être fusionnés dans un unique état « ne peut pas attaquer ».

- **Provoc** : bloque les attaques de catégorie Statut pendant une durée définie par l'attaque qui l'applique ; les attaques offensives restent sélectionnables.
- **Encore** : contraint le Pokémon à répéter l'attaque précédemment utilisée, sous réserve de sa disponibilité et des exceptions prévues.
- **Entrave** : rend indisponible une attaque précise pendant une durée.
- **Tourmente** : empêche de répéter immédiatement la même attaque selon ses règles.
- **Bâillon** : empêche l'utilisation des attaques sonores selon ses conditions.
- **Attraction** : peut empêcher l'action sur un tirage ; les conditions de compatibilité et les immunités doivent être évaluées par l'effet lui-même.
- **Bâillement** : programme l'application du sommeil à un événement ultérieur ; ce n'est pas un sommeil immédiat.
- **Vampigraine** : applique un effet de drain récurrent lié à la cible et à sa position/type ; il possède son propre traitement de changement de Pokémon et d'immunité.
- **Cauchemar, Malédiction, Aqua-Anneau, Racines, Clonage, Octoprise et Sel Purificateur** : effets individualisés avec leurs propres déclencheurs, dégâts, soins, restrictions ou conditions de retrait.

Pour ces effets, la table ci-dessus décrit la famille fonctionnelle, pas une durée universelle. Les durées exactes et les exceptions sont définies par l'attaque ou la capacité qui applique la condition. Les données d'attaques et les callbacks de `data/moves.ts`, `data/abilities.ts` et `data/conditions.ts` doivent être consultés ensemble.

## 5. Conditions de côté et du terrain : ne pas les stocker sur le Pokémon

Certaines mécaniques ressemblent à des états volatils, mais appartiennent à un autre objet :

- **Côté** : Protection, Mur Lumière, Voile Aurore, Picots, Piège de Roc, Pics Toxik, Toile Gluante, Garde Large et autres effets collectifs.
- **Emplacement** : attaques différées ou effets attachés à un emplacement précis, qui peuvent persister même si le Pokémon occupant l'emplacement change.
- **Terrain** : météo, Champ Électrik, Champ Herbu, Champ Brumeux et Champ Psychique.

Le modèle de données doit donc distinguer `pokemon.volatiles`, `side.conditions`, `side.slotConditions` et `field.pseudoWeather/weather` (noms conceptuels issus de l'architecture source). Un effet attaché à un côté ne doit pas disparaître simplement parce qu'un Pokémon change.

## 6. Chronologie des contrôles

La séquence conceptuelle à implémenter doit respecter les événements, et non une série de tests codés en dur :

1. **Avant l'action** : recharge, sommeil, gel, paralysie, confusion, apeurement, attraction, Provoc, Encore, Entrave et verrouillages.
2. **Préparation de l'attaque** : vérification de la possibilité d'utiliser l'attaque, des contraintes de choix et des effets de préparation.
3. **Résolution de l'attaque** : ciblage, redirection, précision, immunités, protections, dégâts et effets secondaires.
4. **Après l'attaque** : réactions à l'impact, soins, recul, drain, baies, capacités et retrait d'états.
5. **Fin de tour** : résidus de statut, météo, terrains, entraves, pièges et autres effets temporisés dans l'ordre des événements.
6. **Changement de Pokémon** : retrait des états volatils concernés, maintien des statuts non volatils, réinitialisation de compteurs spécifiques et vérification des effets attachés au côté ou à l'emplacement.

L'ordre précis dépend des priorités et des événements du simulateur. Les dégâts résiduels ne doivent pas être résolus dans un ordre arbitraire : un K.-O. peut empêcher des événements ultérieurs ou déclencher des remplacements.

## 7. Exigences de conception pour Sunset Arise

- Définir un registre de conditions avec un identifiant stable et une catégorie explicite.
- Définir pour chaque condition ses événements, priorités, durée, renouvellement, retrait et propriétaire.
- Séparer les compteurs d'action, les compteurs de tour et les durées de terrain.
- Conserver la source de l'effet pour les messages, les dégâts résiduels et les règles qui dépendent de la source.
- Centraliser l'application des statuts et les tests d'immunité, tout en laissant les capacités/objets/terrains modifier le résultat via événements.
- Sauvegarder tous les compteurs et états volatils pour permettre une reprise déterministe.
- Tester les combinaisons : sommeil + verrouillage, statut + capacité protectrice, entrave partielle + changement forcé, confusion + recharge, statut résiduel + K.-O., et effets attachés au côté pendant un changement.
- Ne pas traiter Dynamax comme une mécanique de Sunset Arise : il apparaît dans le snapshot Showdown mais est exclu de la référence Gen 9 choisie pour le jeu. Les conditions propres à un format ou à des mécaniques exclues doivent être filtrées.

## 8. Sources techniques dans le snapshot conservé

Révision amont : `fffbaec21d70695badea6bdf6b6c2d2747c56954`.

- `third_party/pokemon-showdown/snapshot/data/conditions.ts` : callbacks des statuts et conditions ; notamment `brn`, `par`, `slp`, `frz`, `psn`, `tox`, `confusion`, `flinch`, `partiallytrapped`, `lockedmove`, `twoturnmove`, `choicelock`, `mustrecharge`.
- `third_party/pokemon-showdown/snapshot/data/moves.ts` : attaques qui appliquent, prolongent, retirent ou modifient ces états.
- `third_party/pokemon-showdown/snapshot/data/abilities.ts` : immunités, protections et effets de statut des capacités.
- `third_party/pokemon-showdown/snapshot/sim/pokemon.ts` : stockage et cycle de vie du statut/volatiles sur le Pokémon.
- `third_party/pokemon-showdown/snapshot/sim/battle.ts` : distribution et ordre des événements.
- `third_party/pokemon-showdown/snapshot/sim/battle-actions.ts` : contrôles avant action, résolution des attaques et dégâts de confusion.
- `docs/battle/GEN9_EVENT_DISPATCH_AND_TURN_FLOW.md` : analyse du système d'événements déjà publiée.

## 9. Limites et points à valider avant codage

- Showdown est une implémentation communautaire de référence, pas le code source des jeux Nintendo.
- Certaines durées sont définies par les attaques, objets ou capacités qui appliquent la condition ; elles ne sont pas constantes dans la condition elle-même.
- La présente documentation couvre les statuts majeurs et les états volatils fréquents/structurants. Elle ne prétend pas épuiser chaque condition interne, chaque effet de format ni chaque interaction rare.
- Les noms anglais sont des identifiants techniques ; l'interface française devra utiliser les noms localisés du catalogue Sunset Arise.
- Les tests exhaustifs de comportement et l'implémentation du moteur restent à faire après validation de toute la documentation, conformément à l'ordre de travail du projet.

