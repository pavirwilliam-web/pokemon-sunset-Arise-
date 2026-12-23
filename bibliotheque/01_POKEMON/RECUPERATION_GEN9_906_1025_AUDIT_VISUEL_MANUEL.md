# Audit visuel manuel — GIF de combat Gen 9 ciblés

Date : 23 décembre 2026  
Dépôt : `pavirwilliam-web/pokemon-sunset-Arise-`  
Run GitHub Actions : [51409882355](https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/51409882355)  
Artefact des planches : [gen9-battle-gif-visual-audit](https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/51409882355/artifacts/17695563036)

## Périmètre

Espèces contrôlées par numéro de Pokédex national : 990, 991, 992, 993, 994, 995, 1006, 1008, 1010, 1017, 1022, 1023, 1024 et 1025.

Pour chaque espèce, les quatre fichiers suivants ont été contrôlés :
- face normale ;
- dos normal ;
- face shiny ;
- dos shiny.

## Résultat technique

- Fichiers attendus : 56.
- Fichiers lisibles par Pillow : 56.
- Fichiers manquants : 0.
- Lignes de métadonnées : 56.
- GIF mono-image : 0.
- Nombre d'images par GIF : 4 à 137 pour les vues de face ; 4 à 80 pour les vues de dos.
- Dimensions observées : face 49–108 × 54–100 px ; dos 44–95 × 52–131 px.

Le workflow s'est terminé avec succès. Les planches montrent pour chaque GIF un échantillon début / milieu / fin.

## Contrôle visuel des quatre planches

- Les sprites sont visibles, nets et en pixel art ; aucun fichier manifestement corrompu n'apparaît dans les planches.
- Les vues de face et de dos sont disponibles pour les 14 espèces.
- Les variantes shiny sont présentes et montrent des palettes alternatives sur les planches.
- Les fonds sont transparents.
- Les dimensions et proportions varient selon les espèces ; cela n'est pas en soi une anomalie, mais le cadrage devra être validé dans le moteur de combat.

## Décision de classement

**VALIDÉS pour présence, lisibilité et contrôle visuel préliminaire.**

**NON VALIDÉS comme choix artistique définitif.** Le rendu est du pixel art moderne de sprites de combat ; les planches ne démontrent pas une conformité exacte au style Pokémon Rouge/Bleu, ni une correspondance complète avec le rendu DS/5G recherché pour le projet.

Avant intégration définitive :
1. tester les 56 GIF en lecture réelle dans un aperçu de combat ;
2. contrôler la vitesse, les boucles, les éventuels sauts de position et le centrage ;
3. comparer un échantillon à la direction artistique retenue pour Sunset Arise ;
4. conserver ces fichiers comme candidats tant que ces contrôles ne sont pas achevés.

Aucun fichier GIF source n'a été modifié par cet audit.
