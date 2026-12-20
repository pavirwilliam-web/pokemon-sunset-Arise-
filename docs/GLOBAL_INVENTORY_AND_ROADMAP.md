# Vision globale et inventaire des moyens — Pokémon Sunset Arise

Date : 19 décembre 2026  
Statut : état des lieux documentaire. Aucun moteur adopté, aucun prototype lancé, aucun développement du jeu commencé.

## 1. Vision et méthode

Pokémon Sunset Arise doit être une aventure Pokémon classique entièrement personnalisée selon la vision de son créateur : région et cartes sur mesure, personnages, dialogues, événements, quêtes, exploration, Pokémon officiels, combats, captures, progression, arènes, badges, Ligue, Conseil 4, Champion et conclusion narrative.

Le scénario est déjà préparé par le porteur du projet. Il ne faut ni le remplacer ni le réécrire. Il reste à l'intégrer et le structurer dans le dépôt avant de produire les cartes et événements correspondants.

Le porteur travaille depuis un iPhone et ne programme pas. Le flux doit privilégier les outils web/cloud et l'assistance IA. La première cible est un jeu jouable dans un navigateur mobile.

La priorité est la fidélité à la vision, pas la vitesse. Six mois ou davantage ne posent aucun problème si le projet avance dans la bonne direction. La création réelle ne commence qu'après inventaire des besoins, ressources, outils, formats et validation du socle.

## 2. Ce que nous avons déjà

### Vision, décisions et organisation
- Nom : Pokémon Sunset Arise.
- Dépôt GitHub dédié : https://github.com/pavirwilliam-web/pokemon-sunset-Arise-
- Projet séparé de Toryguite ; l'ancien projet doit rester intact.
- Scénario déjà préparé par le porteur, mais son contenu détaillé n'est pas encore répertorié dans ce dépôt.
- Gameplay visé : aventure Pokémon traditionnelle, pas un roguelike. Référence de combat souhaitée : PokéRogue, sans adopter sa structure roguelike.
- Contraintes : création depuis iPhone, aucune programmation manuelle demandée au porteur, jeu d'abord jouable sur navigateur mobile.
- ChatGPT : documentation, recherches, audits, coordination et préparation de l'architecture.
- IA numéro 2 : inventaire général des ressources et systèmes hors combat, sur la mission autorisée par le porteur ; aucun développement n'est actuellement autorisé.
- Dépôt, documents de cadrage, rapports d'audit, brief de direction et registre des outils déjà créés.

### Premières orientations graphiques provisoires
Ces préférences sont des pistes de direction artistique à étudier ; elles ne constituent pas encore une décision définitive ni une spécification technique.
- Style souhaité : hybride GBA/DS, avec **Pokémon HeartGold et SoulSilver comme référence visuelle principale**. L'objectif est de retrouver leur apparence générale, et non de mélanger arbitrairement des éléments GBA et DS.
- Perspective souhaitée : vue de dessus classique (« top-down »), dans l'esprit de HeartGold/SoulSilver.
- Précisions supplémentaires : aucune pour le moment.
- À étudier ensuite : ce qui constitue précisément la référence HGSS (proportions et animations des personnages, rendu des décors, tuiles, palette, interface et combats), puis résolution et dimensions techniques adaptées au moteur.
- Toute décision finale devra être vérifiée au regard des capacités et contraintes du moteur retenu.

### Référence provisoire du système de combat
- Référence de conception choisie par le porteur : **PokéRogue** pour le système de combat.
- Cette référence concerne le combat lui-même : présentation de l'écran, déroulement des tours, choix des attaques, gestion des Pokémon, objets, effets, animations et feedback visuel. Les détails exacts à reproduire ou adapter restent à inventorier.
- Cette inspiration ne change pas le genre du jeu : Sunset Arise reste une aventure Pokémon classique scénarisée, et ne doit pas devenir un roguelike. Les boucles de progression roguelike, vagues successives et autres systèmes propres à PokéRogue ne sont pas adoptés par défaut.
- Il faudra analyser les systèmes de PokéRogue, leurs dépendances, leurs licences et la séparation entre code et assets. Une référence visuelle ou technique ne donne pas automatiquement le droit de réutiliser ses ressources.
- La compatibilité ou l'intégration avec DreamMist n'est pas démontrée ; il faudra distinguer ce que DreamMist fournit déjà, ce qui peut être configuré et ce qui demanderait une adaptation ou un développement complémentaire.

### Projets et moteurs étudiés
- DreamMist : candidat le plus proche d'un studio web intégré ; éditeur, cartes, entités, scripts, histoire, combats, capture, badges, sauvegardes et partage sont documentés. Non validé en pratique.
- OpenMon : jeu web avec combats, capture, données, cartes, scripts, quêtes et sauvegardes locales ; exige du développement TypeScript et ne fournit pas de studio no-code adapté au workflow visé.
- Kanto Open World : référence technique d'exploration, pas un jeu complet.
- Pokémon Studio / PSDK : référence fonctionnelle de fangame, mais chaîne desktop.
- PokeBuilder, Reliqui Studio, RPG Studio MK, Pokémon Essentials/RPG Maker XP, Tallgrass et OpMon : références, pistes de veille ou solutions desktop selon les audits ; aucun n'est adopté.

### Outils et ressources techniques documentés
- PixLab Online Tilemap Editor : création de cartes 2D dans le navigateur, export PNG et Tiled TMX/TMJ ; pas d'événements Pokémon, compatibilité iPhone non testée.
- Tiled : éditeur de cartes desktop, formats TMX/JSON.
- PokéAPI : données structurées Pokémon, potentiellement exportables et mises en cache.
- Pokémon Showdown : référence/simulateur de combats générations 1 à 9 ; package principal non directement utilisable dans le navigateur selon sa documentation.
- GenPKM / PKHeX Online : édition de Pokémon pour jeux existants, pas pipeline de fangame.
- Bylo.ai et VEED.IO : outils de concepts et médias, pas outils de construction du jeu.
- PokéWebKit : toolkit de modification de ROM GBA, écarté comme base du jeu indépendant.
- GitHub : dépôt de référence et versionnement.
- Codespaces et Replit : environnements cloud à évaluer seulement si le moteur les exige ; non configurés et non validés.

## 3. Ce qui nous manque

### Ressources de contenu à réunir et organiser
Les éléments ci-dessous ne sont pas encore inventoriés de manière exploitable dans le dépôt. Cela ne signifie pas forcément qu'ils n'existent pas déjà chez le porteur : leur présence, leur version et leur format restent à intégrer ou confirmer.

- Copie structurée du scénario complet, chapitres, séquences et conditions.
- Liste des lieux : villes, routes, grottes, bâtiments, intérieurs, donjons et connexions.
- Plans, croquis ou références de cartes, dimensions et transitions.
- Liste des personnages : héros, rival, professeur, PNJ, antagonistes, dresseurs, chefs d'arène et Ligue.
- Dialogues et textes contextuels.
- Inventaire des événements, quêtes principales/secondaires, déclencheurs, conditions, récompenses et conséquences.
- Liste des Pokémon, formes, évolutions, rencontres, équipes de dresseurs et niveaux.
- Attaques, capacités, objets, boutiques, récompenses et règles de progression souhaitées.
- Direction artistique : style visuel, palettes, tilesets, sprites, portraits, animations et interface.
- Musiques, ambiances et effets sonores.
- Écran titre, menus, icônes, crédits et identité visuelle.
- Fichiers sources et provenance/licences des ressources.

Le scénario préparé est bien une ressource existante déclarée par le porteur. Son absence du dépôt signifie qu'il reste à intégrer, pas qu'il faut le réécrire.

### Capacités techniques non garanties
- Moteur définitivement choisi et testé.
- Éditeur de région/cartes réellement confortable sur iPhone.
- Système d'événements, variables et états assez puissant pour tout le scénario.
- Capacité de créer toutes les cartes nécessaires sans quota bloquant.
- Compatibilité des cartes et ressources avec le moteur final.
- Système de combat inspiré de PokéRogue, à analyser et spécifier précisément ; intégration et compatibilité avec le moteur à valider.
- Sauvegarde fiable d'une longue campagne et reprise après fermeture du navigateur.
- Arènes, badges, Conseil 4, Champion et fin de campagne validés de bout en bout.
- Import/export et versionnement robustes de tous les contenus.
- Hébergement, publication, coûts et quotas confirmés.
- Tests réels sur iPhone Safari, pour l'éditeur et pour le jeu.
- Pipeline de création/distribution d'un APK Android.
- Pipeline éventuel d'une version Windows .exe.

### Livrables de distribution absents
- Aucun build web de Sunset Arise.
- Aucun prototype jouable.
- Aucun APK Sunset Arise.
- Aucun exécutable Windows .exe Sunset Arise.
- Aucune version publiée.

## 4. Outils : existants, candidats et manquants

« Documenté » ne signifie pas « installé », « testé », « gratuit », « compatible iPhone » ou « adopté ».

| Besoin | Outil/piste | État |
|---|---|---|
| Studio web intégré | DreamMist | Candidat prioritaire, non testé en pratique |
| Référence moteur web | OpenMon | Audité, nécessite du code |
| Cartes web | PixLab | Documenté, iPhone et import à tester |
| Cartes desktop | Tiled | Documenté, inadapté au flux iPhone seul |
| Données Pokémon | PokéAPI | Source documentée, extraction/intégration à faire |
| Référence de système de combat | PokéRogue | Référence choisie ; analyse détaillée et faisabilité d'intégration à faire |\n| Simulation de combat complémentaire | Pokémon Showdown | Référence technique, intégration navigateur non prête |
| Pokémon pour jeux existants | GenPKM | Hors pipeline principal |
| Concepts et médias | Bylo.ai, VEED.IO | Compléments optionnels |
| ROM GBA | PokéWebKit | Écarté comme base |
| Dépôt et coordination | GitHub | Créé et utilisé pour les documents |
| Environnement cloud | Codespaces, Replit | Pistes non configurées/non validées |
| Packaging Android | À choisir selon le moteur | Aucun pipeline choisi |
| Packaging Windows | À choisir selon le moteur | Aucun pipeline choisi |

Outils ou ressources complémentaires à trouver selon le moteur : éditeur d'événements avancé, gestionnaire de variables/flags, pipeline d'assets (tilesets, sprites, animations, audio), gestionnaire/validateur de campagne et solution de sauvegarde cloud si le moteur ne la fournit pas.

## 5. APK PokéRogue et futur .exe

### APK de PokéRogue
Le porteur souhaite éventuellement transmettre un APK de PokéRogue pour examiner la possibilité d'avoir aussi une application Android. Cette idée est enregistrée comme piste exploratoire, pas comme méthode retenue.

Un APK est un paquet d'application déjà compilé. Le modifier pour remplacer son jeu par Sunset Arise n'est généralement pas une simple insertion : il faudrait comprendre son architecture, ses dépendances, ses ressources, son lancement et sa signature. Le résultat pourrait être fragile et difficile à maintenir, et rester soumis aux licences et droits du projet d'origine.

Approche privilégiée : construire Sunset Arise comme jeu web autonome, puis étudier un emballage Android propre qui ouvre ou embarque notre propre jeu et produire notre propre APK signé. L'APK PokéRogue pourra éventuellement servir à une inspection technique limitée s'il est fourni, mais ne sera pas considéré comme la base à détourner ni comme une source de contenu.

### Fichier Windows .exe
Une version Windows .exe est enregistrée comme objectif de distribution ultérieur éventuel. Elle ne remplace pas la version navigateur et n'est pas prioritaire avant la réalisation du jeu web. La méthode dépendra du moteur final.

## 6. Ordre de travail et portes de validation

Ces étapes préparent le chemin ; elles ne constituent pas une autorisation automatique de développer.

1. Consolider les ressources existantes : intégrer le scénario et inventorier lieux, personnages, dialogues, cartes, événements et assets déjà préparés.
2. Définir les besoins de contenu : traduire le scénario en liste exhaustive de cartes, PNJ, événements, quêtes, combats, objets et progression, sans modifier l'intention créative.
3. Combler les ressources manquantes : déterminer ce qu'il faut créer, dessiner, écrire, obtenir ou remplacer.
4. Combler les outils manquants : vérifier éditeurs, formats, gestionnaires et pipelines non fournis par le moteur candidat.
5. Valider le moteur et le workflow : tests iPhone, cartes, événements, combats, sauvegardes, publication et limites. DreamMist est le premier candidat à éprouver, pas un choix définitif.
6. Revue de préparation : présenter les ressources et outils réunis, les lacunes, risques et coûts.
7. GO explicite de démarrage : seulement alors, commencer la création réelle et, si nécessaire, donner à l'IA n°2 une mission précise avec autorisation explicite.
8. Distribution ultérieure : stabiliser le jeu web, puis étudier l'APK Android et éventuellement le .exe.

Ne pas inventer de contenu de scénario, ne pas démarrer le prototype ou le jeu sans autorisation, ne pas demander au porteur de programmer et ne pas attribuer de mission à une IA sans autorisation explicite du porteur.

## 7. État de préparation actuel

- Vision et contraintes : connues.
- Préférences graphiques initiales : référence visuelle Pokémon HeartGold/SoulSilver, style hybride GBA/DS et perspective de dessus ; orientations provisoires à étudier.\n- Référence de combat : PokéRogue ; aventure classique conservée, sans structure roguelike.
- Scénario : déjà préparé par le porteur, à intégrer/structurer.
- Outils et projets : largement documentés.
- Moteur : aucun choix définitif.
- Ressources graphiques/audio et contenu détaillé : inventaire incomplet.
- Pipeline de création iPhone : non validé.
- Prototype : non commencé.
- Version web : non commencée.
- APK et .exe : objectifs futurs, pas immédiats.

La règle de réussite n'est pas d'aller vite : c'est de ne passer à l'étape suivante que lorsque les éléments nécessaires à la direction créative et technique sont réunis et vérifiés.

## 8. Registre des sprites Pokémon et des Méga-Évolutions de Pokémon Legends: Z-A

Date de mise à jour : 20 décembre 2026.

### Archive Pokémon Showdown reçue

Archive : `PokeAPI-sprites-sprites-pokemon-other-showdown.zip` (renvoyée le 20 décembre 2026).

Inventaire vérifié :
- Taille : 100 720 624 octets (environ 100,7 Mo).
- 1 000 fichiers GIF dans le dossier `showdown/`.
- 998 GIF animés et 2 GIF à image unique.
- Noms de fichiers majoritairement numériques, avec quelques suffixes de formes.
- Dimensions et durées d'animation variables.
- Cette archive est une collection de sprites Showdown utile comme ressource de référence, mais ne constitue pas à elle seule un Pokédex animé complet.
- La présence de chaque Méga-Évolution de Pokémon Legends: Z-A n'est pas confirmée individuellement. Les identifiants numériques du ZIP doivent être rapprochés des formes officielles avant de déclarer un sprite disponible.
- Aucun sprite de dos n'est confirmé par cet inventaire ; ne pas considérer cette archive comme un pack front/back complet.
- Provenance : collection communautaire Pokémon Showdown/PokéAPI. Les droits de réutilisation et conditions de redistribution des sprites doivent être vérifiés avant toute intégration dans une version distribuée de Sunset Arise.

### Nouvelles Méga-Évolutions du jeu principal Pokémon Legends: Z-A

Registre de 26 formes nouvelles, réparties entre 23 formes du jeu principal et 3 récompenses de combats classés.

**23 formes du jeu principal**
1. Mega Meganium
2. Mega Emboar
3. Mega Feraligatr
4. Mega Barbaracle
5. Mega Starmie
6. Mega Pyroar
7. Mega Clefable
8. Mega Scolipede
9. Mega Victreebel
10. Mega Excadrill
11. Mega Eelektross
12. Mega Dragonite
13. Mega Malamar
14. Mega Dragalge
15. Mega Froslass
16. Mega Hawlucha
17. Mega Scrafty
18. Mega Chandelure
19. Mega Falinks
20. Mega Skarmory
21. Mega Drampa
22. Mega Floette
23. Mega Zygarde

**3 récompenses de combats classés**
- Mega Greninja
- Mega Delphox
- Mega Chesnaught

Les noms anglais sont conservés ici comme identifiants de référence non ambigus ; les libellés français officiels pourront être ajoutés au catalogue de localisation.

### Nouvelles Méga-Évolutions du DLC Mega Dimension

Formes recensées dans la liste spécialisée Serebii :
- Mega Raichu X
- Mega Raichu Y
- Mega Chimecho
- Mega Absol Z
- Mega Staraptor
- Mega Garchomp Z
- Mega Lucario Z
- Mega Heatran
- Mega Darkrai
- Mega Golurk
- Mega Meowstic
- Mega Crabominable
- Mega Golisopod
- Mega Magearna
- Mega Magearna (Original Color)
- Mega Zeraora
- Mega Scovillain
- Mega Glimmora
- Mega Tatsugiri (Curly Form)
- Mega Tatsugiri (Droopy Form)
- Mega Tatsugiri (Stretchy Form)
- Mega Baxcalibur

La liste comprend les variantes de couleur et de forme séparément lorsqu'elles ont des sprites distincts à inventorier.

### Autres Méga-Évolutions présentes ou distribuées dans Z-A

À suivre séparément des nouvelles formes créées pour Z-A :
- Mega Diancie
- Mega Mewtwo X
- Mega Mewtwo Y
- Mega Latias
- Mega Latios
- Mega Rayquaza

### Comparaison effective entre le ZIP et les formes Z-A

Méthode : comparaison des noms de fichiers numériques présents dans `showdown/` avec les identifiants des formes du catalogue PokeAPI (`pokemon.csv`). Chaque fichier annoncé présent a aussi été ouvert comme GIF pour vérifier qu'il est lisible et animé. Cette comparaison prouve la présence d'un fichier sprite dans l'archive, pas une autorisation de réutilisation.

**Jeu principal — 26 nouvelles formes**

| ID PokeAPI | Forme | Fichier dans le ZIP | Résultat |
|---:|---|---|---|
| 10278 | Mega Clefable | `10278.gif` | Présent, animé |
| 10279 | Mega Victreebel | `10279.gif` | Présent, animé |
| 10280 | Mega Starmie | `10280.gif` | Présent, animé |
| 10281 | Mega Dragonite | `10281.gif` | Présent, animé |
| 10282 | Mega Meganium | `10282.gif` | Présent, animé |
| 10283 | Mega Feraligatr | `10283.gif` | Présent, animé |
| 10284 | Mega Skarmory | `10284.gif` | Présent, animé |
| 10285 | Mega Froslass | `10285.gif` | Présent, animé |
| 10286 | Mega Emboar | `10286.gif` | Présent, animé |
| 10287 | Mega Excadrill | — | Absent |
| 10288 | Mega Scolipede | — | Absent |
| 10289 | Mega Scrafty | — | Absent |
| 10290 | Mega Eelektross | — | Absent |
| 10291 | Mega Chandelure | — | Absent |
| 10292 | Mega Chesnaught | — | Absent |
| 10293 | Mega Delphox | — | Absent |
| 10294 | Mega Greninja | — | Absent |
| 10295 | Mega Pyroar | — | Absent |
| 10296 | Mega Floette | — | Absent |
| 10297 | Mega Malamar | — | Absent |
| 10298 | Mega Barbaracle | — | Absent |
| 10299 | Mega Dragalge | — | Absent |
| 10300 | Mega Hawlucha | — | Absent |
| 10301 | Mega Zygarde | — | Absent |
| 10302 | Mega Drampa | — | Absent |
| 10303 | Mega Falinks | — | Absent |

**Bilan du jeu principal : 9 formes sur 26 présentes (dont 9 GIF animés) ; 17 absentes.** Les trois Méga distribuées comme récompenses classées (Chesnaught, Delphox et Greninja) sont bien comptées dans les 26 formes et sont absentes du ZIP.

**DLC Mega Dimension — 23 entrées de formes distinctes dans le catalogue**

| ID PokeAPI | Forme | Résultat |
|---:|---|---|
| 10304 | Mega Raichu X | Absent |
| 10305 | Mega Raichu Y | Absent |
| 10306 | Mega Chimecho | Absent |
| 10307 | Mega Absol Z | Absent |
| 10308 | Mega Staraptor | Absent |
| 10309 | Mega Garchomp Z | Absent |
| 10310 | Mega Lucario Z | Absent |
| 10311 | Mega Heatran | Absent |
| 10312 | Mega Darkrai | Absent |
| 10313 | Mega Golurk | Absent |
| 10314 | Mega Meowstic (forme mâle) | Absent |
| 10315 | Mega Crabominable | Absent |
| 10316 | Mega Golisopod | Absent |
| 10317 | Mega Magearna | Absent |
| 10318 | Mega Magearna (Original Color) | Absent |
| 10319 | Mega Zeraora | Absent |
| 10320 | Mega Scovillain | Absent |
| 10321 | Mega Glimmora | Absent |
| 10322 | Mega Tatsugiri (Curly Form) | Absent |
| 10323 | Mega Tatsugiri (Droopy Form) | Absent |
| 10324 | Mega Tatsugiri (Stretchy Form) | Absent |
| 10325 | Mega Baxcalibur | Absent |
| 10326 | Mega Meowstic (forme femelle) | Absent |

**Bilan du DLC : 0 forme sur 23 présente dans ce ZIP.** Les formes mâle et femelle de Méga-Mistigrix sont conservées séparément parce que le catalogue leur attribue des entrées distinctes.

### Synthèse opérationnelle

- Nouvelles Méga Z-A du jeu principal : **9/26 présentes**, **17 à trouver**.
- Méga-Dimension : **0/23 présente**, **23 à trouver**.
- Total de ce contrôle : **9/49 entrées de formes présentes** et **40/49 absentes**.
- Les 9 fichiers présents sont tous des GIF animés lisibles ; leurs dimensions et nombres d'images diffèrent.
- Le contrôle concerne uniquement les sprites frontaux trouvés dans ce dossier Showdown. Aucun sprite arrière, chromatique, ni pack complet front/back n'est confirmé par ce test.
- Les formes anciennes de Méga-Évolutions (antérieures à Z-A) sont distinctes de ce bilan et ne sont pas comptabilisées dans les 49 nouvelles entrées.
- Avant intégration ou redistribution dans Sunset Arise, les conditions de licence et la provenance des sprites doivent être vérifiées.

Références utilisées pour le rapprochement des identifiants :
- Catalogue des formes et identifiants : https://raw.githubusercontent.com/PokeAPI/pokeapi/master/data/v2/csv/pokemon.csv
- Liste du Méga-Dex Z-A : https://www.pokepedia.fr/M%C3%A9ga-Dex
- Liste des nouvelles Méga du DLC : https://www.serebii.net/legendsz-a/dlc-megaevolutions.shtml


## 8. Inventaire direct GitHub — sprites animés Showdown (20 décembre 2026)

Contrôle effectué directement sur le dépôt public PokeAPI/sprites, sans demander de nouveau ZIP à l'utilisateur.

Sources exactes :
- Sprites animés de face : https://github.com/PokeAPI/sprites/tree/master/sprites/pokemon/other/showdown
- Sprites animés de dos : https://github.com/PokeAPI/sprites/tree/master/sprites/pokemon/other/showdown/back

Résultat de l'énumération des deux dossiers via l'API GitHub :
- Dossier de face : 1 000 fichiers GIF, environ 104 761 578 octets au total.
- Dossier de dos : 1 000 fichiers GIF, environ 92 227 390 octets au total.
- 992 noms de fichiers sont communs aux deux dossiers.
- 8 noms existent uniquement dans le dossier de face : 10084.gif, 10195.gif, 10197.gif, 10209.gif, 10210.gif, 10211.gif, 10226.gif, 10227.gif.
- 8 noms existent uniquement dans le dossier de dos : 666.gif, 667.gif, 668.gif, 669-blue.gif, 669-orange.gif, 669-white.gif, 669-yellow.gif, 669.gif.
- Les fichiers de face et de dos sont des ressources distinctes (les SHA GitHub diffèrent pour les mêmes noms).

Lien direct vers les dossiers :
- Face : https://github.com/PokeAPI/sprites/tree/master/sprites/pokemon/other/showdown
- Dos : https://github.com/PokeAPI/sprites/tree/master/sprites/pokemon/other/showdown/back

Lien pour télécharger un dossier complet :
- ZIP de face : https://github.com/PokeAPI/sprites/archive/refs/heads/master.zip (archive complète du dépôt, non recommandée : trop volumineuse).
- ZIP de dos : même dépôt ; le dossier peut être téléchargé séparément avec un outil de téléchargement de dossiers GitHub.

Limites du contrôle :
- Le comptage des dossiers est une énumération de leurs entrées GitHub (1 000 éléments par dossier dans la réponse consultée). Il ne constitue pas une validation visuelle individuelle de chaque GIF, ni une preuve que chaque espèce/formulaire des 1 025 espèces possède un sprite.
- Les 8 différences de noms sont des différences de couverture entre les deux dossiers, à examiner dans la liste globale des formes ; elles ne signifient pas automatiquement 8 espèces manquantes.
- Le ZIP frontal précédemment fourni par l'utilisateur avait été inventorié à 1 000 GIF. Sa correspondance binaire exacte avec l'état actuel du dépôt n'a pas été comparée dans cette session.
- Aucun fichier GIF n'a été copié dans le dépôt Sunset Arise pendant ce contrôle. Ce travail est un inventaire et un rapprochement des sources. Les licences et droits de réutilisation doivent être examinés avant toute redistribution/intégration.


## 9. Audit approfondi du Pokédex animé Showdown — 20 décembre 2026

Cette section complète et corrige les limites du premier comptage de l'API Contents (qui s'arrêtait à 1 000 éléments par dossier). L'audit approfondi a utilisé l'arbre Git récursif du dossier Showdown : **6 303 entrées au total, dont 6 296 fichiers et 7 dossiers ; réponse GitHub indiquée comme non tronquée**. Les chemins ont été comparés aux identifiants de `pokemon_species.csv` et `pokemon.csv` de PokeAPI.

Sources :
- Dépôt de sprites : https://github.com/PokeAPI/sprites
- Arbre Showdown : https://github.com/PokeAPI/sprites/tree/master/sprites/pokemon/other/showdown
- Données espèces : https://raw.githubusercontent.com/PokeAPI/pokeapi/master/data/v2/csv/pokemon_species.csv
- Données formes : https://raw.githubusercontent.com/PokeAPI/pokeapi/master/data/v2/csv/pokemon.csv

### Quatre catégories animées

Le dossier Showdown comprend bien les quatre catégories distinctes :
- Face : `sprites/pokemon/other/showdown/`
- Dos : `sprites/pokemon/other/showdown/back/`
- Face chromatique : `sprites/pokemon/other/showdown/shiny/`
- Dos chromatique : `sprites/pokemon/other/showdown/back/shiny/`

Comptage des GIF dans ces catégories : 1 283 face, 1 275 dos, 1 283 face chromatique et 1 275 dos chromatique. Ces nombres comprennent les formes et variantes ; ils ne représentent pas le nombre d'espèces de base.

### Couverture des 1 025 espèces de base

Pour chacun des quatre types de sprite, **1 011 espèces sur 1 025** ont un fichier portant leur identifiant national. Les 14 espèces absentes sont identiques dans les quatre catégories :

| N° | Nom anglais PokeAPI | Face | Dos | Face chromatique | Dos chromatique |
|---:|---|---|---|---|---|
| 990 | Iron Treads | Absent | Absent | Absent | Absent |
| 991 | Iron Bundle | Absent | Absent | Absent | Absent |
| 992 | Iron Hands | Absent | Absent | Absent | Absent |
| 993 | Iron Jugulis | Absent | Absent | Absent | Absent |
| 994 | Iron Moth | Absent | Absent | Absent | Absent |
| 995 | Iron Thorns | Absent | Absent | Absent | Absent |
| 1006 | Iron Valiant | Absent | Absent | Absent | Absent |
| 1008 | Miraidon | Absent | Absent | Absent | Absent |
| 1010 | Iron Leaves | Absent | Absent | Absent | Absent |
| 1017 | Ogerpon | Absent | Absent | Absent | Absent |
| 1022 | Iron Boulder | Absent | Absent | Absent | Absent |
| 1023 | Iron Crown | Absent | Absent | Absent | Absent |
| 1024 | Terapagos | Absent | Absent | Absent | Absent |
| 1025 | Pecharunt | Absent | Absent | Absent | Absent |

**Conclusion : la collection Showdown auditée n'est pas un Pokédex complet des 1 025 espèces.** Elle ne doit pas être qualifiée de complète tant que ces 14 entrées et leurs quatre variantes n'ont pas été trouvées ou créées.

### Formes régionales

Le rapprochement des identifiants de formes PokeAPI a recensé **60 entrées régionales** dans les familles Alola, Galar, Hisui et Paldea. Résultat : **60/60 présentes** dans chacune des quatre catégories (face, dos, face chromatique, dos chromatique).

Cette validation porte sur les 60 entrées régionales présentes dans le catalogue PokeAPI consulté, pas sur toutes les formes alternatives possibles dans l'univers Pokémon.

### Pokémon Paradoxes

Contrôle des 20 espèces Paradoxes répertoriées dans les données utilisées : **10/20 présentes dans les quatre catégories et 10/20 absentes**.

Absentes dans les quatre catégories :
- Iron Treads (990)
- Iron Bundle (991)
- Iron Hands (992)
- Iron Jugulis (993)
- Iron Moth (994)
- Iron Thorns (995)
- Iron Valiant (1006)
- Iron Leaves (1010)
- Iron Boulder (1022)
- Iron Crown (1023)

Présentes dans les quatre catégories : Great Tusk, Scream Tail, Brute Bonnet, Flutter Mane, Slither Wing, Sandy Shocks, Roaring Moon, Walking Wake, Gouging Fire et Raging Bolt.

### Autres formes du catalogue PokeAPI

En dehors des 49 formes Méga identifiées par les IDs 10278 à 10326, le catalogue comprend 277 autres entrées de formes (IDs 10001 à 10277).
- Face : 263/277 présentes ; 14 absentes.
- Face chromatique : 263/277 présentes ; 14 absentes.
- Dos : 255/277 présentes ; 22 absentes.
- Dos chromatique : 255/277 présentes ; 22 absentes.

Les 14 formes non-Méga absentes en face et en face chromatique sont :
- Maushold famille de trois (10257)
- Les quatre formes de déplacement de Koraidon (10264–10267)
- Les quatre modes de Miraidon (10268–10271)
- Les trois masques d'Ogerpon (10273–10275)
- Terapagos Terastal et Stellaire (10276–10277)

Les 8 absences supplémentaires pour les sprites de dos et de dos chromatiques sont :
- Pikachu Libre (10084)
- Florizarre Gigamax (10195)
- Tortank Gigamax (10197)
- Gorythmic Gigamax (10209)
- Pyrobut Gigamax (10210)
- Lézargus Gigamax (10211)
- Shifours Poing Final Gigamax (10226)
- Shifours Mille Poings Gigamax (10227)

### Réconciliation du registre des Méga-Évolutions

Le rapprochement par identifiant confirme le bilan déjà établi, mais cette fois pour les quatre catégories :
- Jeu principal Z-A : **9/26 présentes** dans chaque catégorie ; 17 absentes.
- DLC Méga-Dimension : **0/23 présente** dans chaque catégorie ; 23 absentes.
- Total : **9/49 présentes** et **40/49 absentes** pour face, dos, face chromatique et dos chromatique.

Les 17 formes du jeu principal absentes (IDs 10287–10303), selon les identifiants PokeAPI :
- 10287 Mega Excadrill
- 10288 Mega Scolipede
- 10289 Mega Scrafty
- 10290 Mega Eelektross
- 10291 Mega Chandelure
- 10292 Mega Chesnaught
- 10293 Mega Delphox
- 10294 Mega Greninja
- 10295 Mega Pyroar
- 10296 Mega Floette
- 10297 Mega Malamar
- 10298 Mega Barbaracle
- 10299 Mega Dragalge
- 10300 Mega Hawlucha
- 10301 Mega Zygarde
- 10302 Mega Drampa
- 10303 Mega Falinks

Les 23 formes du DLC absentes (IDs 10304–10326) :
- 10304 Mega Raichu X
- 10305 Mega Raichu Y
- 10306 Mega Chimecho
- 10307 Mega Absol Z
- 10308 Mega Staraptor
- 10309 Mega Garchomp Z
- 10310 Mega Lucario Z
- 10311 Mega Heatran
- 10312 Mega Darkrai
- 10313 Mega Golurk
- 10314 Mega Meowstic (male)
- 10315 Mega Crabominable
- 10316 Mega Golisopod
- 10317 Mega Magearna
- 10318 Mega Magearna (Original Color)
- 10319 Mega Zeraora
- 10320 Mega Scovillain
- 10321 Mega Glimmora
- 10322 Mega Tatsugiri (Curly)
- 10323 Mega Tatsugiri (Droopy)
- 10324 Mega Tatsugiri (Stretchy)
- 10325 Mega Baxcalibur
- 10326 Mega Meowstic (female)

Les identifiants et noms anglais sont conservés pour éviter toute ambiguïté de traduction/localisation.

### Précaution sur les droits

Le README PokeAPI indique que les GIF Showdown sont des sprites de combat conçus par la communauté Smogon. Les données de licence du dépôt PokeAPI/sprites indiquent « Other / NOASSERTION », et le README remercie les artistes et communautés contributeurs sans accorder à lui seul une licence générale de réutilisation commerciale ou de redistribution. Ces fichiers sont donc **inventoriés comme références et ressources candidates**, pas déclarés libres de droits. Toute intégration ou distribution dans Sunset Arise nécessite une vérification de provenance et d'autorisation.

### Décision de travail

1. Ne pas déclarer le Pokédex complet : 14 espèces de base et plusieurs formes alternatives restent à combler.
2. Conserver les 60 formes régionales présentes comme résultat positif vérifié.
3. Traiter les 10 Paradoxes absents comme lacunes prioritaires du Pokédex.
4. Passer ensuite à la recherche des 40 formes Méga absentes, en exigeant pour chacune face, dos, chromatique face et chromatique dos.
5. Ne pas confondre existence d'un fichier, qualité visuelle adaptée à HGSS et droit de réutilisation.


## 10. Recherche des 17 Méga manquantes du jeu principal Z-A — première passe (20 décembre 2026)

Objectif demandé : trouver, pour chacune des 17 formes absentes de l'archive PokeAPI Showdown, un ensemble aussi proche que possible du cahier des charges : pixel art, animation, face, dos, chromatique face et chromatique dos.

### Source de recherche principale : PokeStats

PokeStats propose des pages d'archives de sprites individuelles pour les Méga Z-A. Selon la page, les ressources sont séparées en plusieurs familles qui ne doivent pas être confondues :
- rendus officiels de Pokémon Champions / Legends: Z-A, y compris des WebP animés de face, dos, chromatique et dos chromatique ;
- sprites communautaires pixelisés de style Pokémon Noir/Blanc, parfois avec les quatre GIF animés ;
- sprites Showdown, parfois incomplets (ex. animation frontale seulement) ;
- images fixes officielles et icônes.

**Important : un WebP animé de rendu 3D n'est pas un sprite pixel art HGSS/NDS.** Il peut servir de référence visuelle ou de solution de remplacement, mais il ne satisfait pas le besoin artistique pixelisé. Une page qui affiche quatre images fixes ne prouve pas l'existence de quatre animations.

Pages de référence repérées pour les 17 formes :
- Mega Excadrill : https://pokestats.gg/sprites/excadrill-mega
- Mega Scolipede : https://pokestats.gg/sprites/scolipede-mega
- Mega Scrafty : https://pokestats.gg/sprites/scrafty-mega
- Mega Eelektross : https://pokestats.gg/sprites/eelektross-mega
- Mega Chandelure : https://pokestats.gg/pokemon/chandelure-mega
- Mega Chesnaught : https://pokestats.gg/pokemon/chesnaught-mega
- Mega Delphox : https://pokestats.gg/pokemon/delphox-mega
- Mega Greninja : https://pokestats.gg/pokemon/greninja-mega
- Mega Pyroar : https://pokestats.gg/sprites/pyroar-mega
- Mega Floette : https://pokestats.gg/sprites/floette-mega
- Mega Malamar : https://pokestats.gg/sprites/malamar-mega
- Mega Barbaracle : https://pokestats.gg/sprites/barbaracle-mega
- Mega Dragalge : https://pokestats.gg/sprites/dragalge-mega
- Mega Hawlucha : https://pokestats.gg/sprites/hawlucha-mega
- Mega Zygarde : https://pokestats.gg/pokemon/zygarde-mega
- Mega Drampa : https://pokestats.gg/sprites/drampa-mega
- Mega Falinks : https://pokestats.gg/sprites/falinks-mega

### Vérifications détaillées déjà obtenues

| Forme | Ce que la page consultée confirme | État vis-à-vis du besoin pixel animé complet |
|---|---|---|
| Mega Excadrill | Page archive : quatre vues principales (face, dos, chromatique face, chromatique dos) et section Showdown ; le détail des animations pixel doit encore être vérifié. | À vérifier |
| Mega Scolipede | Quatre vues principales ; la section Showdown n'affiche qu'une image frontale dans l'index consulté. | Incomplet / à compléter |
| Mega Scrafty | Un Showdown frontal animé est listé ; dos, chromatique et dos chromatique Showdown indiqués absents. Des images pixel communautaires fixes sont listées. | Incomplet |
| Mega Eelektross | Quatre WebP animés Legends: Z-A et quatre WebP animés Pokémon Champions ; en plus, quatre GIF animés communautaires pixel noir/blanc (face, dos, chromatique face, chromatique dos). | Candidat pixel complet trouvé ; fichiers et provenance à contrôler |
| Mega Chandelure | Quatre WebP animés de rendu Legends: Z-A annoncés. | Animation trouvée, mais rendu 3D, pas pixel |
| Mega Chesnaught | Quatre images principales et quatre vues Showdown listées dans l'index. Le statut animé/pixel de chaque vue doit être contrôlé sur les fichiers. | À vérifier |
| Mega Delphox | Quatre WebP animés Legends: Z-A annoncés. | Animation trouvée, mais rendu 3D, pas pixel |
| Mega Greninja | Quatre WebP animés Legends: Z-A annoncés. | Animation trouvée, mais rendu 3D, pas pixel |
| Mega Pyroar | Quatre vues principales, dont face/dos et deux chromatiques, listées. | À vérifier animation et style |
| Mega Floette | Quatre vues principales et quatre GIF communautaires pixel noir/blanc (face, dos, chromatique face, chromatique dos) listés dans l'index détaillé. | Candidat pixel complet trouvé ; fichiers et provenance à contrôler |
| Mega Malamar | Quatre vues principales (face, dos, chromatique face, chromatique dos) listées. | À vérifier animation et style |
| Mega Barbaracle | Quatre vues principales listées. | À vérifier animation et style |
| Mega Dragalge | Quatre vues principales listées. | À vérifier animation et style |
| Mega Hawlucha | Quatre WebP animés Legends: Z-A ; quatre GIF animés communautaires pixel noir/blanc (face, dos, chromatique face, chromatique dos). | Candidat pixel complet trouvé ; fichiers et provenance à contrôler |
| Mega Zygarde | Quatre WebP animés Legends: Z-A annoncés. | Animation trouvée, mais rendu 3D, pas pixel |
| Mega Drampa | Quatre WebP animés Legends: Z-A ; quatre GIF animés communautaires pixel noir/blanc. | Candidat pixel complet trouvé ; fichiers et provenance à contrôler |
| Mega Falinks | Quatre vues principales listées ; la page d'archive ne prouve pas quatre animations pixel. | À vérifier |

### Autre piste communautaire

Le fil de ressources « 9 Gen sprites » de Whack a Hack contient des contributions et crédits de plusieurs artistes pour des sprites de Méga Z-A, y compris des faces et dos. Il documente par exemple Mega Absol Z et Mega Excadrill, et répertorie des sprites de Mega Raichu X, Mega Chimecho, Mega Staraptor, Mega Lucario Z, Mega Heatran, Mega Darkrai, Mega Froslass, Mega Emboar, Mega Malamar et Mega Scovillain. Il s'agit d'un fil de forum avec contributions individuelles, pas d'un pack uniforme et complet ; chaque fichier doit être vérifié et l'autorisation des artistes obtenue.
- Fil : https://www.whackahack.com/foro/threads/9-gen-sprites.67492/page-58

### Résultat de cette première passe

- PokeStats est une piste solide pour trouver des rendus animés récents et des sprites communautaires.
- Au moins quatre formes (Eelektross, Floette, Hawlucha et Drampa) ont une piste explicitement décrite comme proposant quatre animations pixel communautaires, normales et chromatiques, face et dos.
- Plusieurs autres formes ont des animations 3D WebP de Legends: Z-A ou Champions, mais elles ne correspondent pas à la direction pixel art recherchée.
- Certaines formes n'ont pour l'instant que des vues fixes ou un sprite Showdown frontal.
- Aucun des 17 lots n'est encore considéré comme téléchargé, archivé, validé image par image ou autorisé pour redistribution. Les pages sont des pistes de localisation ; aucune copie d'asset n'a été faite.
- PokeStats affiche un avertissement de non-affiliation et ne fournit pas, sur les pages consultées, de licence globale transférant les droits des créations Pokémon ou des sprites communautaires. Les crédits et autorisations des artistes doivent être recherchés séparément.

### Étape suivante de l'audit

1. Contrôler les liens de fichiers individuels des quatre candidats pixel complets (Eelektross, Floette, Hawlucha, Drampa).
2. Examiner les formes qui n'ont que des images fixes ou un Showdown frontal, puis chercher les compléments auprès des artistes identifiés.
3. Rechercher les versions chromatiques et les dos manquants ; ne jamais fabriquer une version chromatique par simple recoloration automatique sans validation artistique.
4. Faire un tableau de validation fichier par fichier avant de marquer une Méga comme complète.


### 10.1. Contrôle approfondi des quatre lots candidats — 20 décembre 2026

Les pages PokeStats détaillées ont été ouvertes et leurs quatre lignes de fichiers d'animation pixel communautaire ont été examinées. Les identifiants de formes PokeAPI permettent de retrouver les fichiers GIF dans l'arborescence Generation V / Black-White / animated.

| Méga | ID PokeAPI | Face animée | Dos animé | Face chromatique animée | Dos chromatique animé | Résultat |
|---|---:|---|---|---|---|---|
| Mega Eelektross | 10290 | GIF 90×63 | GIF 135×115 | GIF 90×63 | GIF 135×115 | 4/4 annoncés |
| Mega Floette | 10296 | GIF 88×80 | GIF 90×73 | GIF 88×80 | GIF 90×73 | 4/4 annoncés dans l'index PokeStats |
| Mega Hawlucha | 10300 | GIF 87×73 | GIF 87×71 | GIF 87×73 | GIF 87×71 | 4/4 annoncés |
| Mega Drampa | 10302 | GIF 72×87 | GIF 92×94 | GIF 72×87 | GIF 92×94 | 4/4 annoncés |

Pages de vérification :
- Mega Eelektross : https://pokestats.gg/sprites/eelektross-mega
- Mega Floette : https://pokestats.gg/sprites/floette-mega
- Mega Hawlucha : https://pokestats.gg/sprites/hawlucha-mega
- Mega Drampa : https://pokestats.gg/sprites/drampa-mega

Modèle d'URL des quatre GIF par ID, selon la structure de fichiers affichée par les liens de la page Mega Eelektross :
- Face : https://assets.pokestats.gg/pokeapi/v1/pokemon/versions/generation-v/black-white/animated/{ID}.gif
- Dos : https://assets.pokestats.gg/pokeapi/v1/pokemon/versions/generation-v/black-white/animated/back/{ID}.gif
- Face chromatique : https://assets.pokestats.gg/pokeapi/v1/pokemon/versions/generation-v/black-white/animated/shiny/{ID}.gif
- Dos chromatique : https://assets.pokestats.gg/pokeapi/v1/pokemon/versions/generation-v/black-white/animated/back/shiny/{ID}.gif

Remplacer {ID} par 10290, 10296, 10300 ou 10302 selon la forme. Pour Mega Eelektross, les liens de page révèlent explicitement les quatre fichiers et leurs dimensions. Pour Mega Drampa et Mega Hawlucha, les pages exposent également quatre GIF animés communautaires. La page indexée Mega Floette expose les quatre GIF animés communautaires et leurs dimensions ; une ancienne version du rendu HTML ouvert ne présentait plus ces liens, donc conserver un statut « annoncés par l'index, accès direct à revalider ».

**Limite du contrôle :** l'outil de navigation a refusé d'ouvrir les URL binaires GIF et le téléchargement direct de test n'a pas abouti. Les fichiers n'ont donc pas encore été copiés dans le dépôt Sunset Arise, inspectés image par image, ni comparés visuellement à la direction HGSS. Ce contrôle valide les quatre références de fichiers annoncées par les pages, pas la lecture effective des octets dans notre espace de travail.

### 10.2. Classement après contrôle

- Candidats avec quatre animations pixel annoncées : Mega Eelektross, Mega Floette, Mega Hawlucha, Mega Drampa.
- À considérer comme « candidats complets à récupérer », et non comme ressources intégrées/validées.
- Les fichiers sont des créations communautaires Black / White style. Ce style est plus proche d'un pixel-art DS que les rendus 3D récents, mais il n'est pas automatiquement identique à HeartGold/SoulSilver.
- Aucun transfert vers le dépôt du jeu n'a été effectué.



### 10.3. Recontrôle des répertoires et rectification des liens — 20 décembre 2026

Le contrôle des pages détaillées PokeStats montre que les URL Showdown simplifiées envoyées précédemment sous la forme `https://play.pokemonshowdown.com/sprites/ani/{nom}-mega.gif` n'ont pas été vérifiées une par une. Elles ne doivent donc pas être considérées comme des liens de téléchargement confirmés. Ne pas les compter comme ressources reçues ou disponibles.

Constats issus des pages détaillées consultées lors de cette passe :
- Mega Excadrill : la page PokeStats expose quatre entrées dans la section Showdown (face, dos, face shiny, dos shiny). Le résultat indexé ne précise pas explicitement le format/animation de chacune ; conserver « quatre vues Showdown repérées, format à contrôler », pas « quatre GIF validés ». Source : https://pokestats.gg/sprites/excadrill-mega
- Mega Scolipede : la page expose quatre vues principales et une seule entrée Showdown frontale. Les quatre vues principales ne prouvent pas à elles seules une animation. Source : https://pokestats.gg/sprites/scolipede-mega
- Mega Scrafty : PokeStats précise une animation Showdown frontale en WebP 86×90 ; dos, shiny et dos shiny Showdown absents. Les quatre sprites communautaires Black/White sont des PNG fixes 96×96, pas des GIF animés. Source : https://pokestats.gg/sprites/scrafty-mega
- Mega Dragalge : la page expose une seule entrée Showdown frontale ; les quatre vues de la section génération V sont présentes, mais leur animation n'est pas établie par le résultat consulté. Source : https://pokestats.gg/sprites/dragalge-mega
- Mega Falinks : page de forme consultée ; ne pas déclarer quatre animations pixel sur la seule base de quatre images principales. Source : https://pokestats.gg/pokemon/falinks-mega

Le contrôle confirme également la distinction déjà imposée dans le cahier des charges : quatre images affichées, quatre vues Showdown, quatre WebP 3D animés et quatre GIF pixel animés sont quatre situations différentes. Seule la dernière satisfait le critère strict de sprite pixel animé dans les quatre variantes.

### 10.4. Transfert technique vers le dépôt Sunset Arise

Le connecteur GitHub permet en théorie de créer des blobs binaires encodés en base64, de construire un arbre Git, puis un commit et de déplacer la référence de branche. Toutefois, le connecteur ne télécharge pas directement les binaires depuis des hôtes externes tels que `assets.pokestats.gg`. La lecture GitHub standard ne prend pas en charge les réponses binaires brutes via son outil générique. Pour transférer un fichier provenant de PokeStats, il faut donc d'abord obtenir ses octets via une source accessible et un mécanisme de téléchargement effectif.

Aucun sprite Mega supplémentaire n'a été copié dans le dépôt pendant cette passe. En outre, les pages consultées ne fournissent pas une autorisation générale de redistribution des créations communautaires Pokémon. Le transfert vers le dépôt du jeu reste bloqué tant que l'accès effectif au fichier et les droits/autorisations de réutilisation ne sont pas établis. Les pages demeurent des références de recherche, pas des fichiers intégrés.



### 10.5. Audit des Méga-Dimension : lots pixel animés communautaires identifiés — 20 décembre 2026

Nouvelle passe sur les pages PokeStats détaillées. Pour les formes ci-dessous, la page liste explicitement quatre GIF « Pixel, Black / White style (community), Animated (GIF) » : face, dos, face chromatique et dos chromatique. Ce sont des références de lots complets selon l'index de la page ; les octets des fichiers n'ont pas encore été récupérés ni inspectés localement.

| Forme | ID PokeAPI | Face GIF | Dos GIF | Face shiny GIF | Dos shiny GIF | Page de référence |
|---|---:|---:|---:|---:|---:|---|
| Mega Chimecho | 10306 | 113×102 | 117×103 | 113×102 | 117×103 | https://pokestats.gg/sprites/chimecho-mega |
| Mega Absol Z | 10307 | 70×77 | 90×89 | 70×77 | 90×89 | https://pokestats.gg/sprites/absol-mega-z |
| Mega Garchomp Z | 10309 | 113×104 | 130×99 | 113×104 | 130×99 | https://pokestats.gg/sprites/garchomp-mega-z |
| Mega Lucario Z | 10310 | 75×71 | 67×71 | 75×71 | 67×71 | https://pokestats.gg/sprites/lucario-mega-z |
| Mega Heatran | 10311 | 153×111 | 134×110 | 153×111 | 134×110 | https://pokestats.gg/sprites/heatran-mega |
| Mega Darkrai | 10312 | 143×102 | 132×107 | 143×102 | 132×107 | https://pokestats.gg/sprites/darkrai-mega |
| Mega Golurk | 10313 | 118×104 | 129×103 | 118×104 | 129×103 | https://pokestats.gg/sprites/golurk-mega |
| Mega Meowstic (male) | 10314 | 54×99 | 60×96 | 54×99 | 60×96 | https://pokestats.gg/sprites/meowstic-male-mega |
| Mega Golisopod | 10316 | 98×97 | 102×97 | 98×97 | 102×97 | https://pokestats.gg/sprites/golisopod-mega |
| Mega Zeraora | 10319 | 115×103 | 108×103 | 114×103 | 108×109 | https://pokestats.gg/sprites/zeraora-mega |
| Mega Scovillain | 10320 | 80×85 | 89×79 | 80×85 | 89×79 | https://pokestats.gg/sprites/scovillain-mega |
| Mega Baxcalibur | 10325 | 123×119 | 134×122 | 123×119 | 134×122 | https://pokestats.gg/sprites/baxcalibur-mega |
| Mega Meowstic (female) | 10326 | 54×99 | 60×96 | 54×99 | 60×96 | https://pokestats.gg/sprites/meowstic-female-mega |

Sources page-level detail:
- Chimecho: https://pokestats.gg/sprites/chimecho-mega
- Absol Z: https://pokestats.gg/sprites/absol-mega-z
- Garchomp Z: https://pokestats.gg/sprites/garchomp-mega-z
- Lucario Z: https://pokestats.gg/sprites/lucario-mega-z
- Heatran: https://pokestats.gg/sprites/heatran-mega
- Darkrai: https://pokestats.gg/sprites/darkrai-mega
- Golurk: https://pokestats.gg/sprites/golurk-mega
- Meowstic male: https://pokestats.gg/sprites/meowstic-male-mega
- Meowstic female: https://pokestats.gg/sprites/meowstic-female-mega
- Golisopod: https://pokestats.gg/sprites/golisopod-mega
- Zeraora: https://pokestats.gg/sprites/zeraora-mega
- Scovillain: https://pokestats.gg/sprites/scovillain-mega
- Baxcalibur: https://pokestats.gg/sprites/baxcalibur-mega

### 10.6. Autres formes DLC contrôlées lors de la même passe

- Mega Staraptor : la page indique une animation Showdown WebP frontale seule ; dos/shiny/back shiny Showdown absents. Les quatre sprites communautaires Black/White sont des PNG fixes, pas quatre GIF animés. Page : https://pokestats.gg/sprites/staraptor-mega
- Mega Crabominable : la page consultée expose quatre sprites principaux (face, dos, shiny, shiny dos), mais n'établit pas quatre animations pixel communautaires. Page : https://pokestats.gg/sprites/crabominable-mega
- Mega Glimmora : page indexée avec quatre vues principales ; dans le Showdown consulté, les vues sont WebP et ne constituent pas quatre GIF pixel communautaires animés. Page : https://pokestats.gg/sprites/glimmora-mega
- Mega Raichu X et Mega Raichu Y : pages d'archive montrant les quatre vues principales, mais seulement une entrée Showdown frontale chacune ; aucune preuve de quatre GIF pixel communautaires. Pages : https://pokestats.gg/sprites/raichu-mega-x et https://pokestats.gg/sprites/raichu-mega-y
- Mega Magearna et Mega Magearna Original Color : l'index Magearna consulté renvoie des entrées de sprites, mais ne prouve pas la présence de quatre GIF pixel animés pour chaque forme. Page : https://pokestats.gg/sprites/magearna-mega
- Mega Tatsugiri (Curly, Droopy, Stretchy) : pages et fichiers détaillés à retrouver/contrôler ; aucun lot 4 GIF ne doit être déclaré confirmé à ce stade.

### 10.7. Bilan provisoire des formes DLC

Sur les 23 formes DLC inventoriées, 13 ont désormais une page PokeStats qui annonce explicitement quatre animations pixel communautaires Black/White : Chimecho, Absol Z, Garchomp Z, Lucario Z, Heatran, Darkrai, Golurk, Meowstic mâle, Meowstic femelle, Golisopod, Zeraora, Scovillain et Baxcalibur.

Ce bilan concerne l'existence annoncée des liens et dimensions sur les pages, pas le téléchargement effectif ni une validation des octets. Les 10 autres formes DLC restent à rechercher/contrôler. La page PokeStats et ses liens ne confèrent pas de licence générale de redistribution. Aucune copie binaire n'a été transférée au dépôt Sunset Arise pendant cet audit.


### 10.8. Contrôle final des 10 formes DLC restantes — 20 décembre 2026

Contrôle complémentaire des pages PokeStats et de leurs sections de sprites. Résultat strict : aucune des dix formes ci-dessous n'a été confirmée comme disposant d'un lot de quatre GIF pixel communautaires animés (face, dos, face shiny, dos shiny).

| Forme DLC | ID PokeAPI | Résultat du contrôle | Référence |
|---|---:|---|---|
| Mega Raichu X | 10304 | Quatre sprites principaux référencés ; une seule entrée Showdown frontale. Aucun lot de quatre GIF pixel animé confirmé. | https://pokestats.gg/sprites/raichu-mega-x |
| Mega Raichu Y | 10305 | Quatre sprites principaux référencés ; une seule entrée Showdown frontale. Aucun lot de quatre GIF pixel animé confirmé. | https://pokestats.gg/sprites/raichu-mega-y |
| Mega Staraptor | 10308 | Une animation Showdown WebP frontale signalée ; quatre sprites communautaires Black/White fixes en PNG, pas quatre GIF animés. | https://pokestats.gg/sprites/staraptor-mega |
| Mega Crabominable | 10315 | Quatre vues principales et quatre vues Showdown indiquées ; pas de preuve d'un lot de quatre GIF pixel communautaires animés. | https://pokestats.gg/sprites/crabominable-mega |
| Mega Magearna | 10317 | La page de forme et l'index Magearna montrent des ressources, mais aucun lot de quatre GIF pixel communautaires propre à cette Méga n'est établi. | https://pokestats.gg/pokemon/magearna-mega |
| Mega Magearna Original Color | 10318 | La page montre les quatre vues de modèle 3D et quatre WebP animés Legends: Z-A ; ce ne sont pas des GIF pixel art. Aucun lot pixel animé confirmé. | https://pokestats.gg/pokemon/magearna-original-mega |
| Mega Glimmora | 10321 | Quatre vues principales/Showdown référencées, sans preuve de quatre GIF pixel communautaires animés. | https://pokestats.gg/sprites/glimmora-mega |
| Mega Tatsugiri (Curly) | 10322 | La page de la forme Mega présente les ressources Legends: Z-A en modèle 3D/WebP animé ; aucun lot de quatre GIF pixel communautaires confirmé. | https://pokestats.gg/pokemon/tatsugiri-curly-mega |
| Mega Tatsugiri (Droopy) | 10323 | La page de la forme Mega présente les ressources Legends: Z-A en modèle 3D/WebP animé ; aucun lot de quatre GIF pixel communautaires confirmé. | https://pokestats.gg/pokemon/tatsugiri-droopy-mega |
| Mega Tatsugiri (Stretchy) | 10324 | Quatre vues fixes et quatre WebP animés Legends: Z-A (256×256) ; il s'agit de rendu 3D, pas de sprites pixel GIF. | https://pokestats.gg/pokemon/tatsugiri-stretchy-mega |

Pages vérifiées en complément : https://pokestats.gg/sprites/raichu-mega-x ; https://pokestats.gg/sprites/raichu-mega-y ; https://pokestats.gg/sprites/staraptor-mega ; https://pokestats.gg/sprites/glimmora-mega ; https://pokestats.gg/sprites/crabominable-mega ; https://pokestats.gg/sprites/magearna ; https://pokestats.gg/pokemon/magearna-original-mega ; https://pokestats.gg/pokemon/tatsugiri-stretchy-mega ; pages Mega Tatsugiri Curly et Droopy accessibles depuis les liens de formes du Pokédex PokeStats.

**Bilan DLC mis à jour :** les 23 formes DLC ont toutes fait l'objet d'une passe de recherche. Treize disposent d'une page qui annonce quatre GIF pixel communautaires animés ; les dix autres n'ont pas de lot de quatre GIF pixel animés confirmé dans les pages examinées. Cela ne prouve pas qu'aucune ressource communautaire alternative n'existe ailleurs.

**Transfert inchangé :** aucun de ces fichiers n'a été téléchargé ni copié dans le dépôt Sunset Arise. Les pages de référence ne constituent pas une autorisation de redistribution. La prochaine étape technique reste l'obtention effective des octets depuis une source accessible, puis la vérification des droits avant toute publication.


### 10.9. Recontrôle direct de l'arborescence complète Showdown PokeAPI — 20 décembre 2026

Nouvel audit effectué directement via l'arbre Git récursif du dépôt public PokeAPI/Sprites, sur le SHA de dossier Showdown `fd7003b1d05b68e0f632807e18aa12788378abfe`. Réponse GitHub : 6 303 entrées d'arbre, `truncated=false`. Les comptes ci-dessous sont donc issus de l'arborescence complète reçue, et non d'une page de navigation limitée à 1 000 éléments.

**Décompte des fichiers GIF :**

| Dossier | GIF |
|---|---:|
| `showdown/` — face normale | 1 476 |
| `showdown/back/` — dos normal | 1 468 |
| `showdown/shiny/` — face chromatique | 1 476 |
| `showdown/back/shiny/` — dos chromatique | 1 468 |
| **Sous-total des quatre catégories de combat** | **5 888** |
| `showdown/female/` | 102 |
| `showdown/back/female/` | 102 |
| `showdown/shiny/female/` | 102 |
| `showdown/back/shiny/female/` | 102 |
| **Total de tous les GIF de l'arborescence** | **6 296** |

Les 408 GIF des sous-dossiers `female` sont des variantes féminines séparées. Les 5 888 GIF des quatre dossiers principaux représentent des sprites animés de combat (face/dos, normal/chromatique). Il s'agit de fichiers GIF contenant des sprites animés, et non de 5 888 espèces distinctes.

**Espèces de base Gen I–IX :** comparaison avec les 1 025 espèces par défaut du fichier PokeAPI `pokemon.csv`. Les quatre catégories principales contiennent chacune 1 011 espèces sur 1 025. Les 14 absentes de chacune des quatre catégories sont : Iron Treads (990), Iron Bundle (991), Iron Hands (992), Iron Jugulis (993), Iron Moth (994), Iron Thorns (995), Iron Valiant (1006), Miraidon (1008), Iron Leaves (1010), Ogerpon (1017), Iron Boulder (1022), Iron Crown (1023), Terapagos (1024) et Pecharunt (1025).

**Formes régionales :** 60 formes régionales identifiées dans PokeAPI ; 60/60 présentes dans chacun des quatre dossiers principaux.

**Autres formes et Méga-Évolutions :**
- Formes non-Méga avec IDs 10001–10277 : 263/277 présentes en face normale et face chromatique ; 255/277 présentes en dos normal et dos chromatique.
- 14 formes non-Méga absentes des deux vues de face : Maushold famille de trois (10257), quatre formes de voyage de Koraidon (10264–10267), quatre modes de Miraidon (10268–10271), trois masques d'Ogerpon (10273–10275), Terapagos Teracristal et Stellaire (10276–10277).
- Huit autres formes ont les vues de face mais pas les vues de dos (normale ou chromatique) : Pikachu Libre (10084), Florizarre Gigamax (10195), Tortank Gigamax (10197), Gorythmic Gigamax (10209), Pyrobut Gigamax (10210), Lézargus Gigamax (10211), Shifours Poing Final Gigamax (10226), Shifours Mille Poings Gigamax (10227).
- Méga-Évolutions IDs 10278–10326 : 9/49 présentes dans chacun des quatre dossiers principaux (IDs 10278–10286). Les 40 autres ne sont pas présentes dans ces dossiers.

**Comparaison avec l'archive ZIP précédemment fournie :** l'archive PokeAPI Showdown examinée dans la conversation contient 1 000 GIF de face seulement. Elle est un sous-ensemble/instantané antérieur de la collection et ne doit pas être additionnée aux 6 296 GIF recensés dans l'arbre actuel. Les 10 GIF Méga reçus séparément de PokeStats ne sont pas inclus dans ce décompte PokeAPI.

**Limites et statut projet :** cet audit confirme la présence des fichiers et leur classement dans les dossiers, mais ne constitue pas une inspection visuelle individuelle des 6 296 animations ni une autorisation de réutilisation/redistribution. Aucun de ces GIF PokeAPI n'a été copié dans le dépôt Pokémon Sunset Arise pendant cet audit. Le dépôt Showdown reste une source externe.


### 10.10. Vérification des droits de réutilisation des sprites Showdown — 20 décembre 2026

Vérification complémentaire des mentions de licence et de provenance avant tout transfert binaire vers le dépôt Sunset Arise.

- Le dépôt PokeAPI/Sprites contient un fichier `LICENCE.txt` indiquant que les contenus d'image sont « Copyright The Pokémon Company » et que le dépôt est distribué sous CC0 1.0 Universal. Cette déclaration générale ne suffit pas à établir que PokeAPI détient les droits nécessaires pour placer sous CC0 les sprites Pokémon appartenant à The Pokémon Company, ni les œuvres communautaires intégrées.
- Le README PokeAPI décrit les GIF du dossier `other/showdown` comme des animations de combat conçues par la communauté Smogon. Il remercie également la communauté Smogon pour l'autorisation d'héberger et de servir certains sprites personnalisés de style Noir/Blanc. Cette mention de remerciement n'est pas une licence explicite et générale de redistribution pour chaque GIF du dossier Showdown.
- Le dépôt officiel `smogon/sprites` distingue explicitement le code (MIT) des images. Son README indique que les sprites sont la propriété de Nintendo / Game Freak / The Pokémon Company et que la licence des sprites communautaires reste à déterminer ; il demande de contacter Smogon avant de les utiliser.
- La FAQ Smogon indique que les artistes conservent leurs droits sur leurs œuvres et peuvent généralement réutiliser leurs contributions ailleurs. Cela ne remplace toutefois pas l'autorisation des titulaires des droits Pokémon sous-jacents et ne permet pas d'identifier les droits individuels attachés à chacun des GIF Showdown.

**Conclusion opérationnelle : transfert suspendu.** Les mentions de licence consultées sont insuffisantes et potentiellement contradictoires pour autoriser une copie publique des 6 296 GIF dans Sunset Arise. Ne pas déclencher de workflow de copie et ne pas intégrer ces fichiers au dépôt tant qu'une autorisation claire couvrant les sprites concernés et leur redistribution n'a pas été obtenue auprès des ayants droit pertinents. La disponibilité publique des fichiers et la possibilité technique de les télécharger ne valent pas autorisation juridique.

**Prochaine action recommandée :** demander une clarification écrite à Smogon sur la portée exacte de son autorisation accordée à PokeAPI, les catégories de GIF Showdown concernées, les conditions d'utilisation dans un fangame et la possibilité de redistribution dans un dépôt GitHub public. Pour les éléments qui restent des sprites officiels Pokémon, une autorisation de leurs ayants droit peut également être nécessaire. En parallèle, privilégier des sprites originaux commandés ou créés pour Sunset Arise, avec cession/licence écrite explicite.

Références vérifiées le 20 décembre 2026 :
- PokeAPI Sprites — licence : https://github.com/PokeAPI/sprites/blob/master/LICENCE.txt
- PokeAPI Sprites — README et provenance Showdown : https://github.com/PokeAPI/sprites/blob/master/README.md
- Smogon Sprites — déclaration de licence des images : https://github.com/smogon/sprites
- FAQ Smogon — droits des artistes : https://www.smogon.com/smeargle/infoandfaq/approved

**État du transfert :** aucun GIF n'a été transféré ; aucun workflow de transfert n'a été ajouté ou lancé. La préparation technique reste possible après clarification des droits.


### 10.11. Premier audit des objets, badges de types et interface du sac — 20 décembre 2026

Cette passe ouvre l'inventaire des objets et l'étude de l'interface. Elle constitue un relevé de ressources et une proposition de périmètre ; elle ne lance ni programmation, ni intégration d'images, ni prototype.

#### A. Catalogue d'objets — base PokéSprite

Le dépôt public PokéSprite (msikma/pokesprite) annonce des sprites d'objets d'inventaire de générations III à VIII, en 32×32 pixels, avec une variante avec contour blanc inspirée de Sword/Shield et une variante sans contour. Les fichiers sont classés par catégories et accompagnés de données de correspondance entre fichiers et identifiants d'objets. Les données annexes distinguent les sprites non reliés à un identifiant (souvent doublons/anciens fichiers) et les sprites legacy. Source : https://github.com/msikma/pokesprite (README).

Un relevé antérieur du fichier item-map.json a compté 904 identifiants d'objets reliés à des sprites. Répartition constatée dans ce relevé :

| Catégorie | Nombre |
|---|---:|
| Objets clés | 178 |
| Objets tenus | 103 |
| Baies | 73 |
| Soins / médecine | 53 |
| Méga-Gemmes | 47 |
| Objets d'évolution | 39 |
| Poké Balls | 38 |
| Cristaux Z | 35 |
| Autres objets | 29 |
| Ingrédients de curry | 25 |
| Objets de valeur | 23 |
| Mints / aromates de nature | 21 |
| Gemmes | 18 |
| Bonbons AV | 18 |
| TR | 18 |
| Plaques | 17 |
| Mémoires | 17 |
| Fossiles | 15 |
| CT | 15 |
| Lettres | 12 |
| Cadeaux partenaire | 12 |
| Objets Roto | 10 |
| Bonbons Pokémon | 10 |
| Objets de combat | 9 |
| Encens | 9 |
| Paillis | 8 |
| Stockage | 8 |
| Objets EV | 7 |
| Noigrumes | 7 |
| Pétales | 7 |
| Flûtes | 5 |
| Foulards | 5 |
| Bonbons Exp. | 5 |
| Tessons | 4 |
| CS | 4 |

Important : ces 904 entrées sont une base de fichiers/IDs, pas le nombre d'objets qui seront nécessairement retenus dans Sunset Arise. La collection déclarée couvre Gen III–VIII, pas une couverture exhaustive Gen I–IX. Les doublons, objets supprimés, objets propres à des épisodes et variantes de présentation devront être dédupliqués et décidés. Les objets Gen I–II, les objets Gen IX et les éventuels objets propres aux jeux récents restent à vérifier/compléter.

**Alerte droits :** le README PokéSprite précise que les images sont © Nintendo/Creatures Inc./GAME FREAK Inc. ; la licence MIT ne couvre que le code et les autres éléments non-image. Le fait que les images soient téléchargeables ou le code MIT ne donne donc pas une licence de redistribution des sprites Pokémon. Source : https://github.com/msikma/pokesprite (README, section License).

#### B. Périmètre fonctionnel proposé pour le sac Sunset Arise

Le catalogue maître devra conserver au minimum, pour chaque objet : identifiant interne, nom français, nom anglais de référence, catégorie, génération d'introduction, description, empilable ou non, quantité maximale, prix d'achat/vente si applicable, mode d'obtention, utilisable hors combat/en combat, objet tenu ou non, conditions/effets, formes ou variantes, fichier visuel, dimensions, format, provenance et statut des droits.

Catégories fonctionnelles à inventorier :
- Poké Balls et variantes de capture ;
- soins, potions, antidotes, remèdes de statut et rappels ;
- baies, nourriture et ingrédients ;
- objets d'évolution, pierres, objets tenus et Méga-Gemmes ;
- objets de combat et objets de soin utilisables en combat ;
- CT/CS et autres supports d'apprentissage ;
- objets clés, objets de quête et objets de scénario ;
- fossiles, trésors, objets de vente et monnaies ;
- objets de collection, lettres, accessoires et objets contextuels ;
- objets de génération récente à décider (Cristaux Z, Dynamax, Téracristal, etc.).

Cette liste est un périmètre de recherche, pas une décision de rendre tous ces systèmes disponibles dans le jeu. Les mécaniques correspondantes devront être validées séparément.

#### C. Badges de types — référence HD Sword/Shield

Le dépôt PokeAPI/Sprites répertorie des badges de types avec nom et des symboles séparés. Les images Sword/Shield sont en PNG 200×44 pour les badges avec nom et 60×60 pour les symboles. Scarlet/Violet utilise 200×40 et 60×60. À titre de comparaison, les badges HGSS sont 48×16. Source : https://github.com/PokeAPI/sprites/blob/master/README.md ; navigateur : https://pokeapi.co/sprites.

**Orientation recommandée :** prendre les proportions, la lisibilité et la qualité d'affichage des badges Sword/Shield comme référence visuelle HD, puis créer une version originale adaptée à la palette pixel art de Sunset Arise. Prévoir pour les 18 types :
- badge horizontal avec nom français ;
- symbole seul pour les petites surfaces ;
- versions normales et compactes ;
- états lisibles sur fond clair et fond sombre ;
- source haute résolution et export pixel art à l'échelle réelle, sans flou de redimensionnement.

Les PNG PokeAPI sont des références d'étude et non des fichiers dont les droits de réutilisation ont été établis pour ce projet. Ne pas les copier dans le dépôt public sans autorisation appropriée.

#### D. Interface du sac — direction visuelle

La direction proposée combine :
- structure et lisibilité modernes inspirées du sac de Sword/Shield (Galar) : onglets/pochettes, liste d'objets, icône, nom, quantité, description et panneau d'aide ;
- rendu entièrement pixel art, avec contours nets, palettes limitées, ombres en aplats et mise à l'échelle sans interpolation ;
- cohérence avec l'univers général HGSS : perspective et langage visuel DS, sans transformer tout le jeu en interface 3D ;
- adaptation prioritaire aux écrans mobiles, puis aux formats navigateur plus larges.

Éléments d'interface à inventorier/redessiner : cadre principal, onglets de pochettes, liste et surbrillance de sélection, icône d'objet, compteur de quantité, panneau de description, curseur, flèches de défilement, boutons d'action, fenêtre de confirmation, menu d'utilisation/déplacement/tri, états désactivés et transitions.

Pochettes candidates à confirmer : Objets, Médicaments, Poké Balls, Baies/Nourriture, CT/CS, Trésors, Objets de combat et Objets clés. Leur nombre et leurs intitulés définitifs dépendront des mécaniques retenues.

#### E. Kits d'interface pixel art examinés

- Tavare Studio — Pokémon Style UI Kit : pack pixel art 32×32/64×64 avec panneaux, boutons, contrôles, dialogues et éléments d'inventaire. La page annonce une licence permettant l'utilisation et l'adaptation, y compris commerciale, mais interdit la revente ou redistribution du pack brut. Il s'agit d'une inspiration et d'un candidat à évaluer, pas d'une interface Galar prête à intégrer. https://tavare-studio.itch.io/pokemon-style-ui-kit
- Gabriel Game Assets — Pixel UI / Game Interface Pack : 38 éléments 64×64 en PNG, notamment slots d'inventaire, panneaux, boutons, curseurs et icônes. La page décrit le contenu mais ne fournit pas, dans le relevé actuel, de licence suffisamment claire pour autoriser l'intégration commerciale. Ne pas intégrer avant clarification. https://gabriel-game-assets.itch.io/pixel-ui-game-interface-pack
- Ishihara Asset Forge — Pixel RPG UI Kit : 360 éléments d'interface en six thèmes, 39 icônes d'objets 16×16, atlas et données JSON ; la page autorise l'usage commercial/non commercial dans des jeux et interdit la redistribution des fichiers comme pack d'assets. Candidat générique à évaluer, non spécifique à Pokémon/Galar. https://ishiharaworks.itch.io/pixel-rpg-ui-kit
- Vincent Nguyen — 2D RPG UI & Inventory Starter Pack : éléments originaux, icônes et interface d'inventaire en 32×32, 64×64 et 128×128 ; la page autorise l'utilisation dans des projets personnels et commerciaux, avec interdiction de redistribuer les fichiers d'assets isolément. Candidat générique à comparer. https://vincentnguyen1212.itch.io/2d-rpg-ui-inventory-starter-pack

Aucun de ces packs n'a été acheté, téléchargé, extrait ou intégré pendant cette passe. Les licences doivent être relues sur la page et dans les fichiers livrés avant toute utilisation effective. Un pack acheté peut éventuellement être utilisé dans le jeu selon ses conditions, mais ses fichiers bruts ne doivent pas être ajoutés au dépôt public si la licence interdit leur redistribution.

#### F. Décisions provisoires et prochaines vérifications

1. Garder PokéSprite comme index de référence pour les objets Gen III–VIII, sans considérer ses images comme libres de droits.
2. Compléter la couverture Gen I–II et Gen IX, dédupliquer les objets et établir la liste réellement retenue dans Sunset Arise.
3. Comparer les icônes 32×32 à des rendus plus grands ; déterminer si une création originale HD/pixel art est nécessaire pour la lisibilité sur mobile.
4. Étudier les 18 badges Sword/Shield comme référence de taille et de structure, mais produire des badges originaux.
5. Faire une planche de comparaison de kits UI après obtention/licence des ressources, puis définir le sac final sans programmer.
6. Garder le style HGSS pour le monde et la direction générale ; utiliser Galar comme inspiration de structure et de lisibilité pour le sac et les éléments d'interface.

**Statut :** inventaire initial documenté ; aucun asset téléchargé ou intégré ; aucune interface créée ; aucun développement commencé.

### 10.12. Sprites Pokémon overworld — GameDataPacks Gen 9

**Statut : importation effectuée et inventaire du dépôt vérifié ; intégration dans un moteur non commencée.**

- Source : [PokémonWorkshop/GameDataPacks](https://github.com/PokemonWorkshop/GameDataPacks), dossier `Gen 9/scarlet-violet/graphics/characters/`.
- Commit source épinglé : `1fe96a463dad95e78eabad24601d4fdac7f8de08`.
- Destination : `assets/pokemon/overworld/gamedatapacks/gen9/scarlet-violet/characters/`.
- Workflow : [Import authorized Gen 9 overworld Pokémon sprites](https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/50623635697), terminé avec succès.
- Commit d'import connu : `78d34a51cf6599bd1f9f932238f592ba77551e35`.
- Total vérifié dans l'arbre Git du dépôt : **2 726 fichiers PNG**.

Répartition par conventions de nommage vérifiées :
| Catégorie | Fichiers |
|---|---:|
| Sprites de base (`NNNN.png`) | 1 025 |
| Variantes shiny (`NNNNs.png`) | 1 025 |
| Formes supplémentaires (`NNNN_XX.png`) | 315 |
| Formes supplémentaires shiny (`NNNNs_XX.png`) | 323 |
| Variantes femelles (`NNNNf.png`) | 15 |
| Variantes femelles shiny (`NNNNsf.png`) | 15 |
| Ombres | 2 |
| Variantes femelles shiny numérotées (Pikachu, `0025sf_03.png` à `0025sf_08.png`) | 6 |
| **Total** | **2 726** |

Les six fichiers `0025sf_03.png` à `0025sf_08.png` sont des entrées supplémentaires de la famille Pikachu femelle shiny ; elles ne doivent pas être perdues lors de la normalisation des noms ou de la génération d'un index. Le total des catégories est maintenant réconcilié avec les 2 726 PNG.

**Contrôle technique partiel :**
- Les fichiers PNG représentatifs vérifiés par lecture de leur en-tête (sprites de base, shiny, femelle et une variante femelle shiny numérotée) mesurent **128 × 128 pixels**.
- Le pack est décrit comme une grille 4 × 4, soit des cellules de 32 × 32 pixels si la grille est uniforme. Cette hypothèse doit être confirmée visuellement sur des espèces de tailles différentes avant de figer le découpage.
- Les images sont des spritesheets statiques, pas des GIF animés. L'ordre exact des directions, des poses et des frames, les éventuelles frames immobiles, ainsi que les cas particuliers (vol, nage, formes et Pokémon de tailles atypiques) restent à documenter.
- Le dépôt source et le README amont sont conservés dans `docs/third-party/gamedatapacks-gen9/`. Les crédits des artistes et contributeurs de compilation/traitement y sont maintenus. L'autorisation de redistribution, modification/conversion et usage navigateur/Android est celle déclarée par le propriétaire du projet ; elle ne constitue pas une approbation de Nintendo ou de The Pokémon Company.

**Prochaine étape technique :** établir un index exploitable reliant chaque nom de fichier à son espèce/forme/variante, puis examiner visuellement les spritesheets et relever leur séquençage. Ne pas coder l'animation ou les followers avant cette vérification.

#### 10.12.1. Examen visuel initial des spritesheets

Quatre spritesheets représentatives ont été récupérées depuis le dépôt public et affichées pour contrôle : Bulbizarre (`0001.png`), Pikachu (`0025.png`), une variante femelle shiny de Pikachu (`0025sf_03.png`) et Dracaufeu (`0006.png`). Une autre espèce tardive, Terapagos (`1025.png`), a également été contrôlée visuellement.

Constats confirmés sur cet échantillon :
- Chaque fichier examiné est une image PNG de **128 × 128 pixels**.
- Les images montrent une grille régulière de **4 colonnes × 4 rangées** ; à cette résolution, chaque cellule de la grille mesure 32 × 32 pixels.
- Les rangées présentent des orientations/poses distinctes et les colonnes semblent regrouper les frames d'une séquence. Il s'agit d'une observation visuelle, pas encore d'une table de correspondance directionnelle validée.
- Les variantes femelles/shiny suivent le même format de spritesheet sur les exemples examinés.
- Certaines cellules peuvent contenir des poses très proches ou répétées ; il faudra mesurer les différences frame par frame avant de définir la cadence et les frames d'animation.

**Ce qui n'est pas encore validé :** correspondance exacte rangée → direction (bas/haut/gauche/droite), ordre de lecture des frames, frame d'attente, nombre de frames réellement animées, gestion des transparences/ombres, comportement des espèces volantes ou aquatiques, et cohérence de toutes les 2 726 images. Ne pas coder un contrôleur d'animation sur la seule base de cet échantillon.

#### 10.12.2. Comparaison élargie des spritesheets

Un second échantillon de neuf espèces a été récupéré depuis le dépôt et affiché : Salamèche (0004), Carapuce (0007), Rattata (0019), Léviator (0130), Ptéra (0142), Ronflex (0143), Ho-Oh (0250), Larméléon (0816) et Terapagos (1025).

Constats supplémentaires sur ces neuf fichiers :
- Les neuf images présentent elles aussi une grille apparente de 4 colonnes × 4 rangées au format 128 × 128 pixels. La structure 4 × 4 est donc observée sur un échantillon plus varié, comprenant des silhouettes terrestres, aquatiques et volantes ; elle n'est toutefois pas encore certifiée pour chaque fichier du pack.
- Les rangées successives montrent des vues/poses nettement différentes. Cette organisation paraît stable entre plusieurs morphologies, mais les captures affichées ne suffisent pas à attribuer avec certitude chaque rangée à une direction cardinale.
- Les quatre colonnes ne sont pas nécessairement quatre dessins tous différents : plusieurs cellules paraissent répétées ou très proches selon l'espèce et la rangée. Il faut distinguer les duplications exactes des changements subtils de pixels avant de définir une animation.
- Les espèces volantes (Ptéra, Ho-Oh) et aquatiques (Léviator) conservent la même organisation générale apparente. Cela ne prouve pas que le pack fournisse des états de vol/nage séparés ni que ces états soient déclenchés par un contrôleur commun.
- Les espèces de grande silhouette et les petites espèces restent contenues dans les cellules apparentes de 32 × 32 ; l'alignement du point d'ancrage et la position au sol doivent encore être mesurés.

**Conclusion de cette passe :** la grille 4 × 4 est fortement corroborée par douze exemples visuels au total (les cinq du contrôle initial et les neuf de cette comparaison, avec Terapagos présent dans les deux échantillons, soit treize contrôles d'affichage, douze espèces et treize fichiers distincts). L'organisation en quatre vues et quatre colonnes de frames est une hypothèse de travail plausible, pas une spécification d'animation validée. Aucune correspondance directionnelle ni cadence ne doit encore être codée.

**Étape suivante recommandée :** effectuer une comparaison déterministe des pixels des 16 cellules sur un échantillon plus large, relever les cellules strictement identiques et les différences, puis confronter les orientations à des repères visuels fiables. Ensuite seulement, produire une spécification de découpage et d'animation, avec une liste explicite des exceptions.


### 10.13. Personnages humains overworld — jeux Pokémon Nintendo DS

**Périmètre confirmé :** sprites humains au format Nintendo DS, et non Game Boy/Game Boy Color. Les références prioritaires sont HeartGold/SoulSilver (HGSS) et Noir/Blanc (BW), puis Noir 2/Blanc 2 (B2W2), Diamant/Perle/Platine (DPPt) et les autres jeux Pokémon DS pertinents. Conserver les styles natifs distincts : ne pas convertir automatiquement les personnages BW au style Gen 4, ni mélanger les proportions HGSS et BW.

**Catégories à couvrir :**
- protagonistes masculins et féminins, tenues/variantes et animations de déplacement ;
- rivaux, amis, famille et personnages de scénario ;
- PNJ ordinaires et personnages de services ;
- classes de dresseurs et leurs variantes ;
- champions d'arène, Conseil 4, maîtres et personnages de Ligue ;
- professeurs, antagonistes, équipes criminelles et personnages spéciaux ;
- animations particulières : marche/course, vélo, surf, pêche, interactions, poses de scénario et animations propres à certains personnages.

#### 10.13.1. Sources et collections repérées

| Ressource | Couverture/format annoncé | Droits et décision |
|---|---|---|
| [ALL Official Gen 4 Overworld Sprites — VanillaSunshine](https://www.eeveeexpo.com/resources/404/) | Collection quasi complète des personnages overworld HGSS et DPPt : héros HGSS avec course/vélo/pêche/surf, dresseurs, PNJ, champions et Conseil 4 ; sprites alignés pour RMXP. | **Autorisation orale rapportée par l'utilisateur le 20 décembre 2026 via appel Discord** : téléchargement, extraction, modification, conversion, redimensionnement, renommage, réorganisation, intégration au jeu et republication dans le dépôt GitHub public ; utilisation dans un jeu de fan non lucratif et gratuit, navigateur/Android. Crédit obligatoire aux artistes/contributeurs. La page d'origine interdit la redistribution ; conserver la trace de l'autorisation individuelle et respecter ses limites. Crédits cités : Neo-Spriteman, VanillaSunshine, PurpleZaffre & Maicerochico, AtomicReactor. **Aucune autorisation commerciale n'a été demandée ni accordée.** |
| [ULTIMATE Gen 4 Overworlds Pack — PurpleZaffre](https://www.eeveeexpo.com/resources/609/) | Annonce plus de 200 overworlds humains DPPt/HGSS, animations des protagonistes et autres ressources. | **Autorisation orale rapportée par l'utilisateur le 20 décembre 2026 via appel Discord** pour téléchargement, extraction, modification, conversion, redimensionnement, renommage, réorganisation, intégration et republication publique dans le cadre du jeu de fan gratuit et non lucratif, avec crédit obligatoire. La page d'origine interdit la redistribution ; conserver la trace de l'autorisation individuelle et respecter ses limites. **Aucune autorisation commerciale n'a été demandée ni accordée.** |
| [Gen 5 Characters in Gen 4 OW Style — DiegoWT](https://www.eeveeexpo.com/resources/370/) | Annonce tous les personnages overworld BW/BW2 redessinés au style Gen 4, quatre directions et animations spéciales ; deux organisations de fichiers. | Utile pour inventorier la couverture BW/B2W2, mais ce n'est pas le style natif BW demandé. Ne pas considérer la redistribution autorisée sans vérification des conditions et des droits de chaque contribution. |
| [ULTIMATE Gen 5 Overworlds Pack — PurpleZaffre](https://www.eeveeexpo.com/resources/619/) | Collection native BW et B2W2 annoncée comme couvrant presque 200 personnages humains overworld ; sprites extraits, compilés et alignés pour RMXP. | C'est la meilleure correspondance de couverture et de style natif Gen 5 trouvée. **Autorisation orale rapportée par l'utilisateur le 20 décembre 2026 via appel Discord** pour téléchargement, extraction, modification, conversion, redimensionnement, renommage, réorganisation, intégration et republication publique dans le cadre du jeu de fan gratuit et non lucratif. Crédit obligatoire à PurpleZaffre. La page d'origine interdit la redistribution ; conserver la trace de l'autorisation individuelle et respecter ses limites. **Aucune autorisation commerciale n'a été demandée ni accordée.** |
| [Gen 4-5 Beta Overworlds & Assets — PurpleZaffre](https://www.eeveeexpo.com/resources/1586/) | Ajoute des overworlds inédits provenant des versions bêta de Platinum, HGSS, BW et B2W2 ; les mises à jour annoncent notamment 66 overworlds bêta BW supplémentaires. | La page interdit explicitement la redistribution. Référence de recherche uniquement ; les assets bêta ne doivent pas être importés ni republiés sans autorisation adaptée. Crédit : PurpleZaffre. |
| [Project Octagram — Mahian23](https://www.pokecommunity.com/threads/project-octagram-a-gen-4-overworld-style-open-source-public-spriting-project-aiming-to-be-the-biggest-spriting-project-for-gen-4.529889/) | Projet collaboratif de sprites de dresseurs au style DPPt ; l'auteur annonce 12 spritesheets personnelles, dont plongée, surf, vélo et animations spéciales. | L'auteur indique que ses sprites peuvent être utilisés et modifiés librement, crédit apprécié. Pour éviter d'étendre cette permission aux contributions d'autres artistes, limiter toute éventuelle réutilisation aux 12 spritesheets explicitement déclarées comme créées par Mahian23, après inspection de l'archive et vérification de leur provenance. |
| [Taiga's Trainer Collection (Other)](https://www.eeveeexpo.com/resources/1057/) | Collection de classes de dresseurs issues de plusieurs générations, dont un Burglar HGSS, plus classes personnalisées. | Compilation avec contributions de Taiga, DiegoWT, Neo-Spriteman, Vanilla Sunshine, AtomicReactor, PizzaSun et Tebited. Pas de licence générale de redistribution identifiée dans la page consultée ; droits à clarifier auteur par auteur. Complément éventuel, pas une base DS complète. |
| [DS Pokémon Hacking — Sprite Locations (BW)](https://ds-pokemon-hacking.github.io/docs/generation-v/resources/sprite_locations/bw-sprite_locations/) et [B2W2](https://ds-pokemon-hacking.github.io/docs/generation-v/resources/sprite_locations/b2w2-sprite_locations/) | Documentation technique des emplacements des sprites dans les jeux DS. Pour BW, protagonistes masculins/féminins et animations (marche/course, vélo, surf, objet trouvé, sauvegarde, Pokémon Center, Poké Ball, équilibre, pêche) ; entrées correspondantes documentées pour B2W2. | Référence technique d'extraction et de couverture, pas une licence d'utilisation des graphismes Nintendo. Les sprites extraits des jeux ne doivent pas être republiés dans le dépôt sans droits appropriés. |

#### 10.13.2. Constat et stratégie

- **HGSS/DPPt :** une base de couverture très large existe déjà sous forme de collections communautaires. L'utilisateur rapporte avoir obtenu oralement de PurpleZaffre et VanillaSunshine les autorisations nécessaires pour télécharger, extraire, modifier, intégrer au jeu et republier leurs collections Gen 4 dans le dépôt public, avec crédits obligatoires. Les restrictions affichées sur les pages d'origine doivent être lues avec les permissions individuelles rapportées ; conserver les traces des appels et toute confirmation écrite disponible.
- **BW/B2W2 :** DiegoWT propose une couverture annoncée complète, mais redessinée en style Gen 4. Elle peut aider à établir la liste des personnages manquants, mais ne remplace pas les sprites natifs de la cinquième génération.
- **Style natif BW :** le pack ULTIMATE Gen 5 de PurpleZaffre couvre BW/B2W2 dans le style natif. L'utilisateur rapporte avoir obtenu oralement de PurpleZaffre l'autorisation de téléchargement, extraction, modification, intégration au jeu et republication publique, avec crédit obligatoire.
- **Project Octagram :** meilleure piste actuelle pour une petite sélection d'assets Gen 4 explicitement annoncés comme utilisables et modifiables par leur créateur. La couverture est limitée à 12 spritesheets personnelles annoncées ; inspection des fichiers et attribution précise à Mahian23 nécessaires avant intégration.
- **Extraction des jeux DS :** la documentation de DS Pokémon Hacking décrit les emplacements et animations. Elle peut servir à établir un inventaire technique et à vérifier les besoins, mais n'accorde aucun droit sur les graphismes officiels.
- **À la date de cette mise à jour, aucune archive humaine n'a encore été téléchargée, importée ou publiée dans le dépôt.** L'utilisateur rapporte avoir obtenu oralement les autorisations de PurpleZaffre (packs Gen 4 et Gen 5) et VanillaSunshine (collection Gen 4).

#### 10.13.3. Prochaines étapes

1. Examiner le ZIP de Project Octagram et identifier précisément les 12 spritesheets attribuées à Mahian23, leur dimensions, directions, frames et animations.
2. Établir deux inventaires séparés : HGSS/DPPt et BW/B2W2, en utilisant les listes de personnages des jeux et les collections communautaires comme références croisées.
3. Chercher une source native BW/B2W2 dont l'auteur autorise explicitement l'utilisation, la modification et la republication dans un dépôt public.
4. Préparer l'import des packs Gen 4 et Gen 5 autorisés, après téléchargement et inspection des archives, vérification des fichiers et inventaire des contributeurs.
5. Conserver les éléments disponibles relatifs aux autorisations orales et, si possible, obtenir une confirmation écrite récapitulative ; respecter strictement l'usage gratuit et non lucratif ainsi que les crédits obligatoires.

**Statut :** périmètre DS confirmé ; les trois collections Gen 4/Gen 5 autorisées selon le compte rendu oral de l'utilisateur ont été importées dans le dépôt le 20 décembre 2026, soit 1 067 fichiers. L'audit technique préliminaire est consigné en section 10.13.5 et dans `docs/third-party/ds-human-overworlds/TECHNICAL_AUDIT.md`. Projet de fan gratuit et non lucratif uniquement ; aucun droit d'exploitation commerciale n'a été demandé ni accordé.


#### 10.13.4. Autorisations rapportées par l'utilisateur

Le 20 décembre 2026, l'utilisateur a indiqué avoir parlé directement sur Discord avec **PurpleZaffre** et **VanillaSunshine** et avoir obtenu leur accord oral pour les ressources suivantes :
- **PurpleZaffre** : [ULTIMATE Gen 4 Overworlds Pack](https://www.eeveeexpo.com/resources/609/) et [ULTIMATE Gen 5 Overworlds Pack](https://www.eeveeexpo.com/resources/619/).
- **VanillaSunshine** : [ALL Official Gen 4 Overworld Sprites](https://www.eeveeexpo.com/resources/404/).

Selon le compte rendu de l'utilisateur, les deux auteurs autorisent :
1. le téléchargement et l'extraction des packs ;
2. la modification, conversion, redimensionnement, renommage et réorganisation des fichiers ;
3. l'intégration des sprites dans Pokémon Sunset Arise ;
4. la publication des fichiers, modifiés ou non, dans le dépôt GitHub public du projet ;
5. l'utilisation dans le jeu distribué sur navigateur et Android ;
6. l'attribution et le crédit des auteurs/contributeurs, qui sont obligatoires.

**Limite d'utilisation :** le projet est un jeu de fan gratuit et non lucratif. L'utilisateur précise ne pas avoir demandé d'autorisation commerciale, car il ne prévoit pas de faire payer le jeu. **Aucune utilisation commerciale n'est donc couverte par les autorisations rapportées.** Ne pas monétiser les packs ni le jeu sur la base de ces accords.

**Nature de l'information :** il s'agit d'autorisations orales rapportées par l'utilisateur après ses appels Discord, et non d'une vérification indépendante par ChatGPT. Les pages des ressources comportent toujours des mentions générales interdisant la redistribution ; les accords individuels rapportés doivent être conservés avec leurs éventuelles limites. Garder les enregistrements/transcriptions et métadonnées des échanges uniquement dans le respect des règles applicables et du consentement des interlocuteurs. Si possible, obtenir une courte confirmation écrite récapitulant le périmètre convenu.

**Crédits :** préserver les crédits et la provenance de chaque pack et de chaque artiste/contributeur mentionné dans les fichiers ou pages d'origine. Ne pas réduire les crédits au seul nom du compilateur lorsque les artistes sources sont identifiés.

**Statut au 20 décembre 2026 :** autorisations orales rapportées comme obtenues pour les trois collections ci-dessus ; les trois archives ont été importées dans le dépôt le 20 décembre 2026 (1 067 fichiers extraits au total). Les fichiers sources et crédits sont conservés séparément. Un audit visuel préliminaire a confirmé des spritesheets 4 × 4 sur plusieurs exemples, mais le mapping exact des directions/frames et l'intégration moteur restent à valider.


## 11. Spécification d'exploration et audit de complétude des systèmes généraux

Mise à jour documentaire : 21 décembre 2026.

- Spécification fonctionnelle des mécaniques d'exploration et hors combat publiée : [EXPLORATION_AND_OVERWORLD_SYSTEMS_SPECIFICATION.md](EXPLORATION_AND_OVERWORLD_SYSTEMS_SPECIFICATION.md). Elle formalise la référence Noir 2 / Blanc 2, le cycle jour/nuit fondé sur le temps de jeu, les six météos du monde, les comportements des Pokémon visibles, les interactions hors combat, l'économie, les quêtes et les déplacements régionaux.
- Audit consolidé des lacunes générales publié : [GENERAL_SYSTEMS_DOCUMENTATION_COMPLETENESS_AUDIT.md](GENERAL_SYSTEMS_DOCUMENTATION_COMPLETENESS_AUDIT.md). Il distingue les règles déjà documentées, les contenus dépendant du scénario/Pokédex régional, les réserves de provenance des ressources et les validations dépendant du futur moteur.
- Les décisions générales hors combat documentables sans scénario sont désormais formalisées. Les lieux, cartes, personnages, dialogues, quêtes concrètes, rencontres, événements, prix et autres données spécifiques restent à extraire du scénario et du Pokédex régional du propriétaire ; aucun contenu n'a été inventé.
- L'audit B1–B8 a été corrigé pour ne plus présenter le Multi Exp de Sunset Arise comme un objet tenu. La règle courante est celle de B4 : objet rare commun activable/désactivable depuis le sac.
- Aucun moteur n'est adopté, aucun prototype n'est commencé et aucune mécanique n'est déclarée implémentée ou testée. La phase actuelle reste documentaire et préparatoire.
