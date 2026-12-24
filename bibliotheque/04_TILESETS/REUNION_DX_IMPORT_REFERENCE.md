# Re:Union DX — référence des tilesets et autotiles

- L'index principal `REUNION_DX_IMPORT_INDEX.csv` conserve **569 chemins**.
- Deux compléments recensent les **18 autotiles** et les **12 tilesets** absents de l'index principal : `REUNION_DX_AUTOTILES_COMPLEMENT_18_FICHIERS.csv` et `REUNION_DX_TILESETS_COMPLEMENT_12_FICHIERS.csv`.
- Le relevé environnement/tilesets atteint donc **599 chemins documentés**, dont **213 autotiles** et **167 tilesets** disponibles dans la source.
- Les binaires restent conservés dans `assets/reunion-dx/library/` avec leurs chemins source d'origine. Ils ne sont pas recopiés dans `bibliotheque/04_TILESETS/` afin d'éviter une seconde copie physique ; les dossiers de cette catégorie servent au classement et à l'indexation.
- Les compléments utilisent le SHA GitHub du blob pour pointer sans ambiguïté vers les fichiers source ; il ne s'agit pas de SHA-256.
- Les 569 lignes de l'index principal conservent leur schéma et leurs empreintes SHA-256 d'origine.
