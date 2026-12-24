# Inventaire historique des ressources d'interface Galar/Montblanc

> **Statut depuis le 24 décembre 2026 :** Galar/Montblanc n'est plus la référence principale de l'interface. Pokémon Royal a pris cette place. Les 122 ressources recensées ici restent conservées comme réserve et ne peuvent compléter Royal que lorsqu'un élément UI nécessaire est absent de Royal.

# Inventaire des ressources d'interface Galar retenues

Les ressources binaires sont conservées dans `assets/ui/galar/montmoguri/`. Cette page sert de registre de bibliothèque et évite de dupliquer les fichiers.

| Famille | Dossier source | Nombre | Utilisation prévue |
|---|---|---:|---|
| Sac | `graphics/bag/swsh/` | 13 | Sac, poches, sélection, argent et prix |
| Chiffres / flèches | `graphics/fonts/` | 5 | Numéros et continuation de texte |
| Interface commune | `graphics/interface/swsh/` | 6 | Curseur, catégories, statuts, quantité |
| Popup de carte | `graphics/map_popup/` | 1 | Indicateur de lieu |
| Équipe | `graphics/party_menu/swsh/` | 13 | Liste de l'équipe, capacités et objets tenus |
| PC | `graphics/pokemon_storage/swsh/` | 56 | Boîtes, grille, marqueurs et fonds |
| Résumé Pokémon | `graphics/summary_screen/swsh/` | 23 | Pages du résumé, informations et icônes |
| Fenêtres de texte | `graphics/text_window/` | 4 | Boîtes de dialogue et nom |
| Types | `graphics/types/swsh/` | 1 | Icônes de types d'attaques |
| **Total** | | **122** | |

## Comptage par format

- PNG : 71
- BIN : 48
- PAL : 3

## Fichiers hors du dossier UI mais liés à son usage

- Icônes d'objets : `assets/items/pokesprite/items/` et `assets/items/pokesprite/items-outline/`.
- Données de correspondance PokéSprite : `assets/items/pokesprite/data/`.
- Sprites Pokémon d'équipe/PC : `assets/pokemon/box/`.

Ces éléments restent dans leurs catégories propres et ne sont pas copiés dans `03_INTERFACE`.

## Provenance et autorisation

- Source Montblanc / montmoguri : https://github.com/montmoguri/pokeemerald-expansion
- Branches graphiques utilisées : `swsh_bag_menu`, `swsh_party_menu`, `swsh_storage_system`, `swsh_summary_screen`, `swsh_map_popups`, `swsh_message_box`.
- La permission de republication pour le projet a été déclarée par le propriétaire du projet.
- Crédits amont conservés dans `docs/third-party/montmoguri/README.md` et `docs/third-party/montmoguri/CREDITS.md`.
- Source PokéSprite : https://github.com/msikma/pokesprite ; licence et contributeurs conservés dans `docs/third-party/pokesprite/`.

## Règle de rangement

La bibliothèque `bibliotheque/03_INTERFACE/` conserve les décisions, fiches de contrôle et chemins de référence. Les fichiers binaires originaux restent dans `assets/` pour éviter les doublons et garder une seule source de vérité.


## Vérification d'intégrité du miroir — 24 décembre 2026

- Source : assets/ui/galar/ — 122 fichiers, 121 blobs uniques.
- Destination : bibliotheque/03_INTERFACE/fichiers/galar/ — 122 fichiers.
- Arbres Git source et destination identiques : SHA d'arbre 3148cb8832b6ac8d9b95721fdeadae2e8bd525c7.
- Répartition confirmée : 71 PNG, 48 BIN et 3 PAL ; aucun chemin manquant ou modifié.

Cette vérification confirme la conservation des fichiers, pas leur compatibilité directe avec le moteur web/Android. Les 48 BIN et 3 PAL restent soumis au pipeline de conversion documenté dans SPECIFICATION_CONVERSION_ASSETS_GALAR.md. Le HUD dédié n'existe pas dans le pack et reste à concevoir séparément. Depuis le 24 décembre 2026, Galar/Montblanc est une réserve secondaire ; Pokémon Royal est la base principale de l'interface.
