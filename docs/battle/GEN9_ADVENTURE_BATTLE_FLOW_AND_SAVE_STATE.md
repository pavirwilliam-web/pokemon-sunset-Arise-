# B2 — Déroulement des combats d’aventure et conservation de l’état du jeu

**Projet :** Pokémon Sunset Arise  
**Statut :** spécification de travail — décisions utilisateur intégrées ; points explicitement laissés à préciser signalés comme tels.  
**Référentiel :** mécaniques historiques Pokémon, avec Pokémon Noir 2 / Blanc 2 comme référence DS lorsque les différences liées aux jeux 3D sont pertinentes. Les règles personnalisées de Sunset Arise prévalent.

Ce document décrit le cycle d’une rencontre dans l’aventure. Il ne constitue pas une implémentation du moteur.

## 1. Déclenchement des combats

### 1.1 Pokémon sauvages dans les hautes herbes
- Le combat peut être déclenché lorsque le protagoniste marche dans les hautes herbes / entre en contact avec la zone de hautes herbes.
- Les espèces prévues pour les rencontres dans les hautes herbes ne doivent pas être proposées comme rencontres visibles sur la carte dans la même zone, et inversement. Cette séparation sert à diversifier les espèces disponibles sans obliger le joueur à chercher trop longtemps dans les hautes herbes.

### 1.2 Pokémon sauvages visibles sur la carte
- Certains Pokémon sont présents physiquement sur la carte et se déplacent librement.
- Le combat commence lorsque l’un de ces Pokémon entre en contact avec le protagoniste.
- Les espèces affectées à ce mode sont distinctes de celles réservées aux rencontres dans les hautes herbes.

### 1.3 Dresseurs
- Les dresseurs sont placés sur la carte.
- Chaque dresseur peut posséder un champ de vision / une zone de détection.
- Lorsque le protagoniste entre dans cette zone, le dresseur le repère, se dirige vers lui et déclenche le combat.

### 1.4 Pokémon dominants
- Le combat contre un dominant commence uniquement après une interaction directe du joueur avec lui.

Aucune autre condition particulière de déclenchement n’est actuellement définie.

## 2. Transition exploration → combat

- La position du protagoniste et celle des personnages au moment de la transition restent à préciser dans la partie dédiée aux déplacements et à la mise en scène.
- L’initialisation technique de la rencontre sera déterminée lors de la conception du moteur ; elle ne constitue pas une décision de gameplay à imposer au joueur.
- Si une action ou un événement est interrompu et qu’un événement prioritaire doit être exécuté, le combat en préparation est annulé et l’événement prioritaire est lancé.

## 3. Fuite

- Les conditions ordinaires de réussite et d’échec de la fuite suivent les règles Pokémon de référence compatibles avec la base historique retenue.
- La fuite est interdite contre les dresseurs, les Pokémon dominants, les boss et les gardiens de temple.
- La fuite est également interdite lorsqu’un événement du scénario l’interdit explicitement, par exemple lors du dernier boss.
- Les règles spéciales de rencontre priment sur la règle générale.

## 4. Capture pendant un combat

### 4.1 Règles générales
- La capture en combat suit les règles numériques et les facteurs définis dans `GEN9_ADVENTURE_POKEMON_CAPTURE_SYSTEM.md` (B6, §§2.1–2.3).
- La capture critique est exclue ; aucun tirage de capture critique ne doit être effectué.
- Les cibles interdites et les restrictions propres aux rencontres sont définies au §4.4 et dans B6 §2.1. En cas de différence de niveau de détail, B6 est la référence détaillée de capture.

### 4.2 Échec et réussite
- Une Poké Ball est consommée même si la tentative échoue.
- Si le joueur possède encore des Poké Balls, il peut effectuer une nouvelle tentative lorsque le déroulement du combat le permet.
- Ne plus posséder de Poké Balls ne contraint pas le joueur à mettre K.-O. le Pokémon : il peut fuir si la fuite est autorisée.
- Une capture réussie met immédiatement fin au combat.

### 4.3 Stockage après capture
- Le Pokémon capturé rejoint l’équipe si une place est disponible.
- Si l’équipe compte déjà six Pokémon, le Pokémon capturé est automatiquement envoyé au PC.
- Le joueur peut choisir de remplacer un Pokémon de son équipe ; le Pokémon remplacé est envoyé au PC.

### 4.4 Rencontres où la capture est interdite
La capture est interdite contre les Pokémon appartenant à un dresseur, les dominants, les boss et les gardiens de temple.

## 5. Capture directe hors combat — mécanique originale

La capture directe est spécifiée dans `GEN9_ADVENTURE_POKEMON_CAPTURE_SYSTEM.md` (B6, §§3–3.4). La présente section en rappelle uniquement le périmètre afin d’éviter une seconde définition des coefficients :

- Le joueur peut lancer une Poké Ball sur un Pokémon sauvage visible sur la carte sans entrer dans le système de combat.
- Le calcul n’utilise ni les PV ni les statuts du Pokémon ; il dépend de la difficulté de capture de l’espèce, du niveau ciblé, du multiplicateur de la Ball et du bonus temporaire d’un Parfum actif.
- Les valeurs approuvées sont celles de B6 §3.2.1 : `P = min(95, C × B × L × F)` pour les Balls ordinaires, avec capture garantie par Master Ball ; le modificateur de niveau, le bonus de Parfum (`F = 1,25`) et sa durée de 100 pas y sont détaillés.
- Un échec consomme la Ball, laisse le Pokémon sur la carte et permet une nouvelle tentative sans déclencher automatiquement un combat.
- Une réussite capture le Pokémon sans combat et applique les mêmes règles de destination équipe/PC que la capture en combat.

Les valeurs de difficulté par espèce et les éventuels multiplicateurs des autres Balls restent des données de contenu à établir ; ils ne remettent pas en cause la formule fonctionnelle déjà définie dans B6.

## 6. Apparitions massives

- Des apparitions massives peuvent se produire à des emplacements précis de l’île.
- Leur emplacement est indiqué sur la carte du protagoniste par une icône représentant le Pokémon concerné.
- Le joueur peut se rendre à cet emplacement et capturer les Pokémon présents, notamment par capture directe hors combat.
- Chaque apparition massive est consacrée à une seule espèce de Pokémon : plusieurs individus de cette espèce peuvent être présents, mais plusieurs espèces ne sont pas mélangées au sein d’une même apparition.
- Une liste de Pokémon éligibles aux apparitions massives devra être définie.
- Chaque apparition massive dure sept minutes.
- Elle maintient un maximum de douze individus de l’espèce concernée présents simultanément.
- Lorsqu’un individu est capturé et que le groupe compte moins de douze Pokémon, un nouvel individu apparaît après quinze secondes afin de rétablir l’effectif maximal.
- Le groupe ne dépasse jamais douze individus simultanément.
- Les apparitions massives se déclenchent de manière aléatoire sur l’île, sans intervalle fixe prédéfini. La probabilité exacte de déclenchement et les modalités de renouvellement d’une apparition massive après sa fin restent à définir.

## 7. Victoire et récompenses

### 7.1 Position après victoire
Après un combat sauvage ou un combat contre un dresseur, le protagoniste réapparaît à l’endroit où le combat a commencé.

### 7.2 Récompenses
- Combat sauvage : ressources.
- Combat contre un dresseur : Poképièces et ressources.
- Quêtes : ressources, Poképièces et expérience du protagoniste ; elles ne donnent pas directement de l’expérience aux Pokémon.

### 7.3 Progression du protagoniste
- Le protagoniste possède une barre d’expérience indépendante de celle des Pokémon.
- Son niveau de dresseur progresse de 1 à 5 au maximum.
- Les quêtes lui attribuent de l’expérience.

Les quantités de récompenses et les seuils d’expérience restent à spécifier.

## 8. Défaite

- Lorsque toute l’équipe du joueur est K.-O., le protagoniste réapparaît dans la ville auprès d’une personne capable de soigner ses Pokémon.
- Les soins coûtent des Poképièces lorsque le joueur en possède.
- Si le joueur n’a pas assez de Poképièces, les soins sont gratuits.
- Cette règle personnalisée remplace le retour obligatoire au dernier Centre Pokémon et la perte d’argent standard des jeux de référence.

L’emplacement exact de la personne de soin dans chaque ville sera défini avec les cartes et les PNJ.

## 9. Autres issues et interruptions

- En cas d’égalité, le protagoniste est considéré comme perdant.
- Un K.-O. simultané est possible et doit être traité comme un cas réel, même s’il est rare.
- Aucun bouton général d’abandon de combat n’est prévu.
- La fuite standard reste disponible uniquement dans les rencontres où elle n’est pas interdite.
- Le jeu ne prévoit pas de combats scénarisés comme catégorie générale. Des restrictions ponctuelles de fuite peuvent néanmoins être définies par les règles d’une rencontre ou par le scénario.
- Les boss et gardiens de temple sont des rencontres spéciales comparables aux dominants pour les restrictions déjà décidées.

## 10. Boss et gardiens de temple

- Le niveau de leurs Pokémon est calculé à partir du niveau du Pokémon le plus élevé de l’équipe du protagoniste, auquel on ajoute 20, avec un plafond de niveau 100 : `min(100, niveau maximal de l’équipe du protagoniste + 20)`. Si le résultat dépasse 100, le niveau retenu est donc 100, conformément au niveau maximal ordinaire des Pokémon et au plafonnement déjà retenu pour les Pokémon dominants.
- Ils sont immunisés à tous les statuts principaux : paralysie, brûlure, gel, sommeil, empoisonnement et poison grave.
- La capture est interdite.
- La fuite est interdite.
- Les autres paramètres de ces rencontres restent à définir.

Le plafond de niveau 100 est déjà explicite dans la formule ci-dessus ; aucun dépassement au-delà du niveau 100 n’est prévu par cette règle.

## 11. Retour à l’exploration et persistance

- Les PV, PP et statuts persistants des Pokémon sont conservés après le combat, selon les règles Pokémon de référence.
- Les effets limités à la durée du combat prennent fin avec celui-ci.
- Un Pokémon sauvage vaincu ou capturé disparaît de la rencontre en cours.
- Un dresseur vaincu reste marqué comme battu et ne relance pas immédiatement le même combat.
- Le protagoniste revient à son point de départ du combat, conformément à la règle personnalisée de Sunset Arise.
- Les règles de réapparition des Pokémon sauvages dépendront du type de rencontre ; les rencontres spéciales pourront avoir leurs propres paramètres.

## 12. Sauvegarde et conservation de l’état du jeu

### 12.1 Sauvegarde manuelle
- Le jeu proposera une sauvegarde manuelle classique, inspirée du fonctionnement des jeux Pokémon DS.
- La sauvegarde manuelle ne sera pas disponible pendant un combat ni pendant un événement important en cours.
- Le jeu devra signaler clairement lorsqu’une sauvegarde est en cours et éviter toute interruption de l’écriture des données.

### 12.2 Sauvegarde automatique de sécurité
- En complément de la sauvegarde manuelle, le jeu effectuera une sauvegarde automatique de sécurité lorsqu’il atteint un état stable, hors combat et hors événement.
- Cette sauvegarde automatique vise à limiter la perte de progression en cas de fermeture ou de rechargement du jeu.
- Elle ne doit pas enregistrer un état intermédiaire incohérent, par exemple une rencontre partiellement initialisée ou un événement en cours.
- Les déclencheurs exacts et la fréquence seront déterminés lors de la conception technique, sans modifier la règle de gameplay selon laquelle le joueur peut sauvegarder manuellement hors combat et hors événement.

### 12.3 Données à conserver
La sauvegarde doit préserver au minimum :
- la progression générale et les étapes de scénario déjà validées ;
- l’équipe Pokémon, leurs PV, PP, statuts persistants, niveaux et données de progression ;
- le contenu du PC ;
- les objets et les Poképièces ;
- l’expérience et le niveau de dresseur du protagoniste (niveau 1 à 5) ;
- la position du protagoniste et la zone actuelle ;
- les quêtes terminées, en cours et débloquées ;
- les événements et changements persistants du monde ;
- l’état des dresseurs déjà vaincus ;
- les autres états persistants nécessaires pour restaurer fidèlement la partie.

### 12.4 Points techniques non arrêtés
- Chaque partie dispose d’un seul emplacement de sauvegarde principal ; cette règle n’interdit pas de proposer plusieurs profils de joueur distincts, chacun avec sa propre partie et son emplacement.
- Le nombre de profils distincts éventuellement proposés par le jeu reste à définir.
- Le format de stockage et les mécanismes de récupération après une écriture interrompue seront définis avec la plateforme cible.
- La sauvegarde automatique ne doit pas être confondue avec une sauvegarde pendant un combat ou un événement : ces états restent exclus de la sauvegarde manuelle et des points automatiques stables.

## 13. Références et limites

- Référence historique DS : manuel officiel de Pokémon Version Blanche 2, notamment les consignes de sauvegarde manuelle et les restrictions pendant les combats / événements.
- Les comportements de retour à l’exploration et de persistance sont décrits comme des règles Pokémon de référence générales lorsqu’ils ne sont pas directement attestés par le manuel.
- Les règles explicitement personnalisées pour Sunset Arise prévalent sur les comportements des jeux de référence.
- Ce document est une spécification de gameplay et de comportement attendu ; il ne certifie pas encore la faisabilité technique, les formules numériques ni le fonctionnement sur navigateur ou Android.
