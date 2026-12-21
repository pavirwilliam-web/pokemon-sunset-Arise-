# Inventaire des ressources Pokémon

Dernière vérification : 22 décembre 2026  
Branche : `main`

Cette fiche relie les ressources déjà présentes à la bibliothèque cible. Les décomptes sont des comptages de fichiers Git ; ils ne prouvent ni une couverture complète du Pokédex, ni la compatibilité des animations, ni la validation visuelle de chaque sprite.

## 1. Ressources déjà présentes

| Famille | Emplacement actuel | Contenu constaté | État |
|---|---|---:|---|
| Sprites animés de combat | `assets/pokemon/showdown/` | 6 296 GIF | Présents ; provenance exacte des images à clarifier |
| Sprites PC / équipe | `assets/pokemon/box/pokesprite/gen8/` | 2 710 PNG | Présents ; autorisation de redistribution rapportée par le propriétaire |
| Pokémon visibles en exploration | `assets/pokemon/overworld/gamedatapacks/gen9/` | 2 726 PNG | Présents ; autorisation de modification et redistribution rapportée par le propriétaire |
| Sprites Méga animés dédiés | `assets/pokemon/battle/mega/animated/` | README de registre seulement | 10 GIF décrits comme reçus, mais fichiers binaires non commités |
| Cris Pokémon | `assets/audio/pokemon-cries/pokeapi/pokemon/` | 2 024 OGG | Présents ; voir l'inventaire audio et ne pas dupliquer |

### Détail des sprites Showdown

Le dossier contient 6 296 GIF répartis dans l'arborescence ainsi :
- 1 476 GIF directement à la racine du dossier ;
- 3 140 GIF dans `back/` ;
- 102 GIF dans `female/` ;
- 1 578 GIF dans `shiny/`.

Ces nombres ne doivent pas être additionnés à des nombres d'espèces : plusieurs fichiers représentent des formes, variantes, états ou vues différentes.

**Point de provenance à résoudre avant validation :** le workflow `.github/workflows/import-showdown-gifs.yml` copie actuellement `sprites/pokemon/other/showdown` depuis `PokeAPI/sprites` sur la branche mobile `master`. Le document `docs/third-party/pokemon-showdown/LICENSE.md` décrit la licence MIT du logiciel/données Pokémon Showdown et précise qu'elle ne couvre pas les œuvres Pokémon ou les illustrations tierces. Une autorisation rapportée pour des GIF Smogon ne doit pas être automatiquement étendue à cette autre source. Épingler la révision et consigner la permission correspondant exactement au dépôt d'images avant de classer ces GIF comme validés.

### PokéSprite Gen 8 — sprites PC et équipe

- 1 352 PNG réguliers et 1 353 PNG shiny, soit 2 705 images, plus 5 images de support.
- Source et crédits : `docs/third-party/pokesprite/IMPORT_SOURCE.md`.
- Le propriétaire rapporte une autorisation de redistribution publique pour le projet. Conserver les crédits et distinguer les droits des images Pokémon de la licence du code/documentation du dépôt source.
- Ces sprites sont une base Gen 8 ; ils ne prouvent pas une couverture graphique complète Gen 9.

### GameDataPacks Gen 9 — overworld

- 2 726 PNG dans la collection Scarlet/Violet.
- Source, révision épinglée, artistes et crédits : `docs/third-party/gamedatapacks-gen9/IMPORT_SOURCE.md`.
- Le propriétaire rapporte une autorisation de modification/conversion et d'utilisation dans les versions navigateur et Android, avec crédits.
- La table espèce/forme/identifiant, les dimensions, l'alpha, les offsets et les animations doivent encore être vérifiés. Le nombre de fichiers ne prouve pas la couverture de chaque forme attendue.

## 2. Méga-Évolution et Primo-Résurgence

- Le registre `assets/pokemon/battle/mega/animated/README.md` décrit dix GIF reçus, leurs dimensions et leur nombre de frames.
- **Les dix GIF ne sont pas présents dans Git** à la date de cet inventaire : seul le README existe.
- Il faut récupérer les fichiers binaires depuis les pièces jointes/source conservées par le propriétaire, confirmer chaque espèce et forme, puis les déposer sans les renommer d'après une identité supposée.
- Distinguer les sprites animés du Pokémon Méga/Primo de l'animation de transformation, des effets visuels, des icônes et des objets (Méga-Anneau / Gemme).
- Aucun ensemble complet de sprites Primo-Résurgence n'est validé dans cette arborescence.

## 3. Lacunes à combler

1. **Provenance des GIF de combat :** confirmer la source exacte et la portée de l'autorisation, épingler la révision du dépôt d'images et corriger le dossier de crédits.
2. **Correspondance des espèces et formes :** établir un index reliant numéro National Dex, nom, forme, shiny, sexe si disponible, vue avant/arrière et source.
3. **Sprites d'exploration :** contrôler visuellement les frames, directions, offsets, dimensions, ombres et tailles ; éviter un inventaire exhaustif par nom avant que la table de correspondance soit définie.
4. **Couverture Gen 9 :** repérer les espèces et formes absentes des ressources Gen 8, notamment formes régionales, paradoxes et formes récentes, puis chercher des ressources compatibles.
5. **Méga et Primo :** récupérer les dix GIF reçus, puis combler les formes manquantes et séparer transformation, sprite de combat, icône et effets.
6. **Compatibilité navigateur/mobile :** vérifier poids, cadence, transparence, dimensions et formats sans présumer du moteur final.

## 4. Règles de rangement

- Ne pas dupliquer les fichiers déjà présents sous `assets/pokemon/` dans `bibliotheque/01_POKEMON/` tant que la migration vers un emplacement canonique n'est pas planifiée avec les workflows.
- Les cris sont référencés ici comme famille Pokémon, mais leur emplacement technique reste actuellement sous `assets/audio/pokemon-cries/`.
- Une ressource ne devient « validée » qu'après provenance et droits documentés, identification espèce/forme, contrôle visuel et test technique approprié.
- Le Pokédex régional et la sélection des espèces de la région restent en attente du document de scénario/Pokédex fourni par le propriétaire ; ne pas inventer la sélection régionale à partir des seuls packs disponibles.
