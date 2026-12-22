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

**Historique :** au premier relevé, les PNG n'avaient pas encore été ouverts. Le contrôle a depuis été achevé pour les 11 PNG du résumé ; voir le bilan visuel complet plus bas. L'écran final n'est ni assemblé ni validé sur téléphone.


## Inspection visuelle ciblée — résumé Pokémon

PNG récupéré depuis le dépôt et ouvert : `move_slot.png` (**32 × 80 px**, palette indexée). Il s'agit d'un élément vertical étroit de case/cadre de capacité, avec un bord coloré et une zone intérieure sombre. Il ne représente pas à lui seul une liste de capacités complète ni une page de résumé.

**Historique :** cette première inspection portait sur un seul composant. Les inspections ultérieures ont couvert les 11 PNG ; voir le bilan complet plus bas. Les pages complètes et leur assemblage ne sont pas encore validés.


## Inspection visuelle supplémentaire — planche du résumé

PNG récupéré depuis le dépôt et ouvert : `summary_screen/swsh/tiles.png` (**128 × 192 px**). Cette planche verticale regroupe plusieurs fragments graphiques : motifs/cadres, petits indicateurs et éléments de présentation. Elle n'est pas une capture d'écran ni une page de résumé assemblée. Son découpage et l'affectation exacte des fragments aux différentes pages doivent être confirmés avec la démonstration Montmoguri.

**Historique :** à cette étape intermédiaire, seuls `move_slot.png` et `tiles.png` avaient été ouverts. Le contrôle visuel a depuis été complété pour les 11 PNG. Les ressources Tera restent exclues ; les éléments Dynamax/Gigamax et concours restent en attente/hors sélection active. Aucune page complète ni compatibilité web/Android n'est validée.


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


## Adaptation tactile — spécification du résumé navigateur / Android

Cette spécification décrit le comportement attendu dans Sunset Arise ; elle ne prétend pas que le résumé est déjà assemblé ou fonctionnel.

### Navigation entre pages

- Présenter les pages comme des onglets ou boutons clairement identifiés, avec la page active visuellement marquée.
- Autoriser le balayage horizontal entre pages en complément des boutons précédent/suivant ; le balayage ne doit pas être l'unique méthode.
- Conserver une commande Retour/fermeture toujours visible.
- Ne pas reprendre les raccourcis physiques de la démo GBA comme seule navigation.

### Présentation des informations

- Page générale : espèce, surnom, niveau, types, talent, objet tenu et informations essentielles.
- Page mémo : origine, date/lieu si disponibles dans les données, caractère/nature et caractéristique.
- Page statistiques : six statistiques de base calculées, IV et EV selon les données disponibles et les règles du jeu.
- Page capacités : quatre emplacements, type, puissance, précision, PP et description ; le détail d'une capacité s'ouvre au toucher.
- Page œuf : compteur d'éclosion uniquement pour un œuf, avec texte clair sur la progression restante.
- Les indicateurs de statut, genre et shiny restent cohérents entre équipe, PC et résumé ; une même information ne doit pas changer de signification selon l'écran.

### Ergonomie téléphone et lisibilité

- Éviter de comprimer toutes les statistiques et descriptions sur une seule page étroite ; autoriser un défilement vertical local si nécessaire.
- Les valeurs IV/EV doivent rester lisibles sans zoom obligatoire. Prévoir des libellés complets ou une aide au toucher pour les abréviations.
- Les descriptions longues doivent revenir à la ligne sans déformer les cadres pixel art.
- Les zones tactiles des onglets, flèches et capacités doivent être plus grandes que les éléments pixelisés eux-mêmes.
- L'arrière-plan animé, s'il est conservé, ne doit pas réduire le contraste ni provoquer de mouvement gênant ; prévoir une option de réduction/désactivation de l'animation.
- Conserver le style pixel art net ; les textes et valeurs dynamiques doivent être rendus proprement à différentes densités d'écran.

### Règles de cohérence et exclusions

- Les données affichées proviennent du Pokémon réellement sélectionné, quel que soit le point d'entrée (équipe, PC ou autre écran).
- L'ouverture du résumé depuis l'équipe ou le PC doit permettre un retour au même écran et au même Pokémon sélectionné.
- Les informations Téra sont exclues. Dynamax/Gigamax et concours restent désactivés tant qu'une décision de conception ne les réintroduit pas explicitement.
- Les informations d'amitié et PSS ne sont pas encore retenues : leur utilité doit être confirmée avant de leur réserver une place permanente.

### Points à trancher lors du prototype

- Nombre définitif de pages et libellés français.
- Placement des IV/EV (page dédiée ou sous-vue de la page statistiques).
- Présentation des descriptions de capacités et des valeurs longues.
- Animation de fond et option de réduction du mouvement.
- Priorité portrait/paysage sur téléphone.

**Statut :** spécification tactile rédigée ; aucune page complète n'est assemblée et aucune interaction n'est testée sur navigateur/Android.


## Comparaison visuelle avec la capture officielle Sword/Shield

La capture officielle [SS Summary 1 — Bulbagarden Archives](https://archives.bulbagarden.net/wiki/File:SS_summary_1.jpg) a été ouverte en pleine résolution (1 280 × 720) et inspectée directement.

Constats visibles :
- bande supérieure rouge avec icônes de navigation entre les pages ;
- colonne d'informations à gauche : nom, type, dresseur d'origine, ID, expérience et progression vers le niveau suivant ;
- zone inférieure gauche dédiée à l'objet tenu et à sa description ;
- grande zone de présentation du Pokémon à droite sur un fond clair ;
- nom du Pokémon résumé, niveau et indicateurs dans une barre supérieure noire ;
- commandes de changement de marques et retour en bas.

**Pistes à confronter à Montmoguri :** vérifier la hiérarchie entre onglets, données d'identité, informations complémentaires, description d'objet et grande zone de présentation. Pour Sunset Arise, les valeurs doivent rester dynamiques et les onglets tactiles doivent être plus faciles à toucher que les petites icônes visibles sur la capture.

La capture officielle est une référence de composition, pas la démo pixel art Montmoguri. Les trois images de démonstration du résumé restent non récupérées et non inspectées.


## Registre complet des fichiers et compléments Pokémon Z

La liste exhaustive des fichiers Galar de cette rubrique et les ressources Pokémon Z correspondantes sont centralisées dans [INVENTAIRE_COMPLET_BIBLIOTHEQUE_INTERFACE.md](../../INVENTAIRE_COMPLET_BIBLIOTHEQUE_INTERFACE.md). Les fichiers Z restent dans `assets/pokemon-z/interface/` ; ils sont référencés comme compléments de cette rubrique, sans déplacer ni dupliquer les sources. Les remarques de compatibilité présentes dans cette fiche sont conservées pour la phase ultérieure de conception des écrans et ne retirent aucun fichier du registre.
