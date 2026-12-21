# Recherche de sources — complétion Pokémon en style 5G

Date : 22 décembre 2026
Dépôt : `pavirwilliam-web/pokemon-sunset-Arise-`
Branche cible : `main`

## Règles de sélection impératives

- Combat : pixel art de style Génération 5 (Pokémon Noir/Blanc et Noir 2/Blanc 2) uniquement. Les quatre ressources requises sont face avant normal, face arrière normal, face avant shiny et face arrière shiny.
- Overworld : pixel art uniquement, avec directions requises en normal et shiny. Aucun modèle 3D ou rendu 3D converti en image ne doit être utilisé.
- Équipe/PC et icônes Pokémon : ressources de génération 8 ou 9 acceptées.
- Les formes alternatives (régionales, Méga, Primo-Résurgence, Gigamax, paradoxes, formes de motifs, etc.) doivent être indexées et contrôlées individuellement.
- Ne jamais écraser un fichier existant sans comparaison et décision explicite. Les workflows doivent produire un rapport de couverture et les sommes SHA-256.

## Source candidate prioritaire pour le combat 5G : PokeAPI/sprites

Dépôt : https://github.com/PokeAPI/sprites
Révision consultée : `d7b009d97244ac1454f6ef44ed808ad5b9f8edab`
Arbre associé : `4b49dc5f56ff3465c8c95ed56331bffc54983042`

Chemin de la collection 5G :
`sprites/pokemon/versions/generation-v/black-white/`

Chemins des GIF animés :
- `animated/{id}.gif` : face avant normal
- `animated/back/{id}.gif` : face arrière normal
- `animated/shiny/{id}.gif` : face avant shiny
- `animated/back/shiny/{id}.gif` : face arrière shiny

La documentation du dépôt décrit ces GIF comme des animations de combat Black & White. Elle précise que les sprites 001–649 sont les sprites officiels de Noir/Blanc et que les sprites au-delà de 650 sont des créations communautaires en style 5G, notamment via le projet de sprites Smogon. La documentation PokeAPI décrit également les fichiers fixes 96×96 et les variantes de sexe disponibles.

**Décision provisoire :** source prioritaire à tester pour les quatre animations de combat, sous réserve d'un contrôle de présence fichier par fichier, d'une validation visuelle du style et de la correspondance espèce/forme. Ne pas supposer que chaque forme régionale ou Méga possède un quadruplet animé. La branche `master` ne doit pas être utilisée flottante dans un workflow : épingler la révision identifiée, puis mettre à jour intentionnellement après audit.

Documentation :
- https://github.com/PokeAPI/sprites/blob/master/README.md
- https://github.com/PokeAPI/sprites/blob/master/CONTRIBUTING_SPRITES.md

## Ressources déjà présentes dans Sunset Arise

- `assets/pokemon/showdown/` : 6 296 GIF issus actuellement de `sprites/pokemon/other/showdown` de PokeAPI/sprites. Cette famille est décrite comme des sprites conçus par la communauté Smogon, mais elle n'est pas le chemin spécifique `generation-v/black-white/animated`. Il faut comparer visuellement les deux collections et privilégier la collection explicitement 5G pour le combat.
- `assets/pokemon/box/pokesprite/gen8/` : 1 352 PNG réguliers, 1 353 shiny et 5 fichiers de support. Base utile pour les espèces et formes de la génération 8 ; ne couvre pas la totalité des espèces 906–1025.
- `assets/pokemon/overworld/gamedatapacks/gen9/scarlet-violet/characters/` : 2 726 PNG. Ressource pixel art déjà utilisée ; vérifier les identifiants et formes manquantes sans la remplacer par des rendus 3D.
- `assets/audio/pokemon-cries/pokeapi/pokemon/` : 2 024 OGG. Ne pas re-télécharger ni dupliquer les cris déjà présents avant audit précis.
- Workflow existant `.github/workflows/import-showdown-gifs.yml` : importe actuellement `sprites/pokemon/other/showdown`, et non la collection dédiée Black & White. Il ne doit pas être considéré comme la preuve que tous les GIF actuels sont conformes au standard visuel demandé.

## Recherche et comparaison Re:Union DX

Rapports existants :
- `bibliotheque/11_DOCUMENTATION/REUNION_DX_AUDIT_PERMANENT.md`
- `bibliotheque/11_DOCUMENTATION/REUNION_DX_SELECTION_COMPATIBILITE.md`
- `bibliotheque/11_DOCUMENTATION/REUNION_DX_RECUPERATION_PAR_CATEGORIES.md`

Le run GitHub Actions 8, ID `50921097207`, est terminé avec succès. Il a téléchargé et inspecté l'archive, extrait les fichiers de manière contrôlée sans exécuter scripts ou binaires, puis produit un artifact d'analyse de 29 456 008 octets nommé `reunion-dx-categorized-analysis-reports`. Le workflow ne publie pas les assets source dans le dépôt.

Les rapports montrent des candidats EBDX dans `Graphics/EBDX/Battlers/Front/` et `Graphics/EBDX/Battlers/Back/`, mais les rapports actuels ne suffisent pas à établir que chaque planche correspond au pixel art 5G demandé, ni à confirmer l'ensemble des variantes shiny et des formes. Les candidats Mega identifiés précédemment comprennent plusieurs faux positifs (Meganium et Yanmega ne sont pas des Méga-Évolutions). Les spritesheets EBDX doivent être inspectées visuellement et découpées seulement après confirmation de leur correspondance.

**Garde-fou de provenance :** aucune autorisation spécifique de republication des assets Re:Union DX dans le dépôt public Sunset Arise n'est consignée dans les rapports actuels. Les permissions rapportées pour d'autres packs ne s'étendent pas automatiquement à Re:Union DX. Les ressources Re:Union restent donc des références/candidates d'audit, pas une source à importer automatiquement avant confirmation de droits couvrant modification et republication.

## Familles de sources complémentaires à étudier

1. **Combat 5G** : PokeAPI/sprites, dossier generation-v/black-white/animated ; Smogon Gen 5 Sprite Project comme origine communautaire des créations au-delà de 650 ; vérifier les autorisations déjà rapportées et crédits des artistes.
2. **PC/équipe 8G/9G** : PokeSprite Gen 8 déjà présent ; étudier une collection d'icônes 9G adaptée aux 120 espèces 906–1025 et à leurs formes, en excluant les rendus 3D si l'asset est destiné à être un sprite pixel-art.
3. **Overworld pixel art** : GameDataPacks Gen 9 déjà présent ; chercher uniquement les manques exacts et leurs variantes shiny/directions.
4. **Cris** : PokeAPI/cries déjà présent ; contrôler l'association par espèce et forme avant tout nouvel import.
5. **Méga et autres formes** : rechercher des sprites explicitement dessinés en style 5G ; ne pas remplacer les sprites manquants par des images 3D HOME ou des sprites Showdown d'un style différent.

## Plan de workflow après réception de la liste exacte des manques

Un workflow unique piloté par manifeste est préférable si les sources et formats sont compatibles. Sinon, séparer en workflows :
- `pokemon-gen5-battle-recovery.yml` : récupère uniquement les quatre GIF 5G listés dans un manifeste, valide format GIF, dimensions, animation, taille, checksum, absence de doublons et produit un rapport des manques persistants.
- `pokemon-box-icons-recovery.yml` : récupère uniquement les sprites PC/équipe 8G/9G manquants, sans accepter les rendus 3D si la liste demande des icônes pixel-art.
- `pokemon-overworld-recovery.yml` : récupère les planches pixel-art normal/shiny manquantes et contrôle les directions.
- `pokemon-cries-recovery.yml` : uniquement si l'audit montre des cris réellement absents.

Les workflows doivent :
- être déclenchés manuellement par `workflow_dispatch` ;
- lire une liste versionnée espèce/forme/famille d'asset ;
- épingler les révisions source ;
- télécharger uniquement les chemins demandés ;
- refuser les extensions et formats inattendus ;
- calculer SHA-256, taille, dimensions et nombre de frames ;
- ne pas écraser les fichiers existants par défaut ;
- produire un manifeste de provenance, les crédits et un rapport des fichiers importés, ignorés et encore manquants ;
- ne jamais extraire ni exécuter de scripts/binaries de Re:Union DX ;
- ne publier aucun asset Re:Union DX sans autorisation spécifique documentée.

## État

Recherche initiale effectuée. La source candidate la plus prometteuse pour le combat est identifiée : PokeAPI/sprites, collection generation-v/black-white. Les audits Re:Union DX et les chemins actuels de Sunset Arise sont consultés. Les workflows de récupération ne sont pas encore créés : ils seront générés à partir de la liste exacte fournie par le propriétaire afin de ne pas importer à l'aveugle ni créer des doublons.
