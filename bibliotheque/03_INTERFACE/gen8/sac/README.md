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


## Inspection directe des démonstrations Montmoguri

La page [Feature Branches — Team Aqua's Asset Repo](https://github.com/TeamAquasHideout/Team-Aquas-Asset-Repo/wiki/Feature-Branches) répertorie trois GIF de démonstration pour le sac Sword/Shield de Montblanc. Les trois GIF ont pu être récupérés et ouverts directement.

### Éléments réellement visibles dans les deux démonstrations

- L'écran de démonstration est composé d'une colonne verticale d'icônes de poches à gauche.
- La poche active est nommée dans un bandeau supérieur ; les deux exemples ouverts montrent « Items » et « Poké Balls ».
- La liste des objets occupe la partie droite, avec une ligne sélectionnée et une quantité affichée à droite.
- Une zone de description apparaît en bas et présente le texte de l'objet sélectionné.
- La navigation entre les poches change le contenu de la liste et la description associée.
- Le fond et les cadres jaunes/orangés, la colonne d'icônes et le panneau de description forment ensemble l'écran ; les PNG isolés du dépôt ne suffisent pas à le reconstituer.

Les deux captures ouvertes montrent notamment une sélection d'objet dans la poche Items, puis une sélection dans la poche Poké Balls. Le troisième GIF confirme un autre état de la poche Items, avec des objets et quantités différents ; il complète les deux premiers exemples.

### Conséquences pour l'adaptation Sunset Arise

- Préserver cette composition générale Montmoguri : poches latérales, titre de poche, liste d'objets avec quantités et description de l'objet sélectionné.
- Ne pas décider automatiquement de reprendre à l'identique le nombre ou le classement des poches Sword/Shield ; les catégories définitives doivent correspondre aux objets et mécaniques retenus dans Sunset Arise.
- Sur téléphone, rendre chaque icône de poche et chaque ligne d'objet sélectionnable au toucher, avec une zone interactive plus grande que le dessin pixelisé.
- Prévoir un défilement vertical de la liste, une sélection persistante et un panneau de description qui reste lisible sans masquer les objets.
- Les commandes de validation et les actions contextuelles doivent être explicites au toucher ; ne pas dépendre uniquement des boutons de manette ou d'un survol souris.

**Statut de cette comparaison :** les trois GIF de démonstration Montmoguri ont été ouverts et observés ; composition générale du sac, changement de poche, liste, quantités et description sont confirmés visuellement. Les autres états d'interaction, l'assemblage pixel-perfect et le portage web/Android restent à contrôler.

## Registre complet des fichiers et compléments Pokémon Z

La liste exhaustive des fichiers Galar de cette rubrique et les ressources Pokémon Z correspondantes sont centralisées dans [INVENTAIRE_COMPLET_BIBLIOTHEQUE_INTERFACE.md](../../INVENTAIRE_COMPLET_BIBLIOTHEQUE_INTERFACE.md). Les fichiers Z restent dans `assets/pokemon-z/interface/` ; ils sont référencés comme compléments de cette rubrique, sans déplacer ni dupliquer les sources. Les remarques de compatibilité présentes dans cette fiche sont conservées pour la phase ultérieure de conception des écrans et ne retirent aucun fichier du registre.
