# B6 — Système de capture des Pokémon

Date : 20 décembre 2026 — mise à jour de la formule de capture directe  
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

La capture en combat reprend le calcul de la génération V de Noir 2 / Blanc 2, en supprimant entièrement le tirage de capture critique. Les opérations intermédiaires utilisent une précision fixe de 1/4096 ; elles ne doivent pas être remplacées par un simple calcul flottant suivi d'un arrondi final.

Pour rendre les arrondis reproductibles, on définit :
- `R(x) = round(x × 4096) / 4096` (arrondi au plus proche, demi-unité vers le haut) ;
- `D(x) = floor(x × 4096) / 4096` (arrondi inférieur à la précision 1/4096).

Avec `M` = PV maximum, `H` = PV actuels, `C` = taux de capture de l'espèce, `B` = multiplicateur de la Ball, `S` = multiplicateur de statut, `G` = modificateur d'herbe sombre et `E` = multiplicateur Entralink exprimé en pourcentage, le calcul exact est effectué dans cet ordre :

1. `q1 = R((3 × M − 2 × H) × G)`
2. `q2 = R(q1 × C × B)`
3. `q3 = D(q2 / (3 × M))`
4. `q4 = R(q3 × S)`
5. `X = D(q4 × E / 100)`

Dans Sunset Arise, `G = 1` et `E = 100` : aucun malus d'herbe sombre ni Entralink/Capture Power n'est appliqué. Le multiplicateur de statut `S` vaut 2,5 pour sommeil ou gel, 1,5 pour paralysie, brûlure ou empoisonnement, et 1 sans statut.

Si `X ≥ 255`, la capture est garantie. Sinon, calculer le seuil de secousse dans cet ordre, avec arrondi `R` après chaque opération indiquée :

1. `r1 = R(255 / X)`
2. `r2 = R(sqrt(r1))`
3. `r3 = R(sqrt(r2))`
4. `Y = floor(R(65536 / r3))`

Effectuer trois contrôles indépendants avec un entier aléatoire uniforme compris entre 0 et 65 535. Chaque contrôle réussit si le tirage est strictement inférieur à `Y`. La capture réussit uniquement si les trois contrôles passent. Aucun tirage ni contrôle de capture critique n'est effectué.

Le facteur « herbe sombre » de Noir 2 / Blanc 2 vaut 1 par défaut dans Sunset Arise ; il ne doit pas être appliqué simplement parce qu'une zone est constituée de hautes herbes. Les Pass Powers/Capture Powers valent également 1 et sont absents tant qu'un système équivalent n'est pas explicitement retenu. Le multiplicateur de chaque Ball dépend de la liste d'objets réellement retenue dans l'inventaire général.

### 2.2.1 Cas numériques de référence — contrôle sans capture critique

Les vecteurs ci-dessous utilisent une cible fictive à 100 PV maximum et 1 PV actuel, avec un taux d'espèce de 45. Ils isolent les multiplicateurs de Ball et de statut afin de contrôler l'ordre des arrondis Gen V. Les valeurs sont obtenues avec `G = 1` et `E = 100`.

| Cas | Ball | Statut | X (précision 1/4096) | Seuil Y | Probabilité théorique approximative |
|---|---|---|---:|---:|---:|
| A | Poké Ball ×1 | Aucun | 44,699951 | 42 406 | 27,09 % |
| B | Super Ball ×1,5 | Aucun | 67,049805 | 46 929 | 36,72 % |
| C | Hyper Ball / Ultra Ball ×2 | Aucun | 89,399902 | 50 429 | 45,56 % |
| D | Hyper Ball / Ultra Ball ×2 | Paralysie, brûlure ou poison ×1,5 | 134,099854 | 55 807 | 61,75 % |
| E | Hyper Ball / Ultra Ball ×2 | Sommeil ou gel ×2,5 | 223,499756 | 63 414 | 90,60 % |

Pour le cas C :
- `X = 89,39990234375`, soit `366182 / 4096` ;
- `Y = 50429` après les arrondis intermédiaires successifs ;
- trois contrôles indépendants sont effectués ; chacun réussit si le tirage entier uniforme de 0 à 65 535 est inférieur à `50429` ;
- probabilité théorique : `(50429 / 65536)^3 ≈ 45,56 %`.

Le seuil antérieurement indiqué à 50 428 provenait d'une formule simplifiée à précision insuffisante ; il est remplacé par la valeur exacte de 50 429.

**Vecteur de capture garantie :** avec les mêmes PV, un taux d'espèce de 255 et une Ultra Ball ×2, `X = 506,599853515625`, donc `X ≥ 255` et la capture est garantie sans contrôle de secousse. La Master Ball reste garantie indépendamment du calcul.

Ces vecteurs contrôlent les arrondis de base, les multiplicateurs de statut, les Balls ×1 / ×1,5 / ×2 et le seuil de capture garantie. Ils ne certifient pas encore tous les multiplicateurs conditionnels des Balls, l'intégration du générateur aléatoire ou l'ensemble des espèces.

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


### 3.2.1 Formule numérique approuvée — capture directe hors combat

La capture directe utilise une probabilité propre à Sunset Arise, distincte du calcul Gen V employé en combat. La formule de référence est :

`P = min(95, C × B × L × F)`

où :
- `C` est la chance de base de l'espèce, exprimée en pourcentage ;
- `B` est le multiplicateur de la Ball ;
- `L` est le modificateur de niveau ;
- `F` est le multiplicateur du Parfum actif ;
- `P` est la probabilité finale, plafonnée à 95 % pour les Balls ordinaires.

Aucun arrondi intermédiaire n'est appliqué. L'affichage peut arrondir la probabilité à une décimale, sans modifier la valeur utilisée pour le tirage aléatoire. La Master Ball garantit la capture et ne dépend pas de cette formule.

**Valeurs de base par difficulté d'espèce :**

| Classe indicative | Chance de base C |
|---|---:|
| Très commune | 70 % |
| Commune | 55 % |
| Peu commune | 40 % |
| Rare | 25 % |
| Très rare | 12 % |
| Exceptionnelle | 5 % |

Ces classes servent de valeurs de départ. Chaque espèce reçoit une valeur `C` explicite dans les données du jeu ; elle peut être ajustée individuellement sans changer la formule.

**Multiplicateurs des Balls de référence :**

| Ball | Multiplicateur B |
|---|---:|
| Poké Ball | ×1 |
| Super Ball | ×1,5 |
| Hyper Ball | ×2 |
| Master Ball | Capture garantie |

Les autres Balls éventuelles devront recevoir un multiplicateur lorsqu'elles seront confirmées dans le contenu final.

**Modificateur de niveau :**

`L = 1 / (1 + 0,01 × (N − 1))`

`N` est le niveau du Pokémon ciblé, compris entre 1 et 100.

| Niveau N | Modificateur L |
|---:|---:|
| 1 | ×1,000 |
| 20 | ×0,840 |
| 50 | ×0,671 |
| 75 | ×0,575 |
| 100 | ×0,503 |

**Bonus du Parfum :**
- Un Parfum actif applique le multiplicateur `F = 1,25` (bonus relatif de 25 %).
- La durée initiale proposée et approuvée est de 100 pas.
- Chaque pas parcouru retire un pas à la durée restante.
- Lorsque la durée atteint zéro, le bonus cesse immédiatement.
- Un seul bonus de Parfum peut être actif à la fois ; les bonus ne se cumulent pas. L'activation d'un autre Parfum remplace le bonus actif et réinitialise sa durée à 100 pas.
- Ces paramètres constituent la règle commune initiale des Parfums retenus ; leur disponibilité et leur éventuelle différenciation restent liées à l'inventaire final des objets.

**Exemples de contrôle :**

| Situation | Probabilité finale |
|---|---:|
| Espèce commune (55 %), niveau 5, Poké Ball | 52,9 % |
| Espèce commune (55 %), niveau 20, Super Ball | 69,3 % |
| Espèce rare (25 %), niveau 50, Poké Ball | 16,8 % |
| Espèce rare (25 %), niveau 50, Hyper Ball | 33,6 % |
| Espèce rare (25 %), niveau 50, Hyper Ball + Parfum | 42,0 % |
| Espèce exceptionnelle (5 %), niveau 70, Hyper Ball + Parfum | 7,4 % |

Les PV et statuts ne sont jamais lus par ce calcul. Un échec consomme la Ball, laisse le Pokémon sur la carte et autorise une nouvelle tentative sans déclencher automatiquement un combat.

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
- les valeurs exactes des multiplicateurs conditionnels de chaque Poké Ball disponible ;
- les valeurs individuelles de difficulté `C` pour chaque espèce en capture directe ;
- les multiplicateurs de capture directe des autres Balls éventuelles, au-delà de la Poké Ball, Super Ball, Hyper Ball et Master Ball déjà définies ;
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
