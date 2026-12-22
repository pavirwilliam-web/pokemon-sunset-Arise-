# Spécification fonctionnelle — Exploration et systèmes hors combat

Date : 21 décembre 2026  
Projet : Pokémon Sunset Arise  
Statut : décisions de conception validées ; spécification documentaire ; aucune implémentation ni validation moteur.

## 1. Objet et périmètre

Ce document formalise les décisions validées concernant l'exploration, le monde vivant et les principaux systèmes hors combat de Pokémon Sunset Arise.

Il définit des règles de conception indépendantes du moteur final. Il ne constitue ni une architecture technique, ni une preuve de compatibilité avec un moteur, ni une autorisation de commencer le développement.

Le scénario et le Pokédex régional préparés par le propriétaire restent les références pour tout contenu concret : lieux, cartes, personnages, dialogues, quêtes, événements, espèces, rencontres, récompenses et conditions narratives. Aucun de ces éléments ne doit être inventé dans cette spécification.

## 2. Références de conception

La référence comportementale principale pour l'exploration est Pokémon Noir 2 / Blanc 2 (génération V).

Cette référence concerne notamment :
- le déplacement du personnage ;
- les collisions et les interactions avec le décor ;
- les portes, bâtiments, passages et transitions entre zones ;
- les objets cachés et éléments interactifs ;
- les interactions avec les PNJ ;
- les objets utilisables dans le monde et les obstacles ;
- les éventuelles capacités de terrain.

Ces comportements devront être adaptés à la direction artistique de Sunset Arise et aux possibilités du futur moteur. La référence ne signifie pas que les cartes, ressources ou scripts des jeux officiels doivent être copiés.

## 3. Exploration et environnement

### 3.1 Déplacement et collisions

Le personnage se déplace dans un environnement d'exploration inspiré de la génération V. Le système doit gérer les déplacements, les limites praticables, les collisions avec le décor et les interactions conditionnelles avec les éléments de l'environnement.

Le détail des contrôles, la vitesse, les dimensions des cases ou des hitboxes, les règles de diagonale et les paramètres de collision seront définis après sélection et essais du moteur.

### 3.2 Portes, bâtiments et transitions

Les portes, entrées de bâtiments, passages et connexions entre zones doivent permettre au joueur de passer d'un espace à un autre de manière cohérente.

Les transitions doivent préserver un état de déplacement valide et conduire au point d'arrivée défini par les données de carte et de scénario. Les lieux et connexions concrets ne sont pas définis ici.

### 3.3 Objets cachés et éléments interactifs

Le monde peut contenir des objets cachés et des éléments de décor interactifs. Leur présence, leur emplacement, leurs conditions de découverte et leurs récompenses seront déterminés par le contenu du jeu, notamment le scénario et les données de zones.

### 3.4 Interactions avec les PNJ

Les PNJ doivent pouvoir être approchés et interrogés/interagis dans le monde. Les dialogues, déclencheurs, services, conditions et conséquences sont des données de contenu à dériver du scénario ; ils ne sont pas inventés dans ce document.

## 4. Monde vivant

### 4.1 Cycle jour/nuit

Le monde possède un cycle jour/nuit. Le temps progresse selon le temps écoulé dans le jeu et non selon l'heure réelle du téléphone.

La durée d'un cycle, la longueur des différentes périodes et les éventuels effets de progression hors écran restent à définir lors de la conception technique. Le présent document ne fixe aucune durée arbitraire.

### 4.2 Météo du monde

Six conditions constituent la base initiale des météos naturelles du monde :
1. pluie ;
2. soleil ;
3. neige ;
4. orage ;
5. tempête de sable ;
6. brouillard.

La météo est distribuée par zone : chaque zone possède un ensemble de conditions météorologiques possibles. Des changements régionaux peuvent également survenir. Il n'est donc pas requis que chaque zone utilise les six conditions.

La météo du monde doit être distinguée de la météo de combat. Les effets visuels, sonores, environnementaux et les éventuelles conséquences sur les rencontres ou les combats devront être spécifiés séparément lorsque les besoins du contenu et du moteur seront connus.

Aucune fréquence, durée ou probabilité de météo n'est fixée à ce stade.

### 4.3 Pokémon visibles et comportements

Les Pokémon visibles dans l'environnement peuvent présenter les comportements suivants :
- se déplacer librement dans leur environnement ;
- dormir ou se reposer à certains moments ;
- fuir le joueur ou s'approcher de lui ;
- réagir aux actions du joueur ;
- se déplacer en groupe et interagir entre eux.

Ces comportements constituent le socle retenu. La défense territoriale et la protection des petits ne font pas partie du socle validé à ce stade.

Les comportements précis dépendront des espèces, des zones et des données de contenu disponibles. Il ne faut pas supposer que chaque espèce possède tous les comportements.

### 4.4 Apparitions massives et événements environnementaux

Les apparitions massives existantes constituent le système d'événements environnementaux du jeu. Il n'est pas nécessaire de créer une catégorie générique supplémentaire d'événements environnementaux dans cette spécification.

Les règles déjà définies pour les apparitions massives restent dans leur documentation dédiée. Leur contenu concret — espèces éligibles, lieux et conditions scénaristiques — dépend des données régionales et du scénario.

## 5. Interactions et objets hors combat

Le fonctionnement général prend la génération V comme référence.

Le système doit pouvoir prendre en charge :
- les objets utilisables directement dans le monde ;
- les obstacles et passages particuliers ;
- les éventuelles capacités de terrain ;
- les interactions avec les personnages ;
- les interactions avec les objets et éléments du décor.

La liste des objets concernés, les capacités de terrain effectivement retenues, leurs conditions d'accès et les obstacles correspondants ne sont pas figés ici. Ils devront être établis à partir du contenu du jeu et des possibilités du moteur.

Les règles d'utilisation des objets en combat restent définies dans les documents de combat concernés ; ce document porte sur leur usage et les interactions hors combat.

### 5.1 Familles d'interaction et règles déjà établies

Pour éviter de confondre des comportements distincts, les interactions hors combat sont classées fonctionnellement comme suit. Cette classification organise les règles et les données de contenu ; elle ne crée pas de nouveaux personnages, objets, obstacles ou services.

| Famille | Portée fonctionnelle | État de la règle |
|---|---|---|
| Dialogue / interrogation d'un PNJ | Le joueur approche un PNJ et peut interagir avec lui ; le dialogue et ses conséquences viennent du scénario. | Interaction de principe validée ; déclencheur précis et dialogue dépendants du contenu. |
| Service d'un PNJ | Fonction de jeu proposée par un PNJ (ex. soin, commerce ou autre service déjà défini). | Les services sont mentionnés ; catalogue, accès, conditions et séquence d'utilisation doivent être sourcés dans leur spécification ou le scénario. |
| Objet / élément de décor | Examiner ou utiliser un élément interactif, y compris un objet caché. | Existence possible validée ; emplacement, découverte, conditions et récompense dépendants du contenu. |
| Passage / transition | Entrée, porte, bâtiment ou connexion entre zones. | Le passage doit conduire au point d'arrivée défini par les données de carte/scénario ; activation détaillée et coordonnées restent liées au contenu et au moteur. |
| Obstacle / capacité de terrain | Interaction avec un obstacle ou usage éventuel d'une capacité de terrain. | Prise en charge conceptuelle seulement ; capacités et obstacles réellement retenus non arrêtés. |
| Rencontre spéciale par interaction directe | Interaction directe avec un Pokémon dominant pour commencer le combat. | Règle déjà explicite dans B2 ; ne pas la remplacer par un déclenchement générique de rencontre. |

### 5.2 Fiche minimale de spécification d'une interaction

Chaque interaction concrète ajoutée depuis le scénario ou une décision du propriétaire devra pouvoir être décrite sans ambiguïté par les champs fonctionnels suivants. Les champs sont un modèle documentaire, pas un choix de format technique :

- **Identifiant et source :** ID stable, fichier/page/section/ligne ou identifiant source d'origine.
- **Cible et famille :** PNJ, service, objet, élément de décor, passage, obstacle ou rencontre spéciale.
- **Disponibilité :** lieu/zone, état préalable et conditions d'accès explicitement documentés.
- **Déclencheur :** approche, action explicite, contact, condition de scénario ou procédure propre à la cible ; ne pas en choisir un sans source.
- **Résultat :** dialogue, ouverture de service, obtention/utilisation d'objet, transition, démarrage d'événement ou autre conséquence explicitement définie.
- **Consommation et effets :** objets, monnaie, ressources, drapeaux de campagne ou progression modifiés, uniquement si la source les précise.
- **État après interaction :** répétable, consommé, terminé, verrouillé ou réinitialisé ; statut obligatoire à relever, mais valeur à extraire ou faire arbitrer.
- **Annulation et interruption :** comportement défini par le scénario ou une règle générale approuvée ; ne pas supposer de retour arrière ou de répétition.
- **Références croisées :** quête, dialogue, événement, service, objet, rencontre ou règle B1–B8 concernée.

### 5.2.1 Contrat documentaire par famille

Le tableau ci-dessous précise les preuves et champs à relever pour chaque famille. Il s'agit de critères de complétude documentaire : il ne crée ni déclencheur, ni priorité, ni effet de jeu.

| Famille | Informations obligatoires dans la fiche | Contrôle de cohérence avant validation documentaire |
|---|---|---|
| Dialogue / interrogation d'un PNJ | Référence du PNJ et du dialogue ; conditions d'apparition ; point d'entrée ; choix/branches si présents ; effets de scénario explicitement indiqués ; état de répétition. | Chaque branche et chaque effet renvoient à une source ; ne pas inventer de dialogue, de choix ou de conséquence. |
| Service d'un PNJ | Identité du service ; conditions d'accès ; données d'entrée (objets/monnaie/équipe) ; opération offerte ; coût/consommation ; résultat ; comportement en cas de refus ou d'annulation si la source le précise. | Distinguer le service de la simple conversation ; prix, catalogue et conditions ne sont jamais déduits du seul fait qu'un PNJ existe. |
| Objet / élément de décor | Identifiant de l'objet ; état de visibilité/découverte ; condition d'examen ou d'utilisation ; résultat ; récompense/consommation éventuelle ; état après interaction. | Distinguer examiner, révéler, ramasser et utiliser lorsque la source le fait ; ne pas supposer qu'un objet caché est ramassable ou répétable. |
| Passage / transition | Zone source et destination ; référence de la carte ; conditions d'accès ; point d'arrivée défini par la source ; éventuel changement d'état de campagne. | La destination et le point d'arrivée doivent être traçables ; ne pas inventer de coordonnées, de verrou ou de transition automatique. |
| Obstacle / capacité de terrain | Obstacle concerné ; capacité/personnage/objet requis si spécifié ; condition de déblocage ; résultat attendu ; état de l'obstacle après usage. | La prise en charge conceptuelle ne prouve pas qu'une capacité précise est retenue ; ne pas déduire les capacités depuis une autre génération. |
| Rencontre spéciale par interaction directe | Référence du Pokémon/Dominant et de l'événement ; condition d'accès ; interaction directe ; configuration de rencontre liée ; issue et retour vers l'exploration selon B2. | Conserver le déclenchement direct documenté dans B2 ; ne pas le remplacer par un contact générique ou une rencontre d'herbes. |

### 5.2.2 Contrôles de complétude communs

Une fiche d'interaction est **documentée** lorsque les éléments applicables sont traçables et que les champs inconnus sont explicitement marqués « à confirmer » plutôt que complétés par supposition :

1. source et identifiant stables ;
2. cible, famille et contexte de zone ;
3. conditions de disponibilité et déclencheur ;
4. séquence fonctionnelle observable, sans détail d'implémentation ;
5. résultat attendu et effets sur objets, monnaie, progression ou état de campagne ;
6. consommation, répétabilité et état après interaction ;
7. annulation/interruption et reprise, si définies par une source ;
8. liens vers dialogues, quêtes, événements, services, objets et règles B1–B8 ;
9. cas alternatifs/échecs explicitement décrits ou identifiés comme inconnus.

**Important :** une fiche complète sur le plan documentaire ne signifie pas que le comportement est approuvé, équilibré, implémenté ou testé. Les champs non décidés au niveau global restent soumis aux arbitrages du §5.3 ; les détails de détection, de collision, d'interface et de persistance technique restent du ressort P2/P4/P5.

### 5.2.3 Extraction des interactions concrètes depuis le scénario

La bible propriétaire est intégrée dans `docs/scenario/FAN_GAME_SCENARIO_BIBLE.md`. Une première extraction sourcée des interactions explicitement décrites est publiée dans `docs/P1_04_SCENARIO_INTERACTION_EXTRACTION.md`. Elle couvre notamment les audiences de Watson, les échoppes, les transferts définitifs de Pokémon à Cynthia, les soins au marché, les séquences de Dominants et les services de Mewcaf.

Cette extraction est une cartographie de contenu, pas une nouvelle règle générale. Les interactions non exhaustivement décrites gardent leurs champs inconnus. En particulier, l'extraction signale une séquence du Coliseum à clarifier (retour/parler à Watson dans la décision canonique et lettre remise à Mewcaf dans le déroulé). Elle ne tranche aucun des arbitrages P1-04-A à H et ne modifie pas l'invariant B2 §1.4.

### 5.3 Décisions générales encore requises

Aucune règle générale approuvée dans les sources contrôlées ne fixe actuellement :
1. la méthode de sélection d'une cible lorsque plusieurs cibles sont proches ;
2. la priorité entre PNJ, objet, porte, élément de décor et obstacle ;
3. les conditions génériques de distance, orientation et accessibilité ;
4. la différence entre activation automatique au contact et activation explicite par le joueur ;
5. le comportement d'une interaction déjà terminée ou répétée ;
6. les effets d'une annulation, d'une interruption ou d'une fermeture d'interface ;
7. la reprise d'une interaction après changement de zone, défaite ou chargement de campagne.
8. la hiérarchie de priorité entre invariants approuvés, règles globales, règles par famille et exceptions propres à une interaction/scène.

Ces points ne sont pas des décisions implicites de la référence Noir 2 / Blanc 2. Ils doivent être confirmés par le propriétaire ou extraits d'une règle Sunset Arise déjà approuvée. Pour chaque point, le propriétaire peut retenir une règle globale, définir des exceptions par famille, ou renvoyer entièrement au scénario lorsque le comportement est propre au contenu. La hiérarchie entre ces niveaux doit elle-même être explicite : aucune dérogation ne peut être déduite de l'ordre des documents ou de déclaration. La règle spéciale B2 §1.4 sur le déclenchement direct d'un combat de Dominant reste applicable tant qu'elle n'est pas formellement révisée par le propriétaire.

**Critère de cohérence :** une interaction concrète ne doit pas être déclarée prête tant que son déclencheur, ses conditions, son résultat et son état après interaction ne sont pas traçables. Les détails techniques de détection, collisions, contrôles, hitboxes et interfaces restent réservés à P2/P4/P5.

## 6. Économie et commerces

### 6.1 Monnaie

Les Poképièces constituent l'unique monnaie du jeu. Aucune seconde devise n'est prévue dans le système économique de base.

Les sources de revenus et les conséquences financières déjà approuvées sont définies dans B2/B4 :
- les combats sauvages ne donnent pas de Poképièces ;
- les combats contre les dresseurs peuvent donner des Poképièces et des ressources ;
- les quêtes peuvent donner des Poképièces, des ressources et de l'expérience au protagoniste, mais pas d'expérience directe aux Pokémon ;
- après une défaite totale, les soins coûtent des Poképièces si le joueur en possède ; ils sont gratuits si son solde est insuffisant.

Les montants et tables de récompenses restent des données de rencontre/contenu. Voir `battle/GEN9_ADVENTURE_REWARDS_AND_PROGRESSION.md` (B4) et `battle/GEN9_ADVENTURE_BATTLE_FLOW_AND_SAVE_STATE.md` (B2).

### 6.2 Marché central

Chaque ville possède un marché central.

Le marché central propose notamment :
- des Poké Balls ;
- des objets de soin ;
- des objets soignant les altérations de statut ;
- des ressources nécessaires à la fabrication de Poké Balls et d'objets de soin ;
- des Repousses ;
- des Parfums permettant d'attirer ou d'éloigner les Pokémon ;
- des objets de capture complémentaires ;
- des articles courants utiles à l'exploration.

Cette liste décrit les catégories retenues, pas un catalogue exhaustif. Les articles précis, leur disponibilité, leurs prix, les stocks éventuels et les conditions d'achat seront définis ultérieurement à partir du contenu et de l'équilibrage du jeu.

La vente d'objets par le joueur, les remboursements, les limites d'achat, les stocks partagés/individuels et les éventuelles restrictions par progression ne sont pas définis par les règles actuellement consignées ; aucune de ces fonctions ne doit être supposée.

**Récolte et fabrication :** la direction approuvée prévoit un catalogue conséquent de ressources récoltables ou obtenables, avec des usages documentés pour presque chacune. Les sources possibles incluent l'environnement, les points de récolte, les objets cachés, les récompenses de Pokémon et les quêtes. Les catégories de matériaux, les débouchés et les règles de conception sont détaillés dans `CRAFTING_AND_HARVESTABLE_RESOURCES_SPECIFICATION.md`. Cette spécification distingue les matériaux de référence des propositions propres à Sunset Arise ; elle ne fixe pas encore les emplacements, taux de récolte, quantités ni recettes finales. Les effets dépendant d'une mise en scène 3D, tels que les fumigènes de Pokémon Z, ne sont pas repris tels quels dans le jeu 2D.

### 6.3 Marchand bazar

Un marchand bazar, distinct du marché central, propose des objets aléatoires tirés d'une liste dédiée.

La liste des objets, les règles de tirage, la fréquence de renouvellement, les prix et les conditions d'accès restent à définir. Aucune sélection d'objets n'est inventée ici. Le marchand bazar ne doit pas être confondu avec le marché central ni avec le Mew Caf.

### 6.4 Mew Caf et objets compétitifs

Le Mew Caf est un circuit distinct du marché central. Dans le corpus actuellement contrôlé, la seule règle de service précise retrouvée est la vente des six objets Pouvoir mentionnée par B4 ; aucune autre fonction ne peut être présumée sans source.

Les objets compétitifs restent dans le circuit commercial du Mew Caf ; ils ne sont pas transférés au marché central par cette spécification. B4 indique notamment que les six objets Pouvoir sont vendus au Mew Caf.

**Réserve de source :** aucun document dédié au Mew Caf n'a été retrouvé dans l'arborescence documentaire `docs/` contrôlée pour cette revue. La présente référence ne suffit donc pas à reconstituer ses fonctions, son catalogue, ses prix, ses conditions d'accès ou ses règles de service. Le document source ou les décisions détaillées du propriétaire restent nécessaires ; aucune règle du Mew Caf n'est inventée ou modifiée ici.

## 7. Quêtes et progression narrative

### 7.1 Journal des quêtes

Lorsqu'une quête est attribuée, elle apparaît dans un onglet dédié aux quêtes.

Le joueur peut choisir le moment où il souhaite la réaliser. Le système suit les objectifs et les conditions nécessaires à son accomplissement.

### 7.2 Accomplissement et validation

Une fois les objectifs remplis, la quête suit une méthode de validation adaptée à sa nature :
- validation automatique lorsque les conditions sont satisfaites ;
- retour auprès du PNJ qui a attribué la quête ;
- autre procédure spécifique si la quête le prévoit.

La validation déclenche l'attribution de la récompense prévue.

Il n'existe donc pas une règle unique imposant le retour auprès d'un PNJ pour toutes les quêtes, ni une règle unique imposant la validation automatique.

### 7.4 Récompenses, progression et conservation de l'état

Les récompenses de quête sont alignées sur B2/B4 :
- une quête peut attribuer des ressources, des Poképièces et de l'expérience au protagoniste ;
- une quête ne donne pas directement d'expérience aux Pokémon ;
- la récompense de Pokémon et les EV restent soumis aux règles de combat B4, et ne sont pas ajoutés automatiquement à une quête ;
- les quantités, seuils d'expérience du protagoniste et déblocages associés restent à définir avec les données de progression.

L'état des quêtes doit être conservé dans la progression de campagne. B2 identifie les quêtes débloquées, en cours et terminées parmi les données de sauvegarde. Le modèle d'architecture P2 conserve également les quêtes et les drapeaux de scénario dans le périmètre de la campagne propre au profil. Ces références décrivent la persistance attendue, pas un choix de stockage ou une implémentation.

Les règles actuellement approuvées n'établissent pas encore de comportement générique pour l'échec, l'abandon, la répétition, l'expiration, la mise en pause, les prérequis en chaîne, les quêtes simultanées ou les objectifs cachés. Ces cas doivent être spécifiés seulement si le scénario ou une décision du propriétaire les exige.

### 7.3 Source du contenu

Le scénario est la référence pour les quêtes et la progression narrative. Les identités des donneurs de quête, objectifs, déclencheurs, étapes, conditions, dialogues, récompenses et conséquences doivent être extraits du scénario et des données du jeu.

Aucun contenu scénaristique n'est créé ou supposé dans ce document.

## 8. Déplacements régionaux

### 8.1 Vélo

Le vélo est un moyen de déplacement rapide déjà retenu. Il est utilisable à l'extérieur uniquement.

Les conditions précises d'obtention, les zones particulières éventuellement exclues et les paramètres de vitesse seront définis dans le contenu et lors de l'adaptation au moteur.

### 8.2 Vol

La capacité de voler est débloquée auprès du Baron.

Elle permet de rejoindre rapidement les villes et villages déjà visités par le joueur. Le système ne doit pas proposer comme destinations des villes ou villages qui n'ont pas encore été visités.

Les modalités exactes de présentation de la carte de destination, les conditions supplémentaires éventuelles et les détails de l'animation restent à définir.

### 8.3 Nage

La nage est un moyen de déplacement aquatique retenu et se débloque au cours de l'aventure.

La méthode exacte de déblocage et son éventuel lien avec une capacité ou un Pokémon ne sont pas encore déterminés. Il ne faut donc pas présumer qu'elle est disponible dès le début, ni imposer à ce stade un fonctionnement identique à Surf dans la génération V.

### 8.4 Autres moyens de transport

Aucun autre moyen de transport n'est validé dans le socle actuel. Des moyens supplémentaires pourront être étudiés ultérieurement, sans les considérer comme acquis.

## 9. Ressources graphiques météo et environnementales

Deux pistes de ressources ont été identifiées pour étude :
- un ensemble d'animations environnementales inspirées de Noir 2 / Blanc 2, comprenant notamment des effets liés aux herbes, à l'eau, aux cascades et aux pas dans le sable ou la neige ;
- Easy Weather System, une ressource destinée à Pokémon Essentials 21.1 et proposant des effets météorologiques supplémentaires.

Ces ressources sont des références de recherche et ne sont pas déclarées compatibles avec le futur moteur web de Sunset Arise. Le fait qu'une ressource fonctionne sous Pokémon Essentials ne démontre pas sa compatibilité avec une autre technologie.

Avant toute utilisation ou intégration, il faudra vérifier :
- la provenance et les auteurs des fichiers ;
- la licence et les autorisations de modification ;
- les droits de redistribution dans le dépôt public et dans le jeu distribué ;
- la compatibilité du format et des animations avec le moteur retenu ;
- les besoins de conversion ou d'adaptation ;
- la cohérence visuelle avec la direction artistique de Sunset Arise ;
- les crédits à conserver.

Aucun téléchargement, import ou intégration de ces deux ressources n'est déclaré par le présent document.

## 10. Paramètres réservés à la conception technique et au contenu

Les décisions fonctionnelles sont établies, mais les paramètres suivants restent ouverts et ne doivent pas être remplacés par des valeurs arbitraires :

- durée et granularité du cycle jour/nuit ;
- fréquence, durée et règles de transition des météos ;
- correspondance entre zones et météos possibles ;
- règles de comportement par espèce et par contexte ;
- contrôles, vitesses, collisions, dimensions et format des cartes ;
- format des transitions et points d'arrivée ;
- liste des objets interactifs et des objets utilisables hors combat ;
- capacités de terrain réellement retenues et obstacles associés ;
- catalogue, prix et disponibilités du marché central ;
- liste et règles de tirage du marchand bazar ;
- conditions de validation propres à chaque quête ;
- modalités précises de déblocage de la nage ;
- interface et destinations du déplacement par vol ;
- ressources graphiques et audio compatibles avec le moteur.

Ces paramètres seront déterminés par les données du scénario/Pokédex régional, les choix de contenu, l'architecture future et les essais du moteur. Leur présence dans cette liste ne constitue pas une autorisation de commencer le développement.

## 11. État et limites de cette spécification

- Les décisions fonctionnelles décrites dans les sections 2 à 8 sont validées par le propriétaire du projet.
- Les contenus narratifs et régionaux restent à extraire du scénario et du Pokédex régional fournis par le propriétaire.
- Les paramètres explicitement signalés comme ouverts restent à définir.
- Les ressources externes de la section 9 ne sont ni importées ni validées pour intégration.
- Aucun moteur n'est adopté par ce document.
- Aucune mécanique décrite ici n'est déclarée implémentée ou testée.
- Aucune création de prototype ou de jeu jouable n'est autorisée par cette spécification.

## 12. Références internes

Les règles liées aux combats, aux captures, aux récompenses, aux objets de combat, au Mew Caf et aux apparitions massives restent dans leurs documents spécialisés. Cette spécification les complète sans les remplacer ni rouvrir les décisions déjà validées.

Document créé pour consolider les décisions d'exploration et de systèmes hors combat de Pokémon Sunset Arise.
