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


## Audit complémentaire de lecture réelle — 23 décembre 2026

Run GitHub Actions : [51410757642](https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/51410757642)  
Artefact des quatre aperçus animés et des métriques : [gen9-animation-playback-audit](https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/51410757642/artifacts/17696910156)

### Résultat automatisé

- 56/56 GIF lisibles ; aucun fichier manquant ; aucune erreur de décodage.
- Quatre planches animées synchronisées générées : face normale, dos normal, face shiny et dos shiny.
- Pas de modification ni de recompression des GIF sources.
- Les 56 GIF indiquent une métadonnée de boucle infinie (`loop=0`).
- Nombre d'images : 4 à 137 par GIF.
- Durée totale mesurée : 720 à 12 600 ms.
- Durée d'image observée : 50 à 540 ms.
- Tous les fichiers disposent de transparence.

### Points à revoir à l'œil

Les plus fortes variations du centre de la boîte visuelle sont :
- National Dex 992, face : 18 px horizontalement.
- National Dex 1008, face : 17,5 px horizontalement ; dos : 25 px verticalement.
- National Dex 1024, face : 17 px horizontalement et 26 px verticalement.

Ces valeurs sont des indicateurs de mouvement, pas des défauts confirmés. Il faut lire les aperçus animés pour déterminer si les déplacements sont intentionnels, si le sprite reste correctement cadré et si la boucle est visuellement propre.

### Décision mise à jour

**VALIDÉS techniquement pour lecture et génération d'aperçus : 56/56.** Les quatre planches animées rendent possible le contrôle de la séquence complète, au lieu du seul échantillonnage début/milieu/fin.

**Toujours non validés pour intégration définitive.** Le contrôle humain de la fluidité, des boucles, du centrage en scène de combat et de la cohérence artistique reste à faire. Les espèces 992, 1008 et 1024 sont à examiner en priorité. Aucun changement n'a été apporté aux GIF sources.


## Contrôle humain ciblé des aperçus — espèces prioritaires

Contrôle effectué sur cinq instants de lecture pour les variantes face/dos et normal/shiny des espèces 992, 1008 et 1024. Il s'agit d'un premier tri visuel des aperçus synchronisés, pas encore d'une validation image par image de chaque GIF.

### Observations

- **National Dex 992 — face :** silhouette et placement globalement stables ; mouvement visible des membres. Dérive mesurée de 18 px horizontalement, sans décentrage évident sur les cinq vues.
- **National Dex 992 — dos :** animation globalement stable, mais la dernière vue échantillonnée présente un assombrissement marqué du sprite par rapport aux vues précédentes, en normal comme en shiny. À vérifier pendant la lecture continue pour distinguer un effet animé volontaire d'une transition de palette.
- **National Dex 1008 — face :** silhouette et cadrage visuellement cohérents sur les cinq vues.
- **National Dex 1008 — dos :** changement marqué de pose et de volume visible dans la vue autour de 3,6 s, avec une variation verticale de centre allant jusqu'à 25 px. Le phénomène semble lié à une pose d'animation, mais doit être vérifié en lecture continue pour écarter un saut de cadrage. Observé en normal et shiny.
- **National Dex 1024 — face :** le sprite alterne entre une silhouette sensiblement plus grande et une silhouette très réduite au milieu de la séquence. Les dimensions de boîte visuelle varient de 30 à 52 px en largeur et de 30 à 48 px en hauteur. Le phénomène est présent en normal et shiny ; il faut confirmer que cette variation correspond bien à l'animation attendue de la forme de base et non à un mélange de formes.
- **National Dex 1024 — dos :** silhouette et cadrage beaucoup plus stables sur les cinq vues.

### Décision après ce premier contrôle humain

- Aucun défaut certain ne justifie de supprimer ou modifier un GIF.
- Les variantes face de 992 et 1008 ainsi que les variantes dos de 1024 ne montrent pas de problème évident sur les échantillons examinés.
- Les variantes dos de 992 et 1008, et la face de 1024, restent **à vérifier en lecture continue** avant intégration.
- Ce contrôle ne couvre pas encore toutes les espèces de la sélection : les 11 autres espèces restent à examiner visuellement.


## Contrôle humain des 11 autres espèces — échantillons de lecture

Contrôle complémentaire des espèces 990, 991, 993, 994, 995, 1006, 1010, 1017, 1022, 1023 et 1025. Cinq instants (0, 25, 50, 75 et 100 % de la planche animée) ont été comparés pour les quatre variantes de chaque espèce. Ce contrôle reste un tri par échantillons et ne remplace pas une lecture humaine image par image.

### Observations

- **990 — face :** mouvement globalement cohérent, mais la pose devient très ramassée/enroulée sur l'échantillon à 75 %, puis revient à la pose habituelle. À vérifier en lecture continue pour confirmer que la transition est volontaire et fluide. **Dos :** stable sur les cinq échantillons.
- **991 — face et dos :** poses et cadrages cohérents ; aucune anomalie évidente sur les échantillons.
- **993 — face :** assombrissement très marqué à l'échantillon médian, visible en normal et shiny, puis retour à la palette habituelle. À vérifier en lecture continue (effet d'animation possible, mais transition de palette à confirmer). **Dos :** stable.
- **994 — face :** stable. **Dos :** variation de pose au milieu de la séquence, sans perte évidente de silhouette ni de cadrage ; semble compatible avec une animation normale, à confirmer en lecture continue.
- **995 — face et dos :** mouvement et cadrage cohérents ; aucune anomalie évidente sur les échantillons.
- **1006 — face et dos :** mouvement discret et cadrage cohérent ; aucune anomalie évidente.
- **1010 — face :** légère variation de luminosité/palette sur l'échantillon à 75 %, visible en normal et shiny ; à revoir en lecture continue. **Dos :** stable.
- **1017 — face et dos :** cadrage cohérent ; aucune anomalie évidente sur les échantillons.
- **1022 — face et dos :** poses et cadrages cohérents ; aucune anomalie évidente.
- **1023 — face et dos :** animation discrète et cadrage cohérent ; aucune anomalie évidente.
- **1025 — face :** changements de silhouette très marqués entre les échantillons (forme compacte, silhouette à appendices déployés, puis forme compacte), en normal et shiny. Cela peut être un mouvement de transformation volontaire, mais doit être vérifié en lecture continue avant validation. **Dos :** stable.

### Bilan consolidé du tri humain

- Les 14 espèces ont maintenant toutes fait l'objet d'un premier contrôle visuel par échantillons, sur les quatre variantes.
- **À revoir en lecture continue :** 992 dos, 1008 dos, 1024 face (contrôle précédent) ; 990 face, 993 face, 1010 face et 1025 face (présent contrôle).
- Les autres variantes examinées ne montrent pas de défaut évident sur les échantillons. Cela ne vaut pas validation définitive de leur fluidité ni de leur boucle.
- Aucun GIF source n'a été supprimé, remplacé, modifié ou recompressé.
- **Statut global :** 56/56 techniquement lisibles et contrôlées par échantillons ; intégration définitive toujours en attente de la vérification continue des sept points signalés et du test de cadrage dans une scène de combat.
