# Registre des projets à auditer

Ce registre rassemble les projets évoqués et les candidats identifiés. Être inscrit ici ne signifie ni adoption ni compatibilité confirmée. Les liens sont des points de départ ; l'audit devra relever la date, la version/commit et les preuves consultées.

## Priorité 1 — moteurs navigateur / jeux existants

### 1. DreamMist
- Site : https://dreammist.games/
- Dépôt : https://github.com/MihirJaiswal/dream-mist
- Guide agents IA : https://dreammist.games/agents.md
- Hypothèse : éditeur et moteur browser de monster-catching, avec génération/import de contenu structuré `.city.json`.
- Éléments déjà repérés dans la documentation : cartes extérieures/intérieures, PNJ, dresseurs, rencontres, scripts, triggers, quêtes, story chain, objets, combats et captures ; données d'espèces annoncées très larges et mécaniques inspirées de la génération III.
- Points critiques à vérifier : limites exactes de cartes, arènes/badges/Ligue/Elite Four et fin de campagne, persistance des flags et états, sauvegarde cloud vs locale, publication/partage, import/export, ergonomie tactile iPhone, coûts/quotas et état réel du service hébergé.
- Risques déjà repérés : limite documentaire de 40 cartes à clarifier ; contradiction documentaire autour du surf ; assets Pokémon et assets extraits d'Emerald soumis aux droits de leurs titulaires, non couverts par la licence du code.
- Statut : CANDIDAT PRIORITAIRE À AUDITER, pas encore adopté ni testé sur téléphone.

### 2. OpenMon — MickaelVanhoutte
- Dépôt : https://github.com/MickaelVanhoutte/openmon
- Démo : https://mickaelvanhoutte.github.io/openmon/
- Hypothèse : fangame/moteur web 2.5D avec combats, Pokédex, capture, inventaire, stockage, quêtes, scripts, cartes et sauvegardes.
- Architecture repérée : Svelte 5, TypeScript, Vite, Three.js/Threlte ; code organisé autour des combats, cartes, scripts et Pokémon.
- Points critiques : forte orientation dungeon/roguelike ; vérifier si une campagne fixe, des cartes dessinées à la main, une progression scénarisée, des arènes et une Ligue peuvent être construites sans réécriture importante. Vérifier maturité, bugs, mobile, sauvegardes et statut des fonctions listées.
- Statut : SECOND CANDIDAT ; les fonctionnalités annoncées dans le README ne valent pas validation d'exécution.

### 2. Tallgrass (nouveau candidat de veille)
- Site : https://tallgrass.games/
- Statut public affiché : alpha, téléchargement et code source annoncés « coming soon ».
- Hypothèse : moteur/éditeur 3D de jeu Pokémon DS-like, avec overworld HeartGold, combats Black 2/White 2, systèmes secondaires, export web et Android.
- Points forts annoncés : éditeur visuel de cartes 3D, événements par menus, données 1 025 espèces, système de combat inspiré des scripts Pokémon Essentials, arènes, tournois et Hall of Fame.
- Limites déterminantes : l'éditeur nécessite macOS, Windows ou Linux ; le flux d'import demande des ROMs Platinum, HeartGold/SoulSilver et Black 2/White 2 que l'utilisateur possède ; la version alpha n'est pas encore téléchargeable publiquement ; la sauvegarde web et les tests téléphoniques sont encore « in progress » ; iOS n'est pas encore une cible d'export directe.
- Statut : À SURVEILLER / COMPARATEUR TECHNIQUE IMPORTANT, mais ne répond pas actuellement au flux de création uniquement sur téléphone. Ne pas demander de ROM à l'utilisateur.

### Kanto Open World
- Rapport : `docs/KANTO_OPEN_WORLD_AUDIT.md`.
- Résultat : moteur d'exploration Kanto navigateur uniquement ; pas de combats, captures, progression, scénario ou éditeur de région personnalisée démontrés. Écarté comme fondation complète.

### Pokémon Studio / PSDK, PokeBuilder, Reliqui Studio, RPG Studio MK et OpMon
- Rapport comparatif : `docs/DESKTOP_ENGINES_AUDIT.md`.
- Résultat : références de systèmes et d'éditeurs desktop. Pokémon Studio 3.0 annonce un éditeur d'événements intégré, mais le PSDK actuel dépend encore de RPG Maker XP. PokeBuilder est un framework Godot en développement ; Reliqui est Windows/Essentials ; RPG Studio MK desktop ; OpMon indique ne pas être jouable/distribuable actuellement.

## Résultats provisoires des audits

### DreamMist
- Rapport détaillé : `docs/DREAMMIST_AUDIT.md`.
- Résultat : candidat prioritaire pour prototype, non adopté. La limite de 40 cartes, l'absence de Ligue native démontrée et les tests iPhone/sauvegarde cloud restent déterminants.

### OpenMon (MickaelVanhoutte)
- Rapport détaillé : `docs/OPENMON_AUDIT.md`.
- Résultat : référence technique secondaire. Le jeu possède des systèmes Pokémon mais est orienté donjons procéduraux ; éditeur no-code, région fixe et campagne classique ne sont pas démontrés. La roadmap comporte encore des tâches de stabilisation.

## Priorité 2 — moteurs, éditeurs et projets voisins

### 3. Kanto Open World — blixxurd/kanto
- Dépôt : https://github.com/blixxurd/kanto
- Hypothèse : exploration navigateur de Kanto reconstruite depuis les données de FireRed.
- Éléments repérés : PixiJS 8, TypeScript, Vite, extraction de cartes et ressources, déplacement, collisions, transitions, PNJ.
- Limite majeure : ce qui a été examiné ressemble surtout à un socle d'exploration/carte ; le jeu complet (combat, capture, progression, scénario, arènes, quêtes) n'est pas établi. Dépendance à la décompilation/données FireRed.
- Statut : candidat spécialisé, probablement non suffisant seul.

### 4. Pokémon Studio / PSDK
- Site/docs à retrouver et versionner lors de l'audit : https://pokemonworkshop.com/
- Hypothèse : outils spécialisés de création de fangames.
- Limites connues : logiciel desktop ; la documentation actuelle évoque encore RPG Maker XP pour certains événements, tandis que la version 3.0 annoncée vise une évolution de cette dépendance. Compatibilité navigateur/mobile non acquise.
- Statut : référence de systèmes et de workflow, mais pas solution mobile validée.

### 5. Pokémon Essentials + RPG Maker XP
- Référence : https://essentialsdocs.fandom.com/
- Hypothèse : base de systèmes Pokémon déjà fournie pour un fangame classique.
- Limites : RPG Maker XP est desktop Windows ; ce n'est pas directement une solution navigateur mobile. Un portage web serait un chantier séparé.
- Statut : référence fonctionnelle à comparer, pas candidat retenu à ce stade.

### 6. OpenMon.IO (à ne pas confondre avec le dépôt OpenMon ci-dessus)
- Site : https://openmon.io/
- Documentation : https://www.openmon.io/docs/
- Hypothèse : framework Unity pour jeux de capture de monstres.
- Limites : workflow Unity desktop ; contenu Pokémon de démonstration soumis à restrictions et moteur destiné à des IP originales.
- Statut : comparaison de systèmes seulement ; distinct du jeu web OpenMon.

### 7. OpMon Team / OpMon Lazuli
- Dépôt : https://github.com/OpMonTeam/OpMon
- Hypothèse : projet open source de jeu de capture de monstres basé sur Godot.
- Points à vérifier : identité des créatures, état réel du projet, stabilité, licence, support navigateur et mobile.
- Statut : candidat secondaire non audité en profondeur.

### 8. PokeBuilder
- Dépôt : https://github.com/Mu-L/PokeBuilder
- Hypothèse : framework Godot 4.6 inspiré de Pokémon Essentials v21.1, avec base SQLite, outils visuels et fonctions de combat.
- Points à vérifier : maturité, licences et droits des assets, éditeur de cartes/événements, export web/mobile et effort pour une campagne complète.
- Limite connue au premier regard : Godot/framework de projet, pas studio navigateur hébergé ; probablement workflow de développement desktop.
- Statut : référence technique secondaire, non validée pour notre contrainte mobile.

### 9. Reliqui Studio
- Dépôt : https://github.com/andyu19/Reliqui-Studio
- Hypothèse : éditeur desktop tout-en-un pour projets Pokémon Essentials, incluant cartes, Pokédex, événements et animations.
- Limite connue : Windows 10/11 ; nécessite une base Pokémon Essentials. Ne répond pas au flux téléphone/navigateur.
- Statut : référence de workflow desktop, non candidat principal.

### 10. RPG Studio MK
- Dépôt : https://github.com/Marijnher/RPG-Studio-MK
- Hypothèse : éditeur cross-platform C# pour jeux 2D de style Pokémon, visant à remplacer RPG Maker XP.
- Limites connues : projet desktop avec runtime Ruby ; le dépôt avertit que le moteur peut comporter des bugs et des fonctions manquantes. Export web/mobile non établi.
- Statut : référence à surveiller, non candidat mobile.

### 11. RPG Weaver
- Site : https://rpgweaver.com/
- Hypothèse : éditeur RPG en ligne avec cartes, événements et dialogues.
- Limite connue : ne fournit pas à lui seul l'ensemble des systèmes Pokémon (données, combats, capture, progression).
- Statut : outil potentiel de création, pas moteur Pokémon complet.

## Priorité 3 — outils techniques spécifiques

### 12. PokéWebKit
- Dépôt : à retrouver/valider depuis les résultats de recherche antérieurs ; toolkit ROM GBA dans le navigateur.
- Limite connue : installation locale Angular et lancement de développement requis ; ce n'est pas un studio hébergé prêt à l'emploi.
- Statut : audit à faible priorité ; ne pas demander de ROM à l'utilisateur.

### 13. Pokémon DS Map Studio
- Projet : https://github.com/AdAstra-LD/DS-Map-Studio (URL à revalider lors de l'audit)
- Hypothèse : éditeur de cartes DS générations IV/V.
- Limites : application Java desktop, ne crée pas à elle seule un fangame navigateur.
- Statut : outil spécialisé, probablement hors du chemin critique.

## Questions communes à résoudre
- Peut-on créer une région entièrement originale, pas seulement modifier Hoenn/Kanto ?
- Nombre et taille maximaux des cartes ; transitions et intérieurs.
- Événements disponibles : dialogues conditionnels, interrupteurs/flags, objets, combats, téléportations, portes, changements d'état des PNJ, cinématiques.
- Quêtes principales/secondaires persistantes.
- Dresseurs, arènes, badges, Elite Four, champion et fin de jeu.
- Systèmes Pokémon : données, attaques, talents, objets, captures, évolutions, stockage, sauvegardes.
- Import/export et contrôle par fichiers ; possibilité pour l'IA de générer les données sans édition manuelle de code.
- Fonctionnement réel sur Safari iOS, tactile, performance et sauvegarde.
- Hébergement, partage, compte, quotas, coûts, licence et maintenance.
- Effort d'adaptation réel, mesuré par prototype et non estimé au doigt mouillé.
