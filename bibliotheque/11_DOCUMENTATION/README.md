# Documentation

Cette catégorie regroupe les documents de référence propres à la bibliothèque : provenance, autorisations, compatibilité, crédits, dimensions, formats, fiches techniques et historique des validations.

Le dépôt possède déjà une documentation de projet importante dans `docs/` ainsi que des notices conservées auprès des ressources dans `assets/` et `third_party/`. Pour éviter les copies en double, le point d'entrée transversal est [INDEX_DOCUMENTATION_EXISTANTE.md](INDEX_DOCUMENTATION_EXISTANTE.md).

Les documents existants de récupération et d'audit restent conservés à leur emplacement. Les sous-dossiers spécialisés ne doivent recevoir que des documents validés et sourcés, pas des copies automatiques.


## Réconciliation Re:Union DX — 24 décembre 2026

Les deux rapports de contrôle staging / bibliothèque source ont été archivés dans [historique_validations](historique_validations/) :
- [Rapport Markdown](historique_validations/REUNION_DX_RECONCILIATION_STAGING_VS_LIBRARY.md) — bilan lisible des 19 171 fichiers contrôlés.
- [Rapport JSON](historique_validations/REUNION_DX_RECONCILIATION_STAGING_VS_LIBRARY.json) — données détaillées et compteurs par catégorie.
- [Manifeste d'archivage](REUNION_DX_RECONCILIATION_IMPORT_MANIFEST.json) — provenance et SHA Git des deux originaux.

Les originaux restent dans `assets/reunion-dx/`; les copies archivées sont strictement identiques.


## Notices source — Méga-Évolution

Trois notices de provenance et d'état ont été archivées à partir de `assets/pokemon/battle/mega/` :

- `provenance/pokemon/mega/animated/README.md` : identification des 16 GIF propriétaires déjà présents dans la bibliothèque Pokémon.
- `provenance/pokemon/mega/effects/README.md` : état du dossier d'effets visuels Méga, sans pack graphique complet confirmé.
- `provenance/pokemon/mega/transformation/README.md` : état des animations de transformation, distinctes des sprites animés en combat.

[Manifeste d'archivage et SHA Git](MEGA_ASSETS_SOURCE_NOTES_IMPORT_MANIFEST.json). Les trois documents ont été copiés à l'identique ; aucun binaire graphique n'a été dupliqué.
