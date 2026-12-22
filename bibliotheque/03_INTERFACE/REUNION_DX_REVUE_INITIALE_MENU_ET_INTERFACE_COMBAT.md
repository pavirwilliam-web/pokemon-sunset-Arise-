# Re:Union DX — première revue de l'interface et du menu racine

Date : 22 décembre 2026  
Base : fichiers raster déjà présents dans `assets/reunion-dx/staging/06_INTERFACE/`, manifeste `IMPORT_MANIFEST.json` et inspection visuelle de plusieurs fichiers.

## 1. Résultat immédiat

La sélection contient des éléments utiles d'interface, mais les images `Graphics/Pictures/VPM/menu_*.png` examinées sont des **icônes isolées**, pas une capture ou une composition complète du menu racine.

Exemples inspectés :
- `Graphics/Pictures/VPM/menu_bag.png` : icône Sac.
- `Graphics/Pictures/VPM/menu_party.png` : icône équipe/Pokémon.
- `Graphics/Pictures/VPM/menu_pokedex.png` : icône Pokédex.
- `Graphics/Pictures/VPM/menu_options.png` : icône Options.

Elles sont très petites, pixelisées et lisibles comme pictogrammes individuels. Leur style ne suffit pas à conclure qu'elles s'intègrent à l'identité visuelle retenue pour Sunset Arise. Elles ne constituent pas le menu général complet demandé.

## 2. Familles d'interface visibles dans l'inventaire

- `Graphics/Pictures/VPM/` : 16 images de menu repérées :
  `menu_bag.png`, `menu_date.png`, `menu_debug.png`, `menu_dexnav.png`, `menu_options.png`, `menu_party.png`, `menu_pokedex.png`, `menu_pokegear.png`, `menu_quest.png`, `menu_quit.png`, `menu_quit_game.png`, `menu_quit_safari_game.png`, `menu_save.png`, `menu_simulate_universe.png`, `menu_town_map.png`, `menu_trainer_card.png`.
- `Graphics/Icons/` : 11 icônes de menu, notamment Bag, Options, Pokédex, Pokégear, Pokémon, Quest, Save et Trainer.
- `Graphics/EBDX/Pictures/Bag/` : éléments graphiques du sac (fond, cadres, boutons, icônes de poche, sélection).
- `Graphics/EBDX/Pictures/UI/` : éléments d'interface de combat et de statut, notamment `btnCmd.png`, `dataBox.png`, `dataBoxBoss.png`, `containers.png`, `containersBoss.png`, `partyBalls.png`, `partyBar.png`, `moveSelButtons.png`, `types.png`, `types2.png`, `weaknessButton.png`, `pause.png`, `skin1.png` et `skin2.png`.
- `Graphics/UI/Bag/`, `Party/`, `Storage/`, `Summary/`, `Pokedex/`, `Computer/`, `Battle/` : familles d'écrans et composants de menus.
- `Graphics/Windowskins/` : cadres/fenêtres à analyser comme éléments séparés.

## 3. Décision provisoire pour Sunset Arise

| Élément | Décision actuelle | Motif |
|---|---|---|
| Icônes VPM du menu | Bibliothèque / à comparer | Pictogrammes utiles comme référence ou composants ; pas un menu racine complet. |
| Icônes de menu | Bibliothèque / à comparer | Vérifier taille, cohérence graphique et doublons avec les icônes déjà présentes. |
| Sac EBDX | Bibliothèque / à adapter | Dépendances de disposition et de logique RPG Maker à dissocier. |
| Éléments UI EBDX de combat | Bibliothèque / à adapter | Candidats d'éléments graphiques ; découpe, taille, police et ancrages à examiner. |
| UI de stockage, équipe, résumé et Pokédex | Bibliothèque / à comparer | Comparer aux interfaces prévues et à la base Montmoguri. |
| Écran racine complet | Non confirmé | Aucun écran complet n'a été établi par l'inspection actuelle des icônes VPM. |

## 4. Limites techniques

Les images seules ne décrivent pas :
- l'ordre d'affichage, les contrôles, les transitions et les raccourcis ;
- les états sélectionné/désactivé/indisponible ;
- les règles de navigation, de pagination et de retour ;
- les polices, dimensions de fenêtres et ancrages ;
- les événements et dépendances RGSS/EBDX.

Ces comportements doivent être documentés par lecture statique des scripts pertinents, sans les exécuter ni les copier. Les éléments graphiques seront convertis seulement après inspection et comparaison avec l'interface existante de Sunset Arise.

## 5. Étape suivante

1. Faire un inventaire visuel de tous les composants de `Graphics/UI/Bag`, `Party`, `Storage`, `Summary`, `Pokedex`, `Computer` et `Battle`.
2. Examiner les composants du menu VPM et identifier précisément les images utilisées pour chaque entrée.
3. Examiner l'interface de combat EBDX séparément : boîte de données, commandes, boutons, icônes de types, balles d'équipe, barres et boss.
4. Comparer les candidats aux ressources déjà présentes dans Montmoguri et PokéSprite.
5. Ne promouvoir que les éléments qui apportent une fonction ou une qualité réellement absente de Sunset Arise.

Aucune maquette n'est créée dans le cadre de cette revue.
