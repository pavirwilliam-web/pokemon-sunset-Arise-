# Méga-Évolution — spécification fonctionnelle de Sunset Arise

Date : 20 décembre 2026  
Projet : Pokémon Sunset Arise  
Statut : mécanique retenue par décision de l'utilisateur ; spécification de base à compléter avec les données de contenu  
Référence mécanique : jeux principaux Pokémon, principalement les règles de combat de la génération VII pour la Méga-Évolution  
Périmètre : transformation en combat, effets mécaniques, animation et exigences d'intégration.

## 1. Décision de conception

La Méga-Évolution est retenue dans Pokémon Sunset Arise.

La Téracristallisation est exclue. Elle ne doit pas être proposée dans l'interface, les données de rencontre ou les règles de combat du jeu.

La Méga-Évolution est une transformation temporaire en combat, distincte d'une évolution permanente. Elle ne remplace pas les règles ordinaires d'évolution.

La référence historique de base du jeu reste Pokémon Noir 2 / Blanc 2 pour les mécaniques communes compatibles avec une aventure de style DS. La Méga-Évolution, apparue après cette génération, est une extension explicitement retenue et doit être traitée comme une mécanique séparée, sans importer automatiquement les autres systèmes de combat propres aux générations 3D.

## 2. Conditions de Méga-Évolution

Selon les règles Pokémon de référence :

- Seules les espèces et formes explicitement compatibles peuvent Méga-évoluer.
- Le Dresseur doit posséder le dispositif requis pour établir le lien de Méga-Évolution. Pour le protagoniste de Sunset Arise, ce dispositif est le **Méga-Anneau**, obtenu au cours de l'aventure.
- Le Pokémon doit tenir la Méga-Gemme correspondant à sa Méga-Évolution.
- Dans Sunset Arise, le Méga-Anneau du protagoniste remplit le rôle de la Méga-Gemme clé (Key Stone). Les personnages adverses devront posséder le dispositif équivalent prévu par leurs données.
- La Méga-Gemme est un objet tenu permanent et n'est pas consommée lors de l'activation.
- Une exception canonique existe pour Rayquaza : il doit connaître Draco-Ascension et n'a pas besoin d'une Méga-Gemme correspondante.
- L'affection ou le bonheur ne constituent pas une condition mécanique obligatoire dans les jeux principaux.

La liste des Méga-Évolutions disponibles, des Méga-Gemmes, des dispositifs des personnages adverses et des exceptions d'espèces sera établie dans les données de contenu. Aucun catalogue partiel n'est considéré comme définitif ici.

## 2.1 Déblocage et obtention dans l'aventure Sunset Arise

Le protagoniste obtient le **Méga-Anneau** à un moment de sa progression. Cet objet-clé débloque la possibilité d'utiliser la Méga-Évolution ; il ne remplace pas la Méga-Gemme spécifique que chaque Pokémon compatible doit tenir.

Les Méga-Gemmes sont des objets à découvrir et à collectionner dans l'aventure. Leur distribution doit notamment comprendre :

- des Méga-Gemmes dissimulées dans différents endroits du monde, à découvrir pendant l'exploration ;
- des Méga-Gemmes accordées comme récompenses de certaines quêtes ;
- des Méga-Gemmes obtenues comme récompenses après la victoire contre certains Pokémon dominants.

Ces sources de récompenses sont des catégories prévues, pas une liste exhaustive ni une attribution déjà fixée à chaque quête, emplacement ou dominant. Les emplacements, conditions de découverte, récompenses précises et liste complète des Méga-Gemmes seront définis avec les données de contenu. Le Méga-Anneau et les Méga-Gemmes doivent être enregistrés dans la progression et l'inventaire du joueur.

## 2.2 Disponibilité en combat et interface

Pour le protagoniste, la Méga-Évolution devient accessible uniquement après l'obtention du Méga-Anneau. Il faut également que le Pokémon actif soit compatible et tienne la Méga-Gemme correspondante (sauf exception canonique explicitement gérée, telle que Rayquaza), et que le protagoniste n'ait pas déjà utilisé sa Méga-Évolution pendant ce combat.

Le bouton **Méga-Évolution** est présenté comme une action disponible lorsque ces conditions sont réunies. Si une condition manque — Méga-Anneau non obtenu, Pokémon non compatible, Méga-Gemme absente ou inadéquate, ou activation déjà utilisée pendant le combat — le bouton est masqué ou désactivé et ne peut pas être déclenché. Une rencontre dont les règles interdisent explicitement la Méga-Évolution la désactive pour toute sa durée.

L'équipement ou le changement de Méga-Gemme se fait hors de la résolution du tour, dans les interfaces ordinaires de gestion de l'équipe et des objets tenus. La Méga-Gemme n'est pas consommée par l'utilisation et reste équipée après le combat, sauf si le joueur la change lui-même.

Pour les adversaires, la possibilité de Méga-évoluer est déterminée par les données du dresseur ou de la rencontre : le personnage doit disposer de son dispositif de Méga-Évolution et aligner un Pokémon compatible avec la Méga-Gemme correspondante (ou une exception canonique applicable). La Méga-Évolution n'est donc pas accordée automatiquement à tous les adversaires. Lorsqu'elle est autorisée, l'IA décide de l'utiliser selon son évaluation tactique et la limite d'une utilisation par dresseur et par combat. Les profils et critères de décision relèvent également de la spécification B5 de l'IA adverse.

## 3. Limite d'utilisation et déroulement du tour

Règle de référence retenue :

- Chaque Dresseur ne peut Méga-évoluer qu'un seul Pokémon par combat.
- L'activation est choisie pendant le tour et ne remplace pas l'attaque : le Pokémon peut Méga-évoluer puis exécuter l'attaque choisie au même tour.
- La transformation est traitée avant la plupart des actions du tour, à l'exception des changements de Pokémon qui ont leur propre ordre de résolution.
- Pour la référence de génération VII retenue pour cette mécanique, les statistiques de Vitesse après Méga-Évolution servent à déterminer l'ordre des actions du tour.
- Une fois Méga-évolué, le Pokémon conserve sa forme Méga même s'il est rappelé puis renvoyé au combat. L'activation est une commande de combat dédiée : le joueur choisit le bouton **Méga-Évolution** pour le Pokémon actif compatible, puis choisit son attaque normalement dans le même tour.
- Il retrouve sa forme normale à la fin du combat ou lorsqu'il est mis K.-O.
- Un Pokémon déjà transformé par Morphing / Imposteur ne peut pas activer sa propre Méga-Évolution.

La limite d'une activation par Dresseur et par combat s'applique indépendamment du nombre de Pokémon compatibles dans son équipe. Les règles propres à un combat spécial pourront interdire cette mécanique explicitement.

## 4. Effets mécaniques de la transformation

La Méga-Évolution ne crée pas un nouveau Pokémon indépendant. Elle modifie l'état de combat de l'instance existante.

Au moment de l'activation, les données de la forme Méga remplacent les données correspondantes de la forme normale, selon la fiche officielle de l'espèce :

- statistiques de base modifiées, sauf les PV de base ;
- type ou combinaison de types éventuellement modifiés ;
- talent éventuellement remplacé ;
- apparence, nom de forme et données de combat spécifiques ;
- éventuelles règles particulières propres à l'espèce.

Les PV actuels, les PV maximums calculés, les attaques, les PP, le niveau, les IV, les EV, la nature, le sexe et les autres attributs individuels ne doivent pas être réinitialisés par une recréation artificielle du Pokémon. Les statistiques dérivées doivent être recalculées à partir des données de la forme Méga et des attributs conservés.

Les interactions d'attaques, de talents, d'objets, de types, de changements de statistiques et de vitesse doivent utiliser les données actives de la forme Méga dès que la transformation est résolue.

Les Méga-Gemmes ne peuvent pas être retirées ou transférées par les interactions ordinaires d'objets en combat lorsque cela empêcherait ou détournerait la Méga-Évolution, conformément aux exceptions de la mécanique de référence.

## 5. Animation de Méga-Évolution — exigence visuelle

La Méga-Évolution doit bénéficier d'une véritable séquence animée dédiée. Un simple changement instantané de sprite ou un message textuel ne satisfait pas l'objectif visuel retenu.

La séquence cible doit, lorsque le contexte le permet, montrer :

1. la réaction / activation du dispositif du Dresseur (Méga-Anneau ou objet-clé propre au personnage) ;
2. la mise en évidence de la Méga-Gemme portée par le Pokémon ;
3. la connexion visuelle entre le Dresseur, la Méga-Gemme clé et le Pokémon ;
4. l'enveloppement du Pokémon par l'énergie de Méga-Évolution ;
5. la transition animée de sa forme normale vers sa forme Méga ;
6. la présentation claire de la nouvelle forme et de son entrée en combat.

Les animations du joueur et de l'adversaire doivent être adaptées au côté du terrain, à l'orientation des sprites et à la position du Dresseur. Les personnages possédant un dispositif distinct peuvent afficher leur propre accessoire, si les ressources nécessaires existent.

La séquence doit être synchronisée avec le changement des données de combat : le Pokémon ne doit pas afficher la forme Méga avant que l'état correspondant soit activé, et les effets mécaniques ne doivent pas être appliqués deux fois.

Une option permettant d'accélérer ou de passer l'animation devra être prévue. Le réglage général des animations de combat devra pouvoir désactiver la séquence longue sans désactiver la mécanique elle-même ; un changement visuel court doit alors signaler la transformation.

L'animation devra être conçue pour rester lisible sur écran tactile mobile et ne pas dépendre d'une résolution desktop particulière.

## 6. Références de projets et méthode d'adaptation

Projets étudiés comme références de conception et non comme moteurs à intégrer tels quels :

- Deluxe Battle Kit pour Pokémon Essentials v21.1 : fournit une séquence de Méga-Évolution animée, avec distinction entre côté joueur et côté adverse, affichage du dispositif du Dresseur et de la Méga-Gemme, et option de passer l'animation.
  Documentation : https://lucidious89-tutorials.gitbook.io/deluxe-battle-kit-tutorial/deluxe-battle-kit-for-v21.1/deluxe-animations/animation-mega-evolution
- Open-Source EBDX Renovation Project : ajoute des sprites animés de Pokémon, y compris des Méga-Évolutions, avec des métriques de positionnement adaptées aux sprites animés.
  Présentation : https://eeveeexpo.com/resources/1831/
- Mega Evolution Scene : exemple de module dédié à une animation améliorée de Méga-Évolution pour Pokémon Essentials v21.1.
  Présentation : https://eeveeexpo.com/resources/1488/

Ces ressources ciblent Pokémon Essentials / RPG Maker et ne sont pas directement compatibles avec le futur runtime navigateur et Android de Sunset Arise. Elles servent à étudier les séquences, les états visuels, les sprites et les méthodes d'animation. Toute adaptation ou réutilisation de code, d'images, de sons ou d'autres fichiers exige une vérification de licence et de provenance ressource par ressource. Le fait qu'un projet soit annoncé « open source » ne donne pas automatiquement les droits sur les sprites et sons Pokémon qu'il redistribue.

## 7. Données et état à conserver

L'état de combat doit pouvoir enregistrer et restaurer :

- la forme normale d'origine ;
- la forme Méga active, le cas échéant ;
- l'identifiant de la Méga-Gemme compatible ;
- l'état d'utilisation de la Méga-Évolution pour chaque Dresseur / côté ;
- les statistiques, le type et le talent actifs ;
- l'état de l'animation et les événements déjà résolus si une reprise de combat est un jour autorisée.

Une sauvegarde ou une restauration d'état ne doit ni autoriser une deuxième Méga-Évolution au même Dresseur pendant le même combat, ni rejouer les effets mécaniques de la transformation.

## 8. Points restant à définir avec le contenu et l'analyse technique

- Liste exacte des espèces et formes Méga présentes dans Sunset Arise.
- Liste et emplacement précis des Méga-Gemmes dissimulées, ainsi que leur attribution aux quêtes et aux récompenses de dominants.
- Moment exact de l'aventure où le protagoniste obtient le Méga-Anneau.
- Dispositifs de Méga-Évolution utilisés par les personnages adverses.
- Rencontres qui interdisent explicitement la Méga-Évolution, et éventuelles rencontres qui l'imposent.
- Traitement des Méga-Évolutions spéciales et des exceptions propres aux espèces.
- Inventaire des animations et sprites réellement disponibles, leurs auteurs, licences, formats et dimensions.
- Format technique final des animations pour le runtime navigateur et Android.
- Tests de cohérence des statistiques, talents, types, vitesse, changements de Pokémon et fin de combat.

Ces paramètres ne doivent pas être inventés avant que les données de contenu et les choix techniques correspondants soient disponibles.

## 9. Sources

- Pokémon — présentation officielle de la Méga-Évolution et des objets requis : https://mega.pokemon.com/en-us/
- Bulbapedia — règles générales et différences de génération : https://bulbapedia.bulbagarden.net/wiki/Mega_Evolution
- Bulbapedia — activation et propriétés des Méga-Gemmes : https://bulbapedia.bulbagarden.net/wiki/Mega_Stone
- Deluxe Battle Kit — documentation de l'animation : https://lucidious89-tutorials.gitbook.io/deluxe-battle-kit-tutorial/deluxe-battle-kit-for-v21.1/deluxe-animations/animation-mega-evolution
- Open-Source EBDX Renovation Project : https://eeveeexpo.com/resources/1831/
- Mega Evolution Scene : https://eeveeexpo.com/resources/1488/

Cette spécification décrit une décision de conception et un comportement attendu. Elle ne constitue pas une implémentation, une validation d'assets ni une certification technique.
