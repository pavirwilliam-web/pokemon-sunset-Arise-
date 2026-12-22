# Résumé Pokémon — Interface Galar

Ressources sources : `assets/ui/galar/montmoguri/graphics/summary_screen/swsh/` (23 fichiers : 11 PNG, 11 BIN et 1 PAL).

## Références Sword/Shield

- [Résumé Pokémon — page 1, Bulbagarden Archives](https://archives.bulbagarden.net/wiki/File:SS_summary_1.jpg) — capture 1 280 × 720.
- [Résumé Pokémon — page 2, Bulbapedia](https://bulbapedia.bulbagarden.net/wiki/File:SS_summary_2.jpg) — capture 1 280 × 720.
- [Résumé Pokémon — page de description](https://archives.bulbagarden.net/wiki/File:SS_summary_2_desc.png) — capture 1 280 × 720.
- [Documentation générale de l'écran de résumé](https://bulbapedia.bulbagarden.net/wiki/Summary_screen).

## Ressources Montmoguri recensées

**PNG :** `tiles.png`, `move_slot.png`, `page_arrows.png`, `gender_icons.png`, `shiny_icon.png`, `pokerus_cured_icon.png`, `heart.png`, `contest_hearts.png`, `dynamax_levels.png`, `gigantamax.png`, `tera_types.png`.

**BIN / PAL :** 11 BIN et 1 PAL, données du moteur d'origine qui ne doivent pas être chargées directement dans le navigateur ou Android.

## Comparaison structurelle

| Élément du résumé | Ressources Montmoguri | Contrôle / amélioration |
|---|---|---|
| Fond, cadres et composition | `tiles.png` | Reconstituer les pages à partir de la démo Montmoguri et des captures ; la planche seule n'est pas un écran. |
| Navigation | `page_arrows.png` | Contrôler les états actif/inactif et prévoir une commande tactile claire. |
| Informations générales | `tiles.png` et données dynamiques | Afficher nom, niveau, types, talent, objet tenu et informations pertinentes du Pokémon. |
| Statistiques | `tiles.png` et données du Pokémon | Présenter les six statistiques ; prévoir IV/EV selon les besoins compétitifs du jeu. |
| Capacités | `move_slot.png` | Afficher nom, type, puissance, précision et PP à partir des données réelles. |
| Indicateurs | `gender_icons.png`, `shiny_icon.png`, `pokerus_cured_icon.png` | Contrôler visibilité et usage exact de chaque marqueur. |
| Concours / Dynamax / Téracristal | `contest_hearts.png`, `dynamax_levels.png`, `gigantamax.png`, `tera_types.png` | Ne pas intégrer automatiquement ; les éléments incompatibles restent exclus ou en attente. |

## Décisions pour Sunset Arise

- Montmoguri reste la base visuelle ; les captures Sword/Shield guident les améliorations.
- Organiser les informations en pages distinctes, navigables au tactile, clavier et manette.
- Les valeurs doivent provenir des données réelles du Pokémon et non être dessinées en dur dans les images.
- Préserver la lisibilité sur téléphone, notamment pour les statistiques et les capacités.
- La Téracristallisation est exclue ; `tera_types.png` ne fait pas partie de la sélection active.
- Les éléments Dynamax/Gigamax et concours ne sont pas validés pour le jeu.

## Statut

**Références de pages Sword/Shield identifiées ; ressources Montmoguri inventoriées ; comparaison structurelle documentée.** Les PNG du résumé n'ont pas encore été inspectés visuellement dans le dépôt. Dimensions, transparences, pixels, découpage et rendu restent à contrôler. L'écran final n'est ni assemblé ni validé sur téléphone.


## Inspection visuelle ciblée — résumé Pokémon

PNG récupéré depuis le dépôt et ouvert : `move_slot.png` (**32 × 80 px**, palette indexée). Il s'agit d'un élément vertical étroit de case/cadre de capacité, avec un bord coloré et une zone intérieure sombre. Il ne représente pas à lui seul une liste de capacités complète ni une page de résumé.

**Limite :** inspection d'un seul composant. La planche `tiles.png`, les flèches de pages, icônes de genre/shiny et les autres PNG restent à examiner. Les pages complètes et leur assemblage ne sont donc pas encore validés.


## Inspection visuelle supplémentaire — planche du résumé

PNG récupéré depuis le dépôt et ouvert : `summary_screen/swsh/tiles.png` (**128 × 192 px**). Cette planche verticale regroupe plusieurs fragments graphiques : motifs/cadres, petits indicateurs et éléments de présentation. Elle n'est pas une capture d'écran ni une page de résumé assemblée. Son découpage et l'affectation exacte des fragments aux différentes pages doivent être confirmés avec la démonstration Montmoguri.

**Bilan résumé actualisé :** deux PNG ont maintenant été ouverts directement depuis le dépôt (`move_slot.png` et `tiles.png`). La planche principale est inspectée visuellement, mais les autres PNG restent à contrôler. Les ressources Tera restent exclues ; les éléments Dynamax/Gigamax et concours restent en attente/hors sélection active. Aucune page complète ni compatibilité web/Android n'est validée.


## Inspection visuelle — autres PNG du résumé

Les neuf autres PNG de `summary_screen/swsh/` ont été récupérés et ouverts. Avec `tiles.png` et `move_slot.png` déjà inspectés, les **11 PNG du résumé sont maintenant tous visualisés**.

| Fichier | Dimensions | Observation visuelle | Décision pour Sunset Arise |
|---|---:|---|---|
| `contest_hearts.png` | 32 × 64 px | Planche verticale de petits cœurs colorés. | Hors sélection active tant que les concours ne sont pas retenus. |
| `dynamax_levels.png` | 16 × 176 px | Colonne de segments/repères colorés. | Mis de côté avec Dynamax. |
| `gender_icons.png` | 16 × 32 px | Deux symboles de genre empilés. | Candidat à conserver ; comparer au doublon PC et choisir une source commune si approprié. |
| `gigantamax.png` | 16 × 16 px | Petit symbole rose/vert. | Mis de côté avec Gigamax. |
| `heart.png` | 8 × 56 px | Colonne de petits cœurs rouges/verts. | Fonction exacte à confirmer dans la démo avant sélection. |
| `page_arrows.png` | 32 × 8 px | Bande de petites flèches de navigation. | Candidat à conserver et adapter au tactile. |
| `pokerus_cured_icon.png` | 8 × 8 px | Petit indicateur carré coloré. | Candidat ; signification et affichage à confirmer. |
| `shiny_icon.png` | 8 × 8 px | Petit indicateur shiny. | Candidat à conserver ; harmoniser avec la source PC. |
| `tera_types.png` | 16 × 336 px | Colonne de plusieurs icônes de types Téra. | Exclu : la Téracristallisation n'existe pas dans Sunset Arise. |

### Bilan visuel du résumé

Les 11 PNG du résumé ont été ouverts individuellement. Les ressources forment des planches verticales, des icônes ou des fragments ; elles ne constituent pas une page complète. Les éléments Dynamax, Gigamax, concours et Téra ne sont pas activés par leur simple présence dans le pack. Les candidats compatibles doivent encore être replacés dans leur contexte grâce à la démo Montmoguri. Aucune page complète ni compatibilité web/Android n'est validée.


## Contrôle fonctionnel de la démonstration Montmoguri (documentation source)

La page de documentation dédiée au résumé confirme que cette reproduction est un « demake » du résumé Sword/Shield et qu'elle reprend largement la structure du résumé de RavePossum (BW). Les fonctions explicitement documentées sont :

- coloration de nature pour signaler une nature modifiée par une menthe ;
- affichage configurable des IV/EV, icônes PSS, niveau d'amitié, Gigamax et type Téra ;
- icônes de types Sword/Shield, avec option de palette SV ;
- compteur de pas restant avant l'éclosion d'un œuf ;
- caractéristique du Pokémon sur la page mémo ;
- arrière-plan animé avec défilement.

**Transposition Sunset Arise :** conserver comme candidats fonctionnels les pages et informations IV/EV, nature, types, œuf, mémo/caractéristique et fond animé. Ne pas activer les informations Téra ni Gigamax. L'affichage PSS et l'amitié restent à confronter aux besoins du jeu. La source indique une compatibilité avec la branche master de pokeemerald-expansion, mise à jour vers 1.15.0 en mars 2026 ; ce détail décrit la dépendance du projet GBA d'origine, pas une compatibilité web/mobile de Sunset Arise.

La documentation source indique également que la branche Party Menu peut être combinée proprement avec le résumé (note datée du 29 mai 2026). C'est une indication de cohérence entre les deux démos, non une validation de leur portage dans notre projet.

Référence : https://github-wiki-see.page/m/montmoguri/pokeemerald-expansion/wiki/Sword-%26-Shield-Summary-Screen
