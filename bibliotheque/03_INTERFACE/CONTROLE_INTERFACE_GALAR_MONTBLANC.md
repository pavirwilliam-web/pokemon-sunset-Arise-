# Contrôle de la sélection d'interface — Galar / Montblanc

Date du contrôle : 22 décembre 2026  
Projet : Pokémon Sunset Arise  
Dossier de bibliothèque : `bibliotheque/03_INTERFACE/`

## Décision de sélection

La direction retenue pour l'interface est **une inspiration Pokémon Épée / Bouclier (Galar), en pixel art**. Le pack de ressources graphiques Montblanc / montmoguri déjà importé est conservé comme **base de référence visuelle et matière première d'adaptation**.

Cela ne signifie pas que l'interface du jeu est terminée, ni que les fichiers du pack sont déjà intégrables tels quels dans le moteur navigateur/Android.

## Contrôle du dépôt

Le dépôt contient bien le dossier source :

`assets/ui/galar/montmoguri/`

Inventaire du dossier au moment du contrôle :
- 122 fichiers au total ;
- 71 PNG ;
- 48 BIN ;
- 3 PAL ;
- 112 362 octets au total dans le dossier d'interface Galar.

Répartition :
| Famille | Fichiers |
|---|---:|
| Sac | 13 |
| Polices / chiffres / flèches | 5 |
| Interface commune | 6 |
| Popup de carte | 1 |
| Menu équipe | 13 |
| Stockage PC | 56 |
| Résumé Pokémon | 23 |
| Fenêtres de texte | 4 |
| Types | 1 |
| **Total** | **122** |

Le workflow d'import antérieur est confirmé réussi :
- Workflow : `.github/workflows/import-galar-ui-and-pokesprite.yml`
- Exécution : [50868236401](https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/50868236401)
- Conclusion GitHub : success.
- Commit de l'exécution : `ac4943be0e229e08e79eb1f321f7f193fd9733b4`.

## Contrôle visuel ciblé — sac Galar

Premier lot ouvert directement depuis le dépôt : `assets/ui/galar/montmoguri/graphics/bag/swsh/`.

Les 8 PNG de ce sous-dossier ont été visualisés :
| Fichier | Observation visuelle | Décision provisoire |
|---|---|---|
| `tiles.png` | Planche de petites tuiles graphiques servant de matière première à la composition du sac. | À conserver comme référence ; découpage et rendu à reconstruire. |
| `hover_slot.png` | Petit élément d'état de survol/sélection d'une case. | Candidat utile ; adapter l'état au tactile et au focus clavier. |
| `money.png` | Petit élément graphique lié à l'affichage de la monnaie. | Candidat utile ; vérifier lisibilité et association avec le compteur. |
| `pocket_arrows.png` | Flèches de navigation entre poches/catégories. | Candidat utile ; prévoir aussi des commandes tactiles explicites. |
| `scroll_thumb.png` | Curseur/poignée de barre de défilement. | Candidat utile ; agrandir la zone tactile sans flouter le pixel art. |
| `select_button.png` | Petit bouton portant l'indication « SEL ». | Référence secondaire ; adapter les libellés et commandes à l'interface web/mobile. |
| `hm.png` | Marqueur « HM ». | Ne pas intégrer automatiquement ; vérifier sa pertinence avec les mécaniques retenues. |
| `contest_hearts.png` | Petites icônes de cœurs liées aux concours. | Non retenu pour le sac de base à ce stade ; réexaminer seulement si une mécanique correspondante est documentée. |

**Bilan de ce premier lot :** les PNG examinés sont des composants isolés et une planche de tuiles, pas une interface de sac autonome. Ils fournissent une bonne base graphique de référence, mais il faudra reconstruire la disposition, les listes d'objets, les catégories, les états de sélection, les descriptions et les interactions dans notre propre interface. Les fichiers BIN du même sous-dossier ne sont pas validés par cette inspection visuelle.

Contrôle effectué : 8 PNG sur les 71 PNG du pack. Il s'agit d'un premier contrôle visuel ciblé, pas d'une validation complète du sac ni du pack entier.


## Contrôle visuel ciblé — menu de l'équipe

Deuxième lot ouvert directement depuis le dépôt : `assets/ui/galar/montmoguri/graphics/party_menu/swsh/`.

Les 6 PNG de ce sous-dossier ont été visualisés :
| Fichier | Observation visuelle | Décision provisoire |
|---|---|---|
| `held_item_info.png` | Petit bandeau graphique d'information sur l'objet tenu. | Candidat utile ; le texte et les données seront rendus par l'interface du jeu. |
| `hold_icons.png` | Petite planche d'icônes associées aux objets tenus/états. | Candidat à conserver ; vérifier chaque symbole et sa lisibilité à l'échelle téléphone. |
| `message_window.png` | Élément de cadre/fenêtre de message. | Candidat utile comme référence de cadre ; reconstruire le panneau et son texte dans notre UI. |
| `move_types.png` | Planche verticale d'icônes de types associées aux capacités. | Candidat utile ; vérifier la correspondance complète avec les types retenus et la lisibilité en petit format. |
| `select_frame.png` | Éléments de cadre/état de sélection des cases. | Candidat utile ; adapter les états sélectionné, focus et tactile. |
| `tiles.png` | Planche de tuiles avec fragments de cadres et éléments d'interface. | À conserver comme matière première ; découpage et assemblage à reconstruire. |

**Bilan de ce lot :** les PNG donnent des composants visuels pour les cases, la sélection, les objets tenus, les types de capacités et les fenêtres. Ils ne constituent pas à eux seuls un écran d'équipe complet affichant six Pokémon. Les sprites, noms, niveaux, PV, statuts et interactions devront être alimentés et rendus par le jeu à partir des données Pokémon déjà centralisées. Les 7 fichiers BIN du dossier ne sont pas validés par cette inspection visuelle et ne doivent pas être chargés directement dans la version web/Android.

Contrôle effectué : 6 PNG sur les 6 PNG du dossier équipe. Ce contrôle est visuel et ciblé ; il ne certifie pas encore la composition finale de l'écran ni les dimensions tactiles.

## Compatibilité technique

| Format / famille | Résultat du contrôle | Suite nécessaire |
|---|---|---|
| PNG | Fichiers graphiques présents ; les 8 PNG du sac ont fait l'objet d'une première inspection visuelle. | Continuer l'examen des 63 autres PNG ; vérifier dimensions, transparence, découpage et cohérence de chaque planche. |
| BIN | Données graphiques du moteur GBA source | Ne pas les charger directement dans le navigateur ou Android. Reconstruire les éléments visuels à partir des PNG ou convertir avec une procédure documentée. |
| PAL | Palettes de couleurs du moteur GBA source | Extraire/reconstruire les couleurs nécessaires dans le format de rendu du jeu. |
| Sac / équipe / PC / résumé | Familles présentes | Refaire la logique et les interactions dans notre propre interface ; les ressources seules ne fournissent pas le comportement. |
| Polices | Chiffres et flèches présents | Ce n'est pas une police complète ; contrôler les caractères français et choisir une police de texte complète. |

**Conclusion technique :** ressources graphiques utilisables comme références et sources à adapter ; pack non compatible « prêt à lancer » avec une application web/Android. Aucun script, plugin ou moteur de Montblanc n'est importé dans ce dossier de ressources.

## Points de vigilance propres à Pokémon Sunset Arise

- L'interface doit rester lisible sur téléphone et être utilisable au tactile.
- Le projet est en pixel art ; il faut conserver des pixels nets, sans flou de redimensionnement.
- La Téracristallisation est exclue du projet : `tera_types.png` est donc exclu de la sélection active, même s'il reste dans l'archive source importée.
- Les éléments Dynamax/Gigamax visibles dans le pack doivent être examinés selon les mécaniques effectivement retenues ; leur présence dans la source ne vaut pas validation automatique.
- Les icônes d'objets PokéSprite sont conservées dans `assets/items/pokesprite/`, sans duplication dans l'interface.
- Les sprites PC Pokémon restent dans `assets/pokemon/box/`, sans duplication.

## Contrôle restant avant validation finale

1. Examiner visuellement les 57 PNG restants (dimensions, spritesheets, couleurs, transparence, qualité et cohérence).
2. Continuer les contrôles par écran : sac, équipe, PC, résumé, dialogues, menu commun et HUD.
3. Déterminer précisément quelles planches sont conservées, adaptées ou écartées.
4. Reconstituer les composants nécessaires sans dépendre du moteur GBA.
5. Vérifier les écrans sur téléphone, notamment lisibilité, zones tactiles et pixel-perfect scaling.
6. Enregistrer les crédits et la provenance avec chaque lot conservé.

## Statut

**RÉFÉRENCE GALAR RETENUE — 8 PNG DU SAC ET 6 PNG DU MENU ÉQUIPE EXAMINÉS — VALIDATION FINALE ET ADAPTATION WEB/MOBILE EN ATTENTE.**

Ce rapport ne certifie pas que chaque élément graphique est validé pour le jeu final.
