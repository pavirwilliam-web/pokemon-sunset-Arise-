# Inventaire des copies physiques de la bibliothèque

Les originaux restent dans assets/. Les copies sont rangées dans les rubriques correspondantes. Les ressources Royal exclues du périmètre UI (fonds, sols et plateformes de combat) sont archivées séparément et restent vérifiables.

- Total de fichiers copiés au dernier relevé complet : **32902**
- Ajout postérieur du 24 décembre 2026 : **401 fonds/sols de combat** (manifeste complémentaire ; le JSON historique ci-dessous n'a pas encore été régénéré).
- Total physique connu après cet ajout : **33303**
- Manifeste détaillé : [INVENTAIRE_COPIES_PHYSIQUES.json](INVENTAIRE_COPIES_PHYSIQUES.json)

## Répartition par rubrique

- 01_POKEMON : **5660** fichiers
- 02_PERSONNAGES : **3850** fichiers
- 03_INTERFACE : **7877** fichiers
- 04_TILESETS : **339** fichiers au relevé historique + **401** environnements de combat = **740**
- 06_OBJETS : **5788** fichiers
- 07_AUDIO : **2565** fichiers
- 08_EFFETS_VISUELS : **6784** fichiers
- 09_DONNEES_ET_MECANIQUES : **39** fichiers

## Répartition par classification

- excluded_combat_environment : **32** fichiers
- excluded_title_screen : **2** fichiers
- interface_candidate : **1141** fichiers
- standard : **31727** fichiers

## Sources absentes

- assets/reunion-dx/staging/02_PERSONNAGES_PNJ
- assets/reunion-dx/staging/04_ENVIRONNEMENT_TILESETS

Le manifeste JSON donne pour chaque fichier le chemin source exact, le chemin dans la bibliothèque, la taille, le SHA-256 et, pour Royal, la classification.


## Complément postérieur au relevé historique

Les 401 fichiers importés le 24 décembre 2026 sont décrits dans [ENVIRONNEMENTS_COMBAT_IMPORT.json](04_TILESETS/ENVIRONNEMENTS_COMBAT_IMPORT.json). Le fichier `INVENTAIRE_COPIES_PHYSIQUES.json` conserve le manifeste SHA-256 du relevé de 32 902 fichiers antérieur ; il n'a pas été artificiellement complété avec des SHA-256 non recalculés. Pour les 401 nouveaux fichiers, le manifeste complémentaire conserve les SHA Git des blobs sources réutilisés à l'identique.
