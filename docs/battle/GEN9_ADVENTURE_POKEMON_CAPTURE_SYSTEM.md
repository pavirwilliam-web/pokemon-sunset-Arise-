# B6 — Système de capture des Pokémon

Date : 20 décembre 2026  
Projet : Pokémon Sunset Arise  
Périmètre : capture pendant un combat et capture directe hors combat

## 1. Objectif et références

Cette spécification rassemble les règles de capture Pokémon de référence retenues pour Sunset Arise et les extensions explicitement décidées pour la capture directe sur la carte.

La référence historique prioritaire est Pokémon Noir 2 / Blanc 2 pour les mécanismes compatibles avec une aventure de style DS. Les différences propres aux générations ultérieures ne sont pas importées automatiquement. La capture critique est explicitement exclue.

La capture en combat suit le système traditionnel Pokémon. La capture directe hors combat est une mécanique originale de Sunset Arise et possède ses propres facteurs de calcul.

## 2. Capture pendant un combat

### 2.1 Cibles autorisées

La capture en combat est possible contre les Pokémon sauvages ordinaires.

Elle est interdite contre :
- les Pokémon appartenant aux dresseurs ;
- les Pokémon dominants ;
- les boss ;
- les gardiens de temple.

Les restrictions particulières des rencontres dominantes, boss et gardiens restent prioritaires.

### 2.2 Facteurs de capture

Le calcul traditionnel prend en compte :
- le taux de capture de base propre à l'espèce ;
- les PV actuels par rapport aux PV maximums ;
- le multiplicateur de la Poké Ball utilisée ;
- le statut principal éventuel de la cible ;
- les modificateurs de capture explicitement disponibles dans le jeu.

Les statuts améliorent la capture selon les règles Pokémon de référence : sommeil et gel apportent le bonus le plus important ; paralysie, brûlure et empoisonnement apportent un bonus inférieur. Sans statut, aucun bonus de statut n'est appliqué.

Les Balls possèdent leurs multiplicateurs et conditions d'utilisation habituels. La Master Ball garantit la capture d'une cible capturable.

Les effets de génération ou de jeu qui ne sont pas présents dans Sunset Arise (par exemple les Pass Powers ou Meal Powers) ne sont pas ajoutés artificiellement.

### Référence numérique Gen V — capture normale sans capture critique

La capture en combat utilise le calcul Gen V de Noir 2 / Blanc 2, en supprimant entièrement le tirage de capture critique :

1. Calculer le taux modifié : `a = floor(((3 × PVmax − 2 × PVactuels) / (3 × PVmax)) × 4096 × tauxEspèce × multiplicateurBall) × multiplicateurStatut`.
2. Le multiplicateur de statut vaut 2,5 pour sommeil ou gel, 1,5 pour paralysie, brûlure ou empoisonnement, et 1 sans statut.
3. Si `a ≥ 1 044 480`, la capture est garantie. La Master Ball reste garantie indépendamment de ce calcul.
4. Sinon, calculer la probabilité d'une secousse : `b = floor(65 536 × racineQuatrième(a / 1 044 480))`.
5. Effectuer trois contrôles de secousse successifs, conformément à la capture normale Gen V. La capture réussit uniquement si les trois contrôles passent. Aucun contrôle ni tirage de capture critique n'est effectué.

Les valeurs intermédiaires et arrondis suivent la précision Gen V (notamment la représentation à l'échelle 1/4096 du taux modifié). Le facteur « herbe sombre » de Noir 2 / Blanc 2 vaut 1 par défaut dans Sunset Arise ; il ne doit pas être appliqué simplement parce qu'une zone est constituée de hautes herbes. Les Pass Powers valent également 1 et sont absents tant qu'un système équivalent n'est pas explicitement retenu. Le multiplicateur de chaque Ball dépendra de la liste d'objets réellement retenue dans l'inventaire général.

### 2.2.1 Cas numérique de référence — contrôle sans capture critique

Un vecteur de contrôle reproductible est ajouté à la formule Gen V, en prenant les données de Zekrom dans Noir 2 / Blanc 2 (taux de capture 45) :

- Cible : Zekrom avec 100 PV maximum et 1 PV actuel.
- Ball : Ultra Ball, multiplicateur 2 ; aucun statut ; aucun Pass Power ; pas de modificateur d'herbe sombre.
- Taux modifié : `a = floor((298 / 300) × 4096 × 45 × 2) = 366182`.
- Seuil de secousse : `b = floor(65536 × (366182 / 1044480)^(1/4)) = 50428`.
- En l'absence de capture critique, trois contrôles indépendants sont effectués ; chacun réussit si le tirage entier uniforme de 0 à 65 535 est inférieur à `50428`. La capture ne réussit que si les trois contrôles passent.
- Probabilité théorique correspondante, à titre de contrôle : `(50428 / 65536)^3 ≈ 45,56 %`.

**Résultat attendu du test :** `a = 366182`, `b = 50428`, trois contrôles requis. Ce vecteur vérifie le calcul sans statut et sans modificateur spécial ; il ne valide pas encore les arrondis des multiplicateurs de statut, les autres Balls, les cas de capture garantie ni l'intégration du générateur aléatoire.

### 2.3 Déroulement et résultat

- Le joueur peut lancer une Poké Ball lorsqu'une action de capture est autorisée.
- Une capture ratée consomme la Poké Ball.
- Après un échec, le joueur peut lancer une autre Ball s'il lui en reste et si la rencontre autorise toujours la capture.
- Une capture réussie met immédiatement fin au combat.
- La capture critique n'est pas utilisée.
- Les vérifications de secousses suivent le modèle traditionnel de la génération de référence retenue, sous réserve de validation technique de la formule exacte au moment de l'implémentation.

### 2.4 Destination du Pokémon capturé

- Si l'équipe possède moins de six Pokémon, le Pokémon capturé la rejoint.
- Si l'équipe contient déjà six Pokémon, le Pokémon capturé est envoyé automatiquement au PC.
- Lorsque l'équipe est pleine, le joueur peut choisir de remplacer un Pokémon de son équipe : le Pokémon remplacé est envoyé au PC et le nouveau Pokémon rejoint l'équipe.

Les données individuelles du Pokémon capturé (espèce, forme, niveau, sexe, talent, nature, capacités, statistiques, provenance et autres attributs applicables) doivent être conservées conformément au modèle de données des Pokémon.

## 3. Capture directe hors combat — mécanique originale Sunset Arise

### 3.1 Principe

Le joueur peut lancer directement une Poké Ball sur un Pokémon sauvage visible sur la carte, sans entrer dans le système de combat.

Cette action ne crée pas de combat et ne passe pas par les règles de capture en combat.

### 3.2 Facteurs pris en compte

Le calcul de capture directe prend en compte exclusivement :
- la difficulté de capture propre à l'espèce ;
- le niveau du Pokémon ciblé, un niveau plus élevé rendant la capture plus difficile ;
- la qualité et le niveau de la Poké Ball utilisée ;
- le bonus temporaire d'un Parfum actif.

Les PV et les statuts du Pokémon ne participent pas à ce calcul. Ils ne doivent donc pas modifier les chances de capture directe.

Les Parfums conservent leur utilité Pokémon habituelle et apportent en plus un bonus temporaire à la capture directe hors combat. Leur durée est mesurée en nombre de pas : chaque pas consommé réduit la durée restante et le bonus disparaît lorsque celle-ci atteint zéro.

### 3.3 Échec d'une tentative

Lorsqu'un Pokémon sort de la Poké Ball lors d'une tentative de capture directe :
- la Poké Ball utilisée est consommée ;
- le Pokémon reste sur la carte ;
- le joueur peut tenter à nouveau sa capture ;
- aucun combat ne se déclenche automatiquement.

### 3.4 Réussite

En cas de capture directe réussie, le Pokémon est capturé sans déclenchement de combat et rejoint l'équipe ou le PC selon les mêmes règles de capacité d'équipe que pour une capture en combat.

## 4. Apparitions massives

Les règles d'apparitions massives sont détaillées dans B2. Pour le système de capture, les Pokémon présents dans une apparition massive peuvent être ciblés par la capture directe hors combat.

Une apparition massive ne contient qu'une seule espèce, avec plusieurs individus. Elle dure sept minutes, avec un maximum de douze individus présents simultanément. Après une capture, un nouvel individu apparaît quinze secondes plus tard si le groupe compte moins de douze individus, sans jamais dépasser cette limite.

## 5. Paramètres restant à définir

Les règles de conception principales sont consignées, mais les données et paramètres suivants restent à établir avant l'implémentation :
- la liste complète des espèces et leurs taux/difficultés de capture ;
- les valeurs exactes des multiplicateurs de chaque Poké Ball disponible ;
- la formule numérique finale et les règles d'arrondi du calcul de capture directe hors combat ;
- les valeurs du modificateur de niveau pour la capture directe ;
- la valeur du bonus de capture apporté par chaque Parfum et sa durée en pas ;
- les messages, animations, effets visuels et retours d'interface des tentatives et captures ;
- les tests numériques de conformité du calcul de capture en combat à la référence historique retenue.

Ces paramètres ne remettent pas en cause les décisions de gameplay déjà validées dans cette spécification.

## 6. Références documentaires

- Pokémon capture rate et méthode de capture : https://bulbapedia.bulbagarden.net/wiki/Capture_rate
- Guide de capture Pokémon Noir 2 / Blanc 2 : https://www.smogon.com/ingame/guides/cap-bw2
- Règles de déroulement, capture directe et apparitions massives : `GEN9_ADVENTURE_BATTLE_FLOW_AND_SAVE_STATE.md`
- Règles du sac et des Poké Balls : `GEN9_ADVENTURE_BAG_AND_BATTLE_ITEM_USE.md`

## 7. Statut

Cette spécification documente les règles de conception B6. Elle ne constitue pas une implémentation du système de capture ni une certification de ses calculs. Aucun moteur de combat ou de capture Sunset Arise n'a été programmé dans le cadre de cette étape.
