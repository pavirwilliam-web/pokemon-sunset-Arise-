# Sac — Interface Galar

**Référence retenue :** sac de Pokémon Épée / Bouclier, interprété en pixel art.

Ressources sources : `assets/ui/galar/montmoguri/graphics/bag/swsh/` (13 fichiers : 8 PNG et 5 BIN).

Éléments repérés : planches de fond et de tuiles, sélection de poche, défilement, bouton de sélection, argent, prix et emplacements d'équipe.

Les icônes d'objets affichées dans le sac restent dans `assets/items/pokesprite/` ; elles ne sont pas recopiées dans ce dossier.

**À contrôler avant intégration :** rendu visuel, découpage des spritesheets, dimensions, palette, lisibilité sur petit écran, navigation tactile et adaptation navigateur/Android. Les fichiers BIN sont spécifiques à la structure graphique GBA d'origine.


## Comparaison avec les références Galar — premier contrôle


### Références consultées

- [Démonstration Montmoguri — SwSh Bag Menu](https://github-wiki-see.page/m/TeamAquasHideout/Team-Aquas-Asset-Repo/wiki/Feature-Branches) : trois images de démonstration sont répertoriées pour la reproduction pixelisée du sac.
- [Présentation illustrée du sac Épée / Bouclier — PokéKalos](https://www.pokekalos.fr/jeux/switch/pokemonepeepokemonbouclier/articles-sac-et-interface-1520.html) : décrit la refonte graphique et les compartiments du sac.
- [Liste des poches du sac Épée / Bouclier — Bulbapedia](https://bulbapedia.bulbagarden.net/wiki/List_of_items_by_pocket_in_Pok%C3%A9mon_Sword_and_Shield) : documente neuf poches dans la version complète de Sword/Shield.

### Comparaison des éléments

| Élément à retrouver dans l'écran | Ressource Montmoguri déjà inventoriée | Contrôle / amélioration à prévoir |
|---|---|---|
| Fond et composition de la fenêtre | `tiles.png` | Reconstituer la composition complète à partir de la démonstration ; ne pas traiter la planche comme un écran fini. |
| Poches / catégories | `pocket_arrows.png`, `tiles.png` | Vérifier que chaque catégorie est identifiable et que la navigation reste compréhensible sur téléphone. Ne pas figer le nombre ni les catégories du jeu officiel sans validation des objets propres à Sunset Arise. |
| Objet sélectionné | `hover_slot.png` | Garder un état de sélection très lisible ; prévoir un état tactile/focus distinct du simple survol souris. |
| Défilement | `scroll_thumb.png` | Agrandir la zone interactive, tout en conservant le pixel art net. |
| Argent | `money.png` | Vérifier le rendu du compteur et l'intégration de la monnaie du jeu ; ne pas confondre le visuel avec la logique économique. |
| Commande de validation | `select_button.png` | Adapter les indications à la manette, au clavier et au tactile. |

### Conclusion du premier contrôle

Les ressources connues couvrent plusieurs composants nécessaires, mais la liste actuelle ne prouve pas à elle seule que tous les états de l'écran officiel sont couverts. La priorité est de comparer la composition générale de la démo Montmoguri avec l'organisation du sac officiel, puis de combler les éventuels manques sans remplacer les éléments déjà adaptés au pixel art.

**À ne pas importer automatiquement :** les catégories ou éléments officiels qui ne correspondent pas aux objets et mécaniques effectivement retenus pour Sunset Arise. Les neuf poches de Sword/Shield constituent une référence d'organisation, pas une décision de conception déjà adoptée pour notre jeu.

**Statut de comparaison :** références documentaires identifiées ; comparaison structurelle effectuée à partir de l'inventaire existant ; superposition pixel par pixel et validation de l'écran final non effectuées.
