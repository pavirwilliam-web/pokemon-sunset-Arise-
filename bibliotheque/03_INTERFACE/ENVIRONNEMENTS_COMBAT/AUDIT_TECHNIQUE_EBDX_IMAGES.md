# Audit technique des images EBDX

Rapport automatisé des propriétés réelles des fichiers sources. Les originaux sont ouverts en lecture seule ; aucune conversion ni modification n'est effectuée.

- Fichiers examinés : **99**
- Erreurs d'ouverture/lecture : **0**
- Images animées : **1**
- Fichiers avec transparence/alpha : **83**
- Fichiers de 1 Mio ou plus : **2**

## Répartition par dossier

- **base** : 4 fichiers ; dimensions distinctes : 384×182.
- **battlebg** : 26 fichiers ; dimensions distinctes : 256×192, 304×234, 384×308.
- **elements** : 69 fichiers ; dimensions distinctes : 11×11, 1200×400, 140×140, 14976×308, 1536×128, 15×15, 210×210, 220×220, 23×12, 240×240, 36×56, 37×38, 384×100, 384×102, 384×105, 384×128, 384×140, 384×18, 384×180, 384×188, 384×192, 384×308, 384×64, 384×98, 400×400, 402×192, 420×98, 46×46, 4×4, 500×96, 512×192, 59×116, 61×102, 62×150, 64×149, 68×116, 68×78, 708×120, 708×167, 74×116, 768×194, 77×36, 8100×240, 8×8.

## Fichiers animés

- `assets/reunion-dx/library/Graphics/EBDX/Battlebacks/battlebg/Test.gif` — 304×234, 6 frames, 10945 octets.

## Fichiers volumineux (≥ 1 Mio)

- `assets/reunion-dx/library/Graphics/EBDX/Battlebacks/elements/matrix-27.png` — 8100×240, 4402318 octets, mode RGBA.
- `assets/reunion-dx/library/Graphics/EBDX/Battlebacks/elements/starfield-39.png` — 14976×308, 2637149 octets, mode RGB.

## Erreurs de lecture

- Aucune.

## Contrôle visuel

Trois planches de contact sont générées en artefacts GitHub Actions : `contact-sheet-base.jpg`, `contact-sheet-battlebg.jpg` et `contact-sheet-elements.jpg`. Les transparences sont prévisualisées sur damier. Les planches sont des aperçus réduits et ne remplacent pas l'inspection à résolution native.

Le JSON et le CSV contiennent les dimensions, le format, le mode couleur, l'indication de transparence, le nombre d'images/frames, la taille et le SHA-256 de chaque fichier.

Cet audit technique ne valide pas les droits, l'adéquation artistique, les associations de couches ou les performances en jeu. Les originaux restent inchangés.
