# B3 — Sac et utilisation des objets pendant les combats

**Projet :** Pokémon Sunset Arise  
**Statut :** spécification de référence — règles Pokémon standard reprises ; exceptions propres à Sunset Arise intégrées lorsqu'elles sont déjà approuvées.  
**Référence principale :** Pokémon Noir 2 / Blanc 2 (Gen 5, DS). Les règles personnalisées du projet prévalent.  
**Portée :** utilisation des objets du sac pendant un combat d'aventure. Les objets tenus par les Pokémon relèvent de la spécification fonctionnelle dédiée aux objets tenus.

Ce document décrit les règles de gameplay attendues. Il ne constitue pas une implémentation du moteur.

## 1. Accès au sac et organisation

- Le joueur peut ouvrir le sac depuis le menu de combat.
- L'interface de combat présente les objets selon leur fonction, plutôt que comme une liste indifférenciée.
- Les familles de référence sont :
  - **Soin PV / PP** : restauration des PV ou des PP ;
  - **Poké Balls** : tentative de capture d'un Pokémon sauvage ;
  - **Soins de statut** : remèdes de statuts et objets de rappel ;
  - **Objets de combat** : boosts temporaires, protection contre les baisses de statistiques et objets permettant de fuir une rencontre sauvage.
- Seuls les objets utilisables dans le contexte du combat sont proposés comme actions. Les objets clés et objets exclusivement utilisables hors combat ne deviennent pas utilisables simplement parce que le sac est ouvert.

## 2. Action consommée et ordre de résolution

- Utiliser un objet constitue l'action du Pokémon actif pour le tour : ce Pokémon ne lance donc pas d'attaque pendant ce tour.
- L'effet de l'objet est résolu avant les attaques du tour.
- Le joueur peut choisir comme cible n'importe quel Pokémon de son équipe, et pas uniquement le Pokémon actuellement sur le terrain.
- La cible doit être compatible avec l'effet de l'objet : par exemple, un objet de soin ordinaire ne soigne pas un Pokémon K.-O., tandis qu'un objet de rappel cible un Pokémon K.-O.
- Dans un combat double, chaque Pokémon actif dispose de sa propre action. Une action « objet » remplace l'action du Pokémon actif qui l'a choisie ; les commandes choisies sont ensuite résolues selon l'ordre normal du tour.
- Si l'objet ne peut produire aucun effet applicable, il n'est pas consommé et, conformément à la règle retenue pour Sunset Arise, l'action n'est pas perdue.
- Lorsqu'un objet produit bien son effet, il est consommé selon les règles normales de cet objet.

## 3. Restauration des PV

Les objets de soin restaurent les PV du Pokémon ciblé, sans dépasser ses PV maximum.

Exemples de familles et d'effets de référence Noir 2 / Blanc 2 :
- Potion : restaure 20 PV.
- Super Potion : restaure 50 PV.
- Hyper Potion : restaure 200 PV.
- Potion Max : restaure tous les PV manquants.
- Guérison : restaure tous les PV et soigne les problèmes de statut.
- Les boissons, jus et médicaments amers conservent leurs valeurs de restauration propres à chaque objet.

Un objet de soin ordinaire ne peut pas être appliqué à un Pokémon K.-O. Les objets de rappel constituent une catégorie distincte.

## 4. Restauration des PP

- Huile : restaure jusqu'à 10 PP à une capacité choisie.
- Huile Max : restaure tous les PP d'une capacité choisie.
- Élixir : restaure jusqu'à 10 PP à chacune des capacités du Pokémon.
- Max Élixir : restaure tous les PP de toutes les capacités du Pokémon.
- Les objets de restauration de PP ne dépassent jamais les PP maximum de la capacité.
- Un objet de PP ne produit aucun effet si aucune capacité ciblée ne peut récupérer de PP.

Les PP perdus pendant un combat restent persistants après le combat, conformément aux règles générales déjà définies dans B2.

## 5. Rappels

- Rappel : ranime un Pokémon K.-O. avec la moitié de ses PV maximum.
- Rappel Max : ranime un Pokémon K.-O. avec tous ses PV.
- Herbe Rappel : ranime un Pokémon K.-O. avec tous ses PV ; son effet secondaire traditionnel sur l'amitié est conservé si le système d'amitié est retenu dans le jeu.
- Cendre Sacrée : ranime tous les Pokémon K.-O. de l'équipe avec tous leurs PV, mais uniquement hors combat en Gen V ; elle est exclue des actions du sac pendant un combat.
- Un rappel ne peut pas être utilisé sur un Pokémon déjà en état de combattre.

## 6. Soins des statuts

Les remèdes ciblés conservent leur fonction habituelle :
- Antidote : empoisonnement ;
- Anti-Brûle : brûlure ;
- Anti-Para : paralysie ;
- Antigel : gel ;
- Réveil : sommeil ;
- Total Soin : problèmes de statut et confusion.
- La Guérison, Poudre Soin, Lava Cookie, Vieux Gâteau et Glace Volute soignent également la confusion en Gen V.

La Guérison restaure également tous les PV en plus de soigner les problèmes de statut. Les remèdes ne retirent que les conditions qu'ils sont conçus pour traiter ; un objet sans effet applicable suit la règle de non-consommation de la section 2.

La confusion est une condition volatile distincte des statuts principaux, mais plusieurs objets la soignent explicitement en Gen V : Guérison, Total Soin, Poudre Soin, Lava Cookie, Vieux Gâteau et Glace Volute. Les autres effets volatils ne sont pas automatiquement guéris par les remèdes de statut.

## 7. Objets de combat

Les objets de combat sont des consommables utilisés sur un Pokémon de l'équipe afin de modifier temporairement le déroulement du combat.

La base Noir 2 / Blanc 2 comprend notamment :
- Attaque + : augmente l'Attaque d'un cran ;
- Défense + : augmente la Défense d'un cran ;
- Spécial + : augmente l'Attaque Spéciale d'un cran ;
- Déf. Spé. + : augmente la Défense Spéciale d'un cran ;
- Vitesse + : augmente la Vitesse d'un cran ;
- Précision + : augmente la Précision d'un cran ;
- Muscle + : augmente le taux de coups critiques d'un cran ;
- Défense Spéciale : protège l'équipe contre les baisses de statistiques pendant cinq tours.

Les augmentations de statistiques et de taux de coups critiques suivent les paliers et plafonds habituels du combat Pokémon. Les effets temporaires qui sont attachés au Pokémon actif disparaissent lorsqu'il est retiré du terrain, conformément au comportement de référence. Les effets d'équipe, comme la protection contre les baisses de statistiques, suivent leur propre durée.

Les objets spéciaux du Lanceur Miracle de combats multijoueurs ne sont pas repris : ce système n'appartient pas au combat d'aventure standard visé par ce document.

## 8. Objets de fuite

- Les objets de fuite prévus pour les rencontres sauvages peuvent provoquer une fuite selon leur effet de référence.
- Ils ne contournent aucune interdiction de fuite déjà définie dans B2.
- Ils ne permettent donc pas de fuir un combat contre un dresseur, un dominant, un boss ou un gardien de temple, ni une rencontre dont les règles ou le scénario interdisent explicitement la fuite.

## 9. Poké Balls et limites de capture

- Les Poké Balls sont utilisables pendant un combat contre un Pokémon sauvage lorsque la capture est autorisée.
- Elles ne permettent pas de capturer le Pokémon d'un dresseur.
- Les restrictions de capture des dominants, boss et gardiens de temple définies dans B1/B2 restent prioritaires.
- Une Poké Ball est consommée même si la tentative échoue.
- Une capture réussie met fin au combat et le Pokémon est envoyé dans l'équipe ou le PC selon les règles de B2.
- Les facteurs et la formule de capture en combat, les animations de secousses et les messages seront spécifiés dans le dossier B6 ; ce document ne les redéfinit pas.
- La capture directe hors combat et les apparitions massives sont les mécaniques personnalisées déjà décrites dans B2 et ne sont pas modifiées ici.

## 10. Restrictions propres à Sunset Arise déjà approuvées

- Les objets de soin sont interdits pendant les combats contre les Pokémon dominants.
- Les Poké Balls sont interdites pendant les combats contre les dominants.
- Les règles particulières des boss et gardiens de temple restent soumises à leurs paramètres de rencontre déjà approuvés ; aucune règle nouvelle n'est créée ici.
- Les restrictions de fuite de B2 s'appliquent même si un objet de fuite figure dans le sac.
- Les autres règles de ce document reprennent le comportement Pokémon de référence lorsqu'aucune exception propre au projet n'a été décidée.

## 11. Points renvoyés aux autres spécifications

Ce document ne fixe pas :
- la liste finale des objets disponibles dans le jeu et leur disponibilité dans les boutiques/récompenses ;
- les quantités, prix et méthodes d'obtention des objets ;
- la validation des pénalités d'amitié et des durées d'effets temporaires dans les tests numériques ;
- les messages, animations et détails d'interface ;
- la formule de capture, ses facteurs détaillés et les animations de capture (B6) ;
- les règles de progression et de récompenses après combat (B4) ;
- les restrictions propres à chaque rencontre qui seront définies avec le contenu du jeu.


## 11.1 Inventaire de référence des objets utilisables en combat — Noir 2 / Blanc 2

Cette liste établit le catalogue de référence des objets du sac qui peuvent produire un effet pendant un combat d'aventure. Elle ne signifie pas que chaque objet sera distribué dans Sunset Arise : la disponibilité dans le contenu reste une décision séparée. Les Poké Balls restent détaillées dans B6 ; les objets tenus et les Baies consommées automatiquement relèvent de leur propre système.

### Restauration des PV — valeurs Noir 2 / Blanc 2

| Objet | Effet de référence |
|---|---:|
| Potion | +20 PV |
| Super Potion | +50 PV |
| Hyper Potion | +200 PV |
| Potion Max | restaure tous les PV |
| Eau Fraîche | +50 PV |
| Soda Cool | +60 PV |
| Limonade | +80 PV |
| Lait Meumeu | +100 PV |
| Poudrénergie | +50 PV ; baisse l'amitié |
| Racinénergie | +200 PV ; baisse l'amitié |
| Jus de Baie | +20 PV |
| Chococoeur | +20 PV |
| Bonbon Rage (Rage Candy Bar) | +20 PV en Gen V |
| Guérison (Full Restore) | restaure tous les PV et soigne les problèmes de statut |

Poudrénergie et Racinénergie restaurent respectivement 50 et 200 PV et abaissent l'amitié. Poudre Soin soigne les problèmes de statut et abaisse également l'amitié. Herbe Rappel ranime avec tous les PV et abaisse l'amitié. Ces pénalités sont des effets de référence de Gen V, à conserver si ces objets sont retenus dans Sunset Arise. Les PV restaurés ne dépassent jamais les PV max du Pokémon.

### Soins des statuts

| Objet | Effet |
|---|---|
| Antidote | soigne le poison |
| Anti-Brûle | soigne la brûlure |
| Antigel | soigne le gel |
| Réveil | soigne le sommeil |
| Anti-Para | soigne la paralysie |
| Total Soin | soigne les problèmes de statut, y compris la confusion |
| Poudre Soin | soigne les problèmes de statut, y compris la confusion ; baisse l'amitié |
| Lava Cookie | soigne les problèmes de statut, y compris la confusion |
| Vieux Gâteau | soigne les problèmes de statut, y compris la confusion |
| Glace Volute (Casteliacone) | soigne les problèmes de statut, y compris la confusion |

Les effets amers sont ceux de la médecine de Gen V : ils abaissent l'amitié. Cette pénalité ne sera reproduite dans Sunset Arise que si le système d'amitié est retenu.

### Rappels

| Objet | Effet |
|---|---|
| Rappel | réanime un Pokémon K.-O. avec la moitié de ses PV max |
| Rappel Max | réanime un Pokémon K.-O. avec tous ses PV |
| Herbe Rappel | réanime un Pokémon K.-O. avec tous ses PV ; baisse l'amitié |

**Cendre Sacrée : exclue du sac en combat.** Dans Noir 2 / Blanc 2, elle ranime toute l'équipe uniquement hors combat. Elle ne doit donc pas être proposée comme action pendant un combat.

### Restauration des PP

| Objet | Effet |
|---|---|
| Huile (Ether) | restaure jusqu'à 10 PP à une capacité choisie |
| Huile Max (Max Ether) | restaure tous les PP d'une capacité choisie |
| Élixir | restaure 10 PP à chacune des capacités du Pokémon |
| Élixir Max | restaure tous les PP de toutes les capacités du Pokémon |

La restauration est plafonnée au PP maximal courant de chaque capacité. L'objet ne restaure pas les PP au-delà de cette limite.

### Objets de combat à activation manuelle

Dans la référence Gen V, les objets de combat à activation manuelle portent les noms français suivants. Les six objets X augmentent la statistique ciblée d'un cran (+1) :

- Attaque + : Attaque +1 cran.
- Défense + : Défense +1 cran.
- Vitesse + : Vitesse +1 cran.
- Précision + : Précision +1 cran.
- Spécial + : Attaque Spéciale +1 cran.
- Déf. Spé. + : Défense Spéciale +1 cran.
- Muscle + : augmente le taux de coups critiques d'un cran.
- Défense Spéc. (Guard Spec.) : protège toute l'équipe contre les baisses de statistiques pendant cinq tours.

Les changements de statistiques restent soumis aux limites habituelles des paliers de combat. Les effets qui disparaissent au retrait du Pokémon suivent le comportement de référence ; la protection de Défense Spéc. est une protection d'équipe temporaire.

**Attention aux flûtes de Noir 2 / Blanc 2 :** les flûtes colorées sont des objets de collection/revente dans cette génération et ne soignent pas les statuts en combat. Elles ne font donc pas partie des objets utilisables au combat de cette référence.

Les objets Miracle Shooter/Wonder Launcher et leurs variantes X 2/X 3/X 6 sont exclus : ils appartiennent à un système spécial multijoueur qui n'est pas dans le périmètre des combats d'aventure.

### Objets de fuite pour les combats sauvages

- Poké Poupée (Poké Doll) ; Queue Skitty (Fluffy Tail) ; Poképlumet (Poké Toy).

Ils garantissent la fuite d'un combat contre un Pokémon sauvage dans la référence Gen V, indépendamment des facteurs ordinaires de fuite. Ils ne peuvent jamais contourner les interdictions de fuite propres à Sunset Arise ; ils sont sans effet dans les combats contre dresseurs, dominants, boss et gardiens de temple.

### Objets volontairement séparés de cet inventaire

- Poké Balls : spécification B6.
- Baies tenues et déclenchements automatiques : système des objets tenus ; elles ne sont pas traitées comme des consommables activés depuis le sac dans cette liste.
- Vitamines, objets d'évolution, objets de quête, objets clés, objets de soin hors combat, CT/CS et objets de progression : inventaire global du jeu, pas actions du sac de combat.
- Objets tenus : spécification dédiée, y compris les interactions avec les capacités et les transformations.

**Statut :** effets numériques et principaux effets de référence consignés pour les familles d'objets ci-dessus. La liste finale des objets retenus dans le contenu Sunset Arise, les quantités, prix, méthodes d'obtention et éventuelles valeurs personnalisées restent à définir dans l'inventaire global.

## 12. Sources de référence

- Pokémon Noir 2 / Blanc 2 — inventaire et effets des médicaments : https://www.pokebip.com/page/jeux-video/pokemon-noir-2-blanc-2/liste-objets
- Pokémon Noir 2 / Blanc 2 — liste des objets par poche et descriptions : https://bulbapedia.bulbagarden.net/wiki/List_of_items_by_pocket_(Black_2_and_White_2)
- Pokémon Noir et Blanc — organisation du sac en combat, sélection de la cible et résolution des objets : https://upcarchive.playker.info/0/upokecenter/content/pokemon-black-version-and-pokemon-white-version-use-of-items.html
- Pokémon Noir 2 / Blanc 2 — objets de combat et effets : https://www.serebii.net/black2white2/items.shtml
- Mécanique générale du sac en combat depuis la génération IV : https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_battle

Les sources externes servent à établir les comportements de référence ; les décisions explicites de Pokémon Sunset Arise prévalent.
