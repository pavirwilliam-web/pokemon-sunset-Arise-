# Dossier de bibliothèque

Emplacement réservé aux ressources de cette catégorie. Déposer uniquement les fichiers validés, avec provenance, crédits, dimensions, format et compatibilité documentés. Les animations restent intégrées au dossier de la ressource à laquelle elles appartiennent. Ne pas dupliquer les fichiers entre catégories.

## Ressources Re:Union DX — contrôle des chemins du 24 décembre 2026

Le dossier physique `fichiers/reunion-dx/Graphics/` contient **1 002 fichiers** et les ressources suivantes sont vérifiées :

- **728 fichiers EBDX uniques** couvrent 840 chemins source (614 animations + 226 transitions). Les 112 chemins supplémentaires ont un contenu binaire strictement identique à un fichier déjà conservé ; ils sont documentés comme alias dans le manifeste principal, sans nouvelle copie.
- **274 fichiers supplémentaires** déjà présents à l'identique : 107 animations, 93 animations de combat, 22 transitions, 8 brouillards et 44 éléments du staging combats/effets.
- Un chemin source de `Battle animations` (`ball_SPORTBALL_open.png`) est un alias binaire exact de `ball_POKEBALL_open.png` ; il n'est pas dupliqué.
- Les 12 animations de combat Pokémon Z sont déjà conservées sous `fichiers/pokemon-z-battle/animations/`.

Manifeste des chemins supplémentaires et alias : [REUNION_DX_GRAPHICS_EFFECTS_PATH_MANIFEST.json](REUNION_DX_GRAPHICS_EFFECTS_PATH_MANIFEST.json). Manifeste EBDX mis à jour : [REUNION_DX_EBDX_ANIMATIONS_TRANSITIONS_IMPORT_MANIFEST.json](REUNION_DX_EBDX_ANIMATIONS_TRANSITIONS_IMPORT_MANIFEST.json).

Le contrôle porte sur la présence et l'identité des fichiers, pas sur la complétude fonctionnelle des séquences, leurs timings, leur association aux mouvements ou leur compatibilité moteur.

## Complément MODTS — overlays

Deux overlays du pack MODTS Re:Union DX ont été classés dans `fichiers/reunion-dx/Graphics/MODTS/Overlays/`, sans modification des originaux.

- Manifeste : [REUNION_DX_MODTS_OVERLAYS_IMPORT_MANIFEST.json](REUNION_DX_MODTS_OVERLAYS_IMPORT_MANIFEST.json).


## Total Re:Union DX — état vérifié au 24/12/2026

- EBDX Animations + Transitions : 728 fichiers uniques (840 chemins source, 112 alias).
- Graphics Animations / Battle animations / Fogs / Transitions : 230 nouveaux fichiers uniques.
- Overlays MODTS : 2 nouveaux fichiers uniques.

**Total Re:Union DX conservé dans cette catégorie : 960 fichiers uniques.** Les chiffres comptent les fichiers binaires uniques de destination, pas les alias source.


## Chemins EBDX Pictures préservés

Le contrôle des 44 fichiers de `assets/reunion-dx/library/Graphics/EBDX/Pictures/` a confirmé que 42 chemins étaient déjà présents à l'identique. Deux chemins d'origine manquaient, alors que leur contenu était déjà représenté ailleurs : `Evolution/evobg.png` et `Evolution/ray.png`. Ils ont été ajoutés comme alias Git sous `fichiers/reunion-dx/Graphics/EBDX/Pictures/Evolution/` pour préserver les chemins attendus par la structure EBDX.

- [Manifeste des deux alias](REUNION_DX_EBDX_PICTURES_PATH_ALIASES.json).
- Aucun contenu graphique nouveau n'a été dupliqué ; les blobs source sont réutilisés.


## Chemin SPORTBALL — Battle animations

Le lot source `assets/reunion-dx/library/Graphics/Battle animations/` compte 94 chemins. Le contenu de `ball_SPORTBALL_open.png` était déjà archivé sous le nom `ball_POKEBALL_open.png`, mais le chemin source SPORTBALL manquait. Un alias exact a été ajouté pour préserver cette variante ; les 94 chemins source sont maintenant conservés.

- [Manifeste de l'alias](REUNION_DX_BATTLE_ANIMATIONS_PATH_ALIAS.json).
