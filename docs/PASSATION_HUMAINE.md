# Passation humaine — Pokémon Sunset Arise

Date de l'état des lieux : 25 décembre 2026. Branche inspectée : `main`.

Ce document est le point de reprise destiné au propriétaire du projet et à une personne qui récupérera le dépôt sur un futur ordinateur. Il remplace les anciennes instructions d'IA comme guide pratique de reprise. Il ne prétend pas que le jeu est terminé.

## 1. Ce qu'est ce dépôt aujourd'hui

**État confirmé sur `main` : dépôt de conservation de ressources et de pipelines d'import/audit, pas un projet de jeu directement ouvrable dans RPG Maker.**

L'arborescence actuellement suivie contient principalement :
- `.github/workflows/` : 67 workflows automatisés d'import, d'extraction, de réconciliation et d'audit ;
- `assets/reunion-dx/` : bibliothèque graphique et données brutes Re:Union DX ;
- `assets/pokemon-z/` : ressources et données extraites de Pokémon Z ;
- `assets/pokemon/` : ressources Pokémon organisées par usage (combat, boîte, empreintes, overworld, etc.) ;
- `assets/characters/` : personnages et ressources d'overworld ;
- `assets/items/` : icônes d'objets, dont PokéSprite ;
- `assets/audio/` : musiques, ambiances, cris et effets sonores ;
- deux briefs d'IA historiques à la racine, explicitement marqués comme remplacés.

À la date de l'inspection, l'arbre GitHub de `main` contenait environ 61 349 entrées et le dépôt était indiqué à environ 2,5 Go par l'API GitHub. Ce volume ne signifie pas que les fichiers ont tous été contrôlés manuellement ni qu'ils sont tous utilisables dans un même moteur.

**Absences importantes confirmées à la racine de `main` :** aucun `package.json`, `Cargo.toml`, `vite.config.*`, `tsconfig.json`, projet RPG Maker (`.rxproj`), projet Pokémon Essentials prêt à ouvrir, ni exécutable du jeu. Il n'existe donc pas de commande fiable du type « lancer le jeu » à partir de `main`.

Le README précédent renvoyait vers un dossier `docs/` et des registres qui ne sont pas présents dans l'arbre actuel de `main`. Cette passation crée enfin un point d'entrée documentaire réel. Ne pas supposer que les anciens chemins cités dans des briefs historiques existent encore.

## 2. Récupérer le dépôt sur un futur ordinateur

1. Installer Git et un outil de décompression d'archives (7-Zip sous Windows, par exemple).
2. Cloner le dépôt :
   ```bash
   git clone https://github.com/pavirwilliam-web/pokemon-sunset-Arise-.git
   cd pokemon-sunset-Arise-
   git switch main
   ```
3. Faire une copie de sauvegarde du dossier cloné avant toute conversion, renommage ou import dans un moteur.
4. Lire dans cet ordre :
   - `README.md`
   - `docs/PASSATION_HUMAINE.md`
   - `docs/ETAT_BIBLIOTHEQUES_ET_TRAVAUX_RESTANTS.md`
   - `docs/VISION_CIBLE_ET_DECISIONS_DE_JEU.md`
5. Explorer les ressources en place sans les déplacer. Les chemins sont la référence : les workflows, manifestes et scripts peuvent dépendre de leur emplacement exact.

Il n'est pas nécessaire d'installer Node.js, Rust, RPG Maker ou Pokémon Essentials pour simplement consulter et sauvegarder la bibliothèque. **Ne lance pas d'installation de dépendances sur la base d'un ancien rapport d'IA** : aucun moteur n'est actuellement choisi sur `main`.

## 3. Les prototypes techniques ne sont pas la version du jeu

Des branches et PR de prototypes navigateur ont été créées pendant les essais J1–J4. Elles sont distinctes de `main`. À l'inspection, les PR suivantes étaient encore ouvertes :

- #4 — socle Vite + Phaser (J1) ;
- #5 — simulateur Gen 9 dans le navigateur (J2) ;
- #9, #12, #13, #14, #15 — essais et corrections BattleSession / simulateur (J3) ;
- #16 — interface de combat locale (J4), explicitement non validée par le propriétaire ;
- #2 — dossier de référence IA Run & Bun ;
- #6 — préparation de prévisualisation mobile.

Les PR #12 à #16 et les branches empilées ne doivent pas être fusionnées en bloc. Le prototype J4 testé par le propriétaire ne correspondait pas à l'interface attendue et ne constituait pas un combat final satisfaisant. Les succès de compilation ou de déploiement ne prouvent pas qu'un jeu fonctionne.

La prévisualisation GitHub Pages qui a été publiée est un essai technique, pas une version livrée du jeu. Conserver les branches/PR comme archives tant qu'une personne n'a pas décidé explicitement quoi en récupérer. Ne pas supprimer ou fusionner ces branches automatiquement.

## 4. Quel moteur utiliser plus tard ?

Aucun choix final n'a été pris. Le futur propriétaire pourra reprendre le contenu à la main dans :
- **Pokémon Essentials avec RPG Maker XP**, si la priorité est de construire un fangame Pokémon classique avec les outils et conventions Essentials ;
- **Pokémon SDK / PSDK**, si une vérification de compatibilité et de la version de RPG Maker nécessaire confirme que cela convient ;
- un autre SDK/moteur, après comparaison réelle des formats, des événements, de l'export et de la maintenance.

Ne pas confondre la bibliothèque d'assets avec un projet Essentials/PSDK complet : il manque notamment le projet moteur, les scripts/plugins compatibles, les bases de données converties, les cartes de la région du jeu, les événements, les dialogues et les paramètres de campagne.

Le choix doit se faire sur un petit test local, sur ordinateur : importer une carte, un tileset, un personnage, un Pokémon suiveur, un combat et une sauvegarde. Il faudra vérifier les droits d'utilisation et de redistribution avant d'intégrer les ressources dans un jeu public.

## 5. Sauvegarde et sécurité

- Garder une copie locale complète et une seconde copie sur un autre support/cloud.
- Conserver les manifestes SHA-256 et les fichiers sources bruts.
- Ne pas mettre de mots de passe, jetons, clés API ou liens privés dans GitHub.
- Ne pas supprimer les archives ou les dossiers de staging simplement parce qu'ils semblent redondants.
- Les fichiers binaires `.dat`, `.ebdx`, `.rxdata` et autres formats propriétaires doivent être considérés comme des données sources à analyser avec l'outil adapté, pas comme des fichiers texte à éditer au hasard.

## 6. Règle de reprise

Le futur travail peut être réalisé manuellement, sans conserver une organisation en IA P1/P2. Le propriétaire décide du moteur, des priorités, des conversions et des suppressions. Toute ressource dont les droits ou la provenance sont incertains reste en quarantaine documentaire jusqu'à vérification.

Le but de cette passation est de préserver le travail déjà accumulé et de permettre une reprise sereine, pas de forcer la continuation de l'ancienne architecture technique.
