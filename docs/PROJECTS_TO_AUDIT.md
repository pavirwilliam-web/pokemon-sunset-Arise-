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

### 8. RPG Weaver
- Site : https://rpgweaver.com/
- Hypothèse : éditeur RPG en ligne avec cartes, événements et dialogues.
- Limite connue : ne fournit pas à lui seul l'ensemble des systèmes Pokémon (données, combats, capture, progression).
- Statut : outil potentiel de création, pas moteur Pokémon complet.

## Priorité 3 — outils techniques spécifiques

### 9. PokéWebKit
- Dépôt : à retrouver/valider depuis les résultats de recherche antérieurs ; toolkit ROM GBA dans le navigateur.
- Limite connue : installation locale Angular et lancement de développement requis ; ce n'est pas un studio hébergé prêt à l'emploi.
- Statut : audit à faible priorité ; ne pas demander de ROM à l'utilisateur.

### 10. Pokémon DS Map Studio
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
