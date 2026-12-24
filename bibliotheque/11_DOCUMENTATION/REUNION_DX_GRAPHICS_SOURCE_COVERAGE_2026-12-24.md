# Couverture des sous-dossiers Graphics Re:Union DX

**Contrôle :** 24 décembre 2026.  
**Source :** assets/reunion-dx/library/Graphics/.  
**Objet :** vérifier que les principales familles graphiques ont une destination ou un index dans la bibliothèque, sans recopier les doublons ni effectuer un inventaire individuel de chaque image.

## Synthèse par famille

| Source | Volume source | Classement / résultat |
|---|---:|---|
| Pokemon/ | 4 072 chemins | 3 536 contenus uniques importés dans 01_POKEMON ; 536 alias ou contenus déjà présents référencés dans le manifeste. |
| Characters/Followers/ et Followers shiny/ | 2 759 chemins | 2 662 contenus uniques importés dans 01_POKEMON ; 97 alias ou contenus déjà présents référencés. |
| Characters/ — fichiers directs hors followers | 1 461 fichiers | 990 sprites sélectionnés importés dans 02_PERSONNAGES ; 471 restent dans la source, non copiés en bloc faute de sélection/validation visuelle. |
| Characters/MSteps et Characters/Shadows | 10 fichiers | 8 sprites de déplacement et 2 ombres importés dans 02_PERSONNAGES. |
| Trainers/ | 316 fichiers | 316/316 importés dans 02_PERSONNAGES, arbre identique à la source. |
| Items/ | 813 chemins | Tous les contenus sont déjà présents dans 06_OBJETS ; aucune copie supplémentaire. |
| Tilesets/ | 167 chemins | Indexés dans 04_TILESETS ; originaux conservés dans assets/reunion-dx/library/Graphics/Tilesets/, pas de deuxième copie binaire. |
| Autotiles/ | 213 chemins | Indexés dans 04_TILESETS ; originaux conservés dans la source. Les compléments de 18 autotiles et 12 tilesets sont également référencés. |
| Battlebacks/ | 200 fichiers | 154 fonds hors unused/ déjà importés ; 46 fichiers unused/ ajoutés séparément dans 03_INTERFACE. |
| Pictures/ | 15 fichiers | 15/15 contenus déjà présents à l'identique dans 03_INTERFACE. |
| MODTS/Backgrounds/ | 16 fichiers | Importés dans 03_INTERFACE. |
| MODTS/Overlays/ | 2 fichiers | Importés dans 08_EFFETS_VISUELS. |
| MODTS/Panorama/ | 5 fichiers | Importés dans 04_TILESETS, comme panoramas/environnements. |
| Dracrixco/Story_Line/StoryNodes/ | 1 fichier | Image de nœud narratif importée dans 03_INTERFACE. |
| Panoramas/ | 1 fichier | Importé dans 04_TILESETS, conservé comme ressource d'environnement candidate. |

## Contrôles de cohérence

- Le manifeste 02_PERSONNAGES/REUNION_DX_PERSONNAGES_IMPORT_MANIFEST.json compte 1 316 fichiers : 990 characters, 316 trainer battlers, 8 movement steps et 2 shadows.
- Les 2 759 suiveurs sont bien séparés des personnages humains et classés dans 01_POKEMON.
- Les 4 072 ressources de Graphics/Pokemon et les 2 759 suiveurs ont été dédupliqués par blob Git avant import. Les SHA de tous les contenus source uniques sont présents dans la catégorie Pokémon.
- Les 71 nouveaux fichiers issus des petits lots MODTS/Dracrixco/Panoramas/Battlebacks unused ont chacun été vérifiés par chemin et SHA après import.
- Le lot EBDX Animations/Transitions comprend 840 chemins source et 728 fichiers uniques de destination (112 alias). Le complément Graphics Animations/Battle animations/Fogs/Transitions ajoute 230 fichiers uniques. Les 2 overlays MODTS ajoutés ensuite portent le total Re:Union DX de 08_EFFETS_VISUELS à **960 fichiers uniques**.

## Ressources non copiées en double

Les fichiers de Items, Pictures, Tilesets et Autotiles restent disponibles dans le dossier source et/ou sont déjà présents dans leur catégorie ou indexés par les manifestes CSV. Ils ne sont pas recopiés uniquement pour changer de chemin. Les 471 fichiers directs de Characters restent dans le dossier source en attente d'une sélection visuelle, notamment pour ne pas mélanger des sprites humains, Pokémon, objets et ressources d'autres styles.

## Limites

Cet audit porte sur la présence, le classement et les identifiants Git. Il ne certifie pas la qualité visuelle de chaque image, sa compatibilité avec le moteur futur, son association à une espèce ou son intégration dans le jeu.
