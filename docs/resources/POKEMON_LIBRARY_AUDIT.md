# Audit Pokémon — bibliothèque principale

Date de l'audit : 2026-12-21
Branche : main
Périmètre : arborescence Git récursive du dépôt (18 322 fichiers suivis au moment de l'audit).
Aucun fichier n'a été déplacé ni copié dans bibliotheque/ pendant cet audit.

## Résumé des ressources repérées

| Famille | Fichiers repérés | Emplacement source principal | Conclusion |
|---|---:|---|---|
| Sprites Showdown | 6 296 GIF | assets/pokemon/showdown/ | Grande collection animée de combat. Couverture exacte par espèce, forme, shiny et face/dos à contrôler. |
| Pokémon overworld | 2 726 fichiers | assets/pokemon/overworld/ | Collection importante. La couverture par National Dex et les directions/animations doivent être mesurées. |
| Sprites PC/boîtes | 2 710 fichiers | assets/pokemon/box/ | Collection importante. Vérifier variantes, tailles, shiny et cohérence d'affichage. |
| Cris Pokémon | 1 351 fichiers OGG | assets/audio/pokemon-cries/pokeapi/pokemon/latest/ | Les 1 025 identifiants National Dex de base (1 à 1025) sont tous présents. 326 identifiants supplémentaires correspondent à des entrées de formes/espèces supplémentaires dans cette source. |
| Données Pokémon | nombreux CSV | data/pokemon/pokeapi/v2/csv/ | Base structurée PokeAPI présente ; schéma et sélection des tables utiles au jeu à définir. |
| Overworld DS source packs | fichiers PNG | assets/characters/overworld/ds/source-packs/ | Ressources DS supplémentaires, mais plusieurs noms de fichiers et leur contenu doivent être rapprochés des espèces et variantes. |

## Vérification des cris

- Fichiers OGG numérotés repérés : 1 351.
- Identifiants distincts : 1 351.
- Identifiants de base 1 à 1 025 : 1 025/1 025 présents.
- Identifiants de base manquants : aucun.
- Identifiants supplémentaires au-delà de 1 025 : 326.

Cette vérification confirme la présence des fichiers numérotés, pas l'écoute de chaque son ni la validation de sa qualité, de sa durée ou de son attribution à une forme précise.

## Sources de sprites repérées

- `assets/pokemon/showdown/` : 6 296 GIF.
- `assets/pokemon/overworld/` : 2 726 fichiers.
- `assets/pokemon/box/` : 2 710 fichiers.
- `assets/characters/overworld/ds/source-packs/` : packs DS source, notamment Gen 4 et Gen 5.

Le comptage est basé sur les chemins/extensions et n'est pas un décompte de Pokémon uniques. Les GIF Showdown ne sont pas encore classés ici par catégorie exacte (front/back, forme, shiny, animation complète). Les fichiers overworld doivent être contrôlés par contenu et par espèce.

## Données structurées

Le dépôt contient un ensemble de tables PokeAPI dans `data/pokemon/pokeapi/v2/csv/` et un fichier `assets/items/pokesprite/data/pokemon.json`.

Ces fichiers sont des sources de données candidates. Ils ne sont pas encore fusionnés dans un format de données définitif pour Sunset Arise. Il faudra sélectionner les tables réellement utiles et documenter les champs retenus.

## Éléments non encore confirmés

1. Couverture complète des sprites de combat pour les 1 025 espèces.
2. Présence systématique des sprites avant et arrière.
3. Couverture shiny des sprites de combat et overworld.
4. Couverture des formes régionales, formes alternatives et Méga-Évolutions.
5. Couverture homogène des chibis PC/équipe.
6. Dimensions, nombre de frames, vitesse et compatibilité de chaque famille.
7. Correspondance entre noms de fichiers, numéro National Dex et identifiant de forme.
8. Autorisations et conditions applicables à chaque pack/source.

## Décision pour la bibliothèque

Aucun fichier n'est déclaré « validé » sur la seule base de cet audit de chemins. Les sources restent dans leurs emplacements actuels. Les dossiers `bibliotheque/01_POKEMON/` restent vides de ressources de jeu jusqu'à la validation individuelle ou par lot documenté.

## Prochaine étape technique

Créer un manifeste détaillé par famille :
- inventaire des chemins exacts ;
- extraction des identifiants d'espèce et de forme ;
- dimensions et formats des images ;
- nombre de frames pour les GIF ;
- détection des variantes shiny/front/back ;
- comparaison avec une liste de référence National Dex 1–1025 ;
- liste précise des manques et doublons.
