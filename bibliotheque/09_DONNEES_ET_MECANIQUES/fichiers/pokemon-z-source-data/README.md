# Pokémon Z — données source

Fichiers PBS/Data copiés sans modification depuis l'archive Pokémon Z v2.19.0. Les chemins, tailles et empreintes SHA-256 sont consignés dans `SOURCE_DATA_MANIFEST.json`.

Les fichiers binaires RXDATA/DAT sont conservés bruts : le workflow d'import ne les exécute pas et ne les modifie pas. Une lecture structurelle statique et ponctuelle de certaines données Marshal (notamment `MapInfos.rxdata` et `Tilesets.rxdata`) a été réalisée séparément, sans lancer le jeu ni ses scripts, afin d'identifier des associations de configuration. Les résultats et limites sont documentés dans `bibliotheque/04_TILESETS/pokemon-z/ASSOCIATIONS_CARTES_TILESETS.md`. Les fichiers sources restent inchangés.

Scripts.rxdata, plugins, exécutables et fichiers audio sont exclus de cet import.
