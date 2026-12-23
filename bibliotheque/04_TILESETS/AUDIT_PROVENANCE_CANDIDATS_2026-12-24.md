# Vérification des provenances et licences — candidats tilesets (24/12/2026)

Ce relevé documente les quatre PNG recensés dans `AUDIT_CANDIDATS_TILES_2026-12-24.md`. Il distingue l'identification de la source, la licence déclarée par la source et la validation de l'identité du fichier local. Une licence déclarée pour un pack ne prouve pas automatiquement que chaque fichier local en provient.

## Résultats

| Fichier local | Source retrouvée | Auteur indiqué | Licence constatée | Décision |
|---|---|---|---|---|
| `tiletest.png` | [Ritpop — Modern Houses Tileset TopDown](https://ritpop.itch.io/modern-houses-tileset-topdown) | DavidR / Ritpop | CC0 déclaré dans la description de l'auteur | Source et licence identifiées ; identité du fichier à confirmer par comparaison du binaire avec le téléchargement original |
| `punyworld-overworld-tileset.png` | [Shade — 16x16 Puny World](https://merchant-shade.itch.io/16x16-puny-world) ; [entrée OpenGameArt](https://opengameart.org/content/16x16-puny-world-tileset) | Kurt Gabriel Sotelo (Shade) | CC0 1.0 indiqué sur la page itch.io et dans les métadonnées OpenGameArt | Source et licence identifiées ; identité du fichier à confirmer par comparaison du binaire avec le téléchargement original |
| `punyworld-dungeon-tileset.png` | [Shade — 16x16 Puny Dungeon](https://merchant-shade.itch.io/16x16-puny-dungeon) ; [entrée OpenGameArt](https://opengameart.org/content/16x16-puny-dungeon-tileset) | Shade | OpenGameArt référence le pack sous CC0 ; la page itch.io affiche aussi CC0 dans son texte de licence, mais ses métadonnées indiquent « Asset license: Creative Commons Attribution 4.0 International » | **Licence contradictoire entre les métadonnées itch.io et le texte/OGA : ne pas promouvoir en ressource validée avant clarification de la licence applicable** |
| `puny-trees-tileset.png` | Correspondance possible mais non établie avec [Crossing Lears — PunyTrees (Unity Rule Tile)](https://crossinglears.itch.io/puny-trees) | Crossing Lears pour le package Unity ; Shade est l'auteur du tileset Puny World d'origine | La page retrouvée décrit un package Unity Rule Tile, pas le PNG local ; aucune licence explicite exploitable ni correspondance binaire démontrée pour le fichier local | **Provenance et licence non établies : conserver en candidat non validé** |

## Notes importantes

- La page itch.io de Ritpop nomme explicitement le téléchargement `TILETEST.png` et indique que la licence est CC0. Le fichier du dépôt porte le nom normalisé `tiletest.png`, mais sa taille seule ne prouve pas qu'il s'agit du même binaire.
- La page itch.io Puny World décrit le pack comme une refonte de Miniworld et affiche CC0 1.0 Universal. Le fichier attendu est proposé directement sous le nom `punyworld-overworld-tileset.png`.
- Pour Puny Dungeon, ne pas ignorer la contradiction : le texte de la page dit CC0, alors que le champ de métadonnées de licence indique CC BY 4.0. L'entrée OpenGameArt référence le pack comme CC0. Demander confirmation à l'auteur ou conserver le statut bloqué avant publication.
- La page Crossing Lears décrit une règle Unity prête à l'emploi pour les arbres de Shade's Puny World et propose un fichier `PunyTrees.unitypackage`. Cela ne suffit pas à attribuer cette provenance au PNG local `puny-trees-tileset.png`.
- Même pour les lots dont la licence semble favorable, la compatibilité artistique et technique avec le projet reste à évaluer séparément. Aucune promotion automatique dans les ressources validées n'est faite ici.

## Actions de suivi nécessaires

1. Comparer les SHA-256 des quatre fichiers locaux avec les PNG extraits des archives originales téléchargées depuis les pages des auteurs.
2. Pour Puny Dungeon, obtenir une clarification de l'auteur sur la licence applicable à la version distribuée.
3. Pour Puny Trees, retrouver le fichier source exact et sa licence ; à défaut, écarter le PNG de la bibliothèque utilisable.
4. Faire l'inspection visuelle et la vérification des dimensions/grilles après établissement de la provenance.

Aucun fichier graphique n'a été déplacé, modifié ou converti pendant cette vérification.


## Mise à jour du contrôle des binaires — 24/12/2026

Les pages sources ont été reconsultées :
- Puny World confirme le fichier distribué `punyworld-overworld-tileset.png` et le champ de licence CC0 1.0 Universal.
- Puny Dungeon confirme le fichier distribué `punyworld-dungeon-tileset.png`, mais son champ de métadonnées de licence affiche CC BY 4.0 alors que le visuel du texte de licence annonce CC0. Le statut reste bloqué.
- Puny Trees reste un package Unity Rule Tile (`PunyTrees.unitypackage`) ; cela ne prouve toujours pas la provenance du PNG local.
- Modern Houses reste associé au téléchargement `TILETEST.png` et à une déclaration CC0 de l'auteur.

**Comparaison SHA-256 non effectuée :** les téléchargements binaires originaux n'ont pas pu être récupérés dans cet environnement de vérification. Aucune égalité de hash n'est donc revendiquée. Les deux candidats Puny World et Modern Houses gardent le statut « source/licence identifiées, identité binaire à confirmer ». Puny Dungeon et Puny Trees restent non validés.

Sources reconsultées : [Puny World — itch.io](https://merchant-shade.itch.io/16x16-puny-world), [Puny Dungeon — itch.io](https://merchant-shade.itch.io/16x16-puny-dungeon), [Puny Trees — itch.io](https://crossinglears.itch.io/puny-trees), [Modern Houses — itch.io](https://ritpop.itch.io/modern-houses-tileset-topdown).
