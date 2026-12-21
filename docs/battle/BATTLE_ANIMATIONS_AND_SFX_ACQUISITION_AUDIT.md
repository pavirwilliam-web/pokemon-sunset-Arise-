# Audit des animations de combat et des bruitages — Pokémon Sunset Arise

**Date :** 21 décembre 2026  
**État :** critères corrigés ; premières sources publiques recherchées et classées. Aucun nouvel asset tiers n'est encore importé.

## 1. Critères de référence validés

Les animations visuelles et les bruitages d'attaques suivent deux règles différentes.

### Animations visuelles des attaques
- Objectif : couvrir les attaques des générations 1 à 9.
- Priorité aux animations issues des jeux Pokémon ou fidèlement adaptées en pixel art / style DS, y compris lorsqu'une animation d'une génération récente a été recréée dans ce style.
- Si aucune adaptation pixel art convenable n'existe pour une attaque, utiliser comme référence l'animation des jeux jusqu'à la génération 5.
- Ne pas substituer automatiquement une animation 3D récente à une animation pixel art recherchée.
- Cataloguer par ID d'attaque, avec variantes et exceptions, et non par espèce.

### Bruitages propres aux attaques
- Référence sonore : génération 9 (Écarlate/Violet).
- Chercher un son distinct pour chaque attaque lorsque le jeu en possède un ; consigner les sons partagés, absents ou contextuels.
- Les bruitages des générations 1 à 7 trouvés dans des packs communautaires sont des références secondaires, pas le choix final demandé.

### Sac et navigation
- Référence demandée : génération 8 (Pokémon Épée/Bouclier).
- Cela concerne ouverture/fermeture du sac, navigation, déplacement du curseur, changement de poche/catégorie ou d'objet, sélection, validation, annulation et transitions.
- Les sons Gen8 doivent être identifiés dans les banques d'effets d'interface du jeu, et non remplacés par des sons Gen9 ou par un pack générique non vérifié.

## 2. Ressources déjà présentes dans le dépôt

Le dépôt contient :
- les données Gen9 des attaques, capacités, objets et effets dans `data/battle/gen9_battle_database.json` ;
- les comportements de combat documentés et les sources de simulation Pokémon Showdown épinglées ;
- six bruitages génériques de combat sous `assets/audio/sfx/` ;
- trois cues originaux : découverte shiny, super efficace et coup critique ;
- les cris Pokémon Gen1–9 sous `assets/audio/pokemon-cries/pokeapi/`.

Cela ne constitue pas une bibliothèque d'animations visuelles par attaque ni de sons Gen9 individuels. Les sprites animés de Pokémon ne sont pas des animations d'attaques.

## 3. Sources publiques trouvées — couverture et statut

| Source publique | Ce qu'elle contient / annonce | Utilité et limites |
|---|---|---|
| [Gen 8 Move Animation Project (PokeCommunity)](https://www.pokecommunity.com/threads/gen-8-move-animation-project-discontinued.446303/) | Animations personnalisées de tous les mouvements normaux Gen1–8 annoncées ; base issue de Pokémon Reborn, complétée par la communauté. | Piste centrale pour les animations style Essentials/pixel art. Projet arrêté et prévu pour Essentials v18.1 ; vérifier chaque animation et les dépendances. Ne contient pas les Max Moves ni les Z-Moves dans le format attendu par ZUD. |
| [Gen 9 Move Animation Project (Eevee Expo)](https://www.eeveeexpo.com/resources/1480/) | Successeur du projet Gen8 ; animations regroupées par génération et corrections de compatibilité Essentials v20.1/v21.1. | Piste pour les attaques Gen1–9 en style rétro, mais projet déclaré incomplet. À comparer au pack V22 plus récent. |
| [Essentials V22 Gen 9 Move Animations Pack](https://eeveeexpo.com/resources/2048/) et [dépôt GitHub HazyCrazy](https://github.com/HazyCrazy/Essen-V22-Gen9-Animation-Pack) | Projet collaboratif lancé en novembre 2026 visant plus de 900 animations d'attaques ; la page indique 91 animations incluses dans Essentials V22 de base et 22 animations communes/états/objets/météo déjà incluses sur environ 50+. Le pack vise aussi les Z-Moves, Dynamax et autres gimmicks. | Piste actuelle à examiner en priorité pour les trous Gen1–9. Le projet est explicitement en cours ; la page estime une fin entre fin 2027 et début 2029 selon le nombre de contributeurs. Les fichiers incluent PBS, graphiques et parfois audio, mais le format Essentials n'est pas directement celui du moteur Sunset Arise. |
| [EBDX Renovation v21.1](https://www.eeveeexpo.com/resources/1831/) | Animations de mouvements et animations communes, animations Ball Burst pour Balls récentes, overlay de changements de stats et sprites animés Gen1–9. | Source utile pour effets communs, Ball, statistiques et architecture d'animation. Le projet est une base Essentials/EBDX, pas un pack prêt à brancher sur notre moteur. |
| [Poké Ball sprites en style Gen4](https://www.pokecommunity.com/threads/all-pokeball-sprites-in-gen4-style.425316/) | Spritesheets annoncées avec lancer, aspiration, secousses, rupture/échec et capture réussie ; 32 frames 64×64 par Ball. | Piste pixel art très pertinente pour le cycle de capture. Vérifier la disponibilité du ZIP, les crédits et les conditions de redistribution avant import. |
| [Pokémon Essentials v20.1](https://luka-sj.com/essentials/resources/PE20) | Animations système pour lancer de Ball, apparition/retrait de Pokémon, capture et scintillement de capture ; annonces de Gen8. | Référence de comportement et d'effets système. Le code/format Essentials nécessite une adaptation. |
| [Pokémon Showdown — animations des attaques](https://github.com/smogon/pokemon-showdown-client/blob/master/play.pokemonshowdown.com/src/battle-animations-moves.ts) | Grand catalogue de code d'animations de combat web, mouvements et effets. | Référence pour cartographier les attaques et comprendre les séquences. Ce n'est pas le rendu pixel art DS demandé ; vérifier licence du code et droits séparés des médias avant réutilisation. |
| [Showdown — ressources audio](https://pokemonshowdown.com/files/resources/) | Archives audio publiques de plusieurs centaines de Mo. | À inventorier pour déterminer les sons disponibles et leur provenance. Ne pas supposer que les sons sont les bruitages officiels Gen9 ni qu'ils sont classés un son par attaque. |
| [BellBlitzKing — Pokémon SFX Gen1–7](https://bellblitzking.itch.io/pokemon-sound-collection) | Pack annoncé de plus de 4 500 bruitages d'attaques GB/GBA/NDS/3DS jusqu'à Alola. | Pas la génération 9 demandée ; utile comme référence comparative seulement. Conditions exactes de réutilisation/redistribution à confirmer. |
| [PokeModelExporter](https://github.com/GoldenCarrotMLP/PokeModelExporter) | Outil MIT qui lit des fichiers de jeux déjà extraits ; supporte Sword/Shield et Scarlet/Violet. Pour Gen9, il identifie notamment `PM_SKILLS.bnk` comme banque des sons de mouvements et peut résoudre les événements Wwise. Pour Sword/Shield, il propose `swsh-sound`. | Outil d'extraction/inspection, pas un pack d'assets redistribuable. Il faut fournir les fichiers du jeu déjà extraits. La licence MIT porte sur l'outil, pas sur les sons Nintendo extraits. Très utile pour identifier les sons Gen9 et les sons d'interface Gen8. |
| [The Sounds Resource — Sword/Shield](https://sounds.spriters-resource.com/nintendo_switch/pokemonswordshield/) | Page publique de sons de Sword/Shield avec catégories visibles, principalement des cris dans l'index consulté. | Ne fournit pas, dans la page vérifiée, une collection complète identifiée des sons de navigation du sac. Ne pas la considérer comme source complète pour l'UI. |
| [KM-Editor Sound Studio](https://github.com/KotMatrosk1n/KM-Editor/wiki/Sound-Studio) | Outil d'exploration des enregistrements Wwise, avec catégories effets de combat, interface, ambiance et autres ; supporte Sword/Shield et Scarlet/Violet. | Excellent outil de repérage/écoute des événements et médias, mais pas une licence de redistribution des enregistrements du jeu. |

## 4. Cartographie des familles demandées

### A. Attaques : animation pixel art + son Gen9
- Générer la liste maîtresse à partir de `data/battle/gen9_battle_database.json`.
- Pour chaque ID, rechercher d'abord une animation pixel art/DS couvrant Gen1–9.
- Si l'animation n'existe pas en adaptation pixel art convenable, utiliser une référence de jeu jusqu'à Gen5.
- Pour le son, rechercher le son de l'attaque dans les banques Gen9 Scarlet/Violet (notamment banque `PM_SKILLS` via PokeModelExporter / Wwise event names).
- Conserver une ligne par attaque et signaler les sons partagés, absents ou contextuels.

### B. Talents — référence visuelle Gen8
- Animation d'activation d'un talent : référence obligatoire = génération 8 (Pokémon Épée/Bouclier).
- Rechercher le signal visuel Gen8 correspondant à l'activation d'un talent, y compris les variantes selon le talent ou le contexte ; ne pas remplacer par l'ability splash Gen5/Gen8 d'Essentials si une référence Sword/Shield existe.
- Identifier séparément le bruitage Gen8 associé à l'activation, lorsqu'il existe ; ne pas supposer que tous les talents ont un son unique.
- Déclenchements successifs, effets persistants et conditions spéciales doivent être répertoriés.
- Le système d'ability splash d'Essentials et les animations communes EBDX restent des références techniques de comportement uniquement, sauf adaptation explicite à la référence visuelle Gen8.

### C. Poké Balls et cycle du Pokémon
- Lancer, ouverture, sortie du Pokémon, rappel et retour dans la Ball.
- Capture : absorption, fermeture, secousses, échec et réussite.
- Envoi d'un Pokémon après changement volontaire ou K.-O.
- Pistes publiques : spritesheets Balls style Gen4, animations système Essentials, animations Ball Burst EBDX. Séparer chaque étape visuelle et sonore.

### D. Statistiques et états — référence visuelle Gen5
- Augmentation et diminution d'une statistique : référence obligatoire = génération 5 (Pokémon Noir/Blanc et Noir 2/Blanc 2).
- Reproduire le rendu/rythme pixel art Gen5 pour les hausses et baisses, y compris les changements de plusieurs niveaux ou de plusieurs statistiques ; adapter la durée sans remplacer le style par un overlay 3D récent.
- Identifier séparément les bruitages correspondant aux hausses et baisses ; la référence visuelle Gen5 ne fixe pas à elle seule la génération du son.
- Statuts majeurs, protections, immunités, précision/esquive et effets volatils sont inventoriés séparément.
- EBDX Stat Change Overlay reste une piste technique à comparer, mais ne remplace pas la référence visuelle Gen5 demandée.
- Première recherche : aucun pack autonome complet et clairement réutilisable de l'animation de changement de stats Gen5 n'a été confirmé. Il faut extraire/étudier la séquence depuis une copie Gen5 du propriétaire ou reconstruire fidèlement la séquence à partir de références visuelles vérifiées ; ne pas prendre un overlay Essentials récent comme substitut.

### E. Objets en combat
- Animation du dresseur/de l'objet, application sur le Pokémon et son correspondant.
- Distinguer soins, soins de statut, réanimation, boosts, Balls et objets tenus.
- Les common animations / item-use animations du pack V22 et d'EBDX sont des pistes à examiner.

### F. Sac et navigation Gen8
- Référence : Sword/Shield.
- Sons à identifier : ouverture/fermeture, curseur, changement de poche, changement de sélection, validation, annulation, objet sélectionné, objet utilisé, retour au menu.
- Piste technique : extraire/inspecter les événements Wwise Sword/Shield via `PokeModelExporter swsh-sound` et KM-Editor Sound Studio, puis identifier les événements réellement utilisés par l'interface du sac.
- Aucun pack public complet de sons du sac Gen8 n'a été confirmé dans cette première recherche. Les outils permettent d'identifier les médias à partir des fichiers du jeu, mais ne confèrent pas de droits sur les sons extraits.

## 5. Registre par attaque et contrôle qualité

Pour chaque attaque retenue dans la base Gen9, enregistrer :
- ID stable, nom FR/EN et génération d'introduction ;
- animation : jeu/génération de référence, style, format, dimensions, durée et cadence ;
- son : référence Gen9, identifiant Wwise/event si disponible, format, durée et éventuel son partagé ;
- synchronisation : départ, projectile, impact, dégâts et fin ;
- variantes : lanceur, cible, allié/adversaire, cible simple/multiple, terrain, météo et formes ;
- source, auteur, commit/version, licence ou autorisation déclarée, crédits et checksum ;
- statut : à rechercher, trouvé, droits à vérifier, importé, contrôlé, intégré.

## 6. Méthode d'acquisition

1. Établir la liste exacte des attaques depuis la base Gen9 existante.
2. Récupérer et inventorier le projet Gen8 arrêté, son successeur Gen9 et le pack V22 actuel ; mesurer la couverture réelle et les dépendances.
3. Examiner EBDX/Essentials pour les animations communes, Ball, stats, talents et objets.
4. Identifier les sons d'attaque Gen9 dans les banques Scarlet/Violet et les sons d'interface Gen8 dans les banques Sword/Shield ; conserver les IDs d'événement et les correspondances.
5. Vérifier la provenance, les droits, les crédits et les conditions de redistribution avant import.
6. Importer les lots validés avec versions épinglées, manifestes, checksums et contrôles de doublons.
7. Documenter les conversions ; ne pas prétendre que les fichiers sont joués par le moteur avant intégration et tests.

Pour les ressources extraites des jeux Pokémon, toute autorisation rapportée par le propriétaire doit être consignée avec son périmètre exact ; la licence d'un outil d'extraction ne couvre pas automatiquement les fichiers extraits.

## 7. Ressources audio existantes — portée réelle

| Ressource | Portée |
|---|---|
| `sfx-attack.ogg`, `sfx-block.ogg`, `sfx-damage.ogg`, `sfx-command.ogg`, `sfx-turn-end.ogg`, `sfx-charge.ogg` | Six effets génériques, pas un son par attaque |
| `shiny-discovery.wav`, `super-effective.wav`, `critical-hit.wav` | Trois cues originaux |
| `assets/audio/pokemon-cries/pokeapi/` | Cris de Pokémon, pas sons d'attaques |

La provenance des six effets génériques et des trois cues originaux est dans `docs/third-party/community-battle-sfx/PROVENANCE.md`.

## 8. Statut après recherche publique

- Piste d'animations rétro Gen1–8 identifiée : Gen8 Move Animation Project, mais projet arrêté et ancien format.
- Piste rétro Gen1–9 identifiée : successeur Gen9, incomplet.
- Piste actuelle V22 identifiée : vise plus de 900 animations, mais le projet est encore en cours et seule une fraction est déjà incluse dans Essentials de base.
- Pistes pour Ball, états, stats, objets et effets communs identifiées dans Essentials/EBDX.
- Piste technique crédible pour les sons d'attaques Gen9 : banque `PM_SKILLS` de Scarlet/Violet et événements Wwise.
- Piste technique crédible pour l'interface Gen8 : événements Wwise Sword/Shield via PokeModelExporter et KM-Editor.
- Aucune collection complète de sons d'interface Gen8 prête à télécharger n'a été confirmée.
- Aucun des nouveaux packs de cette recherche n'est encore importé dans Sunset Arise ; aucun branchement au moteur audio/animation n'est revendiqué.


## 9. Précisions de recherche — animation des talents Gen8 et stats Gen5

- **Talent Gen8 :** la référence recherchée est l'annonce visuelle de Sword/Shield (bandeau latéral coulissant). Un guide public de Sword/Shield décrit explicitement l'overlay qui arrive depuis la gauche lors du déclenchement d'un talent. Il faut encore extraire/identifier les images, timings et sons exacts depuis les fichiers du jeu du propriétaire ; PokeModelExporter lit les banques Wwise Sword/Shield fournies localement.
- **Stats Gen5 :** la référence est la séquence de Noir/Blanc ou Noir 2/Blanc 2. Les recherches ont trouvé des références communautaires aux particules de hausse/baisse, mais pas un pack complet prêt à intégrer. L'extraction du jeu nécessite les fichiers Gen5 du propriétaire ; AnimaEngine est un outil d'extraction de sprites de combat Pokémon Gen5 et ne doit pas être confondu avec un extracteur d'effets UI/statistiques.
- **PokeModelExporter :** dépôt MIT, code outil uniquement ; il lit des fichiers de jeu déjà extraits. Sa documentation précise que les assets Pokémon restent la propriété de Nintendo/Game Freak/The Pokémon Company et que les sorties extraites ne doivent pas être partagées selon les conditions de l'outil. Son code MIT ne couvre donc pas les sons ou graphismes extraits.
- **Workflow ajouté :** `.github/workflows/audit-public-battle-animation-sources.yml`. Le run GitHub Actions `50883521893` (21 décembre 2026, commit `ea0b0e3`) est terminé avec succès : inventaire généré, commité et poussé dans le dépôt ; artefact `public-battle-animation-source-inventory` créé. La correction consiste à commiter l'inventaire avant le `git pull --rebase`, afin d'éviter le refus de rebase sur un répertoire modifié. Le fichier publié recense les chemins et nombres de fichiers des dépôts/outils ciblés ; il s'agit d'un inventaire de dépôts, pas d'une mesure de couverture exhaustive des attaques. Les ressources tierces restent en mode inventaire uniquement : aucun média n'a été copié dans le jeu. Les licences/conditions restent à vérifier source par source avant toute réutilisation.


## 10. Projets communautaires supplémentaires à inventorier

Les projets ci-dessous élargissent les pistes d'acquisition. Ils ne sont pas encore importés dans le jeu.

| Projet | Ressources / intérêt | Décision |
|---|---|---|
| [Elite Battle System (EBS4)](https://luka-sj.com/essentials/resources/ebs4) | Système de combat Essentials orienté Gen5 : spritesheets Pokémon/dresseurs animés, mouvement de scène, météo, transitions, animations communes et attaques, messages de talents stylés Gen5, plusieurs fichiers audio. | Étudier comme référence de séquençage et source de ressources individuelles ; ne pas reprendre son message de talent comme rendu final, car la référence choisie est Sword/Shield Gen8. Vérifier les conditions et crédits asset par asset. |
| [pokemon-assets](https://github.com/hexparrot/pokemon-assets) | Icônes de menu jusqu'à Gen8, icônes d'objets, symboles UI, polices GBC/GBA/DS, données, musique d'événements et effets sonores d'actions courantes. | Très utile pour l'inventaire du sac et les sons UI candidats. Examiner le fichier de licence et les notices de chaque média avant toute copie ; ne pas considérer le README comme une licence globale. |
| [AnimaEngine](https://github.com/KillDaWill/AnimaEngine) | Outil C99 MIT pour extraire/visualiser les sprites de combat Gen5 à partir d'un dump légal fourni par l'utilisateur ; export PNG, GIF animés et JSON de reconstruction. | Candidat technique pour les sprites Pokémon et l'étude des animations idle Gen5. Ce n'est pas un extracteur confirmé des effets UI de hausse/baisse de statistiques ; aucune donnée Nintendo n'est incluse. |
| [pku-spu](https://github.com/prof64/pku-spu) | Bibliothèque de 750 sprites animés B2/W2 au format éditable SPU, avec parties, animations, variantes shiny et aperçus animés. | Très utile comme référence technique / aperçu des sprites de combat. Les auteurs signalent explicitement que les illustrations appartiennent à leurs créateurs et que le dépôt ne confère aucune licence sur ces artworks : ne pas importer sans autorisation distincte. |
| [PokemonBattleCreator](https://github.com/SenshiSentou/PokemonBattleCreator) | Outil de création de combats ; code et contenu original du créateur annoncés CC0, avec exclusion explicite des sprites Pokémon officiels et contenus tiers. | Peut aider à comprendre la composition d'un combat et la génération de scènes. N'autorise pas la redistribution des sprites Pokémon officiels ni des ressources tierces. |
| [Crystal Battle Simulator](https://github.com/Radnyx/crystal) | Projet de combat web utilisant PIXI.js ; utile pour étudier une architecture navigateur et le rendu d'effets animés. | Référence d'architecture et de synchronisation d'événements ; pas une bibliothèque complète d'assets à copier. |
| [Animated Sprites by Ghasty001](https://github.com/Ghasty001/Animated_sprites_by_Ghasty001) | Animations pixel art supplémentaires de Pokémon, réutilisation annoncée avec crédit par l'auteur, avec crédits des sprites de base. | Candidat complémentaire pour les sprites animés de Pokémon (pas les animations d'attaques). Vérifier la liste d'attribution et les autorisations des sprites de base avant import. |

### Priorité d'acquisition mise à jour

1. **Inventaire sans copie** des dépôts publics ci-dessus : fichiers, formats, nombre de séquences, couverture des attaques/objets/effets et licences/attributions.
2. **Récupération des ressources originales explicitement réutilisables** (code, outils, créations propres, CC0 ou licences documentées), dans un espace de staging distinct, sans mélanger avec les médias Pokémon officiels.
3. **Adaptation technique** des animations Essentials/PIXI vers le format du moteur Sunset Arise, après analyse des dépendances.
4. **Ressources Pokémon officielles extraites** : ne pas les télécharger depuis des sources non autorisées ni les publier automatiquement ; les traiter seulement dans le cadre des autorisations et fichiers locaux fournis par le propriétaire, en conservant la portée de chaque autorisation.
5. **Contrôle** : manifestes, checksums, attribution, licence par fichier et test visuel/audio avant toute intégration.

### Correction de référence

- Le bandeau / animation d'activation des talents demandé par le propriétaire est **Gen8 Sword/Shield**, et non Gen9.
- Les effets de hausse/baisse des statistiques restent **Gen5 Black/White et Black2/White2**.
- Les bruitages de mouvements restent **Gen9 Scarlet/Violet** ; les sons du sac et de navigation restent **Gen8 Sword/Shield**.


## 11. Triage technique après publication de l'inventaire

Le nouvel inventaire confirme des pistes distinctes, mais les nombres de fichiers ne représentent pas une couverture de mouvements. Ils incluent aussi documentation, code, interfaces, sprites, sons génériques et fichiers de données.

| Source | Volume recensé | Constat vérifié | Décision actuelle |
|---|---:|---|---|
| Essentials V22 Gen9 animation pack | 674 fichiers | Aucun fichier de licence trouvé dans le dépôt inventorié. Présence de sons par mouvement, masques communs et images de séquences d'attaque ; l'inventaire affiche au plus 500 chemins. | Priorité d'analyse fonctionnelle, mais aucune copie/import avant clarification des droits et des crédits. |
| PokeModelExporter | 278 fichiers | Licence MIT pour le code de l'outil. | Outil technique réutilisable sous conditions MIT ; les données extraites de jeux Pokémon ne sont pas couvertes par cette licence. |
| pokemon-assets | 5 216 fichiers | Fichier LICENSE MIT présent. | Le code et les éléments réellement détenus par l'auteur peuvent relever de MIT ; les médias Pokémon et contenus tiers doivent être vérifiés séparément avant réutilisation. |
| AnimaEngine | 84 fichiers | Licence MIT présente. | Outil technique candidat pour lire/visualiser les sprites de combat Gen5 fournis localement ; la licence du code ne couvre pas les sprites extraits. |
| pku-spu | 5 485 fichiers | Aucun fichier de licence trouvé dans le dépôt. | Ne pas importer les sprites ; conserver uniquement comme référence de format et d'architecture tant qu'une autorisation distincte n'est pas établie. |
| PokemonBattleCreator | 73 300 fichiers | Aucun fichier de licence détecté par l'inventaire. Le dépôt distingue ses éléments propres des sprites officiels/tiers. | Étude de l'outil et de son pipeline uniquement ; ne pas reprendre les sprites officiels ni les médias tiers. |
| Crystal Battle Simulator | 73 fichiers | Aucun fichier de licence détecté par l'inventaire. | Référence d'architecture web/PIXI, pas une banque d'assets à importer. |
| Animated Sprites by Ghasty001 | 204 fichiers | Aucun fichier de licence détecté par l'inventaire ; les crédits des sprites de base doivent être respectés. | Candidat visuel à examiner, mais pas d'import sans confirmation des droits sur chaque couche de contribution. |

### Résultat opérationnel

1. **À étudier d'abord :** V22 Gen9 pour établir une matrice mouvement par mouvement (présent / absent / partiel), puis AnimaEngine et PokeModelExporter comme outils de lecture et de conversion.
2. **À isoler :** les outils sous MIT des médias Pokémon qu'ils peuvent manipuler. Une licence MIT sur le programme ne donne aucun droit sur les fichiers Nintendo extraits.
3. **À ne pas intégrer actuellement :** pku-spu, les médias officiels inclus dans les outils communautaires, et tout pack dont la licence ou l'autorisation des créateurs n'est pas confirmée.
4. **Prochaine mesure utile :** produire un tableau de couverture des mouvements depuis les listes de mouvements terminés/incomplets du pack V22, puis comparer les entrées aux attaques réellement utilisées dans Sunset Arise. Le nombre global de fichiers ne suffit pas.

Aucun fichier média n'a été copié dans le jeu pendant ce triage.


## 12. Mesure de couverture V22 Gen9

Le commit source `fa8b85a103dd712af8818029c645f1c506715dd1` a été vérifié via son arbre Git complet (674 fichiers, arbre non tronqué) : 239 fichiers graphiques de combat et 207 fichiers audio d'animation. Les listes de suivi déclarent 121 lignes d'attaques (112 noms distincts) et 66 lignes de mouvements de statut (64 noms distincts) terminées. Ces nombres sont des déclarations du projet source, pas une validation en jeu ni une couverture complète des attaques Gen9.

La liste canonique contient 953 entrées numérotées et la liste alphabétique 952 entrées. Les chiffres ne sont pas directement comparables aux mouvements jouables du jeu, car ces listes peuvent contenir des entrées historiques, spéciales et mécaniques.

Analyse détaillée et listes extraites : [V22 Gen9 Move Coverage](source-inventories/V22_GEN9_MOVE_COVERAGE.md).

**Décision :** utiliser ce document comme base de matrice de couverture, puis comparer avec les attaques réellement retenues pour Sunset Arise. Ne pas intégrer le pack tel quel : cohérence du style DS/pixel-art, dépendances, test des séquences, sons et droits restent à contrôler. La Téracristallisation est exclue du périmètre Sunset Arise ; la Méga-Évolution reste pertinente.


## Inspection technique complémentaire — 21 décembre 2026

Une inspection des données PBS, des dépendances graphiques/audio et du script Ruby du pack V22 a été publiée : [V22_ANIMATION_DATA_TECHNICAL_INSPECTION.md](source-inventories/V22_ANIMATION_DATA_TECHNICAL_INSPECTION.md). Elle recense 213 définitions PBS, explique leur structure déclarative et confirme que le pack dépend du moteur d'animations Pokémon Essentials V22. Aucun média tiers n'a été importé.


## Correspondance avec le catalogue des événements

La matrice événement → animation/audio/fallback est documentée dans [`BATTLE_PRESENTATION_EVENT_ASSET_MAPPING.md`](BATTLE_PRESENTATION_EVENT_ASSET_MAPPING.md). Elle sert de cible d'acquisition et ne constitue pas une preuve de disponibilité, de droits ou de test des médias.


## Familles d'effets partagés

Les familles visuelles et sonores à inventorier et à acquérir sont définies dans [`BATTLE_PRESENTATION_SHARED_EFFECT_FAMILIES.md`](BATTLE_PRESENTATION_SHARED_EFFECT_FAMILIES.md). Les clés sont conceptuelles et ne signifient pas que les médias sont disponibles.

## Classification des attaques Gen9

La première classification des 685 IDs d'attaques standard du snapshot Gen9 est disponible dans [`GEN9_MOVE_PRESENTATION_CLASSIFICATION.md`](GEN9_MOVE_PRESENTATION_CLASSIFICATION.md), avec les données détaillées dans `../../data/battle/gen9_move_presentation_classification.json`. Les appariements de sons restent non effectués et les candidates dédiées doivent être revues.
