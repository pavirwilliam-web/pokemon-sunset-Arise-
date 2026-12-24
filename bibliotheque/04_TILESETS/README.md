# Dossier de bibliothèque

Emplacement réservé aux ressources de cette catégorie. Déposer uniquement les fichiers validés, avec provenance, crédits, dimensions, format et compatibilité documentés. Les animations restent intégrées au dossier de la ressource à laquelle elles appartiennent. Ne pas dupliquer les fichiers entre catégories.


## Environnements de combat

Les fonds et sols de combat sont classés séparément des tilesets de monde et des effets visuels :

- [Collection physique des 401 fonds et sols de combat](fichiers/environnements-combat/README.md)
- [Dossier documentaire, inventaire et audits](ENVIRONNEMENTS_COMBAT/README.md)
- [Manifeste physique détaillé](ENVIRONNEMENTS_COMBAT_IMPORT.json)

Le lot importé comprend 149 fichiers Pokémon Z, 154 Battlebacks Re:Union DX hors `unused/`, et 98 PNG EBDX Battlebacks. Le GIF `Test.gif` reste hors bibliothèque comme fichier de test. Les originaux sont conservés sous `assets/`.

## Classement par biomes

- [Audit général des biomes et décorations (24/12/2026)](AUDIT_GENERAL_BIOMES_DECORATIONS_2026-12-24.md)
- Biomes retenus : enneigé, montagneux, automnal, jungle et désertique (index préliminaires dans `environnements/`).
- Biomes candidats non retenus : aquatique, côtier, marais et tempéré ; autres thèmes spéciaux recensés dans l'audit.

- [Index complémentaire des 18 autotiles Re:Union DX manquants de l'index initial](REUNION_DX_AUTOTILES_COMPLEMENT_18_FICHIERS.csv) — rapprochement effectué avec les 213 fichiers présents.
- [Réserve transversale des grottes et cavernes](environnements/grottes/README.md) — catégorie documentaire, pas un biome ajouté au jeu.

- [Audit général des biomes, saisons et environnements de réserve](AUDIT_GENERAL_BIOMES_DECORATIONS_2026-12-24.md) — inclut désormais les familles printemps, été, sous-marin et extérieur spécial de Pokémon Z.

- [Réserve de villages et lieux habités](environnements/villages/README.md) — maisons, boutiques, étals, tour de garde, mobilier et intérieurs Analog Studios CC0 ; catégorie documentaire séparée d'Ovare et des cinq biomes principaux.
- [Réserve d'architecture urbaine](environnements/urbain/README.md) — villes, maisons, centres, commerces et infrastructures ; distincte des villages et du littoral d'Ovare.

- [Associations entre cartes et tilesets Pokémon Z](pokemon-z/ASSOCIATIONS_CARTES_TILESETS.md) — référentiel des 48 tilesets configurés et premières correspondances vérifiées entre cartes, IDs de tilesets et atlas graphiques.

- [Index central de la végétation et des décorations naturelles](vegetation/README.md) — classement des arbres, herbes, fleurs, cultures, végétation spécialisée et manques par biome.


## Compléments de l'index Re:Union DX

Le contrôle des chemins source a retrouvé **30 fichiers** présents dans `assets/reunion-dx/library/Graphics/` mais absents de l'index CSV initial :

- 18 autotiles : [complément des 18 autotiles](REUNION_DX_AUTOTILES_COMPLEMENT_18_FICHIERS.csv) ;
- 12 tilesets : [complément des 12 tilesets](REUNION_DX_TILESETS_COMPLEMENT_12_FICHIERS.csv).

Ils sont déjà conservés dans la bibliothèque source `assets/reunion-dx/library/` : aucun binaire n'a été recopié. Les deux compléments rendent leur chemin et leur blob Git vérifiables. L'ensemble de l'index et de ses compléments référence maintenant **599 chemins** : 213 autotiles et 167 tilesets, plus les autres familles de ressources déjà répertoriées.


## Panoramas Re:Union DX ajoutés le 24/12/2026

Six ressources de panorama ont été classées dans `fichiers/reunion-dx/Graphics/` : cinq fichiers du sous-dossier MODTS/Panorama et un panorama autonome. Ces éléments restent des ressources d'environnement candidates, pas des croquis ni des cartes finales.

- Manifeste : [REUNION_DX_PANORAMAS_IMPORT_MANIFEST.json](REUNION_DX_PANORAMAS_IMPORT_MANIFEST.json).


## Réserve Re:Union DX — Battlebacks classés unused

Le dossier source `assets/reunion-dx/library/Graphics/Battlebacks/unused/` contient **46 ressources** qui n'étaient pas comprises dans le lot physique principal de 401 fonds et sols de combat. Pour ne pas les perdre et garder la bibliothèque exhaustive, les 46 blobs ont été archivés sans modification dans :

`fichiers/reunion-dx/Graphics/Battlebacks/unused/`

- [Manifeste de la réserve](REUNION_DX_UNUSED_BATTLEBACKS_RESERVE_IMPORT.json) : chemins source/destination, tailles et SHA Git des 46 fichiers.
- Ces ressources restent **non validées pour le jeu** : leur présence en réserve ne signifie pas qu'elles doivent être utilisées.
- `unused_message.png` est conservé parce qu'il appartient au dossier source, sans être requalifié comme sol ou fond de terrain.
- Le GIF `Test.gif` reste séparément exclu du lot physique, conformément au manifeste principal.


## Chemins source Graphics/Battlebacks préservés

Les **154 fonds principaux** de `assets/reunion-dx/library/Graphics/Battlebacks/` étaient déjà classés dans `fichiers/environnements-combat/reunion-dx/Battlebacks/`. Leurs chemins source sous `fichiers/reunion-dx/Graphics/Battlebacks/` ont été ajoutés comme alias Git, sans dupliquer les contenus.

Avec les 46 ressources du sous-dossier source `unused/` archivées en réserve, les **200 chemins Battlebacks source** sont maintenant conservés sous `fichiers/reunion-dx/Graphics/Battlebacks/`.

- [Manifeste des 154 alias principaux](REUNION_DX_BATTLEBACKS_GRAPHICS_PATH_ALIASES.json).
- Les 46 ressources `unused` restent signalées comme réserve non validée pour le jeu.
