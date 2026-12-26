# Pokémon Réminiscence V2.3 + DLC 1 — inventaire initial des interfaces

## Périmètre

Cet inventaire repère les ressources susceptibles de servir à l'interface de Projet X : fenêtres et cadres, menus, sac, icônes, aides de commandes, carte, journal/logros et écrans de titre.

Les images de scènes, illustrations, portraits, animations de capacités et interfaces propres aux systèmes de combat ou aux menus Pokémon ne sont pas automatiquement considérées comme des éléments d'interface réutilisables. Chaque famille devra être examinée visuellement et reliée à son usage réel dans les scripts.

## Comptage issu de l'inventaire de 16 346 fichiers

| Dossier | Fichiers | Première interprétation |
|---|---:|---|
| `Graphics/Windowskins` | 117 | Cadres de fenêtres, bulles, panneaux, choix et styles de dialogue. |
| `Graphics/Icons` | 2 161 | 717 icônes à la racine et 1 444 fichiers dans `IconPoke`. Les icônes Pokémon seront séparées des icônes d'interface et d'objets. |
| `Graphics/Pictures` | 2 093 | Grand ensemble mixte : écrans, menus, fonds, illustrations, portraits et éléments d'interface. |
| `Graphics/Titles` | 15 | Éléments liés au titre, crédits et effets de présentation. |

## Familles prioritaires repérées dans Graphics/Pictures

| Famille | Nombre de fichiers | Usage à vérifier |
|---|---:|---|
| `Main Menu/` | 24 | Écrans et éléments du menu principal, versions linguistiques incluses. |
| `Bolsa/` | 10 | Fonds et éléments visuels du sac. |
| `HelpUI/` | 24 | Panneaux d'aide et éléments d'interface. |
| `Teclas/` | 10 | Icônes et indications de touches/commandes. |
| `Logros/` | 38 | Écran et icônes de succès. |
| `Mapa/` | 14 | Éléments graphiques de carte et de navigation. |
| `EffectivenessCheck/` | 10 | Icônes d'efficacité/retour de combat ; à classer dans l'interface de combat si confirmé. |
| `Poffin/` | 14 | Interface d'un mini-système de préparation de poffins ; réutilisation facultative. |

Autres familles présentes dans `Graphics/Pictures` — par exemple `Mugshots`, `AthanBubbles`, `LuciusFireAnim`, `MahiBubblesAnim`, `PokemonAmie`, `DatingSimStuff`, `SkillTree` et `Tile Puzzle` — sont des ressources de dialogue, d'animation, de mini-jeu ou de systèmes annexes. Elles ne seront pas mélangées aux menus généraux.

## Windowskins

Le dossier contient 107 fichiers à sa racine et 10 variantes dans `Jess_Letreros/`. Plusieurs noms indiquent des styles inspirés de différentes générations Pokémon (par exemple BW, BW2, DPP, HGSS, Let's Go, ORAS, SM et XY), mais les noms seuls ne permettent pas de conclure à leur usage effectif. Les images et les références de scripts doivent être examinées avant de sélectionner les variantes.

Les fichiers `choice 1` à `choice 28`, `choice dp`, `choice ug`, les familles `speech dp`, `speech hgss`, `speech pl` et les skins de panneau seront regroupés en familles, plutôt que traités comme 117 interfaces indépendantes.

## Premières références de scripts confirmées

Le rapport de références de scripts associe notamment :
- `Graphics/Windowskins/001-Blue01` à plusieurs classes de fenêtres.
- `Graphics/Pictures/uparrow`, `downarrow` et `selarrow` à des contrôles de navigation/sélection.
- `Graphics/Pictures/pause` à l'affichage de pause.
- `Graphics/Pictures/helpbg` et les fichiers `help*key` à l'écran d'aide des commandes.
- `Graphics/Pictures/martSel`, `martScreen`, `Graphics/Icons/itemBack` et `Graphics/Windowskins/goldskin` à l'interface de boutique.

Ces références sont des indices d'utilisation par les scripts de Réminiscence ; elles ne garantissent pas que les interfaces puissent être transplantées directement dans Projet X.

## Étapes nécessaires avant adaptation

1. Générer des planches de contact ciblées pour les Windowskins et les familles d'interface prioritaires, sans mélanger les portraits ou les illustrations narratives.
2. Examiner les éléments visuels pour regrouper les variantes, repérer les états (normal, sélectionné, vide, désactivé) et noter les dimensions/transparences.
3. Croiser les ressources avec les références de scripts pour distinguer les éléments réellement utilisés des variantes inutilisées ou anciennes.
4. Établir une liste de composants réutilisables, à redessiner ou à écarter pour Projet X.
5. Ne pas copier les assets source dans le dépôt à ce stade ; conserver les rapports et les références, puis préparer les adaptations dans un espace de travail dédié.

## Source

- Audit automatisé Pokémon Réminiscence V2.3 + DLC 1, GitHub Actions Run 17 (`51848846357`).
- Artefact `reminiscencia-audit-report`, fichiers `inventory.csv` et `SCRIPT_RESOURCE_REFERENCES.md`.
- Workflow : `.github/workflows/projet-x-reminiscencia-audit.yml`.
