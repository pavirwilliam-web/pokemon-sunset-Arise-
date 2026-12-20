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
- lorsqu'il est désactivé, seuls les Pokémon ayant participé au combat reçoivent l'expérience selon les règles d'attribution applicables ;
- lorsqu'il est activé, les Pokémon de l'équipe qui n'ont pas participé reçoivent également une part d'expérience ;
- les Pokémon ayant participé doivent recevoir une part nettement supérieure à celle des Pokémon restés en réserve ;
- le partage doit rester modéré : il sert à limiter les écarts de niveau au sein de l'équipe et à éviter d'imposer l'envoi successif de chaque Pokémon au combat, sans permettre de faire progresser toute l'équipe au même rythme que le combattant ;
- un Pokémon K.-O. ne reçoit pas sa part ;
- la répartition tient compte du niveau de chaque bénéficiaire et ne doit pas produire une progression disproportionnée.

**Paramètres non verrouillés :** le pourcentage exact attribué aux Pokémon en réserve, la règle d'arrondi et le traitement des cas limites doivent être calibrés par des tests. Une base de travail de 10 % de l'expérience de référence par Pokémon en réserve (avec un plafond global de 50 % supplémentaire) a été proposée, mais n'est pas considérée comme une valeur définitive tant que les tests d'équilibrage ne l'ont pas confirmée.

Le partage personnalisé de Sunset Arise remplace entièrement le partage de l'objet tenu de Noir 2 / Blanc 2. La formule Gen V reste la référence de calcul de l'expérience individuelle, sous réserve de l'adaptation nécessaire à cette distribution personnalisée.

#### Vecteur d'équilibrage provisoire du Multi Exp Sunset Arise

Pour tester une progression modérée, la base de travail proposée est de donner à chaque Pokémon de réserve 10 % de sa propre expérience de référence calculée individuellement, sans réduire la part du ou des participants. Ce taux n'est pas encore une décision définitive ; il doit être comparé en simulation sur des équipes de niveaux variés.

Exemple avec un seul participant niveau 55 contre Zekrom niveau 62 :
- Participant : 4 339 EXP.
- Réserve niveau 55 : 10 % de 4 339, soit 434 EXP après arrondi Gen V.
- Cinq réserves de même niveau : 434 EXP chacune, soit 2 170 EXP distribuées en réserve au total.
- Total distribué à l'équipe : 6 509 EXP, contre 4 339 sans Multi Exp.

La formule étant adaptative, la part de réserve doit être calculée selon le niveau de chaque bénéficiaire, et non copiée depuis le combattant. Dans ce même combat, la référence individuelle avant application du taux de 10 % donne environ 9 715 EXP au niveau 20 (part de réserve 972), 5 941 au niveau 40 (594), 4 339 au niveau 55 (434), 3 283 au niveau 70 (328) et 2 033 au niveau 100 (203). Un Pokémon au niveau 100 ne progresse toutefois plus en EXP ; sa part doit donc être ignorée.

Les tests d'équilibrage doivent comparer :
- une équipe avec un seul combattant et cinq réserves ;
- deux ou trois participants et les réserves restantes ;
- des réserves de niveaux très inférieurs, égaux et supérieurs au combattant ;
- Multi Exp activé pendant plusieurs combats successifs, puis désactivé ;
- les bonus Dresseur, Pokémon échangé et Œuf Chance, pour vérifier qu'ils n'amplifient pas excessivement le partage en réserve.

Le taux de 10 % et le plafond global de 50 % supplémentaire sont des hypothèses de test uniquement. Ils ne doivent pas être considérés comme verrouillés avant simulation de progression sur plusieurs dizaines de combats.


### 2.3 Formule et facteurs

La formule de calcul suit la génération V, afin de rester cohérente avec le modèle DS de l'Exp. Share retenu ci-dessus. Elle applique la mise à l'échelle selon le niveau du bénéficiaire et prend en compte :
- la récompense de base de l'espèce vaincue ;
- le niveau du Pokémon vaincu ;
- le niveau du Pokémon qui reçoit l'expérience ;
- le bonus éventuel d'un combat contre un dresseur ;
- la répartition entre participants et détenteurs d'Exp. Share ;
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
- `s` : sans Exp. Share, nombre de participants non K.-O. ; avec au moins un Exp. Share, `2 × nombre de participants non K.-O.` pour une part de participant, ou `2 × nombre de détenteurs non K.-O. de l'Exp. Share` pour une part d'Exp. Share ; un Pokémon dans les deux catégories reçoit les deux calculs séparément ;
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

- Les Pokémon qui participent au combat reçoivent les EV associés à l'espèce adverse vaincue, selon les données de rendement de cette espèce.
- Les Pokémon restés en réserve reçoivent une part d'expérience lorsque le Multi Exp est activé, mais ne reçoivent pas automatiquement les EV du combat dans la règle personnalisée proposée pour Sunset Arise. Cette séparation évite de dérégler les répartitions EV précises préparées pour les équipes compétitives.
- Un Pokémon qui a participé au combat puis a été retiré conserve les EV gagnés.
- La référence Noir 2 / Blanc 2 permet de gagner des EV au niveau 100 ; cette propriété est conservée pour Sunset Arise.
- Plafonds personnalisés déjà retenus pour Sunset Arise : 252 EV par statistique et 510 EV au total par Pokémon.
- Les six objets Pouvoir ajoutent les EV correspondant à leur statistique selon leurs effets documentés ; leur vente est prévue à la Mew Caf.
- Les objets tenus qui modifient le gain d'EV et les autres multiplicateurs éventuels ne s'appliquent que s'ils sont présents dans le contenu et si leurs effets sont documentés.
- Les EV sont plafonnés indépendamment par statistique et au total : un gain qui dépasserait l'un des plafonds est tronqué au maximum autorisé, sans transférer l'excédent vers une autre statistique.
- La règle « réserve : aucun EV » reste à confirmer par les tests d'équilibrage et de fonctionnement avant implémentation ; elle est enregistrée ici comme proposition de conception, pas comme règle Pokémon officielle.

### 3.1 Batterie de tests EV — vecteur Zekrom

Zekrom donne 3 EV en Attaque. Ce rendement permet de vérifier les objets Pouvoir et les plafonds avec un vecteur simple.

| Configuration du Pokémon bénéficiaire | EV attendus |
|---|---:|
| Participe, aucun objet spécial | +3 Attaque |
| Participe, Poignée Pouvoir | +3 Attaque et +4 Attaque supplémentaires, soit +7 |
| Participe, Pokérus seul (si retenu) | +6 Attaque |
| Participe, Poignée Pouvoir + Pokérus (si retenu) | (3 + 4) × 2 = +14 Attaque |
| Réserve avec Multi Exp, règle proposée Sunset Arise | +0 EV |
| Réserve avec Multi Exp selon la référence Gen V | +3 EV de base ; l'objet Pouvoir d'un autre Pokémon ne lui transfère pas son bonus |

Les objets Pouvoir Gen IV–VI ajoutent 4 EV à leur statistique et leur bonus est doublé par le Pokérus. Le Pokérus n'est pas présumé intégré à Sunset Arise : ces lignes servent de tests de référence uniquement si cette mécanique est retenue. Les objets Pouvoir réduisent aussi la Vitesse du porteur de moitié tant qu'il les tient, conformément à la référence officielle. La règle de Sunset Arise pour les Pokémon en réserve (EXP sans EV) est une proposition de conception destinée à protéger les répartitions compétitives ; elle reste à valider avant d'être définitive.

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
- Le calibrage final du Multi Exp personnalisé (part des Pokémon en réserve, règle d'arrondi et interactions avec les bonus) ; les valeurs de travail ne sont pas encore verrouillées.
- La validation finale du calibrage numérique du Multi Exp personnalisé (part des Pokémon en réserve, arrondis, bénéficiaires K.-O. et interactions avec les bonus) ; l'objet est rare, activable/désactivable depuis le sac.
- La validation finale de la règle EV des Pokémon en réserve ; la proposition actuelle est qu'ils reçoivent de l'expérience mais aucun EV.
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
