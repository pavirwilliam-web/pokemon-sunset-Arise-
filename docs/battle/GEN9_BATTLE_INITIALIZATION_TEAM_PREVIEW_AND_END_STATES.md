# Spécification fonctionnelle Gen9 — initialisation, sélection d'équipe et fin de combat

## 1. Objet et périmètre

Ce document décrit le cycle qui encadre un combat dans le snapshot Pokémon Showdown épinglé par Sunset Arise : création de la rencontre, validation des équipes, éventuelle sélection des Pokémon, mise en place des premiers actifs, demandes d'actions, conditions de victoire, égalité et clôture.

Référence fonctionnelle du projet : Gen9 / Pokémon Écarlate et Violet. Les formats compétitifs Showdown servent de source de comportement technique, mais leurs clauses, bans, limites de temps et règles de tournoi ne deviennent pas automatiquement des règles d'aventure.

Ce document est une spécification issue de l'analyse statique des sources. Il ne constitue pas une implémentation ni une certification d'identité parfaite avec les jeux Nintendo.

## 2. États globaux du combat

Le simulateur distingue notamment :
- `started` : le combat a commencé ;
- `ended` : le combat est terminé ;
- `winner` : nom du vainqueur, ou chaîne vide en cas d'égalité ;
- `turn` : numéro du tour ;
- `requestState` : nature de la demande en cours ;
- `midTurn` : le traitement du tour est en cours ;
- `sides` : côtés participants ;
- `pokemonLeft` : nombre de Pokémon encore aptes à combattre sur un côté.

Les états de demande observés sont :
- `teampreview` : sélection initiale / ordre d'équipe ;
- `move` : choix des actions du tour ;
- `switch` : remplacement obligatoire ;
- chaîne vide : aucune demande active, notamment entre deux tours ou après la fin.

Le client ne doit pas confondre l'absence temporaire de demande et la fin du combat. L'état `ended` est la condition de clôture.

## 3. Création et démarrage

Avant de commencer :
1. le format de combat est déterminé ;
2. les participants et leurs équipes sont créés ;
3. les côtés et les relations adverses/alliées sont reliés ;
4. les règles du format sont chargées ;
5. le simulateur vérifie que tous les côtés requis existent ;
6. une équipe vide interdit le démarrage.

Le démarrage applique ensuite les événements de début du format et des règles actives, puis prépare la sélection d'équipe et place une action de démarrage dans la file. Le moteur passe ensuite dans sa boucle de tour si aucune demande préalable ne suspend le traitement.

### 3.1 Relations entre participants

En combat simple, chaque côté identifie son adversaire. En multi, les relations d'alliés et d'adversaires ne sont pas réductibles à un seul couple. Les conditions partagées entre partenaires peuvent être représentées par un état commun.

Sunset Arise doit choisir explicitement les formats réellement proposés. Le support technique de combats multi ou chacun-pour-soi dans Showdown ne signifie pas que ces modes sont prévus dans le jeu.

## 4. Sélection initiale de l'équipe

Le hook de format `onTeamPreview` peut déclencher une sélection avant le premier tour. Les règles du format peuvent aussi demander une sélection si une taille d'équipe choisie est définie.

Deux comportements sont distingués :
- sélection des Pokémon de départ uniquement ;
- sélection et réorganisation d'une équipe réduite, lorsque le format impose un nombre maximal de Pokémon choisis.

Une demande de sélection contient les informations de l'équipe et, si applicable, la taille maximale autorisée. La sélection doit être validée : indices existants, absence de doublons, nombre requis et disponibilité des Pokémon.

Le protocole peut aussi demander aux participants d'attendre (`wait`) lorsqu'ils n'ont pas de choix à effectuer pendant la demande courante. Ce cas est important dans les combats multi ou les séquences où les côtés ne sont pas tous sollicités de la même façon.

### 4.1 Profil d'aventure recommandé

Pour les combats ordinaires de Sunset Arise, la règle de sélection doit être définie par le scénario :
- combat de dresseur classique : choisir les Pokémon de départ selon la règle du jeu ;
- combat à équipe limitée : sélectionner le nombre prévu par la rencontre ;
- combat scénarisé : le scénario peut imposer un Pokémon ou un ordre, sans contourner la validation des états.

Les formats de tournoi, Team Preview compétitif et règles de sélection propres à Showdown ne doivent pas être importés par défaut.

## 5. Entrée des premiers Pokémon

Après validation de la sélection, les emplacements actifs sont renseignés et les événements d'entrée sont distribués par le chemin commun de changement / entrée.

La spécification de changement publiée séparément couvre le détail de sortie, d'entrée, des pièges, des capacités et des objets. Ici, le point essentiel est que le début du combat ne doit pas inventer un deuxième système d'entrée indépendant : les premiers Pokémon doivent suivre les mêmes responsabilités d'initialisation et d'événements d'entrée que les remplacements ultérieurs, avec les différences propres au premier tour documentées.

L'ordre d'entrée et les déclencheurs simultanés doivent être déterministes et compatibles avec le répartiteur d'événements. Une capacité d'entrée ne doit pas être déclenchée deux fois par une initialisation puis par un événement SwitchIn dupliqué.

## 6. Demandes et choix d'actions

Une demande de type `move` fournit, pour chaque emplacement actif, les attaques sélectionnables et les informations utiles à leur choix. Elle peut aussi contenir les informations d'un allié dans les formats multi.

Une demande `switch` identifie par emplacement les remplacements obligatoires. Un côté sans Pokémon restant n'obtient pas une demande de remplacement ordinaire.

Une demande `wait` signifie que le côté n'a pas de choix à fournir pour cette phase ; elle ne signifie ni victoire ni défaite.

Les choix doivent être contrôlés avant validation :
- action autorisée dans l'état courant ;
- attaque disponible et PP suffisants ;
- cible valide pour la disposition active ;
- remplacement disponible et non déjà choisi pour un autre emplacement ;
- respect des contraintes de piégeage et des remplacements forcés ;
- une seule sélection de chaque ressource/option limitée par les règles de la rencontre.

La validation d'une action et son exécution sont deux phases distinctes. L'ordre effectif est déterminé par la file et les priorités, pas par l'ordre d'arrivée des clics du joueur.

## 7. Détection des K.-O. et contrôle de victoire

La résolution des K.-O. est une phase contrôlée. Les PV à zéro, l'événement de K.-O., les effets déclenchés par le K.-O., les remplacements et la vérification de victoire ne doivent pas être confondus en une seule opération immédiate.

Le système suit notamment :
- les Pokémon en attente de résolution de K.-O. ;
- les événements de K.-O. déjà exécutés ;
- les Pokémon restants par côté ;
- les remplaçants disponibles ;
- les demandes de remplacement ;
- le moment où l'issue du combat peut être vérifiée.

Quand plusieurs Pokémon sont mis K.-O. dans une même séquence, les remplacements doivent être traités par emplacement et par côté, sans double sélection d'un même Pokémon. La vérification de fin doit intervenir au point cohérent avec le lot de K.-O. et les remplacements requis.

La spécification de changements publiée séparément décrit les remplacements après K.-O. ; cette section définit leur relation avec la clôture globale.

## 8. Victoire, défaite et égalité

La clôture du combat doit être idempotente : une fois `ended` vrai, une nouvelle demande de clôture ne doit pas remplacer le résultat déjà enregistré.

Le résultat de base est :
- victoire d'un côté ;
- égalité si aucun vainqueur unique n'est déterminé.

À la clôture :
1. enregistrer le vainqueur ou l'absence de vainqueur ;
2. émettre l'événement de résultat destiné au journal / client ;
3. marquer le combat comme terminé ;
4. effacer l'état de demande ;
5. supprimer les demandes actives de tous les côtés ;
6. empêcher toute nouvelle action de combat.

Dans un combat avec alliés, le résultat peut désigner l'équipe gagnante plutôt qu'un seul participant. Le jeu doit afficher le résultat correspondant au mode réellement utilisé.

### 8.1 Égalité et règles de départage

Le simulateur Showdown possède un départage de tournoi basé notamment sur le nombre de Pokémon non K.-O., puis les PV restants en pourcentage et en valeur absolue. Il s'agit d'une règle de format compétitif, pas d'une règle universelle des jeux principaux.

Pour Sunset Arise, les cas d'égalité doivent être définis par le mode de rencontre. Ne pas importer automatiquement le départage compétitif dans les combats d'aventure. Une égalité de dégâts simultanés, une auto-destruction ou un cas scénarisé doivent suivre une règle explicite du jeu.

### 8.2 Défaite et abandon

Le simulateur distingue la victoire normale de l'appel explicite à une fonction de défaite / abandon. Dans le jeu d'aventure, abandon, fuite, défaite du joueur et victoire du dresseur adverse doivent être des issues de scénario clairement séparées si elles entraînent des conséquences différentes (argent, retour au Centre Pokémon, reprise, dialogue ou progression).

Aucune conséquence économique ou narrative n'est fixée par cette spécification : elle relève des règles d'aventure et du scénario.

## 9. Journal et synchronisation de l'interface

Le journal de combat doit refléter l'ordre réel des événements :
- début de rencontre ;
- éventuelle sélection d'équipe ;
- entrée des Pokémon ;
- demandes d'action et remplacements ;
- K.-O. et remplacements ;
- résultat final.

Les messages privés ou propres à un côté ne doivent pas être exposés à l'autre participant. Les demandes d'attente ne doivent pas afficher un faux choix.

Le client doit distinguer l'état de combat, les demandes d'action et le journal. Le journal seul n'est pas une source d'état fiable.

## 10. Architecture fonctionnelle à préserver

Responsabilités séparées :
1. création de rencontre et sélection du format ;
2. validation des équipes et des participants ;
3. sélection initiale et ordre de l'équipe ;
4. initialisation des Pokémon actifs ;
5. gestion des demandes et validation des choix ;
6. file d'actions et exécution des tours ;
7. résolution des K.-O. et remplacements ;
8. décision de victoire / égalité ;
9. clôture, journal et retour au système d'aventure.

Les données du catalogue Gen9 fournissent espèces, attaques, capacités, objets et conditions. Elles ne définissent pas à elles seules les règles de rencontre, la sélection d'équipe, les récompenses, les dialogues ou la progression narrative.

## 11. Sources inspectées

Snapshot Showdown : `fffbaec21d70695badea6bdf6b6c2d2747c56954`.

Fichiers inspectés :
- `sim/battle.ts` : constructeur, démarrage, runPickTeam, makeRequest, getRequests, win, lose, tie, tiebreak et états de demande ;
- `sim/side.ts` : structure des choix et demandes de sélection, mouvement et remplacement ;
- `sim/teams.ts` : représentation et validation des équipes ;
- `sim/battle-actions.ts` : entrée des Pokémon et distribution SwitchIn ;
- `sim/pokemon.ts` : état individuel, PV, K.-O., capacité, objet et emplacement.

Documents Sunset Arise connexes :
- `docs/battle/GEN9_EVENT_DISPATCH_AND_TURN_FLOW.md`
- `docs/battle/GEN9_SWITCHING_ENTRY_HAZARDS_AND_FAINT_REPLACEMENT.md`
- `docs/battle/GEN9_MOVE_RESOLUTION_FUNCTIONAL_SPECIFICATION.md`
- `docs/battle/GEN9_BATTLE_MECHANICS_REFERENCE.md`

## 12. Limites et statut

Réalisé :
- lecture statique des états de demande et du démarrage ;
- inspection de la sélection d'équipe et de la validation des choix ;
- analyse des demandes move, switch et wait ;
- inspection de la clôture, de la victoire, de l'égalité et du départage compétitif ;
- définition des responsabilités à prévoir dans Sunset Arise.

Non réalisé :
- tests de scénarios en simulation ;
- définition finale des règles d'aventure (fuite, argent, récompenses, reprise, progression) ;
- intégration à un runtime ;
- programmation du moteur de combat.

Aucun moteur n'a été programmé pendant cette étape.
