# Proposition B1 — formats et règles des rencontres

**Projet :** Pokémon Sunset Arise  
**Référence mécanique :** Gen 9 / Pokémon Écarlate et Violet  
**Statut :** approuvé par l'utilisateur le 20 décembre 2026 — règles de référence validées pour la première version  
**Périmètre :** formats de combat et paramètres de composition des rencontres. Les règles de fuite, capture, objets du sac, récompenses et IA sont traitées dans les dossiers B2 à B6.

## 1. Décision directrice proposée

L'aventure utilise le combat simple comme format normal. Le combat double est disponible lorsqu'une rencontre le déclare explicitement. Les formats compétitifs et les formats multi-participants ne sont pas activés par défaut.

Cette politique garde une structure d'aventure classique tout en permettant des exceptions scénarisées.

## 2. Formats pris en charge

| Format | Participants actifs par côté | Règle proposée |
|---|---:|---|
| Simple | 1 Pokémon | Format par défaut pour les rencontres sauvages et les combats de dresseurs |
| Double | 2 Pokémon | Autorisé uniquement si la rencontre le demande explicitement |
| Triple / rotation | 3 ou rotation | Non pris en charge comme format général ; exception 3 contre 3 des Primas l'Arena décrite ci-dessous |
| Multi-dresseurs / chacun-pour-soi | Variable | Hors périmètre initial |

Un combat double signifie deux Pokémon actifs par côté. Il ne signifie pas automatiquement plusieurs dresseurs alliés ou adverses. Les combats multi-dresseurs nécessiteraient des règles supplémentaires de participants, d'équipes, de ciblage, de victoire et de récompenses.

## 3. Équipe du joueur

- L'équipe active d'aventure contient au maximum six Pokémon.
- En combat simple, un seul Pokémon du joueur est actif à la fois.
- En combat double, deux Pokémon sont actifs à la fois.
- En l'absence de règle spéciale, l'ordre de l'équipe détermine les Pokémon envoyés en premier : le premier Pokémon disponible en simple, les deux premiers Pokémon disponibles en double.
- Aucun écran de sélection compétitif « choisir X Pokémon parmi Y » n'est imposé avant les combats ordinaires.
- Le joueur peut réorganiser son équipe hors combat.
- Les remplacements après K.-O. suivent la procédure déjà documentée dans `GEN9_SWITCHING_ENTRY_HAZARDS_AND_FAINT_REPLACEMENT.md`.

## 4. Équipes des dresseurs

- Une équipe de dresseur contient au maximum six Pokémon.
- L'ordre déclaré dans les données de rencontre détermine l'ordre d'envoi.
- En simple, le dresseur envoie un Pokémon à la fois.
- En double, il envoie jusqu'à deux Pokémon disponibles au début et remplace les emplacements libérés selon les règles de remplacement.
- Une rencontre peut déclarer une équipe plus courte, un ordre imposé ou un Pokémon imposé pour des raisons scénaristiques.
- Les équipes, espèces, formes, niveaux, attaques, capacités et objets doivent être définis dans les données de rencontre, et non déduits du niveau du joueur.

## 5. Niveaux et normalisation

- Les niveaux réels des Pokémon sont utilisés.
- Aucun ajustement automatique au niveau 50 ou 100 n'est appliqué.
- Aucun nivellement automatique de l'équipe adverse selon le joueur n'est appliqué par défaut.
- Les niveaux des Pokémon adverses sont fixés dans les données de rencontre, sauf lorsqu'une règle d'adaptation explicite s'applique.
- Une exception de scénario peut imposer un niveau ou un état particulier, à condition que cette exception soit explicite et traçable.

### 5.1 Adaptation des niveaux des Primas l'Arena

Les Primas l'Arena peuvent être affrontées dans l'ordre choisi par le joueur. Pour maintenir une difficulté exigeante sans imposer un ordre de progression, leurs équipes utilisent une adaptation de niveau fondée sur le Pokémon de plus haut niveau de l'équipe actuelle du joueur au moment où le combat commence.

- Chaque champion de Prima l'Arena possède obligatoirement six Pokémon, quelle que soit sa place dans la progression.
- Soit `N` le niveau le plus élevé parmi les Pokémon de l'équipe du joueur au début du combat.
- Les cinq premiers Pokémon du champion sont chacun au niveau `N + 2`.
- Le sixième et dernier Pokémon du champion (son Pokémon vedette) est au niveau `N + 3`.
- Cette règle est réservée aux combats des Primas l'Arena ; elle ne modifie pas les niveaux fixes des rencontres ordinaires.
- Le calcul est effectué au lancement de chaque combat, à partir de l'équipe du joueur à cet instant.

**Plafond de niveau :** les niveaux adaptatifs sont plafonnés à 100, conformément au niveau maximal des jeux Pokémon de référence. Les cinq premiers Pokémon du champion sont donc au niveau `min(100, N + 2)` et le sixième au niveau `min(100, N + 3)`. Aucun Pokémon ne peut dépasser le niveau 100. Le calcul est effectué séparément pour chaque membre de l'équipe.

### 5.2 Niveau adaptatif des Pokémon dominants

Le niveau d'un Pokémon dominant est calculé à partir du Pokémon ayant le niveau le plus élevé dans l'équipe du joueur au moment où la rencontre commence.

**Formule avant plafond :**

`Niveau calculé = niveau le plus élevé de l'équipe du joueur + 10 + rang du dominant`

**Niveau appliqué :**

`Niveau du dominant = min(100, niveau calculé)`

Le plafond de 100 s'applique même si la formule produit un résultat supérieur. Le rang continue d'être calculé normalement ; seul le niveau final appliqué est plafonné.

Le rang correspond à la position du dominant dans l'ordre de progression prévu pour les Pokémon dominants. Le nombre total de dominants n'est pas fixé dans cette règle et sera défini séparément. La formule ne contient donc aucune liste prédéfinie de dominants ni aucun nombre total à maintenir à jour.

Cette règle concerne les Pokémon dominants et ne remplace pas la règle de niveau des champions des Primas l'Arena.

### 5.3 Plafond commun des niveaux adaptatifs

Le niveau maximal applicable à un Pokémon est 100. Ce plafond s'applique à toutes les règles adaptatives de ce document :

- Primas l'Arena : `min(100, N + 2)` pour chacun des cinq premiers Pokémon et `min(100, N + 3)` pour le sixième.
- Pokémon dominants : `min(100, niveau le plus élevé de l'équipe du joueur + 10 + rang du dominant)`.

Le plafond ne modifie pas les niveaux réels des rencontres ordinaires, qui restent ceux déclarés dans leurs données. Il n'existe aucun niveau 101 ou supérieur dans la première version.

### 5.4 Pokémon sauvage allié d'un dominant

Un Pokémon dominant peut être accompagné d'un Pokémon sauvage allié qui combat du même côté que lui.

- **Comportement privilégié :** si l'architecture du combat permet de faire entrer ce renfort en cours de rencontre de manière simple, stable et fiable, le Pokémon sauvage rejoint le combat après son commencement, à un moment défini par la rencontre.
- **Solution de repli :** si cette arrivée en cours de combat exige une complexité technique disproportionnée ou fragilise le déroulement du combat, le dominant et son allié commencent directement la rencontre ensemble.
- Le choix entre ces deux modes sera arrêté lors de l'analyse technique précédant l'implémentation. Il ne faut pas simuler une arrivée différée si elle n'est pas prise en charge proprement.
- Le Pokémon allié est un adversaire du joueur et un allié du dominant ; il ne fait pas partie de l'équipe du joueur.
- L'espèce, le niveau et les paramètres de combat du renfort seront définis dans les données de la rencontre dominante.

### 5.5 Règles particulières des combats contre les dominants

Les combats contre les Pokémon dominants appliquent les restrictions suivantes :

- Le dominant ne peut pas être capturé ; l'utilisation des Poké Balls est bloquée pendant cette rencontre.
- Le joueur ne peut pas utiliser d'objets de soin pendant le combat.
- Le dominant est immunisé contre tous les statuts principaux : paralysie, brûlure, gel, sommeil et empoisonnement (poison et poison grave). Ces statuts peuvent en revanche être infligés à son Pokémon sauvage allié.
- Les capacités du dominant et de son allié doivent être choisies minutieusement afin de créer une difficulté élevée et, lorsque c'est pertinent, des synergies entre les deux adversaires.
- Lorsque les PV du dominant atteignent 50 % ou moins pour la première fois du combat, il reçoit un renforcement de statistiques : une ou plusieurs statistiques définies pour ce dominant augmentent d'un cran selon l'échelle habituelle des modifications de stats en combat. Ce renforcement ne peut se produire qu'une seule fois par combat, même si les PV du dominant remontent ensuite au-dessus de 50 % puis redescendent.
- Les statistiques renforcées seront définies individuellement pour chaque dominant lorsque le scénario et les équipes correspondantes seront opérationnels. Elles ne sont donc pas fixées dans ce document.
- Ce renforcement est une règle de phase propre aux rencontres dominantes. Aucun talent spécial de boss n'est requis par la décision de conception. La représentation technique (déclencheur de rencontre, effet dédié ou réutilisation d'un mécanisme existant) sera choisie lors de l'analyse technique précédant l'implémentation.

## 6. Sélection initiale et aperçu d'équipe

- Pas de Team Preview compétitif par défaut.
- Pas de sélection réduisant une équipe de six à trois ou quatre Pokémon dans les combats ordinaires.
- L'ordre de l'équipe détermine les Pokémon de départ, sous réserve des emplacements disponibles.
- Une rencontre scénarisée peut imposer le premier Pokémon, les deux Pokémon de départ en double ou une composition précise.
- Toute composition imposée doit être validée avant le démarrage : Pokémon existants, non K.-O. si la règle l'exige, aucun doublon d'emplacement et nombre d'actifs conforme.

### 6.1 Exceptions de format des Primas l'Arena

Les combats des champions des Primas l'Arena peuvent déclarer explicitement un format particulier :

- Certains champions proposent un combat double ; le format est indiqué dans les données de leur rencontre.
- Un champion propose un combat spécial 3 contre 3 : le joueur sélectionne exactement trois Pokémon parmi les six de son équipe avant le combat.
- Pour ce combat 3 contre 3, le champion sélectionne aléatoirement trois Pokémon parmi les six de son équipe.
- Seuls les trois Pokémon sélectionnés de chaque côté participent à ce combat ; les trois autres Pokémon du joueur ne peuvent pas être appelés en remplacement.
- Les autres champions utilisent le combat simple.
- Le nombre total de champions proposant chaque format n'est pas encodé ici et pourra être défini dans les données de contenu.

Ces exceptions sont propres aux rencontres concernées et ne rendent pas le format triple disponible comme format général de l'aventure.

## 7. Règles compétitives explicitement exclues

Sauf décision ultérieure propre à une fonctionnalité du jeu, ne pas importer :
- clauses de tournoi ou clauses de sommeil/espèce/évasion ;
- bans, tiers et restrictions Smogon ;
- limites de temps de décision ou horloges de tournoi ;
- niveaux normalisés compétitifs ;
- règles de sélection d'équipe propres aux formats « bring X, pick Y » ;
- départages compétitifs par pourcentage de PV ou nombre de Pokémon restants.

Les règles de victoire/défaite d'aventure, de fuite, de capture et de conséquences de défaite restent à définir dans B2 et les dossiers associés.

## 8. Données minimales d'une rencontre

Chaque rencontre devra déclarer au minimum :
- identifiant stable de la rencontre ;
- catégorie : sauvage, dresseur ou scénarisée ;
- format : simple, double ou exception explicitement prise en charge ;
- participants et côté de chaque participant ;
- équipes et ordre des Pokémon ;
- niveau et données de combat de chaque Pokémon, ou règle adaptative explicitement référencée ;
- nombre d'emplacements actifs ;
- éventuelles contraintes de composition ou de Pokémon de départ ;
- éventuelles règles particulières autorisées par le scénario ;
- pour un dominant accompagné : Pokémon allié, paramètres de combat et mode d'entrée (au début ou en cours de combat, selon la décision technique).

Les paramètres absents doivent recevoir les valeurs par défaut documentées, et non des valeurs compétitives implicites.

## 9. Décision validée

L'utilisateur a validé cette politique le 20 décembre 2026. Elle devient la règle de référence de la première version de Pokémon Sunset Arise :

- combats simples par défaut ;
- combats doubles uniquement lorsque la rencontre les déclare explicitement ;
- équipe du joueur et équipe de chaque dresseur limitées à six Pokémon ;
- niveaux réels pour les rencontres ordinaires, sans normalisation ni mise à l'échelle automatique ;
- exception adaptative des Primas l'Arena : six Pokémon obligatoires, cinq au niveau `N + 2` et le dernier au niveau `N + 3`, où `N` est le niveau le plus élevé de l'équipe du joueur au début du combat ;
- niveau des Pokémon dominants calculé avec le niveau le plus élevé de l'équipe du joueur, plus 10, plus le rang du dominant, puis plafonné à 100 ;
- plafond commun de niveau 100 appliqué aux deux formules adaptatives : `min(100, N + 2)` / `min(100, N + 3)` pour les Primas l'Arena et `min(100, niveau maximal joueur + 10 + rang)` pour les dominants ;
- les dominants peuvent être accompagnés d'un Pokémon sauvage allié ; son arrivée en cours de combat est privilégiée si elle est techniquement simple et fiable, sinon les deux Pokémon commencent ensemble ;
- les combats contre les dominants bloquent les Poké Balls et les objets de soin ; le dominant est immunisé contre tous les statuts principaux, y compris l'empoisonnement et le poison grave, contrairement à son allié ;
- lorsque ses PV atteignent 50 % ou moins pour la première fois, le dominant reçoit un renforcement d'un cran sur une ou plusieurs statistiques définies individuellement lorsque le scénario sera opérationnel ; ce renforcement ne se déclenche qu'une seule fois par combat ;
- certains champions des Primas l'Arena peuvent déclarer un combat double ; une rencontre champion spécifique utilise le format 3 contre 3 avec sélection de trois Pokémon de chaque côté selon les règles de la section 6.1 ;
- ordre de l'équipe utilisé pour déterminer les Pokémon envoyés en premier dans les formats ordinaires ;
- absence de Team Preview compétitif et de sélection « choisir X parmi Y » par défaut ;
- combats multi-dresseurs et chacun-pour-soi exclus du périmètre initial.

Ces formats exclus pourront être réexaminés dans une évolution ultérieure, mais ne font pas partie des exigences de la première version.

## 10. Références internes

- `GEN9_BATTLE_INITIALIZATION_TEAM_PREVIEW_AND_END_STATES.md`
- `GEN9_BATTLE_MECHANICS_REFERENCE.md`
- `GEN9_SWITCHING_ENTRY_HAZARDS_AND_FAINT_REPLACEMENT.md`
- `GEN9_BATTLE_DOCUMENTATION_COMPLETENESS_AUDIT.md`

## 11. Limites

Ce document consigne les règles d'aventure approuvées pour Sunset Arise. Il ne prétend pas que ces choix sont imposés par Pokémon Showdown ni qu'ils reproduisent tous les paramètres des jeux Nintendo. Il ne définit pas les règles de capture, de fuite, d'utilisation du sac, de progression, de récompense ou d'intelligence artificielle. La gestion des niveaux adaptatifs lorsque le joueur approche du niveau maximal reste à décider.

Aucun moteur de combat n'est implémenté par ce document.
