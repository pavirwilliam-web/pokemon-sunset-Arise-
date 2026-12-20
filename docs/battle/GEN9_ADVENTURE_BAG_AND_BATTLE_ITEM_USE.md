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
- Cendresacrée : ranime tous les Pokémon K.-O. de l'équipe et restaure tous leurs PV, si cet objet est disponible dans le contenu du jeu.
- Un rappel ne peut pas être utilisé sur un Pokémon déjà en état de combattre.

## 6. Soins des statuts

Les remèdes ciblés conservent leur fonction habituelle :
- Antidote : empoisonnement ;
- Anti-Brûle : brûlure ;
- Anti-Para : paralysie ;
- Antigel : gel ;
- Réveil : sommeil ;
- Total Soin : problèmes de statut et confusion.

La Guérison restaure également tous les PV en plus de soigner les problèmes de statut. Les remèdes ne retirent que les conditions qu'ils sont conçus pour traiter ; un objet sans effet applicable suit la règle de non-consommation de la section 2.

La confusion est traitée par certains objets de soin comme le Total Soin, mais elle ne doit pas être assimilée à un statut principal. Les autres effets volatils ne sont pas automatiquement guéris par les remèdes de statut.

## 7. Objets de combat

Les objets de combat sont des consommables utilisés sur un Pokémon de l'équipe afin de modifier temporairement le déroulement du combat.

La base Noir 2 / Blanc 2 comprend notamment :
- X Attaque : augmente l'Attaque ;
- X Défense : augmente la Défense ;
- X Spécial : augmente l'Attaque Spéciale ;
- X Déf. Spé. : augmente la Défense Spéciale ;
- X Vitesse : augmente la Vitesse ;
- X Précision : augmente la précision ;
- Muscle : augmente le taux de coups critiques ;
- Spécial + : protège l'équipe contre les baisses de statistiques pendant cinq tours.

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
- les valeurs numériques des objets qui ne figurent pas dans les exemples de référence ;
- la liste finale des objets disponibles dans le jeu et leur disponibilité dans les boutiques/récompenses ;
- les messages, animations et détails d'interface ;
- la formule de capture, ses facteurs détaillés et les animations de capture (B6) ;
- les règles de progression et de récompenses après combat (B4) ;
- les restrictions propres à chaque rencontre qui seront définies avec le contenu du jeu.

## 12. Sources de référence

- Pokémon Noir 2 / Blanc 2 — inventaire et effets des médicaments : https://www.pokebip.com/page/jeux-video/pokemon-noir-2-blanc-2/liste-objets
- Pokémon Noir 2 / Blanc 2 — liste des objets par poche et descriptions : https://bulbapedia.bulbagarden.net/wiki/List_of_items_by_pocket_(Black_2_and_White_2)
- Pokémon Noir et Blanc — organisation du sac en combat, sélection de la cible et résolution des objets : https://upcarchive.playker.info/0/upokecenter/content/pokemon-black-version-and-pokemon-white-version-use-of-items.html
- Pokémon Noir 2 / Blanc 2 — objets de combat et effets : https://www.serebii.net/black2white2/items.shtml
- Mécanique générale du sac en combat depuis la génération IV : https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_battle

Les sources externes servent à établir les comportements de référence ; les décisions explicites de Pokémon Sunset Arise prévalent.
