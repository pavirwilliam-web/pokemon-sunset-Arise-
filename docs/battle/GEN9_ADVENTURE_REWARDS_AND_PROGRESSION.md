# B4 — Récompenses et progression après combat

**Projet :** Pokémon Sunset Arise  
**Statut :** spécification de référence — règles Pokémon de progression reprises, avec les récompenses personnalisées du projet. Les paramètres de contenu encore inconnus sont signalés.  
**Référence fonctionnelle retenue pour cette spécification :** Pokémon Noir 2 / Blanc 2 (Gen 5, DS), y compris le partage d'expérience et la formule d'expérience de cette génération. Les règles personnalisées de Sunset Arise prévalent.

Ce document couvre les récompenses de combat et la progression des Pokémon et du protagoniste. Il ne constitue pas une implémentation.

## 1. Principes généraux

- Les combats sauvages et les combats contre des dresseurs peuvent faire progresser les Pokémon de l'équipe.
- L'expérience des Pokémon provient des combats et des autres moyens Pokémon explicitement prévus par le jeu ; les quêtes ne donnent pas directement d'expérience aux Pokémon dans Sunset Arise.
- Le protagoniste possède une progression indépendante : son expérience et son niveau de dresseur ne sont pas ceux des Pokémon.
- Les récompenses de combat propres à Sunset Arise, déjà définies dans B2, prévalent sur les récompenses monétaires standard des jeux Pokémon.

## 2. Expérience gagnée par les Pokémon

### 2.1 Attribution après K.-O. adverse

- Lorsqu'un Pokémon adverse est mis K.-O., les Pokémon du joueur ayant participé au combat et encore capables de recevoir de l'expérience obtiennent leur part.
- Un Pokémon ayant participé n'a pas besoin d'avoir porté le coup final.
- Un Pokémon K.-O. ne reçoit pas d'expérience pour ce K.-O.
- La quantité dépend notamment de l'espèce et du niveau du Pokémon vaincu, du niveau du Pokémon bénéficiaire et du contexte du combat.
- Un combat contre un dresseur applique le bonus de récompense d'expérience prévu par les règles Pokémon de référence.
- L'expérience est attribuée à chaque adversaire vaincu, et non uniquement à la fin du combat complet. En cas de plusieurs K.-O. provoqués par la même action, les gains sont traités successivement ; si un gain fait monter un Pokémon de niveau, le niveau nouvellement atteint sert au calcul du gain suivant.

### 2.2 Multi Exp personnalisé de Sunset Arise

Le Multi Exp de Sunset Arise est un objet rare commun, et non un objet tenu :
- le joueur peut l'activer ou le désactiver depuis le sac ;
- lorsqu'il est désactivé, seuls les Pokémon ayant participé au combat reçoivent l'expérience ;
- lorsqu'il est activé, chaque Pokémon ayant participé au combat reçoit 100 % de son expérience individuelle normale, même s'il a été remplacé avant le K.-O. adverse ;
- la participation signifie que le Pokémon a été envoyé sur le terrain au moins une fois pendant le combat. Il n'a pas besoin d'avoir attaqué, infligé des dégâts ou porté le coup final ;
- un Pokémon K.-O. ne reçoit pas d'expérience pour le K.-O. concerné ;
- les Pokémon qui n'ont jamais été envoyés au combat reçoivent ensemble une enveloppe supplémentaire égale à 60 % de l'expérience attribuée au Pokémon participant qui a mis l'adversaire K.-O. Cette enveloppe est répartie équitablement entre les Pokémon de l'équipe qui n'ont jamais participé ;
- la part de réserve est donc un partage d'une enveloppe fixe : elle n'est pas de 60 % par Pokémon. Si cinq Pokémon sont restés en réserve, ils se partagent les 60 % en cinq parts égales ; s'il n'en reste que deux, ils se partagent cette même enveloppe en deux parts ;
- si les six Pokémon ont tous participé, il n'existe aucun bénéficiaire de réserve et aucune enveloppe de réserve n'est distribuée ;
- un Pokémon qui n'a jamais participé ne reçoit pas d'EV. Tout Pokémon ayant participé au combat reçoit les EV associés aux K.-O. adverses concernés, même s'il a ensuite été remplacé ;
- la règle de réserve est propre à Sunset Arise et remplace le partage officiel des jeux récents. La formule Gen V reste la référence de calcul de l'expérience individuelle, sous réserve de l'adaptation nécessaire à cette distribution personnalisée.

**Exemples de distribution :**
- Si le Pokémon qui met K.-O. l'adversaire reçoit 1 000 EXP et que cinq Pokémon n'ont jamais participé, l'enveloppe de réserve est de 600 EXP : chacun des cinq reçoit 120 EXP.
- Si deux Pokémon n'ont jamais participé, ils se partagent les mêmes 600 EXP : chacun reçoit 300 EXP.
- Si un Pokémon participe, est remplacé, puis qu'un autre Pokémon termine le combat, les deux participants reçoivent chacun 100 % de leur EXP individuelle. Les Pokémon restés en réserve se partagent l'enveloppe de 60 % calculée à partir de l'EXP du Pokémon qui a porté le K.-O.
- Si les six Pokémon entrent successivement sur le terrain, ils sont tous considérés comme participants : chacun reçoit 100 % de son EXP individuelle et aucune part de réserve n'est créée.

La répartition de réserve est calculée après détermination de l'EXP individuelle finale du Pokémon participant ayant porté le K.-O., après multiplicateurs et plafond B2W2. La règle d'arrondi proposée et ses cas de bord sont détaillés en §2.2.1 ; ils restent soumis à l'approbation du propriétaire avant clôture de P1.10. Le total attribué aux réserves ne doit jamais dépasser l'enveloppe de 60 %.

### 2.2.1 Arrondis, admissibilité et cas limites de la réserve — proposition à valider

Cette sous-section formalise une proposition déterministe compatible avec les invariants déjà approuvés (enveloppe unique de 60 %, partage équitable, aucun dépassement). **Elle ne devient une règle approuvée qu'après validation du propriétaire.**

Soit :
- `X` : EXP entière effectivement attribuée au Pokémon participant ayant mis le Pokémon adverse K.-O., après calcul Gen V, multiplicateurs personnels et plafond de 100 000 EXP pour ce K.-O. ;
- `E = floor(0,60 × X)` : enveloppe entière de réserve ;
- `n` : nombre de Pokémon de l'équipe actuelle qui n'ont jamais été envoyés sur le terrain avant le K.-O. concerné et qui sont encore admissibles à recevoir de l'EXP (notamment niveau inférieur à 100).

**Répartition proposée :**
1. Si le Multi Exp est désactivé, aucune enveloppe de réserve n'est créée.
2. Si le Multi Exp est activé mais que `n = 0`, aucune enveloppe n'est distribuée.
3. Si `X = 0`, l'enveloppe est nulle.
4. Sinon, chaque réserviste admissible reçoit `floor(E / n)` EXP.
5. Le reliquat `E mod n` n'est pas distribué. Ce choix conserve une part identique pour chaque réserviste et garantit que le total attribué ne dépasse jamais l'enveloppe.
6. Les multiplicateurs propres au Pokémon qui a porté le K.-O. sont déjà inclus dans `X`. Aucun multiplicateur personnel supplémentaire n'est appliqué une seconde fois aux parts de réserve.
7. Les réservistes ne reçoivent toujours aucun EV ; les EV restent attribués uniquement aux Pokémon ayant participé, selon §3.

**Interprétation proposée du calcul individuel :**
- Multi Exp désactivé : le diviseur Gen V `s` est le nombre de participants admissibles non K.-O. pour ce K.-O. ; ils se partagent la récompense selon la formule Gen V.
- Multi Exp activé : chaque participant admissible reçoit son calcul individuel complet, avec `s = 1` pour son calcul personnel ; la distribution standard de l'Exp. Share Gen V n'est pas cumulée avec le Multi Exp personnalisé, qui la remplace.
- Le Multi Exp reste l'objet commun activable/désactivable depuis le sac décrit en §2.2, et non un objet tenu ni une seconde catégorie de bénéficiaires « Exp. Share ».

**Participation et admissibilité proposées, évaluées pour chaque K.-O. :**
- Un participant est un Pokémon déjà envoyé sur le terrain au moins une fois avant le K.-O. concerné ; il reste participant après avoir été remplacé.
- Un Pokémon K.-O. au moment de l'attribution ne reçoit pas l'EXP de ce K.-O. S'il avait déjà participé, il ne devient pas pour autant un réserviste.
- Un Pokémon envoyé sur le terrain après un K.-O. ne reçoit pas rétroactivement l'EXP individuelle réservée aux participants pour ce K.-O.
- **Clarification temporelle proposée (P1-10-E, non approuvée) :** le statut de réserviste est évalué à l'instant du K.-O. Un Pokémon qui faisait déjà partie de l'équipe à cet instant, n'avait pas encore participé et était admissible peut recevoir sa part de l'enveloppe de réserve même s'il entre sur le terrain plus tard ; cette entrée ultérieure ne lui donne pas rétroactivement le statut de participant pour ce K.-O. Un Pokémon ajouté à l'équipe après le K.-O. n'entre pas dans le calcul de réserve de ce K.-O.
- Un réserviste est un membre de l'équipe au moment du K.-O. qui n'a jamais été envoyé sur le terrain avant ce K.-O. ; les Pokémon du PC ne sont pas concernés.
- Un Pokémon de niveau 100 est exclu des bénéficiaires admissibles, conformément à §2.4.
- Chaque K.-O. est traité séparément et dans l'ordre de résolution. Une montée de niveau acquise sur un K.-O. est prise en compte pour le calcul du K.-O. suivant.

**Exemples numériques de contrôle de la réserve :**

| EXP finale attribuée au participant ayant mis K.-O. (`X`) | Réservistes admissibles (`n`) | Enveloppe `E = floor(0,60 × X)` | Part par réserviste | Reliquat non distribué |
|---:|---:|---:|---:|---:|
| 1 000 | 5 | 600 | 120 | 0 |
| 1 000 | 4 | 600 | 150 | 0 |
| 1 000 | 3 | 600 | 200 | 0 |
| 1 003 | 4 | 601 | 150 | 1 |
| 4 339 | 2 | 2 603 | 1 301 | 1 |
| 4 339 | 3 | 2 603 | 867 | 2 |
| 4 339 | 5 | 2 603 | 520 | 3 |
| 4 339 | 0 | 2 603 | aucune distribution | 2 603 non distribués |

Pour le vecteur Gen V de §2.5 (Zekrom niveau 62, bénéficiaire niveau 55, 4 339 EXP pour un calcul individuel sans bonus) :
- Multi Exp désactivé, trois participants admissibles de même niveau : le vecteur Gen V donne 1 446 EXP à chacun, comme indiqué en §2.4 ; aucune réserve ne reçoit d'EXP.
- Multi Exp activé, trois participants admissibles de même niveau : chacun reçoit 4 339 EXP (calcul individuel avec `s = 1`). Si trois autres Pokémon sont réservistes admissibles, l'enveloppe vaut 2 603 EXP et chacun reçoit 867 EXP ; deux points d'EXP restent non distribués.
- Si les six Pokémon ont participé, chacun reçoit son EXP individuelle complète avec le Multi Exp actif et aucune enveloppe de réserve n'est créée.
- Si le Pokémon ayant porté le K.-O. est remplacé mais n'est pas K.-O., il reste admissible et sa propre EXP finale sert de base à l'enveloppe.
- Si le Pokémon ayant porté le K.-O. est lui-même K.-O. au moment de l'attribution, il ne reçoit pas d'EXP. La création éventuelle d'une enveloppe à partir d'un K.-O. simultané ou d'un K.-O. provoqué par un effet résiduel/environnemental reste à arbitrer par le propriétaire ; aucun bénéficiaire de réserve ne doit être inventé dans ce cas.

**Décisions propriétaire encore nécessaires :**
1. Valider ou remplacer la règle `floor(0,60 × X)`, la division entière `floor(E / n)` et la perte du reliquat.
2. Valider l'interprétation `s = 1` par participant lorsque le Multi Exp personnalisé est actif, et la suppression de toute distribution Exp. Share Gen V parallèle.
3. Arbitrer les K.-O. sans participant identifiable comme auteur (dégâts résiduels, environnement, auto-K.-O.) et les K.-O. simultanés du Pokémon qui a porté le K.-O.
4. Confirmer que les Pokémon de niveau 100 sont exclus du dénominateur des réservistes, plutôt que comptés puis privés de leur part.
5. Confirmer la règle temporelle P1-10-E : le statut participant et l'admissibilité à la réserve sont évalués séparément au moment de chaque K.-O. ; une entrée ultérieure ne crée pas de participation rétroactive, mais ne supprime pas une part de réserve déjà due à un membre admissible de l'équipe à cet instant ; un membre ajouté après le K.-O. est exclu.

### 2.2.2 Matrice de cas limites et vecteurs de décision

Cette matrice sépare les invariants déjà écrits dans B4 des interprétations encore proposées et des situations qui exigent un arbitrage. Elle sert de base de revue documentaire et de futurs cas de conformité ; elle ne constitue pas un résultat de test moteur.

| Situation par K.-O. | Règle / résultat attendu | Statut |
|---|---|---|
| Multi Exp désactivé | Seuls les participants admissibles reçoivent l'EXP ; le partage individuel suit le diviseur Gen V défini en §2.3. Aucun gain de réserve. | Règle B4 |
| Multi Exp activé, participant toujours sur le terrain | Le participant admissible reçoit 100 % de son EXP individuelle normale ; il peut aussi être la base de calcul de l'enveloppe de réserve s'il porte le K.-O. | Principe B4 |
| Multi Exp activé, participant remplacé avant le K.-O. | Il reste participant et reçoit 100 % de son EXP individuelle normale s'il est admissible au moment du K.-O. | Règle B4 |
| Participant K.-O. au moment de l'attribution | Il ne reçoit pas l'EXP du K.-O. concerné. S'il avait déjà été envoyé au combat, il ne devient pas un réserviste. | Règle B4 |
| Pokémon jamais envoyé au combat, présent dans l'équipe | Il peut être réserviste si admissible ; il partage l'enveloppe unique de 60 % et ne reçoit aucun EV du combat. | Principe B4 |
| Pokémon du PC | Il n'appartient pas à l'équipe bénéficiaire et ne participe pas au partage de réserve. | Interprétation explicitée en §2.2.1 |
| Pokémon envoyé sur le terrain après le K.-O. | Pas d'EXP individuelle rétroactive de participant ; une part de réserve reste possible si le Pokémon appartenait déjà à l'équipe et était admissible au moment du K.-O. ; un Pokémon ajouté après le K.-O. est exclu de ce calcul. | Proposition P1-10-E, à confirmer |
| Six Pokémon tous envoyés au combat | Aucun réserviste ; aucune enveloppe n'est distribuée. | Règle B4 |
| Réserviste niveau 100 | Exclusion du nombre de réservistes admissibles n. | Proposition §2.2.1, arbitrage propriétaire requis |
| Enveloppe non divisible par n | Avec la proposition actuelle, chaque part vaut floor(E/n) et le reliquat E mod n reste non distribué. | Proposition §2.2.1, arbitrage propriétaire requis |
| K.-O. par dégâts résiduels, environnement ou auto-K.-O. | L'identité du participant de référence et la création éventuelle d'une enveloppe ne sont pas fixées. | Arbitrage propriétaire requis |
| K.-O. simultané du participant qui aurait servi de base | L'EXP de ce participant peut être nulle en raison de son K.-O. ; la source de calcul de l'enveloppe n'est pas définie. | Arbitrage propriétaire requis |

**Vecteurs arithmétiques supplémentaires pour la proposition actuelle :**

| X EXP attribuée au participant de référence | E = floor(0,60 × X) | n réservistes admissibles | Part proposée floor(E/n) | Reliquat |
|---:|---:|---:|---:|---:|
| 1 | 0 | 5 | 0 | 0 |
| 0 | 0 | 5 | 0 | 0 |
| 1 003 | 601 | 4 | 150 | 1 |
| 4 339 | 2 603 | 2 | 1 301 | 1 |
| 4 339 | 2 603 | 3 | 867 | 2 |
| 4 339 | 2 603 | 5 | 520 | 3 |
| 4 339 | 2 603 | 0 | aucune distribution | 2 603 |

Les lignes X = 1, X = 0 et n = 0 vérifient les frontières arithmétiques de la proposition. Elles ne déterminent pas l'admissibilité fonctionnelle d'un cas réel.

**Contrôles d'acceptation documentaire :**
1. Une part de réserve ne peut jamais être calculée comme 60 % par réserviste.
2. La somme attribuée aux réservistes ne peut jamais dépasser E, donc jamais dépasser 60 % de X.
3. Un participant remplacé reste participant ; un Pokémon K.-O. n'obtient pas l'EXP du K.-O. concerné.
4. Les réservistes ne reçoivent pas d'EV.
5. Le Multi Exp désactivé ne crée aucune enveloppe de réserve.
6. Un K.-O. ne doit pas produire un gain rétroactif pour un Pokémon entré après sa résolution.
7. La politique exacte de s = 1 en Multi Exp actif, celle du reliquat et la portée temporelle participation/réserve (P1-10-E) restent des propositions tant que le propriétaire ne les a pas approuvées.

#### 2.2.3 Table complète de partage et séquence multi-K.-O. — calcul conditionnel

Les tableaux suivants complètent les exemples numériques en couvrant chaque nombre possible de réservistes (1 à 5 dans une équipe de six) pour deux valeurs de référence déjà utilisées dans B4. **Ils illustrent uniquement la proposition** E = floor(0,60 × X), puis part = floor(E/n) ; ils ne rendent pas ces arrondis ou le reliquat normatifs avant décision du propriétaire.

| EXP finale du participant de référence X | Enveloppe E proposée | Réservistes admissibles n | EXP proposée par réserviste | Reliquat non distribué |
|---:|---:|---:|---:|---:|
| 1 000 | 600 | 1 | 600 | 0 |
| 1 000 | 600 | 2 | 300 | 0 |
| 1 000 | 600 | 3 | 200 | 0 |
| 1 000 | 600 | 4 | 150 | 0 |
| 1 000 | 600 | 5 | 120 | 0 |
| 4 339 | 2 603 | 1 | 2 603 | 0 |
| 4 339 | 2 603 | 2 | 1 301 | 1 |
| 4 339 | 2 603 | 3 | 867 | 2 |
| 4 339 | 2 603 | 4 | 650 | 3 |
| 4 339 | 2 603 | 5 | 520 | 3 |

**Séquence illustrative sur deux K.-O. (Multi Exp actif, sous réserve d'approbation des calculs proposés) :**
1. L'équipe contient A, B, C, D, E et F. A et B ont déjà participé ; C à F n'ont jamais été envoyés sur le terrain.
2. A porte un K.-O. et reçoit une EXP finale de référence X = 1 000. L'enveloppe proposée vaut 600 ; C, D, E et F recevraient chacun 150. Les participants admissibles reçoivent séparément leur EXP individuelle complète selon le principe B4.
3. Avant le K.-O. suivant, C est envoyé sur le terrain. Il devient participant pour les K.-O. ultérieurs, mais ne reçoit pas rétroactivement l'EXP du premier K.-O.
4. B porte le K.-O. suivant avec X = 4 339. Les réservistes de ce K.-O. sont maintenant D, E et F : l'enveloppe proposée vaut 2 603 ; chacun recevrait 867 et le reliquat proposé de 2 EXP resterait non distribué.
5. Les EV restent attribués selon §3 : seuls les Pokémon ayant participé reçoivent les EV associés, indépendamment du partage d'EXP de réserve.

Cette séquence illustre la lecture « par K.-O. » de la proposition : le statut participant/réserviste est réévalué pour chaque K.-O. Elle ne tranche ni les quatre décisions du propriétaire, ni les cas d'auteur de K.-O. non identifiable/simultané. Les nombres sont des vecteurs arithmétiques documentaires, pas des résultats de test moteur.

## 2.3 Formule et facteurs

La formule de calcul suit la génération V, afin de rester cohérente avec le modèle DS de l'Exp. Share retenu ci-dessus. Elle applique la mise à l'échelle selon le niveau du bénéficiaire et prend en compte :
- la récompense de base de l'espèce vaincue ;
- le niveau du Pokémon vaincu ;
- le niveau du Pokémon qui reçoit l'expérience ;
- le bonus éventuel d'un combat contre un dresseur ;
- le mode Multi Exp activé/désactivé et la répartition personnalisée des participants/réservistes ;
- les multiplicateurs applicables, par exemple un Pokémon échangé ou un Pokémon tenant un Œuf Chance, si ces systèmes et objets sont disponibles.

La formule de référence Gen V est la formule mise à l'échelle suivante. Son ordre d'opérations est important : la répartition de l'expérience intervient avant le facteur lié à la différence de niveau, puis les multiplicateurs personnels sont appliqués après le terme de base.

`EXP = (((b × L / 5) × a / s × (N / D)) + 1) × t × e × p`

Avec :
- `b` : rendement de base en expérience de l'espèce vaincue ;
- `L` : niveau du Pokémon vaincu ;
- `Lp` : niveau du Pokémon bénéficiaire au moment du calcul ;
- `N = floor(sqrt(2L + 10) × (2L + 10)^2)` ;
- `D = floor(sqrt(L + Lp + 10) × (L + Lp + 10)^2)` ; les racines carrées intermédiaires suivent la précision Gen V (multiple de 1/4096, arrondi standard) ;
- `a = 1,5` si le Pokémon vaincu appartient à un Dresseur, sinon `1` ;
- `s` : pour la formule Gen V de référence, nombre de participants non K.-O. lorsque le Multi Exp Sunset Arise est désactivé ; lorsque le Multi Exp personnalisé est activé, `s = 1` pour calculer séparément l'EXP individuelle complète de chaque participant (interprétation proposée en §2.2.1, en attente d'approbation). Le partage standard entre détenteurs d'Exp. Share Gen V n'est pas activé en parallèle dans la règle actuelle du projet ;
- `t` : multiplicateur de provenance (1 pour le Dresseur d'origine ; 1,5 pour un Pokémon échangé ; environ 1,7, représenté en Gen V par `6963/4096`, pour un Pokémon échangé provenant d'une version de langue différente). Le bonus de langue remplace ici le multiplicateur 1,5 ; il ne s'y ajoute pas.
- `e` : 1,5 si le bénéficiaire tient un Œuf Chance, sinon 1 ;
- `p` : multiplicateur de pouvoir d'expérience Gen V, égal à 1 en l'absence d'un tel pouvoir.

Les divisions entières et arrondis intermédiaires suivent la référence Gen V ; les multiplicateurs sont arrondis selon cette génération après chaque étape. Dans Noir 2 / Blanc 2, un Pokémon ne peut pas recevoir plus de 100 000 points d'expérience d'un même K.-O. : le gain est plafonné à 100 000. Ce plafond est inclus dans la référence B2W2 retenue pour Sunset Arise. Les systèmes de provenance multilingue et de pouvoir d'expérience ne sont pas activés par cette seule référence : ils ne seront appliqués que si le contenu les prévoit.

### 2.4 Batterie de tests numériques — formule Gen V

Les vecteurs ci-dessous contrôlent la formule officielle avant adaptation au Multi Exp personnalisé. Ils utilisent le même cas de référence : Zekrom niveau 62, base EXP 306, bénéficiaire niveau 55, donc `N = 207857`, `D = 181766` et `Z = 3794` avant bonus de Dresseur et partage.

| Cas | Calcul intermédiaire | Résultat attendu |
|---|---|---:|
| Sauvage, 1 participant | `floor(3794 × N / D) + 1` | 4 339 |
| Sauvage, 2 participants | `floor(floor(3794 / 2) × N / D) + 1` | 2 170 chacun |
| Sauvage, 3 participants | Même calcul avec partage par 3 | 1 446 chacun |
| Sauvage, 4 participants | Même calcul avec partage par 4 | 1 085 chacun |
| Sauvage, 5 participants | Même calcul avec partage par 5 | 867 chacun |
| Sauvage, 6 participants | Même calcul avec partage par 6 | 723 chacun |
| Dresseur, 1 participant | `Z = floor(3794 × 1,5) = 5691`, puis mise à l'échelle | 6 508 |
| Œuf Chance, sauvage, 1 participant | `round_gen5(4339 × 1,5)` ; les demi-unités exactes sont arrondies vers le bas | 6 508 |
| Échange, même langue | `round_gen5(4339 × 1,5)` | 6 508 |
| Échange interlangue | `round_gen5(4339 × 6963 / 4096)` | 7 376 |
| Dresseur + Œuf Chance | `round_gen5(6508 × 1,5)` | 9 762 |
| Dresseur + échange interlangue | `round_gen5(6508 × 6963 / 4096)` | 11 063 |

`round_gen5` signifie arrondi à l'entier le plus proche, avec les valeurs exactement à .5 arrondies vers le bas, conformément à la Gen V. Les cas de partage de participants ci-dessus sont des vecteurs Gen V de référence, pas la règle du Multi Exp de Sunset Arise.

Le plafond B2W2 de 100 000 EXP par K.-O. doit être testé après calcul du gain individuel final, bonus compris. Un Pokémon niveau 100 ne reçoit plus d'EXP et ne doit pas déclencher de progression de niveau ; les EV restent traités séparément selon leur propre règle.

### 2.5 Cas numérique de référence — contrôle de la formule Gen V

Le cas publié par Bulbapedia sert de vecteur de contrôle arithmétique pour le terme de base et le multiplicateur de provenance :

- Pokémon vaincu : Zekrom, niveau 62, rendement de base `b = 306`.
- Pokémon bénéficiaire : niveau 55 ; combat sauvage ; un seul participant ; aucun Exp. Share, Œuf Chance ou pouvoir d'expérience.
- Niveaux : `L = 62`, `Lp = 55`, `X = 2L + 10 = 134`, `Y = L + Lp + 10 = 127`.
- Après l'arrondi des racines carrées à la précision Gen V (multiple de `1/4096`) et le calcul des termes entiers : `N = 207857`, `D = 181766`.
- Terme de base : `floor(306 × 62 / 5) = 3794`.
- Terme mis à l'échelle : `floor(3794 × 207857 / 181766) = 4338`.
- Ajout de la constante : `4338 + 1 = 4339` XP.
- Si le Pokémon bénéficiaire est un Pokémon échangé provenant d'une version de langue différente : arrondi Gen V de `4339 × 6963/4096`, soit **7 376 XP**.

**Résultat attendu du test :** 4 339 XP sans bonus de provenance ; 7 376 XP avec le bonus d'échange interlangue. Ce vecteur contrôle le calcul de base et le multiplicateur interlangue. Il ne certifie pas à lui seul les cas avec bonus de Dresseur, Exp. Share, Œuf Chance, pouvoir d'expérience, plusieurs participants ou plafond B2W2 ; ces cas nécessitent des vecteurs distincts avant implémentation.

## 3. Points d'effort (EV)

- Tout Pokémon envoyé sur le terrain au moins une fois pendant le combat reçoit les EV associés aux espèces adverses vaincues, selon les données de rendement correspondantes, même s'il a ensuite été remplacé avant le K.-O.
- Un Pokémon qui n'a jamais été envoyé au combat ne reçoit pas les EV du combat, même si le Multi Exp lui attribue une part d'expérience.
- Les EV d'un Pokémon ayant participé restent acquis après son retrait du terrain.
- La référence Noir 2 / Blanc 2 permet de gagner des EV au niveau 100 ; cette propriété est conservée pour Sunset Arise.
- Plafonds personnalisés déjà retenus pour Sunset Arise : 252 EV par statistique et 510 EV au total par Pokémon.
- Les six objets Pouvoir ajoutent les EV correspondant à leur statistique selon leurs effets documentés ; leur vente est prévue à la Mew Caf.
- Les objets tenus qui modifient le gain d'EV et les autres multiplicateurs éventuels ne s'appliquent que s'ils sont présents dans le contenu et si leurs effets sont documentés.
- Les EV sont plafonnés indépendamment par statistique et au total : un gain qui dépasserait l'un des plafonds est tronqué au maximum autorisé, sans transférer l'excédent vers une autre statistique.

### 3.1 Batterie de tests EV — vecteur Zekrom

Zekrom donne 3 EV en Attaque. Ce rendement permet de vérifier les objets Pouvoir et les plafonds avec un vecteur simple.

| Configuration du Pokémon bénéficiaire | EV attendus |
|---|---:|
| Participe, aucun objet spécial | +3 Attaque |
| Participe, Poignée Pouvoir | +3 Attaque et +4 Attaque supplémentaires, soit +7 |
| Participe, Pokérus seul (si retenu) | +6 Attaque |
| Participe, Poignée Pouvoir + Pokérus (si retenu) | (3 + 4) × 2 = +14 Attaque |
| A participé puis a été remplacé, sans objet spécial | +3 Attaque |
| N'est jamais entré au combat, même avec Multi Exp activé | +0 EV |

Les objets Pouvoir Gen IV–VI ajoutent 4 EV à leur statistique et leur bonus est doublé par le Pokérus. Le Pokérus n'est pas présumé intégré à Sunset Arise : ces lignes servent de tests de référence uniquement si cette mécanique est retenue. Les objets Pouvoir réduisent aussi la Vitesse du porteur de moitié tant qu'il les tient, conformément à la référence officielle. Dans Sunset Arise, seuls les Pokémon ayant participé au combat gagnent les EV de ce combat ; les réserves qui n'ont jamais été envoyées sur le terrain n'en gagnent pas.

Tests de plafonds :
- À 250 EV dans une statistique, un gain potentiel de 7 ne doit attribuer que 2 EV.
- À 252 EV dans une statistique, aucun EV supplémentaire n'est attribué à cette statistique.
- À 508 EV au total, un gain potentiel de 7 ne doit attribuer que 2 EV au total.
- À 510 EV au total, aucun EV supplémentaire n'est attribué.
- Un Pokémon niveau 100 peut encore gagner les EV auxquels il est admissible.
- Les EV gagnés doivent être enregistrés même si le Pokémon ne monte pas de niveau.

Les rendements EV de chaque espèce proviennent des données Pokémon retenues et ne sont pas fixés ici individuellement.

## 4. Montée de niveau et statistiques

- Lorsqu'un Pokémon accumule suffisamment d'expérience pour atteindre le seuil suivant, son niveau augmente.
- Les statistiques sont recalculées selon les statistiques de base de l'espèce, le niveau, les IV, les EV et la nature.
- Plusieurs niveaux peuvent être gagnés à la suite si l'expérience reçue dépasse plusieurs seuils.
- Le niveau maximal ordinaire est 100.
- Les PV actuels sont ajustés selon les règles normales de montée de niveau ; une montée de niveau ne doit pas être assimilée à un soin complet.
- Les gains d'EV et les autres modificateurs persistants sont pris en compte conformément à la génération de référence.

## 5. Apprentissage des capacités

- Lorsqu'un Pokémon atteint un niveau auquel son espèce apprend une capacité, le jeu lui propose cette capacité.
- Un Pokémon ne peut connaître que quatre capacités à la fois.
- S'il connaît déjà quatre capacités, le joueur choisit laquelle remplacer ; il peut également refuser d'apprendre la nouvelle capacité.
- Les capacités proposées et les niveaux d'apprentissage proviennent des données de progression validées pour Sunset Arise.
- Les capacités apprises par évolution, par CT/CS ou par un autre système sont traitées par leur système respectif et ne doivent pas être confondues avec l'apprentissage automatique par niveau.
- Si plusieurs niveaux sont gagnés après un combat, les propositions d'apprentissage sont traitées dans l'ordre des niveaux atteints.

## 6. Évolution après combat

- Une évolution déclenchée par une montée de niveau est proposée après la fin du combat, pas au milieu de celui-ci.
- Les autres conditions d'évolution restent nécessaires : niveau requis, amitié, capacité connue, objet tenu ou utilisé, moment, lieu ou toute autre condition propre à l'espèce.
- Le joueur peut refuser ou interrompre une évolution.
- Un Pokémon ne peut effectuer qu'une seule évolution déclenchée par niveau après un même combat, même s'il gagne plusieurs niveaux.
- Une évolution ne se déclenche pas à la suite d'un combat perdu par le joueur, selon la référence Gen 5.
- Un Pokémon qui a atteint les conditions d'évolution pendant le combat peut encore évoluer à la fin de celui-ci même s'il est K.-O. ; l'évolution ne le ranime pas.

Les évolutions par échange, objet, amitié ou conditions spéciales seront documentées avec le système général d'évolution et les données des espèces.

## 7. Récompenses de combat propres à Sunset Arise

Les règles déjà approuvées dans B2 sont reprises sans les remplacer :

| Source | Récompenses |
|---|---|
| Combat contre un Pokémon sauvage | Ressources |
| Combat contre un dresseur | Poképièces et ressources |
| Quête | Ressources, Poképièces et expérience du protagoniste ; aucune expérience directe pour les Pokémon |

- Les combats sauvages ne donnent pas de Poképièces selon la règle actuelle.
- Les combats contre les dresseurs donnent des Poképièces et des ressources.
- Les quantités et tables de récompenses seront définies avec les données des rencontres, des ressources et de l'économie du jeu.

## 8. Progression du protagoniste

- Le protagoniste possède une barre d'expérience indépendante de celle des Pokémon.
- Son niveau de dresseur va de 1 à 5 au maximum.
- Les quêtes donnent de l'expérience au protagoniste.
- Les quêtes ne donnent pas directement d'expérience aux Pokémon.
- Les seuils d'expérience, les récompenses de chaque niveau et les éventuels déblocages associés aux niveaux 1 à 5 restent à définir avec la progression générale du jeu.

## 9. Argent, défaite et conséquences

- Les Poképièces reçues après un combat contre un dresseur sont une récompense de Sunset Arise ; les montants seront définis par les données de rencontre.
- La règle de défaite de B2 s'applique : si toute l'équipe est K.-O., le protagoniste revient dans une ville auprès d'une personne qui soigne l'équipe.
- Les soins coûtent des Poképièces lorsque le joueur en possède ; si le joueur n'a pas assez de Poképièces, les soins sont gratuits.
- Cette règle personnalisée prévaut sur la perte d'argent et le retour au Centre Pokémon des jeux de référence.
- Aucun montant de pénalité supplémentaire en cas de défaite n'est ajouté par cette spécification.

## 10. Points restant à fixer avec les données du jeu ou la validation technique

- Les tests d'intégration du calcul d'expérience dans le moteur, y compris les vecteurs de la section 2.5 et les cas de montée de niveau multiple.
- Les tests techniques du Multi Exp personnalisé : arrondis et reliquats de l'enveloppe de 60 %, traitement des bénéficiaires K.-O. et interactions avec les bonus. **Le principe de distribution est établi** : 100 % de l'EXP individuelle pour chaque participant admissible ; une enveloppe supplémentaire unique de 60 % de l'EXP du participant ayant porté le K.-O., partagée entre les Pokémon n'ayant jamais participé. **Les détails arithmétiques et cas limites de §2.2.1–§2.2.2 restent proposés et soumis aux arbitrages du propriétaire** ; ils ne doivent pas être lus comme approuvés.
- Les rendements EV des espèces et les cas de test complets des objets/mécaniques d'entraînement effectivement retenus.
- Les seuils d'expérience des niveaux du protagoniste 1 à 5.
- Les montants de Poképièces et les quantités/types de ressources accordés par chaque rencontre.
- Les tables de récompenses des boss, dominants, champions et autres rencontres spéciales.

## 11. Sources de référence

- Pokémon Black 2 / White 2 — calcul et partage de l'expérience : https://bulbapedia.bulbagarden.net/wiki/Experience ; https://bulbapedia.bulbagarden.net/wiki/Exp._Share
- Documentation de recherche sur la formule d'expérience Gen V : https://www.smogon.com/forums/threads/b-w-research-thread.79340/
- Recherche technique de la formule Gen V (arrondis, partage et bonus) : https://www.smogon.com/forums/threads/b-w-research-thread.79340/
- EV Gen V et objets Pouvoir : https://www.smogon.com/bw/articles/bw_ev
- Pokémon Black 2 / White 2 — évolution et apprentissage des capacités : https://www.gamerguides.com/pokemon-black-white-2/guide/intro-and-gameplay/battle-system/
- Évolution par montée de niveau et déclenchement après combat : https://bulbapedia.bulbagarden.net/wiki/Evolution_methods
- EV et spécificités Noir 2 / Blanc 2 : https://bulbapedia.bulbagarden.net/wiki/Effort_values
- Récompenses monétaires des dresseurs dans Noir 2 / Blanc 2 : https://pente.koro-pokemon.com/bw2/koneta-shoukin.shtml

Les références servent à documenter les comportements Pokémon standards. Les règles explicites de Sunset Arise, notamment les récompenses personnalisées et le soin après défaite, prévalent.
