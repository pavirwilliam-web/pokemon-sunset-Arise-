# Bibliothèque — Interface Pokémon Sunset Arise

## Référence principale

**Pokémon Royal est désormais la source principale de l'interface utilisateur du jeu.** Cette règle remplace les anciennes décisions qui plaçaient Galar/Montblanc ou Pokémon Z en tête de la sélection.

## Décision définitive de sélection pour la composition de l'interface

**L'interface de Pokémon Royal est l'interface retenue comme base de composition de l'interface de Pokémon Sunset Arise.** C'est donc à partir des ressources graphiques et composants UI de Pokémon Royal que l'interface du jeu doit être composée. Galar/Montblanc et les ressources UI de Pokémon Z ne sont pas des bases alternatives à mélanger librement : elles restent des réserves secondaires, utilisables uniquement pour compléter un élément nécessaire qui serait absent de Pokémon Royal, après vérification et classement. Cette décision concerne la sélection de la source graphique ; elle ne signifie pas que les écrans ont déjà été assemblés, adaptés ou intégrés au moteur.

- [Inventaire des ressources Pokémon Royal](INVENTAIRE_POKEMON_ROYAL.md) — extraction, familles, chemins canoniques et exclusions.
- [Décision de migration Pokémon Royal](DECISION_MIGRATION_INTERFACE_POKEMON_ROYAL.md) — périmètre retenu et règles de classement.
- [Triage sémantique Royal](TRIAGE_SEMANTIQUE_POKEMON_ROYAL.md) — premier classement par familles.
- [Audit comparatif Royal / anciennes ressources](AUDIT_COMPARATIF_POKEMON_ROYAL_VS_INTERFACE_ACTIVE.md).
- [Audit visuel Pictures et Icons](AUDIT_VISUEL_PICTURES_ICONS_POKEMON_ROYAL.md).
- [Extraction RGSSAD et provenance](POKEMON_ROYAL_EXTRACTION_RGSSAD.md).

## Ce qui reste hors de l'interface Royal active

1. **Écran titre et démarrage Royal** : conservés dans `archives/pokemon-royal-exclus-titre/`.
2. **Fonds, bases, sols et plateformes de combat Royal** : conservés dans `archives/pokemon-royal-exclus-combat/`.
3. **Fonds, sols et plateformes de combat du jeu** : ils sont classés dans [la bibliothèque 04_TILESETS](../04_TILESETS/README.md), sous `04_TILESETS/fichiers/environnements-combat/`. Ils ne font pas partie de l'interface utilisateur.
4. Les scripts, exécutables et données internes du jeu source ne sont pas des ressources graphiques d'interface à intégrer dans la bibliothèque.

Les animations d'attaques, effets de capacités, animations d'état et autres éléments graphiques utilisés pendant les combats ne sont pas exclus automatiquement : ils restent des ressources Royal à classer selon leur rôle. Les animations ne sont pas confondues avec les fonds/sols de combat.

Les anciennes copies Pokémon Z/Re:Union DX des battlebacks ont été retirées de `03_INTERFACE/fichiers/` pour éviter leur double classement. Les 401 fichiers retenus sont rangés dans `04_TILESETS/fichiers/environnements-combat/`. Le GIF de test `Test.gif` est volontairement exclu. Les rapports d'inventaire et de classement ont été déplacés dans `04_TILESETS/ENVIRONNEMENTS_COMBAT/`. Le dossier `03_INTERFACE/ENVIRONNEMENTS_COMBAT/` ne contient plus qu'un renvoi vers leur nouvel emplacement. Le manifeste actif est `04_TILESETS/ENVIRONNEMENTS_COMBAT_IMPORT.json`.

## Où sont les fichiers ?

Les binaires sont conservés dans leurs dossiers canoniques, sans duplication documentaire :

- Extraction RGSSAD et miroir bibliothèque : `assets/ui/pokemon-royal/extracted-staging-rgssad/` et `fichiers/pokemon-royal/extracted-staging-rgssad/`.
- Premier staging Royal conservé pour traçabilité : `fichiers/pokemon-royal/extracted-staging/`.
- Exclusions titre : `archives/pokemon-royal-exclus-titre/`.
- Exclusions fonds/sols de combat : `archives/pokemon-royal-exclus-combat/`.
- Ancienne interface Galar/Montblanc : `fichiers/galar/` et `assets/ui/galar/montmoguri/`.
- Anciennes ressources UI Pokémon Z : `fichiers/pokemon-z/` et `assets/pokemon-z/interface/`.

## Statut des anciennes sources

Galar/Montblanc et Pokémon Z ne sont plus les références principales. Elles sont conservées comme **réserves documentaires et compléments possibles uniquement lorsqu'une ressource UI nécessaire est absente de Royal**. Leur présence dans le dépôt ne signifie pas qu'elles doivent être mélangées à Royal ni qu'elles remplacent automatiquement un élément Royal.

Les icônes d'objets PokéSprite restent dans leur bibliothèque spécialisée `assets/items/pokesprite/` ; elles ne sont pas déplacées dans l'interface générale.

## Documents historiques

- [Ancien inventaire Galar + Pokémon Z](INVENTAIRE_COMPLET_BIBLIOTHEQUE_INTERFACE.md) — conservé comme inventaire historique des sources antérieures, et non comme sélection active.
- [Inventaire Galar/Montblanc](INVENTAIRE_INTERFACE_GALAR.md).
- [Contrôle Galar/Montblanc](CONTROLE_INTERFACE_GALAR_MONTBLANC.md).
- [Référentiel général antérieur](REFERENTIEL_GENERAL_INTERFACE_SUNSET_ARISE.md) — ses constats Galar/Z sont historiques ; la décision Royal ci-dessus prévaut.
- [Crédits et provenance Montblanc](../../docs/third-party/montmoguri/IMPORT_SOURCE.md).
- [Crédits et provenance PokéSprite](../../docs/third-party/pokesprite/IMPORT_SOURCE.md).

## Règle de cette phase

Pour l'instant, la bibliothèque doit contenir les bons fichiers, leurs chemins, leur provenance et leur classement. La conception des écrans, les choix de composition, l'adaptation Phaser et l'intégration moteur sont reportés jusqu'à ce que la bibliothèque générale soit suffisamment remplie et que les dossiers soient repris un par un.


## Import complémentaire Re:Union DX — ressources d'interface

Les ressources graphiques Re:Union DX déjà sélectionnées dans le staging ont été rangées dans le miroir documentaire de cette catégorie, sans changer la décision de garder Pokémon Royal comme interface principale :

- **40** éléments `Graphics/EBDX/Pictures` ;
- **20** icônes de menus et de poches ;
- **438** éléments `Graphics/UI` ;
- **111** fenêtres, cadres et skins de dialogue ;
- **14** images générales de `Graphics/Pictures` ;
- **1** élément `TypeMatch`.

Soit **624 fichiers importés**. Deux contenus binaires identiques étaient déjà présents dans la bibliothèque et n'ont pas été dupliqués. Les sprites de personnages et followers du staging ne sont pas recopiés ici : ils sont classés dans les catégories Personnages et Pokémon. L'image `overlay_item.png` est déjà classée dans 06_OBJETS.

Les fichiers importés conservent les blobs source sans conversion ni retouche. Voir le [manifeste Re:Union DX Interface](REUNION_DX_INTERFACE_IMPORT_MANIFEST.json). Ces ressources restent une réserve documentaire ; leur import ne les rend pas prioritaires sur Pokémon Royal.

## Compléments Pokémon Z déjà représentés — contrôle du 24 décembre 2026

Le lot `assets/ui/sunset-arise/` contient **45 fichiers**. Les 45/45 contenus sont déjà représentés dans la bibliothèque d'interface : 42 dans `fichiers/complements-pokemon-z/` et 3 dans `fichiers/pokemon-z/`. Les trois fichiers dont le chemin source diffère (`Transitions/Battle.png`, `Transitions/battle1.png`, `Windowskins/Jess_Letreros/BW2.png`) sont déjà présents sous leurs chemins canoniques. Aucun nouveau binaire n'a été copié.

Les **34 exclusions Pokémon Royal** restent volontairement hors du miroir UI actif et sont toutes conservées dans les archives dédiées : 32 ressources de combat et 2 ressources de titre. Le manifeste source est présent dans `fichiers/pokemon-royal/extracted-staging-rgssad/POKEMON_ROYAL_INTERFACE_MANIFEST.json` ; ne pas réimporter ces 34 fichiers dans l'interface active.

## Compléments Re:Union DX classés le 24/12/2026

- 16 fonds MODTS ajoutés dans `fichiers/reunion-dx/Graphics/MODTS/Backgrounds/`.
- 1 image de StoryNodes Dracrixco ajoutée dans `fichiers/reunion-dx/Graphics/Dracrixco/`.
- 46 Battlebacks explicitement rangés dans `Battlebacks/unused/` ont été conservés séparément, sans les confondre avec les fonds actifs.
- Manifeste : [REUNION_DX_GRAPHICS_MISC_IMPORT_MANIFEST.json](REUNION_DX_GRAPHICS_MISC_IMPORT_MANIFEST.json).


## État de couverture et de compatibilité — 24/12/2026

- **Pokémon Royal** : base UI principale retenue. Le miroir actif conserve 1 139 contenus uniques ; les 34 exclusions (32 ressources de combat et 2 images de titre) sont archivées séparément. Le runtime reste non validé faute de scripts consommateurs dans le dépôt.
- **Galar / Montmoguri** : miroir source exact de 122 fichiers (71 PNG, 48 BIN, 3 PAL), conservé comme réserve secondaire. Les BIN/PAL nécessitent le pipeline de conversion documenté ; le pack ne fournit pas de HUD dédié.
- **Compléments Pokémon Z Sunset Arise** : 45/45 contenus source présents dans la bibliothèque.
- **Re:Union DX** : 624 ressources dans le manifeste d'interface, plus 63 compléments graphiques classés le 24/12/2026.

Les inventaires Galar et Royal consignent les contrôles de SHA, les exclusions et les limites de compatibilité. Aucun de ces contrôles ne vaut intégration au moteur.

## Complément Re:Union DX — menus VPM

Le staging `assets/reunion-dx/staging/06_INTERFACE/Graphics/` contient 634 fichiers. Le miroir de bibliothèque en couvre 609 aux mêmes chemins ; 12 autres chemins sont des alias binaires déjà présents dans les rubriques Pokémon, Personnages ou Objets. Les **13 chemins réellement absents** ont été ajoutés sous `fichiers/reunion-dx/Graphics/Pictures/VPM/` (12 blobs uniques, car les deux variantes de fermeture partagent le même contenu).

Le détail des 13 ajouts et des 12 alias est conservé dans [REUNION_DX_INTERFACE_MISSING_MENU_ASSETS_IMPORT_MANIFEST.json](REUNION_DX_INTERFACE_MISSING_MENU_ASSETS_IMPORT_MANIFEST.json). Le dossier `poke_updater` du staging n'est pas importé : il contient des éléments de mise à jour logicielle, pas des ressources graphiques.

## MODTS — Overlays Re:Union DX

Deux images de la source `assets/reunion-dx/library/Graphics/MODTS/Overlays/` manquaient au classement physique : `pokemon.png` et `pokemonOverlay.png`. Elles ont été ajoutées dans `fichiers/reunion-dx/Graphics/MODTS/Overlays/` sans modification.

- [Manifeste d'import et SHA Git](REUNION_DX_MODTS_OVERLAYS_IMPORT_MANIFEST.json).


## Complément UI Re:Union DX

Le contrôle du dossier source `assets/reunion-dx/staging/06_INTERFACE/Graphics/UI/` a confirmé 440 fichiers. Les 438 chemins déjà présents correspondaient à leur SHA source ; deux fichiers manquaient et ont été ajoutés sans modification : `Party/icon_item.png` et `Ready Menu/icon_itembutton.png`.

- [Manifeste du complément](REUNION_DX_STAGING_UI_COMPLEMENT_IMPORT_MANIFEST.json).
