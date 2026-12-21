# Audit de complétude — documentation du combat Gen 9

Date : 20 décembre 2026  
Référence fonctionnelle : Gen 9 / Pokémon Écarlate et Violet  
Dépôt : Pokémon Sunset Arise

## 1. Objet

Cet audit confronte les documents présents dans `docs/battle/` aux systèmes nécessaires pour décrire un combat Pokémon d'aventure jouable, depuis la création de la rencontre jusqu'au retour à l'exploration et à la progression.

Il s'agit d'un audit documentaire statique des fichiers du dépôt. Il ne constitue ni une simulation des combats, ni une certification de conformité aux jeux officiels, ni une implémentation du moteur.

## 2. Corpus contrôlé

Le dossier contient 37 documents Markdown au contrôle direct du 20 décembre 2026. Ils couvrent notamment :

- données de combat et inventaire des ressources ;
- espèces et initialisation d'une instance Pokémon ;
- types et efficacité ;
- attaques, ciblage, résolution, effets secondaires et effets spéciaux ;
- calcul des dégâts, statistiques et précision ;
- capacités et objets tenus ;
- statuts majeurs, conditions volatiles et conditions globales ;
- météo et terrains ;
- protections, effets de côté et pièges ;
- changement de Pokémon, entrée et remplacement après K.-O. ;
- Analyse technique de la Téracristallisation (mécanique exclue du jeu) ;
- Méga-Évolution retenue, avec spécification fonctionnelle et exigence d'animation dédiée ;
- Primo-Résurgence documentée séparément pour Kyogre et Groudon, avec Orbes Bleu/Rouge ;
- Inventaire des 92 Méga-Gemmes et des Orbes de Primo-Résurgence extrait des données PokeAPI et publié ;
- événements, ordre des actions et déroulement des tours ;
- interactions croisées et cartographie des comportements ;
- formats et règles des rencontres d'aventure.

Les documents sont substantiels et couvrent une grande partie du noyau mécanique du combat. Leur présence ne signifie toutefois pas que chaque comportement a été vérifié par simulation.

## 3. Éléments déjà documentés

| Domaine | État documentaire |
|---|---|
| Référence Gen 9 et architecture générale | Documenté comme référence et architecture cible |
| Données de combat | Base auditée ; les hooks restent du code externe non sérialisé |
| Types et efficacité | Spécification présente |
| Attaques | Catalogue, ciblage, flags, résolution, PP et familles d'effets documentés |
| Effets secondaires | Audit statique des 685 attaques : 170 attaques avec effets secondaires sérialisés |
| Dégâts et statistiques | Spécification fonctionnelle présente |
| Capacités | Catalogue de 310 capacités documenté ; remplacement de talent à la Méga-Évolution et événement post-Méga pour Opportuniste explicités ; interactions restantes à vérifier par combinaison |
| Objets tenus | Catalogue de 249 objets documenté ; protections des Méga-Gemmes et Orbes primordiaux précisées ; hooks post-Méga actifs pour Herbe Miroir, Herbe Blanche et Sac Fuite |
| Statuts et conditions | Catalogue et spécifications fonctionnelles présents |
| Météo et terrains | Documents dédiés présents ; Terre Finale, Mer Primaire et Souffle Delta correctement nommés, remplacement mutuel, ordre d'activation, suppression et effets spéciaux précisés |
| Effets de côté et protections | Documentés |
| Entrée, changement et remplacement après K.-O. | Documentés |
| Téracristallisation | Analysée mais explicitement exclue de Sunset Arise |
| Méga-Évolution | Mécanique retenue et spécification publiée ; catalogue de 97 formes techniques PokeAPI et 92 Méga-Gemmes / 86 espèces documentés ; audit de cohérence ajouté : profils classiques avec talents distingués des formes Z-A (jeu sans talents), cas Méga-Staross (100 Attaque + Coloforce en jeux classiques contre 140 sans talent dans Z-A), cinq champs de talent incomplets, variantes de Tatsugiri/Magearna et entrée Mistigrix femelle non comptées comme formes officielles supplémentaires ; contrôle croisé automatisé des 48 formes historiques XY / ROSA avec Pokémon Showdown (commit épinglé bbd68c4f94134dda37434b8be0590e90b29db18a) : 0 divergence sur types, six stats et talents ; ce contrôle confirme une concordance de données de simulation, pas une certification officielle Nintendo ; contrôle croisé Z-A / Mega Dimension : 48 profils officiels attendus (26 jeu de base + 22 profils DLC), 47 concordances statistiques directes et l'exception Méga-Staross explicitée (100 + Coloforce en profil classique contre 140 sans talent dans Z-A) ; 49 lignes techniques présentes dont Mistigrix femelle à exclure comme doublon ; conditions d'activation générales et exceptions par espèce/formes ajoutées : Floette Éternelle seulement, Zygarde Forme Parfaite, Rayquaza avec Draco-Ascension sans gemme, choix X/Y par gemme distincte, gemmes Z dédiées avec règle classique d'une seule activation ; règlements officiels Pokémon Champions confirment les formes Z dans le cadre d'une activation par combat ; validation des talents Z-A via Pokémon Champions : 43 profils confirmés concordent avec le catalogue, 5 restent non confirmés (Méga-Zygarde, Méga-Darkrai, Méga-Magearna et sa couleur originelle, Méga-Zeraora) ; la ligne Mistigrix femelle reste un doublon technique exclu ; correspondance forme → Méga-Gemme contrôlée : 48 profils officiels Z-A reliés à 45 gemmes distinctes (partage de la gemme Tatsugiri entre trois formes et de Magearnite entre les deux couleurs) ; ligne Mistigrix femelle rattachée à Mistigrixite mais exclue du décompte officiel ; Rayquaza confirmé sans gemme et conditionné à Draco-Ascension ; 47 gemmes historiques + 45 gemmes Z-A = 92 ; croisement avec le Pokédex final Sunset Arise reste à faire |
| Primo-Résurgence et compatibilité des formes | Spécifications publiées pour Primo-Kyogre et Primo-Groudon ; matrice croisée Méga / Primo / formes ordinaires / météos spéciales publiée ; interactions des talents remplacés, événements post-Méga, Opportuniste, Herbe Miroir, Herbe Blanche, Sac Fuite et protections des Méga-Gemmes / Orbes contre les manipulations et neutralisations ordinaires d'objets documentées ; conservation des statuts, états volatils, conditions de côté / emplacement, terrains et météos, et ordre pièges d'entrée → Primo-Résurgence documentés ; interactions avec l'ordre Méga → attaque, attaques en deux tours, phases semi-invulnérables, changements de forme par attaque, Morphing / Imposteur, Relais et attaques appelées documentées ; exceptions d'activation (statuts, Chute Libre), Rayquaza sans Méga-Gemme, persistance distincte après K.-O. / réanimation, et distinction des formes Méga Z de Z-A sans import automatique de leur jauge / durée / cadence documentées ; disponibilité dans le Pokédex Sunset Arise, obtention des orbes, animations et tests croisés à exécuter avant implémentation |
| Objets de transformation | Inventaire des 92 Méga-Gemmes (92 objets / 86 espèces) et des Orbes Bleu/Rouge publié ; noms français et associations espèce/objet inventoriés ; matrice explicite des 48 profils Z-A vers 45 gemmes distinctes publiée ; Rayquaza sans gemme (Draco-Ascension) ; partage de Tatsugirinite et Magearnite documenté ; distinction à conserver entre nombre d'objets, nombre d'espèces et entrées du Pokédex Méga ; disponibilité, obtention et attribution dans Sunset Arise à définir après validation du Pokédex et du contenu |
| Événements et tours | Architecture et grands chemins d'exécution documentés |
| Initialisation et fin d'un combat | États, demandes, équipe initiale et clôture documentés à haut niveau |
| Formats et rencontres d'aventure | B1 approuvé ; formats simples/doubles, exceptions des Primas l'Arena et niveau adaptatif des dominants consignés |

## 4. Lacunes bloquantes pour déclarer la documentation d'aventure complète

### B1 — Formats et règles de rencontre

**Statut : approuvé et documenté.**

La politique de base est validée : combats simples par défaut, combats doubles uniquement si la rencontre le déclare explicitement, équipes limitées à six Pokémon, niveaux réels sans normalisation pour les rencontres ordinaires et absence de Team Preview compétitif par défaut.

Les règles particulières des Primas l'Arena sont également consignées :
- chaque champion possède six Pokémon ;
- les cinq premiers sont au niveau du Pokémon le plus élevé de l'équipe du joueur +2, et le dernier +3 ;
- certains champions peuvent proposer un combat double ;
- une rencontre champion spécifique utilise un combat 3 contre 3 : le joueur choisit trois Pokémon parmi ses six, et le champion sélectionne aléatoirement trois Pokémon parmi les siens ;
- les autres champions utilisent le combat simple.

Le niveau des Pokémon dominants est calculé à partir du niveau le plus élevé de l'équipe du joueur, auquel on ajoute 10 puis le rang du dominant dans l'ordre de progression. Le nombre total de dominants reste à définir séparément et n'est pas fixé par la formule. Un dominant peut être accompagné d'un Pokémon sauvage allié : son arrivée en cours de combat est privilégiée si cette solution est techniquement simple, stable et fiable ; si elle ajoute une complexité disproportionnée, le dominant et son allié commencent directement la rencontre ensemble. Le choix d'implémentation doit être confirmé lors de l'analyse technique. Les combats contre les dominants interdisent les Poké Balls et les objets de soin. Le dominant est immunisé contre tous les statuts principaux, y compris l'empoisonnement et le poison grave, tandis que son allié reste vulnérable. Lorsque ses PV atteignent 50 % ou moins pour la première fois, le dominant reçoit un renforcement d'un cran sur une ou plusieurs statistiques définies individuellement ; ce déclenchement est unique pour toute la durée du combat, même si ses PV remontent ensuite.

Le plafond de niveau 100 est désormais défini pour les deux règles adaptatives : `min(100, N + 2)` / `min(100, N + 3)` pour les Primas l'Arena et `min(100, niveau maximal de l'équipe du joueur + 10 + rang)` pour les dominants. Aucun niveau supérieur à 100 n'est autorisé. La lacune documentaire sur le plafond adaptatif est clôturée ; les données de contenu (équipes et rangs) restent à compléter.

La décision complète et les paramètres de données sont consignés dans `GEN9_ADVENTURE_BATTLE_FORMATS_AND_ENCOUNTER_RULES_PROPOSAL.md`.

### B2 — Déroulement complet des combats d'aventure

**Statut : documenté au niveau des règles générales de déroulement ; quelques paramètres de contenu et détails techniques restent à préciser.**

Le document `GEN9_ADVENTURE_BATTLE_FLOW_AND_SAVE_STATE.md` consigne désormais les décisions de gameplay couvrant le cycle de rencontre :

- déclenchement des rencontres sauvages dans les hautes herbes et par contact avec les Pokémon visibles sur la carte, avec séparation des listes d'espèces ;
- détection et approche des dresseurs ; interaction directe obligatoire avec un dominant ;
- priorité d'un événement prioritaire sur un combat en préparation ;
- règles générales de fuite et rencontres où elle est interdite ;
- capture en combat, capture directe hors combat et stockage lorsque l'équipe est pleine ;
- apparitions massives : une seule espèce, emplacement indiqué sur la carte, durée de sept minutes, maximum de douze individus, renouvellement quinze secondes après une capture si le groupe est incomplet et déclenchement aléatoire sans intervalle fixe ;
- victoire, récompenses générales, progression du protagoniste, défaite, égalité et K.-O. simultané ;
- restrictions des boss et gardiens de temple ;
- niveau des Pokémon de boss et gardiens calculé à partir du niveau maximal de l'équipe du joueur +20, plafonné à 100 (min(100, niveau maximal + 20)) ;
- retour à l'exploration, persistance des états et sauvegardes manuelle et automatique, avec un emplacement principal par partie.

Les paramètres suivants restent volontairement renvoyés aux spécifications spécialisées ou à la conception du contenu : paramètres de capture directe et données d'espèces/Balls (B6), objets utilisables et restrictions détaillées du sac (B3), calculs détaillés des récompenses et de l'expérience (B4), liste des espèces éligibles et paramètres précis de probabilité des apparitions massives, emplacement des PNJ de soin, ainsi que choix techniques de stockage et de reprise. Ces points ne remettent pas en cause les règles générales déjà consignées dans B2.

### B3 — Sac et objets utilisables pendant le combat

**Statut : règles d'utilisation et catalogue de référence des objets utilisables en combat documentés ; sélection finale du contenu et paramètres économiques restent à préciser.**

Le document `GEN9_ADVENTURE_BAG_AND_BATTLE_ITEM_USE.md` décrit désormais les règles générales du sac en combat à partir de Noir 2 / Blanc 2 et les exceptions Sunset Arise déjà approuvées :

- catégories du sac et distinction entre objets utilisables en combat et objets hors combat ;
- action consommée par l'utilisation d'un objet, ordre de résolution avant les attaques et ciblage de tout Pokémon de l'équipe ;
- soins de PV, restauration de PP, rappels et remèdes de statuts ;
- objets de combat, boosts temporaires et protection contre les baisses de statistiques ;
- catalogue de référence Noir 2 / Blanc 2 détaillé par familles : Potion (+20 PV), Super Potion (+50), Hyper Potion (+200), Potion Max (PV complets), Eau Fraîche (+50), Soda Cool (+60), Limonade (+80), Lait Meumeu (+100), Poudrénergie (+50), Racinénergie (+200), Jus de Baie (+20), Chococoeur (+20), Bonbon Rage (+20) et Guérison (PV complets + soins de statut) ;
- remèdes ciblés (Antidote, Anti-Brûle, Antigel, Réveil, Anti-Para), Total Soin, Poudre Soin, Lava Cookie, Vieux Gâteau et Glace Volute ; Total Soin, Poudre Soin, Lava Cookie, Vieux Gâteau et Glace Volute soignent également la confusion en Gen V, condition volatile distincte des statuts principaux ; rappels : Rappel (moitié des PV), Rappel Max et Herbe Rappel (PV complets) ; Cendre Sacrée explicitement exclue du sac en combat et réservée à l'utilisation hors combat ;
- restauration des PP : Huile / Huile Max pour une capacité et Élixir / Élixir Max pour toutes les capacités, avec plafonnement aux PP maximum ;
- objets de combat nommés en français : Attaque +, Défense +, Vitesse +, Précision +, Spécial +, Déf. Spé. + et Muscle + (augmentation d'un cran) ; Défense Spéc. protège l'équipe contre les baisses de statistiques pendant cinq tours ;
- pénalités d'amitié des médicaments amers et de l'Herbe Rappel consignées comme effets de référence, à appliquer dans Sunset Arise seulement si le système d'amitié est retenu ;
- objets de fuite de référence : Poké Poupée, Queue Skitty et Poképlumet ; ils ne contournent aucune interdiction de fuite de Sunset Arise ;
- exclusion des objets du Lanceur Miracle et des flûtes colorées (sans effet de soin en combat dans cette génération), séparation des Baies tenues et renvoi des Poké Balls à B6 ;
- consommation d'un objet, absence d'effet et restrictions propres aux dominants.

Restent à préciser avec l'inventaire global : la sélection finale des objets réellement disponibles dans Sunset Arise, leurs quantités, prix et méthodes d'obtention, les messages et animations, ainsi que les éventuelles restrictions particulières de certaines rencontres. Le catalogue de référence n'est pas une décision d'inclure chaque objet. Les objets utilisés par l'IA des dresseurs relèvent de B5.

### B4 — Récompenses et progression après combat

**Statut : règles générales documentées ; paramètres numériques et données de contenu à compléter.**

Le document `GEN9_ADVENTURE_REWARDS_AND_PROGRESSION.md` consigne désormais :
- attribution d'expérience successive après chaque K.-O., y compris plusieurs K.-O. par une même action ; le Multi Exp de Sunset Arise est un objet rare commun activable/désactivable depuis le sac, selon la spécification B4, et non un objet tenu ;
- formule de gain d'expérience Gen V explicitée avec ordre de répartition, multiplicateurs, arrondis et plafond B2W2 de 100 000 XP par K.-O. ;
- gains d'EV, plafonds, recalcul des statistiques et montée de niveau ;
- apprentissage des capacités avec quatre emplacements et choix de remplacement ;
- évolution après combat et conditions générales ;
- récompenses personnalisées de Sunset Arise : ressources après combat sauvage, Poképièces et ressources après combat de dresseur, et expérience du protagoniste attribuée par les quêtes sans expérience directe aux Pokémon ;
- progression indépendante du protagoniste, niveaux de dresseur 1 à 5 ;
- conséquences de la défaite et coût des soins conformément à B2.

Un premier vecteur numérique de référence est désormais consigné dans la section 2.4 de `GEN9_ADVENTURE_REWARDS_AND_PROGRESSION.md` : Zekrom niveau 62 (rendement 306) contre un bénéficiaire niveau 55, donnant 4 339 XP sans bonus de provenance et 7 376 XP avec le bonus d'échange interlangue. Ce contrôle valide ce cas de base, mais ne remplace pas une batterie complète de tests. Restent à fixer : tests numériques de conformité de la formule Gen V et de ses arrondis, présence et disponibilité de certains objets multiplicateurs, seuils d'expérience du protagoniste, montants et tables de récompenses par rencontre, ainsi que les rendements EV détaillés et paramètres d'entraînement retenus.

### B5 — Intelligence artificielle des adversaires

**Statut : spécification tactique enrichie à partir de Pokémon Run & Bun 1.07 ; paramètres numériques, profils et validation technique à compléter.**

Le document `GEN9_ADVENTURE_OPPONENT_AI.md` décrit désormais les principes généraux et les capacités tactiques avancées visées :

- notation tactique des attaques et comparaison des actions légales selon dégâts, K.-O., vitesse, priorité, précision, effets et conséquences attendues ;
- modèle de connaissance d'équipe des profils avancés, inspiré de Run & Bun, permettant d'exploiter les Pokémon, statistiques, attaques et talents connus de l'équipe du joueur ;
- évaluation des statuts, renforcements, soins, protections, pièges, contrôle du terrain, météo, terrains et contreparties ;
- comportement des Pokémon sauvages avec niveau d'évaluation configurable ;
- choix du remplaçant après K.-O. et changements volontaires ;
- utilisation par les dresseurs des seuls objets déclarés et disponibles, selon les règles B3 ;
- coordination des actions et recherche de synergies en combat double, notamment les interactions partenaire/cible et les combinaisons d'actions ;
- profils composables et configurables par dresseur ou rencontre, sans bonus cachés ;
- hasard de départage, équité et reproductibilité ;
- objectif de performance explicitement fixé : IA tactique au moins comparable à Run & Bun 1.07, à démontrer par des tests ;
- cohérence avec les règles particulières des dominants, boss et gardiens de temple.

Restent à fixer : profils concrets et paramètres numériques, calibration des barèmes de notation et de remplacement, méthode de sélection des attaques sauvages par profil, seuils de soin et de changement, limites d'utilisation des objets et profils spécifiques des personnages lorsque leurs équipes seront définies. La spécification tactique est enrichie, mais l'IA n'est pas encore implémentée ni certifiée au niveau de performance visé.

### B6 — Système de capture des Pokémon

**Statut : règles de capture en combat et capture directe hors combat documentées ; paramètres numériques et données de contenu à compléter.**

Le document `GEN9_ADVENTURE_POKEMON_CAPTURE_SYSTEM.md` consigne désormais :
- capture en combat selon la formule numérique Gen V de Noir 2 / Blanc 2 : taux modifié, bonus de statut et de Ball, trois contrôles de secousse, sans capture critique ;
- Master Ball garantie, consommation d'une Ball en cas d'échec et absence de capture critique ;
- interdiction de capturer les Pokémon de dresseurs, dominants, boss et gardiens de temple ;
- fin du combat en cas de capture réussie et transfert vers l'équipe ou le PC, avec remplacement possible si l'équipe est pleine ;
- capture directe des Pokémon sauvages visibles sur la carte, sans combat ;
- calcul hors combat fondé sur la difficulté de capture de l'espèce, le niveau du Pokémon, la Poké Ball et le bonus temporaire des Parfums, sans tenir compte des PV ni des statuts ;
- durée des Parfums mesurée en pas ;
- en cas d'échec hors combat, la Ball est consommée, le Pokémon reste sur la carte et aucune rencontre ne démarre automatiquement ; après un échec, le Pokémon reste sur la carte et le joueur peut réessayer sans déclenchement automatique d'un combat.

Les tests numériques de capture en combat sont enrichis en section 2.2.1 de `GEN9_ADVENTURE_POKEMON_CAPTURE_SYSTEM.md` : cinq vecteurs vérifient les Balls ×1, ×1,5 et ×2, l'absence de statut, les statuts ×1,5 et ×2,5, ainsi qu'un cas de capture garantie. Le contrôle des arrondis successifs Gen V à la précision 1/4096 a corrigé le seuil du cas Ultra Ball de 50 428 à 50 429 ; les valeurs de X et Y sont désormais consignées avec les opérations intermédiaires de référence. Cela vérifie plusieurs cas de formule, mais ne certifie pas encore tous les multiplicateurs conditionnels des Balls ni l'intégration du générateur aléatoire. Pour la capture directe hors combat, la formule numérique est approuvée et consignée en section 3.2.1 : `P = min(95, C × B × L × F)`, avec classes de base proposées pour les espèces, Poké Ball ×1, Super Ball ×1,5, Hyper Ball ×2, modificateur de niveau `L = 1 / (1 + 0,01 × (N − 1))`, Parfum ×1,25 pendant 100 pas, sans cumul de Parfums, et Master Ball garantie. Restent à compléter : valeurs individuelles de difficulté `C` par espèce, multiplicateurs conditionnels des Balls retenues en combat et multiplicateurs des autres Balls en capture directe, disponibilité finale des Parfums, messages et animations, ainsi que les tests d'intégration du générateur aléatoire. Les formules et vecteurs sont documentés ; aucun moteur de capture n'est implémenté ou certifié.

### B7 — Paramètres de combat à relier au scénario

**Statut : dépend du contenu du jeu, non fixé dans ces spécifications.**

La Téracristallisation est exclue de Sunset Arise. La Méga-Évolution est retenue et décrite dans `GEN9_MEGA_EVOLUTION_FUNCTIONAL_SPECIFICATION.md`. La Primo-Résurgence est également intégrée au périmètre documentaire comme système distinct : Kyogre tient l'Orbe Bleu, Groudon l'Orbe Rouge ; la transformation est automatique à l'entrée en combat, ne consomme pas l'activation de Méga-Évolution et peut coexister avec celle-ci. Les règles sont décrites dans `PRIMAL_REVERSION_FUNCTIONAL_SPECIFICATION.md`. Le protagoniste obtiendra un Méga-Anneau au cours de l'aventure ; les Méga-Gemmes seront notamment découvertes dissimulées dans le monde, attribuées comme récompenses de quêtes et obtenues après certains combats contre des dominants. Le Pokémon compatible devra tenir sa Méga-Gemme, et un bouton dédié permettra au joueur d'activer la Méga-Évolution pendant le combat, sans perdre son attaque du tour. Le bouton n'est disponible que si le protagoniste possède le Méga-Anneau, si le Pokémon actif est compatible et équipé de la Méga-Gemme requise, si l'activation n'a pas déjà été utilisée pendant ce combat et si la rencontre ne l'interdit pas. Les adversaires ne peuvent Méga-évoluer que si les données de leur dresseur ou rencontre leur attribuent le dispositif et un Pokémon compatible ; l'IA décide alors de l'activation selon son évaluation tactique B5. La spécification détaille aussi le remplacement des statistiques de base par les valeurs exactes de la forme Méga (sans bonus uniforme supposé), la conservation des PV et attributs individuels, l'application immédiate du type et du talent, l'utilisation de la Vitesse Méga pour l'ordre du tour selon Gen VII, la conservation des crans de statistiques et la protection de la Méga-Gemme contre les effets ordinaires de manipulation d'objets. Le moment exact d'obtention du Méga-Anneau, les gemmes précises, leurs emplacements et leurs récompenses associées, ainsi que les espèces, personnages et exceptions de rencontre restent à relier aux données de contenu. Les autres exceptions de rencontres et issues scénarisées seront complétées lorsque le scénario sera disponible.

### B8 — Transformations et compatibilité des changements de forme

**Statut : règles générales documentées ; disponibilité dans le Pokédex, données de contenu, validation des ressources et tests croisés restent à compléter.**

Les documents GEN9_MEGA_EVOLUTION_FUNCTIONAL_SPECIFICATION.md, PRIMAL_REVERSION_FUNCTIONAL_SPECIFICATION.md et FORME_TRANSFORMATION_COMPATIBILITY_MATRIX.md décrivent désormais le comportement des transformations retenues :

- **Méga-Évolution :** une activation par Dresseur et par combat ; Méga-Anneau / Gemme Sésame du Dresseur, Méga-Gemme tenue par le Pokémon (sauf Rayquaza et Draco-Ascension), bouton dédié, attaque conservée pendant le même tour, statistiques/types/talent exacts de la forme, vitesse Méga utilisée pour l'ordre d'action selon Gen VII, persistance après rappel et retour à la forme normale en fin de combat ou après K.-O. puis réanimation.
- **Primo-Résurgence :** Kyogre avec Orbe Bleu et Groudon avec Orbe Rouge ; activation automatique à l'entrée en combat après les pièges d'entrée et avant les talents météorologiques ; pas de Méga-Anneau, pas de bouton et pas de consommation de l'activation Méga ; coexistence possible avec la Méga-Évolution et persistance de la forme Primo après rappel et après K.-O. / réanimation pendant le combat.
- **Compatibilité croisée :** Méga-Rayquaza et Souffle Delta face à Mer Primaire et Terre Finale ; remplacement des talents, météo spéciale, événements post-Méga, objets tenus, statuts, états volatils, protections de côté, terrains, pièges d'entrée, attaques en deux tours, Morphing / Imposteur, Relais et changements de forme ordinaires.
- **Systèmes explicitement exclus :** Téracristallisation, capacités Z, Ultra-Burst, Dynamax et Gigamax ne sont pas ajoutés par ces spécifications. La Téracristallisation reste conservée dans un fichier de recherche historique explicitement non applicable au jeu.
- **Catalogue :** 97 formes Méga techniques PokeAPI ; 92 Méga-Gemmes pour 86 espèces dans l'inventaire ; 48 profils Z-A / Mega Dimension officiels attendus (47 profils statistiques directement concordants et l'exception Méga-Staross : 100 Attaque + Coloforce dans le profil classique, contre 140 sans talent dans Z-A) ; 43 talents de formes Z-A confirmés par la liste Pokémon Champions et cinq encore non confirmés (Méga-Zygarde, Méga-Darkrai, les deux formes de Méga-Magearna et Méga-Zeraora) ; Mistigrix femelle reste une ligne technique doublon.
- **Sprites :** 57 formes sur 97 possèdent déjà quatre variantes de sprite de combat dans l'arborescence Showdown contrôlée ; les 40 formes restantes ont une correspondance candidate dans EBDX, soit 160 PNG contrôlés techniquement. Aucun fichier EBDX n'a été importé ou converti. Les différences de séquence Pyroar / Golurk et la validation artistique restent à traiter. L'utilisateur rapporte avoir obtenu les autorisations des artistes EBDX ; leur portée exacte pour adaptation/conversion, navigateur/Android, publication GitHub et distribution, ainsi que les crédits par ressource, doit être vérifiée avant tout import.

Restent à compléter avec le contenu ou les validations : croisement avec le Pokédex final de Sunset Arise, disponibilité réelle des formes, attribution et obtention des Méga-Gemmes et des Orbes, moment d'obtention du Méga-Anneau, dispositifs et équipes des adversaires, confirmation des cinq talents encore non documentés, validation des noms français, droits et crédits ressource par ressource, adaptation des animations au runtime navigateur / Android et tests croisés de conformité. La présence d'une forme dans le catalogue de référence n'implique pas son inclusion automatique dans le jeu.

## 5. Lacunes de validation technique — distinctes des lacunes de conception

Même lorsque le comportement est décrit, plusieurs validations restent à effectuer avant de pouvoir déclarer la référence techniquement exhaustive :

1. Exécuter des tests de conformité ciblés contre la référence Showdown pour les systèmes et interactions documentés.
2. Vérifier individuellement les callbacks et dépendances recensés dans la source map, et pas seulement leurs noms ou familles.
3. Simuler les attaques du catalogue et couvrir les branches spéciales, les attaques appelées, les cibles multiples et les interactions.
4. Poursuivre la vérification exhaustive des combinaisons capacités / objets / statuts / météo / terrains / Méga-Évolution / Primo-Résurgence ; les interactions post-Méga, les réactions d'objets, le remplacement des talents, les protections des objets de transformation, la conservation des statuts / états / effets globaux, les interactions avec les attaques / mouvements de changement de forme et les principales exceptions propres aux espèces (Rayquaza, K.-O. Méga vs Primo, activation sous statut, Chute Libre, formes Méga Z de Z-A) sont maintenant documentées, mais les combinaisons rares et les tests de conformité restent à compléter.
5. Auditer les exceptions de formes et d'apprentissage au-delà du contrôle structurel des learnsets hérités.
6. Vérifier la localisation française des noms, descriptions et messages destinés au joueur.
7. Définir les tests de sauvegarde et de reprise autour d'un combat interrompu ou terminé.

Ces travaux sont des validations et non des fonctionnalités d'aventure manquantes. Ils ne doivent pas être confondus avec l'écriture des règles B1 à B8.

## 6. Conclusion

**La documentation de combat est complète au niveau des règles générales documentables sans le scénario ni le Pokédex final, mais elle n'est pas encore complète au niveau des données de contenu et des validations techniques.** B1 est approuvé. B2 à B6 disposent de spécifications générales ; B2 a notamment son plafond de niveau des boss/gardiens clarifié, B4 sa formule Gen V explicitée et B6 sa formule de capture en combat Gen V détaillée sans capture critique. B3 ne nécessite pas d'ajout de règle générale. B5 conserve des profils et seuils à configurer, ainsi que des tests à exécuter. B7 reste dépendant du scénario, qui n'est pas encore disponible. B8 possède ses règles de Méga-Évolution, Primo-Résurgence et compatibilité des formes documentées ; sa disponibilité dans le jeu, les objets, les talents manquants, les assets et les tests restent à compléter.

L'ordre de travail recommandé est de traiter ces règles d'aventure avant de considérer la documentation de référence comme terminée. Les mécaniques originales propres à Sunset Arise viendront seulement après validation de toute cette base de référence.

**Aucun moteur de combat Sunset Arise n'a été programmé dans le cadre de cet audit.**

## 7. Vérification du corpus au 20 décembre 2026

Le contrôle direct du dossier `docs/battle/` confirme désormais 37 fichiers Markdown. Le corpus comprend également `GEN9_BATTLE_DOCUMENTATION_COMPLETENESS_AUDIT.md` et `GEN9_WEATHER_SYSTEM_FUNCTIONAL_SPECIFICATION.md`. La spécification météo complète le traitement dédié de la météo déjà abordé dans les conditions globales ; les lacunes restantes concernent les données de contenu, les dépendances au scénario et les validations techniques ; les règles générales B1 à B8 sont maintenant documentées.

Le contrôle des documents d'initialisation, de mécanique générale, de résolution des attaques, d'événements/tours, des données, capacités, objets, conditions et effets secondaires confirme que ces lacunes ne sont pas déjà spécifiées de façon complète dans un autre fichier. Les mentions de ces sujets dans les documents existants sont des renvois, des recommandations ou des limites explicites, pas des règles de jeu validées.

## Sources internes contrôlées

Documents principaux confrontés pendant cet audit :

- `GEN9_BATTLE_MECHANICS_REFERENCE.md`
- `GEN9_BATTLE_INITIALIZATION_TEAM_PREVIEW_AND_END_STATES.md`
- `GEN9_MOVE_RESOLUTION_FUNCTIONAL_SPECIFICATION.md`
- `GEN9_EVENT_DISPATCH_AND_TURN_FLOW.md`
- `GEN9_BATTLE_DATABASE_AUDIT.md`
- `GEN9_ABILITIES_FUNCTIONAL_SPECIFICATION.md`
- `GEN9_HELD_ITEMS_FUNCTIONAL_SPECIFICATION.md`
- `GEN9_ADVENTURE_BAG_AND_BATTLE_ITEM_USE.md`
- `GEN9_ADVENTURE_OPPONENT_AI.md`
- `GEN9_CONDITIONS_FUNCTIONAL_SPECIFICATION.md`
- `GEN9_WEATHER_SYSTEM_FUNCTIONAL_SPECIFICATION.md`
- `GEN9_TERRAINS_FUNCTIONAL_SPECIFICATION.md`
- `GEN9_MOVE_SECONDARY_EFFECTS_AUDIT.md`

Référence technique Showdown utilisée dans les audits existants : snapshot `fffbaec21d70695badea6bdf6b6c2d2747c56954`.


## 8. Animation de Méga-Évolution — séquence visuelle détaillée

La spécification Méga-Évolution définit désormais une séquence cible en phases : activation du dispositif du Dresseur, réponse de la Méga-Gemme, liaison énergétique, enveloppement, transition de forme, révélation et retour au combat. Elle précise la synchronisation avec l'état mécanique (activation unique, pas de double application des effets, attaque conservée), les variantes protagoniste/adversaire, les cas de Dresseur non visible, combat double, formes X/Y et Rayquaza sans Méga-Gemme, ainsi que la distinction des formes Z sans importer la jauge ou la cadence de Z-A.

Les exigences de confort et d'intégration comprennent le passage ou l'accélération de la séquence, une variante courte, la lisibilité tactile mobile, une intensité visuelle atténuée, le respect des réglages audio et un inventaire par forme des sprites, animations, effets, sons, licences et métriques. La cible initiale de 4 à 6 secondes est un repère de prototypage, non une durée définitive.

Références étudiées :
- Deluxe Battle Kit v21.1 : animation dédiée de Méga-Évolution, variantes selon le camp et option de désactivation / animation courte : https://lucidious89-tutorials.gitbook.io/deluxe-battle-kit-tutorial/deluxe-battle-kit-for-v21.1/deluxe-animations/animation-mega-evolution
- Deluxe Battle Kit : présentation et mises à jour : https://eeveeexpo.com/resources/1470/
- Open-Source EBDX Renovation Project : sprites animés comprenant des formes Méga de Z-A : https://eeveeexpo.com/resources/1831/

Ces projets sont des références d'étude Pokémon Essentials / RPG Maker, pas des dépendances directement compatibles avec le runtime navigateur / Android de Sunset Arise. Aucune ressource graphique, sonore ou ligne de code de ces projets n'a été importée par cette étape. La licence et la provenance doivent être vérifiées pour chaque ressource avant toute réutilisation.


## 9. Inventaire des sprites animés de combat Méga

Un contrôle automatisé a comparé les 97 formes techniques du catalogue Méga avec les fichiers GIF présents dans `assets/pokemon/showdown/`, en utilisant les identifiants PokeAPI de `data/pokemon/pokeapi/v2/csv/pokemon.csv`.

Résultat :
- 57 formes disposent des quatre variantes de sprite de combat attendues : face, dos, face shiny et dos shiny.
- 40 formes n'ont pas de fichiers Méga dédiés dans l'arborescence examinée.
- Les GIF présents sont des sprites de combat animés ; ils ne constituent pas la séquence cinématique de Méga-Évolution montrant le Dresseur, les gemmes et la transformation.
- Le contrôle établit la présence des fichiers, pas leur qualité visuelle, leur compatibilité mobile ou la licence individuelle de chaque ressource.

Le détail forme par forme et la liste des absences sont dans `docs/battle/MEGA_BATTLE_SPRITES_ASSET_AUDIT.md`. Aucun asset n'a été importé ou modifié par cet audit. La sélection finale des formes Méga jouables reste à établir avec le Pokédex de Sunset Arise.


## 10. Source candidate pour les sprites Méga manquants — droits non validés

L'Open-Source EBDX Renovation Project (Pokémon Essentials v21.1) annonce des sprites animés pour les Méga-Évolutions de Z-A. Sa mise à jour 3.0 du 30 septembre 2026 indique que la refonte couvre toutes les Méga-Évolutions sauf Mewtwo, Rayquaza et Manectric, et crédite notamment Aronousqui20 et Ghasty_001. C'est une piste pertinente pour les 40 formes absentes de notre dépôt, mais aucune correspondance exacte fichier par fichier n'a encore été établie.

Le dépôt consulté ne présente pas de fichier LICENSE identifiable. Les crédits et le qualificatif « open-source » ne démontrent pas une autorisation de réutiliser, modifier, republier et distribuer les sprites de chaque artiste. La licence MIT du code Smogon ne couvre pas ses sprites, selon la note explicite du dépôt. Aucun asset EBDX n'a été importé. Toute réutilisation attend les autorisations écrites des artistes concernés et des éventuels contributeurs tiers. Voir `docs/battle/MEGA_BATTLE_SPRITES_ASSET_AUDIT.md` section 7 pour les conditions détaillées et les sources.


## 11. Couverture EBDX des sprites Méga absents — inventaire terminé, import en attente

Le commit source EBDX `8580c34b75fa359e5345674ad2c49b243d879699` (Z-A base et DLC, crédit La Base de Sky) contient 196 PNG de sprites Méga, soit quatre variantes par forme pour 49 formes techniques. Les 40 lignes techniques manquantes de notre inventaire initial ont toutes une correspondance et leurs quatre variantes existent : 160 fichiers contrôlés. Une ligne est le doublon technique Mistigrix femelle déjà signalé ; elle ne représente pas une Méga-Évolution officielle distincte.

Les crédits du dépôt EBDX attribuent les sprites Méga (hors Manectric) à Aronousqui20 et mentionnent La Base de Sky. L'utilisateur confirme avoir obtenu les autorisations des artistes concernés ; cette confirmation est rapportée par l'utilisateur et n'a pas été vérifiée indépendamment. Aucun fichier n'a encore été copié dans Sunset Arise. Dimensions, frames, transparence, cadence et métriques doivent être contrôlées avant import. Voir `docs/battle/MEGA_BATTLE_SPRITES_ASSET_AUDIT.md` section 8 pour les 40 correspondances et le périmètre d'import.


## 12. Contrôle technique des sprites EBDX : terminé au niveau des fichiers, validation d'animation en attente

Les 160 PNG correspondant aux 40 lignes techniques manquantes ont été lus individuellement et leurs en-têtes vérifiés : 160 signatures PNG valides, transparence présente sur les 160 (alpha ou tRNS), aucun APNG. Taille cumulée 5 686 205 octets (~5,42 Mio), dimensions observées 1 608–11 607 px de large et 82–167 px de haut. Il s'agit de bandes de sprites horizontales, pas d'APNG. Le code EBDX utilise `BitmapEBDX` et des paramètres par espèce/forme (`SPRITESPEED`, `FRAMEANIMATION`).

Anomalies à résoudre avant import : Pyroar face shiny (géométrie/nombre apparent de frames différent), Golurk face/dos (22 contre 60 cellules apparentes), doublon SHA exact entre Mistigrix mâle/femelle technique, et fichiers shiny de Barbaracle identiques aux fichiers normaux. Aucune copie ou conversion n'a été effectuée. La validation visuelle frame par frame, le mapping des métriques et un test dans le runtime Sunset Arise restent à faire. Détails : `docs/battle/MEGA_BATTLE_SPRITES_ASSET_AUDIT.md` section 9.


## 13. Architecture des animations EBDX — chargement et métadonnées analysés

L'inspection de `Battler Bitmaps.rb`, `EBDX Sprites.rb`, `EBDX Module.rb`, `POKEMON.rb` et `METRICS.rb` confirme que les planches PNG sont chargées par forme et côté, avec paramètres distincts : `SPRITESPEED`, `FRAMEANIMATION`, `SCALE`, `BACKSCALE`, `ANCHOR`, `BACKANCHOR` et `ALTITUDE`. `FRAMEANIMATION` peut compiler une boucle personnalisée ; l'ordre des frames ne peut donc pas être déduit uniquement de la dimension des planches.

Le runtime Sunset Arise devra reprendre ces principes dans un manifeste de données indépendant, sans dépendre du code Ruby/RPG Maker ou des données binaires EBDX. Limite : les valeurs individuelles des formes dans `Data/pokemon.ebdx` et `Data/metrics.ebdx` n'ont pas encore été extraites, et la classe `BitmapEBDX` n'a pas été localisée dans les scripts texte inspectés. Les vitesses, boucles et ancres exactes restent à établir. Aucun asset n'a été importé ou modifié. Détails : section 10 de `MEGA_BATTLE_SPRITES_ASSET_AUDIT.md`.


## 14. Métadonnées EBDX des 40 formes Méga extraites

Décodage de `Data/pokemon.ebdx` (Ruby Marshal) : 40/40 clés de formes retrouvées. Les fiches contiennent les offsets de position Enemy X/Y (face), Player X/Y (dos) et altitude ; l'altitude est 0 pour les 40. Aucun réglage individuel `SCALE`, `BACKSCALE`, `SPRITESPEED`, `FRAMEANIMATION`, `ANCHOR` ou `BACKANCHOR` n'est défini pour ces formes. Le code applique les valeurs communes : échelle face/dos 2, vitesse transmise 2, boucles et ancrages par défaut. Les offsets exacts sont dans la section 11 de `MEGA_BATTLE_SPRITES_ASSET_AUDIT.md`. Le nombre/ordre/durée des frames reste inconnu car l'implémentation de `BitmapEBDX` n'a pas été retrouvée. Aucun asset importé.


## 15. Algorithme BitmapEBDX retrouvé — correction de l'analyse précédente

La classe `BitmapEBDX` a été retrouvée dans `EBDX Wrapper.rb`. Elle découpe la planche horizontalement en cellules carrées dont le côté est la hauteur du PNG ; le nombre de cellules est `ceil(largeur/hauteur)`. Une boucle personnalisée concatène des plages de frames inclusives répétées selon leur paramètre `repeat`.

Correction importante : le `2` transmis par le chargeur est `@frameSkip`, pas le réglage `@speed = 2`. Pour les 40 formes, `@frameSkip=2` et `@speed=1` (normal) ; le délai est calculé avec le multiplicateur 2 et le facteur `Graphics.frame_rate/40`, soit environ 10 frames de sprite par seconde à cadence stable. La section 12 du document détaillé décrit l'algorithme, la correction de l'interprétation précédente et les règles de transposition au futur runtime. Aucun asset n'a été importé.


## 16. Contrôle visuel et dimensionnel des 160 planches EBDX

Les 40 planches de face normales ont été ouvertes et examinées visuellement. Les 160 fichiers (40 formes techniques × face/dos × normal/shiny) ont été relus en Base64 et leurs dimensions PNG contrôlées. **Les 160 largeurs sont exactement divisibles par leur hauteur : aucune dernière cellule partielle.** Le découpage horizontal en cellules carrées est donc sûr du point de vue des limites de planche.

Deux différences de nombre de frames sont à valider :
- Pyroar Méga : 61 frames sur les vues face/dos normales et dos shiny, mais 69 sur la face shiny.
- Golurk Méga : 22 frames sur les deux faces, mais 60 sur les deux dos.

Ces différences ne proviennent pas de cellules tronquées. EBDX lit chaque vue indépendamment ; leur cohérence artistique doit néanmoins être confirmée. Particularités shiny déjà contrôlées : Barbaracle shiny identique au normal pour face et dos ; Absol Z et Darkrai ont une face shiny identique à leur face normale. Les deux lignes techniques Mistigrix partagent leurs assets et ne représentent pas deux Méga distinctes.

Le détail des 40 comptes de frames par vue, les observations visuelles et les réserves figurent dans la section 13 de `MEGA_BATTLE_SPRITES_ASSET_AUDIT.md`. Aucun fichier n'a été importé, converti ou modifié.

## 7. Correspondance avec le candidat Pokémon Showdown

La matrice documentaire `SHOWDOWN_B1_B8_COMPATIBILITY_MATRIX.md` confronte maintenant les huit dossiers B1–B8 aux capacités du snapshot Showdown épinglé.

Conclusion : **couverture partielle, adaptation métier importante obligatoire**. Le noyau tactique (attaques, dégâts, capacités, objets tenus, statuts, météo, changements et tours) est largement documenté dans Showdown, mais les systèmes d'aventure et règles propres au projet restent à construire ou adapter : sac consommant l'action, progression/Multi Exp, capture directe hors combat, Dominants, niveaux adaptatifs, IA de niveau Run & Bun, rencontres de scénario, et transformations personnalisées.

B7 reste dépendant du scénario et B8 du contenu/formes et des validations dédiées. La base JSON conserve des noms de hooks, pas les fonctions exécutables. Aucun test de conformité ou POC n'a été exécuté ; cette correspondance ne vaut donc pas validation pratique.



## 17. Revue fonctionnelle P1.11 — IA des adversaires

**Document contrôlé :** `battle/GEN9_ADVENTURE_OPPONENT_AI.md` (B5), confronté à B1–B4, B7 et aux règles de combat Gen 9.

### Couverture documentaire confirmée
- sélection d'actions légales et contrôle final par les règles normales du combat ;
- évaluation tactique des attaques, K.-O., vitesse, précision, statuts, renforcement, récupération, protections, pièges, météo, terrains et contreparties ;
- choix de remplaçant après K.-O. et changements volontaires ;
- utilisation d'objets déclarés en quantités finies et restrictions propres aux rencontres ;
- coordination des actions et synergies en combat double ;
- profils configurables par rencontre, hasard limité aux départages et égalité de règles avec le joueur ;
- distinction explicite entre cible de qualité (comparaison à Run & Bun) et performance effectivement démontrée.

### Correction documentaire de liaison B5/B7
B5 renvoie désormais explicitement à B7 pour la légalité et les conditions de Méga-Évolution adverse, et précise que l'activation est une décision distincte de l'attaque du tour. Les critères tactiques peuvent évaluer le changement de forme, de talent, de type et de Vitesse sans contourner la limite d'une activation par Dresseur et par combat.

### Réserve majeure P1.11
B5 §1.4 autorise, pour les profils avancés, l'exploitation des données complètes de l'équipe du joueur (espèces, statistiques, attaques et talents), tandis que §10 interdit les informations cachées/non révélées. La portée de cette connaissance doit être arbitrée : informations révélées en combat uniquement, ou renseignement préalable explicite dans certaines rencontres. La règle a été encadrée comme option non activée par défaut ; elle n'est pas présentée comme une connaissance omnisciente approuvée.

### Éléments non bloquants pour la règle générale, mais ouverts
Profils concrets par dresseur, poids/seuils numériques, seuils d'utilisation d'objets et de changement, méthode exacte de sélection des attaques sauvages, calibration et benchmarks. Les profils par personnage dépendent des équipes et du scénario P3. Les benchmarks sont réservés à P5/P9 et ne sont pas réalisés.

**Conclusion P1.11 :** principes généraux suffisamment spécifiés ; clôture non proposée tant que la politique d'information de l'IA et les profils concrets n'ont pas été arbitrés/configurés. La cible Run & Bun reste non validée en pratique.

## 18. Revue fonctionnelle P1.12 — Méga-Évolution et Primo-Résurgence

**Documents contrôlés :**
- `battle/GEN9_MEGA_EVOLUTION_FUNCTIONAL_SPECIFICATION.md` (B7) ;
- `battle/PRIMAL_REVERSION_FUNCTIONAL_SPECIFICATION.md` ;
- `battle/FORME_TRANSFORMATION_COMPATIBILITY_MATRIX.md` (B8) ;
- `battle/MEGA_EVOLUTION_OFFICIAL_FORMS_CATALOG.md` ;
- `battle/MEGA_STONES_AND_PRIMAL_ORBS_CATALOG.md` ;
- `battle/MEGA_BATTLE_SPRITES_ASSET_AUDIT.md`.

### Couverture documentaire confirmée
- conditions d'éligibilité, Méga-Anneau/Gemme Sésame, Méga-Gemme, exception Rayquaza et limite d'une activation par Dresseur et par combat ;
- activation pendant le tour sans remplacer l'attaque, ordre de résolution et utilisation immédiate des statistiques, du type et du talent de la forme ;
- persistance au rappel, retour à la forme normale à la fin du combat ou au K.-O. pour la Méga-Évolution ;
- Primo-Résurgence automatique à l'entrée en combat avec Orbe Bleu/Rouge, indépendante de la limite de Méga-Évolution et persistante après K.-O. dans le même combat ;
- coexistence Méga/Primo et règles de remplacement mutuel de Mer Primaire, Terre Finale et Souffle Delta ;
- conservation des statuts, états volatils, effets de terrain/côté et distinction avec les changements de forme ordinaires ;
- exclusion explicite de la Téracristallisation, du Dynamax/Gigamax et des mécaniques Z-A (jauge/durée/réactivation) ;
- catalogue de référence séparé du roster réellement retenu dans Sunset Arise.

### Réserves de contenu et de validation
La sélection finale des espèces/formes et Méga-Gemmes dépend du Pokédex du propriétaire (P3). Les personnages adverses, dispositifs, conditions de rencontre, emplacements et récompenses restent à définir avec le scénario. La disponibilité des sprites/animations, la provenance/licence et la validation artistique ne sont pas acquises par l'existence des audits de fichiers. Les cas croisés de combat cités dans B8 restent à tester en P5/P9 ; aucun test d'exécution n'est revendiqué.

### Cohérence observée
Aucune contradiction documentaire bloquante n'a été identifiée entre B7, la spécification Primo et B8 dans le périmètre relu. Les règles distinctes de persistance après K.-O. et de compteur d'activation sont cohérentes. Le catalogue Z-A est traité comme inventaire de formes candidates, pas comme adoption des règles Z-A.

**Conclusion P1.12 :** règles générales suffisamment documentées ; clôture non proposée tant que le roster, les dispositifs adverses, le contenu d'obtention et les assets/licences restent dépendants de P3. Les validations pratiques demeurent hors périmètre.

## 19. Portée de la revue P1.11–P1.12

- Aucun profil de personnage, équipe, seuil numérique ou scénario n'a été inventé.
- Aucun asset n'a été importé, converti ou modifié.
- Aucun benchmark, test de combat, test d'animation ou validation de licence n'a été effectué.
- Les règles générales sont documentées ; les réserves ci-dessus sont maintenues comme décisions/contenus ouverts.
