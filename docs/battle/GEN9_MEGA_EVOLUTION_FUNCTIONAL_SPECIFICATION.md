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

La **Primo-Résurgence** est également retenue comme système distinct et complémentaire. Elle concerne Kyogre et Groudon avec l'Orbe Bleu et l'Orbe Rouge respectivement. Contrairement à la Méga-Évolution, elle se déclenche automatiquement à l'entrée en combat et ne nécessite ni Méga-Anneau ni bouton dédié. Elle ne consomme pas l'utilisation de Méga-Évolution du Dresseur et peut coexister avec une Méga-Évolution dans le même combat. Ses règles détaillées sont documentées séparément dans `PRIMAL_REVERSION_FUNCTIONAL_SPECIFICATION.md`.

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

### 2.1 Périmètre du catalogue officiel de référence

Décision validée : le catalogue de référence de Sunset Arise doit couvrir **toutes les Méga-Évolutions officielles**, sans se limiter aux formes historiques de Pokémon X/Y et Pokémon Rubis Oméga / Saphir Alpha. Cela inclut également les formes introduites dans Pokémon Legends: Z-A et son contenu additionnel Mega Dimension, ainsi que les formes distribuées officiellement par événement ou récompense en ligne.

Ce choix définit l'étendue du catalogue de référence à étudier ; il **ne signifie pas** que toutes les espèces concernées seront automatiquement présentes, capturables ou utilisables dans Sunset Arise. Pour chaque forme, l'inventaire de contenu devra vérifier que l'espèce de base figure dans le Pokédex retenu pour le jeu, puis décider de sa disponibilité, de sa Méga-Gemme et de son obtention dans l'aventure. Aucune espèce ne doit être ajoutée au Pokédex du jeu uniquement parce qu'elle possède une Méga-Évolution officielle.

Repère documentaire au 20 décembre 2026 : le Pokédex Méga-Évolution de Pokémon Legends: Z-A, après le DLC Mega Dimension, répertorie 93 entrées de Méga-Évolution, dont certaines formes alternatives d'une même espèce et des formes liées à des distributions événementielles. Ce nombre est un repère du catalogue Z-A, pas le nombre de Méga-Évolutions qui seront nécessairement jouables dans Sunset Arise.

La liste exhaustive devra être conservée sous forme de données structurées avec, au minimum : espèce de base, identifiant de forme Méga, Méga-Gemme ou condition spéciale, types, statistiques de base, talent, source officielle et statut de disponibilité envisagé dans Sunset Arise. Les formes alternatives (par exemple X/Y ou autres variantes) doivent être des entrées distinctes lorsqu'elles ont des règles ou objets différents.

La liste des Méga-Évolutions disponibles dans le jeu, des Méga-Gemmes, des dispositifs des personnages adverses et des exceptions d'espèces sera établie dans les données de contenu. Aucun catalogue partiel n'est considéré comme définitif ici.

## 2.2 Déblocage et obtention dans l'aventure Sunset Arise

Le protagoniste obtient le **Méga-Anneau** à un moment de sa progression. Cet objet-clé débloque la possibilité d'utiliser la Méga-Évolution ; il ne remplace pas la Méga-Gemme spécifique que chaque Pokémon compatible doit tenir.

Les Méga-Gemmes sont des objets à découvrir et à collectionner dans l'aventure. Leur distribution doit notamment comprendre :

- des Méga-Gemmes dissimulées dans différents endroits du monde, à découvrir pendant l'exploration ;
- des Méga-Gemmes accordées comme récompenses de certaines quêtes ;
- des Méga-Gemmes obtenues comme récompenses après la victoire contre certains Pokémon dominants.

Ces sources de récompenses sont des catégories prévues, pas une liste exhaustive ni une attribution déjà fixée à chaque quête, emplacement ou dominant. Les emplacements, conditions de découverte, récompenses précises et liste complète des Méga-Gemmes seront définis avec les données de contenu. Le Méga-Anneau et les Méga-Gemmes doivent être enregistrés dans la progression et l'inventaire du joueur.

## 2.3 Disponibilité en combat et interface

Pour le protagoniste, la Méga-Évolution devient accessible uniquement après l'obtention du Méga-Anneau. Il faut également que le Pokémon actif soit compatible et tienne la Méga-Gemme correspondante (sauf exception canonique explicitement gérée, telle que Rayquaza), et que le protagoniste n'ait pas déjà utilisé sa Méga-Évolution pendant ce combat.

Le bouton **Méga-Évolution** est présenté comme une action disponible lorsque ces conditions sont réunies. Si une condition manque — Méga-Anneau non obtenu, Pokémon non compatible, Méga-Gemme absente ou inadéquate, ou activation déjà utilisée pendant le combat — le bouton est masqué ou désactivé et ne peut pas être déclenché. Une rencontre dont les règles interdisent explicitement la Méga-Évolution la désactive pour toute sa durée.

L'équipement ou le changement de Méga-Gemme se fait hors de la résolution du tour, dans les interfaces ordinaires de gestion de l'équipe et des objets tenus. La Méga-Gemme n'est pas consommée par l'utilisation et reste équipée après le combat, sauf si le joueur la change lui-même.

Pour les adversaires, la possibilité de Méga-évoluer est déterminée par les données du dresseur ou de la rencontre : le personnage doit disposer de son dispositif de Méga-Évolution et aligner un Pokémon compatible avec la Méga-Gemme correspondante (ou une exception canonique applicable). La Méga-Évolution n'est donc pas accordée automatiquement à tous les adversaires. Lorsqu'elle est autorisée, l'IA décide de l'utiliser selon son évaluation tactique et la limite d'une utilisation par dresseur et par combat. Les profils et critères de décision relèvent également de la spécification B5 de l'IA adverse.

## 2.4 Gemme Sésame et dispositifs des Dresseurs

La **Gemme Sésame** (Key Stone) est le composant fonctionnel porté par le Dresseur. La bague, le bracelet, le pendentif ou tout autre accessoire n'est que son support physique. La Méga-Évolution résulte de la résonance entre cette Gemme Sésame et la Méga-Gemme tenue par le Pokémon. Le dispositif du Dresseur n'est donc pas interchangeable avec la Méga-Gemme du Pokémon.

### Dispositif du protagoniste

Le protagoniste utilisera un **Méga-Anneau contenant sa Gemme Sésame**, obtenu pendant l'aventure. Ce choix est spécifique à Sunset Arise et reste le dispositif de référence de son interface et de sa séquence d'animation.

### Dispositifs possibles pour les adversaires

Les jeux principaux montrent que la Gemme Sésame peut être montée sur des accessoires différents. Les formes documentées comprennent notamment :

- Méga-Anneau ;
- Méga-Bracelet ;
- Méga-Ancre ;
- Méga-Lunettes ;
- Méga-Gant ;
- Méga-Grève ;
- Méga-Charme / pendentif ;
- Méga-Manchette ;
- Méga-Pin's ;
- Méga-Tiare ;
- bracelet ou bague Z contenant une Gemme Sésame ;
- Gemme Sésame intégrée directement à un vêtement, une armure, un gant, un casque, une épingle à cheveux ou un insigne.

Ces exemples constituent un catalogue de références visuelles et canoniques, pas une liste d'objets que Sunset Arise doit tous créer. Chaque Dresseur adverse qui utilise une Méga-Évolution doit posséder une Gemme Sésame fonctionnelle dans ses données. Son apparence peut être représentée par un accessoire visible adapté au personnage ; si aucun asset n'est disponible, la condition mécanique reste enregistrée sans exiger un nouvel objet graphique.

### Règle fonctionnelle commune

- Un Dresseur doit posséder une Gemme Sésame active pour déclencher une Méga-Évolution, sauf exception canonique explicitement documentée.
- Le Pokémon concerné doit posséder la Méga-Gemme correspondante, sauf exception de Rayquaza.
- Le type d'accessoire n'accorde aucun bonus de statistiques, de puissance, de durée ou de nombre d'activations : seule la présence et l'activation de la Gemme Sésame comptent.
- Les données de rencontre indiquent si le Dresseur possède ce dispositif et si une Méga-Évolution est autorisée dans ce combat.
- L'IA adverse ne peut activer la Méga-Évolution que si ces conditions sont réunies et si sa limite d'une activation par combat n'a pas déjà été utilisée.
- Le dispositif doit être montré dans l'animation de Méga-Évolution lorsque le personnage et les ressources graphiques le permettent. Les différents accessoires peuvent avoir des animations ou cadrages adaptés, sans modifier la mécanique commune.

Le choix précis des accessoires de chaque rival, champion, Primas l'Arena, dominant ou autre Dresseur sera fixé avec les personnages et les équipes. Aucun personnage n'est automatiquement équipé d'un dispositif uniquement parce qu'il possède un Pokémon compatible.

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

Les PV actuels, les PV maximums calculés, les attaques, les PP, le niveau, les IV, les EV, la nature, le sexe et les autres attributs individuels ne doivent pas être réinitialisés par une recréation artificielle du Pokémon. Les statistiques dérivées doivent être recalculées à partir des données de la forme Méga et des attributs conservés. La valeur de base des PV ne change pas lors d'une Méga-Évolution classique ; les PV actuels et les PV maximums ne sont donc pas artificiellement augmentés ou réinitialisés par la transformation.

### 4.1 Application exacte des changements de forme

Les données de chaque forme Méga doivent fournir sa propre fiche de statistiques de base. Le moteur ne doit pas appliquer un bonus générique uniforme : la hausse totale est généralement de 100 points de statistiques de base dans les formes classiques, mais il existe des exceptions documentées. Certaines statistiques peuvent diminuer pendant que d'autres augmentent. Les valeurs exactes de la forme, et non une formule approximative, font foi.

À l'activation :
- conserver niveau, IV, EV, nature et autres données individuelles du Pokémon ;
- conserver les PV actuels, les PV maximums et les PP ;
- remplacer les statistiques de base concernées par celles de la forme Méga, puis recalculer les statistiques dérivées selon la formule normale ;
- conserver les modifications de statistiques déjà appliquées en combat (crans positifs ou négatifs), en les réinterprétant selon les règles ordinaires sur les nouvelles statistiques ;
- appliquer immédiatement le type de la forme Méga, y compris pour les calculs de dégâts, faiblesses, résistances et STAB des actions qui suivent ;
- remplacer immédiatement le talent actif par celui de la forme Méga, puis appliquer ses effets selon les règles normales de déclenchement et de priorité ;
- utiliser immédiatement la Vitesse de la forme Méga pour déterminer l'ordre des actions du tour où la transformation a lieu, conformément à la référence Gen VII retenue ;
- utiliser les statistiques, le type et le talent de la forme Méga pour les calculs de dégâts et les effets d'attaques dès que la transformation est résolue.

Le changement de talent ne doit pas rejouer arbitrairement des effets d'entrée en combat : seuls les effets que le talent concerné déclenche réellement lors de son activation ou de son entrée en fonction doivent être exécutés, une seule fois et au moment prévu par la mécanique de référence.

### 4.2 Protection de la Méga-Gemme

La Méga-Gemme compatible ne doit pas être retirée, transférée, échangée ou consommée par les effets ordinaires qui tenteraient de déplacer ou détruire un objet tenu lorsque le Pokémon peut l'utiliser pour Méga-évoluer. Les interactions concernées doivent suivre les exceptions canoniques de la mécanique, notamment pour les attaques et capacités qui manipulent les objets tenus. La Méga-Gemme reste équipée après le combat jusqu'à ce que le joueur la change hors combat.

Les interactions d'attaques, de talents, d'objets, de types, de changements de statistiques et de vitesse doivent utiliser les données actives de la forme Méga dès que la transformation est résolue.

## 5. Animation de Méga-Évolution — séquence cible

La Méga-Évolution doit bénéficier d'une véritable séquence animée dédiée. Un simple changement instantané de sprite ou un message textuel ne satisfait pas l'objectif visuel retenu.

### 5.1 Déroulement visuel de référence

La séquence standard est organisée en phases lisibles, dans cet ordre :

1. **Déclenchement du Dresseur** : bref cadrage ou accent visuel sur le Dresseur ; son Méga-Anneau ou son accessoire contenant la Gemme Sésame réagit et s'illumine.
2. **Réponse de la Méga-Gemme** : la gemme tenue par le Pokémon est mise en évidence par une lueur ou un signal lumineux distinct.
3. **Connexion** : un flux d'énergie relie visuellement la Gemme Sésame au Pokémon. Le lien doit être perceptible, sans nécessiter une représentation littérale identique à celle d'un jeu particulier.
4. **Enveloppement énergétique** : l'énergie entoure le Pokémon ; sa silhouette peut être momentanément masquée ou stylisée afin de préparer la transition.
5. **Transformation** : transition animée entre le sprite normal et le sprite Méga correspondant. Le changement doit être continu et clairement identifiable, et non un remplacement brutal non animé.
6. **Révélation** : apparition de la forme Méga dans une pose lisible, accompagnée d'un effet visuel final et, si approprié, d'un court accent sonore.
7. **Retour au combat** : retour à la caméra et à l'interface de combat ; le nom ou l'indicateur de forme Méga est actualisé, puis le tour reprend avec l'attaque choisie.

Cette séquence est le modèle visuel commun. Le cadrage, le geste du Dresseur, l'accessoire, les couleurs et les effets peuvent varier selon le personnage, la forme et les ressources disponibles, sans modifier les règles mécaniques.

### 5.2 Synchronisation avec l'état de combat

- La validation de toutes les conditions d'activation intervient avant le lancement de la séquence.
- Une activation refusée ne doit déclencher ni animation de transformation ni consommation de l'utilisation Méga du Dresseur.
- Une fois l'activation acceptée, la transformation mécanique est enregistrée une seule fois. Les changements de statistiques, de type, de talent, de forme et les événements associés ne doivent jamais être rejoués par les images ou les étapes de l'animation.
- La séquence visuelle doit afficher la forme normale pendant la préparation, puis révéler la forme Méga au moment de la phase de transformation/révélation. L'état de combat reste la source de vérité ; l'animation ne décide jamais elle-même de la forme ou des effets.
- L'attaque choisie pour le tour est conservée et exécutée après la transformation, conformément à la règle selon laquelle Méga-évoluer ne consomme pas l'action d'attaque.
- En cas de passage ou d'accélération de l'animation, l'état mécanique doit aboutir exactement au même résultat et au même ordre d'action que pendant la séquence complète.

### 5.3 Variantes selon le camp et le contexte

- **Protagoniste** : montrer son Méga-Anneau contenant la Gemme Sésame, puis la réponse de la Méga-Gemme du Pokémon.
- **Adversaire** : utiliser l'accessoire réellement attribué au personnage dans ses données (bracelet, bague, pendentif, etc.). Ne pas afficher un Méga-Anneau générique si le personnage possède un autre dispositif.
- **Pokémon sans Dresseur visible ou animation de Dresseur indisponible** : utiliser une variante raccourcie centrée sur la Méga-Gemme et le Pokémon ; l'absence de sprite de Dresseur ne doit pas empêcher une transformation valide.
- **Combat double** : conserver les deux Pokémon et les informations de combat lisibles. La séquence ne doit pas masquer durablement le partenaire, la cible ou les informations nécessaires ; l'animation ne doit pas modifier le ciblage ni l'ordre des actions.
- **Formes alternatives** : la séquence doit sélectionner l'animation et le sprite de la forme exacte (par exemple X ou Y), sans déduire la forme à partir du seul nom de l'espèce.
- **Rayquaza** : montrer la réaction du Dresseur et la transformation déclenchée par Draco-Ascension, sans inventer ni afficher une Méga-Gemme tenue.
- **Méga-Évolutions Z** : elles utilisent leur forme Méga dédiée, mais aucune jauge, durée, consommation d'énergie ou cadence spécifique à Z-A n'est ajoutée à cette séquence classique de Sunset Arise.

### 5.4 Durée, contrôle et accessibilité

- La séquence complète doit rester spectaculaire mais suffisamment courte pour ne pas ralentir excessivement les combats répétés. Une cible initiale d'environ **4 à 6 secondes** peut servir de repère de prototypage ; cette durée n'est pas une contrainte définitive et devra être mesurée sur appareil mobile.
- Le joueur doit pouvoir accélérer ou passer la séquence. Le réglage général des animations de combat peut désactiver la séquence longue ; une transition courte doit alors confirmer visuellement la transformation.
- Les animations du joueur et de l'adversaire doivent être adaptées au côté du terrain, à l'orientation des sprites et à la position du Dresseur.
- Les effets doivent rester lisibles sur petit écran tactile, sans dépendre d'une résolution desktop, d'une souris ou d'un survol.
- Prévoir une intensité visuelle réglable ou une variante atténuée si les effets lumineux rapides ou clignotants posent un problème de confort.
- Les sons associés doivent pouvoir respecter les réglages audio généraux ; la transformation ne doit pas imposer un son si le volume des effets est coupé.

### 5.5 États visuels et ressources à préparer

Le système d'animation doit pouvoir représenter au minimum les états suivants : préparation du Dresseur, activation du dispositif, réponse de la Méga-Gemme, liaison énergétique, enveloppement, transition de forme, révélation, puis retour à l'interface de combat.

Pour chaque forme Méga retenue dans le Pokédex final, les données de contenu devront référencer :
- le sprite normal et le sprite Méga correspondants, dans la variante chromatique appropriée ;
- les éventuels sprites animés ou séquences spécifiques disponibles ;
- les effets visuels réutilisables (énergie, lueur, particules, flash de révélation) ;
- les éventuels sons, avec leur provenance et leur licence ;
- les points d'ancrage et métriques nécessaires pour aligner correctement le Pokémon, le Dresseur, la gemme et les effets.

En l'absence d'une animation unique pour une espèce, le système doit pouvoir composer la séquence commune avec les ressources génériques et le sprite Méga. Il ne faut pas laisser une forme compatible sans animation fonctionnelle.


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

### 7.1 Exceptions canoniques d'activation et de persistance

- Les statuts principaux et les états volatils ne bloquent pas, à eux seuls, la Méga-Évolution. Un Pokémon endormi ou paralysé peut se transformer même s'il ne parvient pas ensuite à exécuter son attaque.
- Cette règle ne supprime pas les conditions propres à la sélection d'une action. La Méga-Évolution ne doit pas être proposée comme action autonome si le Pokémon n'a aucune attaque/action à exécuter.
- Un Pokémon dans la phase aérienne de Chute Libre ne peut pas Méga-évoluer.
- Une Méga-Évolution persiste après un rappel, mais prend fin si le Pokémon est mis K.-O. puis réanimé : il revient sous sa forme normale.
- Ces conditions sont différentes de la Primo-Résurgence, qui persiste même après K.-O. et réanimation pendant le même combat. Voir la matrice de compatibilité.

**Exception Rayquaza**
- Rayquaza n'utilise aucune Méga-Gemme dédiée.
- Dans la référence Gen VI / VII, il doit connaître Draco-Ascension pour Méga-évoluer.
- Draco-Ascension copiée temporairement par Mimique ne suffit pas.
- Rayquaza peut conserver un autre objet tenu pendant sa Méga-Évolution ; il ne bénéficie donc pas de la protection d'objet propre aux Méga-Gemmes.
- Si Rayquaza figure dans le Pokédex final de Sunset Arise, le bouton Méga-Évolution doit reconnaître cette exception et vérifier Draco-Ascension au lieu d'exiger une Méga-Gemme.

**Conditions propres à certaines espèces et formes**
- La règle classique générale concerne les Pokémon qui ne peuvent plus évoluer davantage. Elle doit être évaluée à partir de la forme et de l'espèce réellement présentes, et non par une règle simpliste « tous les Pokémon doivent être au dernier stade ».
- **Floette** : seule la forme spéciale **Floette Éternelle** est concernée par la Méga-Évolution documentée. Cette Floette particulière ne peut pas évoluer en Florges ; une Floette ordinaire ne doit pas obtenir cette transformation simplement parce qu'elle tient une Floettite.
- **Zygarde** : la forme Méga-Zygarde du catalogue Z-A est associée à **Zygarde Forme Parfaite**. Le contrôle d'éligibilité doit donc vérifier la forme active requise, pas uniquement l'espèce Zygarde. Son changement de capacité propre à la forme Méga (Lumière du Néant remplaçant Sanction Suprême dans la référence documentée) est une donnée de forme séparée, à valider avec le profil final.
- **Rayquaza** : exception déjà documentée ; Draco-Ascension apprise normalement est requise, aucune Méga-Gemme n'est tenue.
- **Formes alternatives X/Y** : Dracaufeu X/Y, Mewtwo X/Y et Raichu X/Y sont des formes Méga distinctes. Le choix résulte de la Méga-Gemme précise tenue ; le moteur ne doit pas choisir arbitrairement une variante.
- **Formes Z de Mega Dimension** : Absol Z, Carchacrok Z et Lucario Z possèdent chacune une Méga-Gemme Z spécifique dans l'inventaire. Elles utilisent le même contrôle général d'éligibilité (dispositif du Dresseur, Pokémon actif compatible, gemme correspondante et activation non encore utilisée). Pokémon Champions confirme leur intégration dans un format où la Méga-Évolution reste limitée à une activation par combat ; ses règlements ne justifient donc pas d'importer la jauge ou les activations répétées propres à Z-A.
- **Stade évolutif** : ne pas appliquer un filtre universel sur le numéro de stade sans tenir compte des exceptions explicitement répertoriées. Chaque entrée de forme doit porter ses conditions d'espèce, de forme, d'objet et, le cas échéant, d'attaque requise.

**Variantes Z issues de Mega Dimension**
- Les formes Méga Z du catalogue sont des formes candidates distinctes, mais leurs règles de combat Z-A ne sont pas importées automatiquement.
- Le système de jauge de Méga-Force, la durée limitée, les activations répétées, la vitesse de déclenchement des attaques et la consommation accélérée de jauge ne font pas partie de la règle classique Gen VII retenue pour Sunset Arise.
- L'intégration éventuelle de chaque forme Z et de ses propriétés particulières reste à confirmer lors de la validation du Pokédex et du roster. La présence d'une forme dans le catalogue de référence n'implique pas son inclusion automatique dans le jeu.

## 8. Compatibilité avec les autres changements de forme

Les règles de coexistence de la Méga-Évolution, de la Primo-Résurgence, des formes de combat ordinaires et des météos spéciales sont centralisées dans `FORME_TRANSFORMATION_COMPATIBILITY_MATRIX.md`. Cette matrice complète la présente spécification ; elle ne remplace pas les règles propres à chaque forme.

## 9. Points restant à définir avec le contenu et l'analyse technique

- Liste exacte des espèces et formes Méga présentes dans Sunset Arise.
- Liste et emplacement précis des Méga-Gemmes dissimulées, ainsi que leur attribution aux quêtes et aux récompenses de dominants.
- Moment exact de l'aventure où le protagoniste obtient le Méga-Anneau.
- Dispositifs de Méga-Évolution utilisés par les personnages adverses.
- Rencontres qui interdisent explicitement la Méga-Évolution, et éventuelles rencontres qui l'imposent.
- Vérification finale des conditions d'espèce et de forme pour chaque profil, notamment Floette Éternelle, Zygarde Forme Parfaite, Rayquaza et les variantes X/Y et Z.
- Inventaire des animations et sprites réellement disponibles, leurs auteurs, licences, formats et dimensions.
- Format technique final des animations pour le runtime navigateur et Android.
- Tests de cohérence des statistiques, talents, types, vitesse, changements de Pokémon et fin de combat.

Ces paramètres ne doivent pas être inventés avant que les données de contenu et les choix techniques correspondants soient disponibles.

## 9.1 État vérifiable du catalogue et des ressources graphiques

Le catalogue officiel et l'audit des sprites doivent être lus ensemble, sans confondre les unités de comptage ni le statut juridique des fichiers.

| Périmètre | Résultat vérifié dans le dépôt | Ce que cela prouve | Ce que cela ne prouve pas |
|---|---|---|---|
| Catalogue Z-A / Mega Dimension | 93 entrées de Pokédex, 87 espèces uniques selon le catalogue de référence | Périmètre documentaire du Pokédex Z-A utilisé comme référence | Disponibilité dans Sunset Arise |
| Données techniques | 97 lignes de formes is_mega dans le snapshot PokeAPI | Couverture technique des formes décrites dans le snapshot | 97 formes officielles distinctes ou jouables |
| Sprites Showdown déjà présents | 57 formes techniques possèdent quatre GIF dans l'arborescence locale contrôlée | Présence des quatre chemins de sprites dans le dépôt | Autorisation juridique de redistribution ou qualité runtime |
| Complément EBDX externe | 40 lignes techniques manquantes ont chacune quatre PNG correspondants, soit 160 fichiers, au commit source identifié dans l'audit | Correspondance et intégrité des fichiers contrôlés dans le dépôt EBDX externe | Droit de copie, import dans Sunset Arise ou compatibilité directe avec son runtime |
| Sprites de combat Primo | 4 GIF par forme pour Kyogre-Primo (ID 10077) et Groudon-Primo (ID 10078), soit 8 chemins présents dans les quatre répertoires Showdown | Présence des variantes face/dos et shiny dans l'arborescence | Intégrité visuelle, dimensions, animation et compatibilité runtime |
| Icônes des Orbes Bleu/Rouge | Icônes normales et contour présentes pour les deux orbes | Présence des quatre chemins PNG | Validation des droits et intégration UI |
| Animation de transformation | Une spécification de séquence existe en §§5.1–5.5 | Besoins fonctionnels et visuels décrits | Existence d'une cinématique finale prête à intégrer |

Les 97 lignes techniques comprennent des variantes distinctes de données et une ligne Meowstic femelle signalée comme doublon technique/non-forme officielle distincte. Elles ne doivent pas être additionnées au nombre d'entrées de Pokédex Z-A.

Le contrôle de l'arborescence montre également les huit GIF de combat Primo (quatre vues/variantes par forme) et les icônes normale/contour des deux Orbes. Ce contrôle établit uniquement l'existence des chemins ; il ne constitue pas une validation visuelle, technique, juridique ou d'intégration.

### 9.2 Particularités qui doivent rester dans le manifeste

L'audit MEGA_BATTLE_SPRITES_ASSET_AUDIT.md établit notamment :
- les 160 PNG EBDX sont lisibles, transparents et divisibles en cellules carrées sans reste ;
- Pyroar face shiny (69 frames contre 61 pour les autres vues) et Golurk face/dos (22 contre 60 frames) ont des séquences de longueur différente, acceptées par le modèle EBDX mais à valider artistiquement ;
- Barbaracle shiny est identique aux planches normales contrôlées ; certaines vues shiny d'Absol et Darkrai sont également identiques ;
- les entrées Meowstic mâle/femelle sont un doublon d'assets ; aucune double importation ne doit être planifiée ;
- les paramètres de positionnement face/dos sont extraits pour 40 formes ; l'échelle, la vitesse et la boucle personnalisées ne sont pas définies par forme dans les données contrôlées, et EBDX applique ses valeurs par défaut.

Ces constats sont des contraintes de provenance et de mapping à conserver. Ils ne constituent pas une validation artistique complète des 160 planches.

### 9.3 Porte d'entrée avant intégration

Aucun asset EBDX ne doit être copié, transformé ou publié dans Sunset Arise sur la seule base de la correspondance technique. Avant import, le propriétaire/responsable des droits doit fournir ou confirmer une autorisation écrite traçable pour les artistes et fichiers concernés, couvrant explicitement l'usage dans le jeu, les adaptations, la republication du dépôt et la distribution navigateur/Android, avec les crédits et éventuelles restrictions. La déclaration antérieure d'autorisations obtenues reste enregistrée comme déclaration du propriétaire ; elle n'est pas une vérification indépendante de chaque droit.

Les sprites Showdown déjà présents ont une déclaration d'autorisation rapportée séparément ; elle ne couvre pas automatiquement les 160 PNG EBDX, les sons, les effets ou la cinématique de transformation. Les droits des marques et illustrations Pokémon restent un sujet distinct de la licence du code des dépôts.

**État P1.12 des assets :** inventaire technique approfondi ; intégration non autorisée par ce seul audit. Les assets Primo et la cinématique dédiée Méga/Primo ne disposent pas d'un dossier de validation équivalent dans les fichiers contrôlés.
## 10. Sources

- Pokémon — présentation officielle de la Méga-Évolution et des objets requis : https://mega.pokemon.com/fr-fr/
- Pokémon Legends: Z-A — présentation officielle du DLC Mega Dimension et des nouvelles Méga-Évolutions : https://legends.pokemon.com/en-us/dlc
- Bulbapedia — Pokédex Méga-Évolution mis à jour avec Mega Dimension (93 entrées, dont formes événementielles) : https://bulbapedia.bulbagarden.net/wiki/MEdex
- Serebii — inventaire des nouvelles Méga-Évolutions de Mega Dimension : https://www.serebii.net/legendsz-a/dlc-megaevolutions.shtml
- Bulbapedia — règles générales et différences de génération : https://bulbapedia.bulbagarden.net/wiki/Mega_Evolution
- Bulbapedia — activation, propriétés, changements de statistiques, conditions d'espèce et différences entre générations : https://bulbapedia.bulbagarden.net/wiki/Mega_Evolution
- Pokémon Champions — règlements officiels M-C et M-D confirmant l'utilisation de Méga-Gemmes et une seule Méga-Évolution par combat, y compris l'ajout de formes Z : https://champions-news.pokemon-home.com/en/page/816.html et https://champions-news.pokemon-home.com/en/page/878.html
- Pokémon.com — glossaire officiel : la Méga-Évolution peut modifier le type, les statistiques et le talent : https://www.pokemon.com/us/play-pokemon/about/video-game-glossary
- Bulbapedia — activation et propriétés des Méga-Gemmes : https://bulbapedia.bulbagarden.net/wiki/Mega_Stone
- Primo-Résurgence — règles et distinction avec la Méga-Évolution : voir `PRIMAL_REVERSION_FUNCTIONAL_SPECIFICATION.md`.
- Deluxe Battle Kit — documentation de l'animation : https://lucidious89-tutorials.gitbook.io/deluxe-battle-kit-tutorial/deluxe-battle-kit-for-v21.1/deluxe-animations/animation-mega-evolution
- Open-Source EBDX Renovation Project : https://eeveeexpo.com/resources/1831/
- Mega Evolution Scene : https://eeveeexpo.com/resources/1488/

Cette spécification décrit une décision de conception et un comportement attendu. Elle ne constitue pas une implémentation, une validation d'assets ni une certification technique.
