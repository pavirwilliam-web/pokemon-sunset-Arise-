# Recherche du cristal d'overworld — antres de Méga Férox

État : recherche en cours. Date : 23 décembre 2026.

## Objectif

Identifier dans les ressources de Pokémon Re:Union DX un élément visible sur la carte (overworld) qui ressemble au cristal/à la structure de Téracristallisation que l'on voit dans Pokémon Réunion. Cette ressource doit servir de référence visuelle pour le point d'accès aux antres de Méga Férox de Pokémon Sunset Arise.

Il ne s'agit pas d'ajouter la mécanique de Téracristallisation au jeu.

## Fichier retiré

- `assets/reunion-dx/library/Graphics/EBDX/Battlebacks/battlebg/Teracristal.png` : supprimé du dépôt. Il se trouvait dans les décors de combat EBDX, donc ce n'était pas une piste valable pour un objet d'overworld.

## Première piste à vérifier

- `assets/reunion-dx/library/Graphics/Characters/Terapagos_Stone.png`
- Dossier : `Graphics/Characters/`, qui contient des sprites de personnages et d'objets/événements utilisés sur les cartes.
- Résultat de l'inspection visuelle : l'image est une petite icône/sprite de pierre isolé sur une grande toile transparente, pas une grande structure cristalline de carte.
- Statut : **non retenu comme point d'accès/structure**. À conserver uniquement comme petite ressource d'objet si un besoin distinct apparaît.
- Les fichiers `TERAPAGOS.png`, `TERAPAGOS_1.png` et `TERAPAGOS_2.png` sont des sprites de Terapagos sous différentes formes/présentations ; ils ne représentent pas le cristal/portail d'overworld recherché.

## Résultat intermédiaire

La première piste liée au nom de Terapagos ne correspond pas au grand cristal/à la structure visible sur la carte que l'on recherche. Il faut donc poursuivre l'examen des planches de tilesets et des sprites d'objets de carte, sans valider un asset uniquement parce que son nom contient « crystal » ou « tera ».

## Autres pistes dans la bibliothèque

- `Graphics/Characters/` : priorité pour les sprites isolés d'objets et les événements placés sur les cartes. Vérifier les autres noms associés à Terapagos, aux pierres, aux cristaux et aux objets de décor.
- `Graphics/Tilesets/` : première piste visuelle secondaire repérée : `assets/reunion-dx/library/Graphics/Tilesets/Crystal - ice path.png`. L'aperçu montre de grandes formations cristallines intégrées à un tileset de zone glacée. Ce n'est pas identifié comme le cristal de Téracristallisation de Pokémon Réunion, mais certaines formes pourraient servir de matière visuelle après découpe/adaptation si aucune ressource plus fidèle n'est retrouvée. `Caves.png` contient aussi des éléments de grotte, sans correspondance spécifique confirmée.
- `Graphics/Autotiles/` : présence de plusieurs ressources nommées `Crystal_park_water*` et `Crystal_tree_flowing_*`. Elles semblent concerner des surfaces/éléments d'environnement, et ne sont pas encore identifiées comme le cristal d'accès recherché.

## Règle de validation

Ne retenir aucun fichier sur la seule base de son nom. Comparer visuellement la ressource au cristal d'overworld de Pokémon Réunion, vérifier son rôle dans le jeu source si possible, puis noter le chemin, les dimensions, les variantes et les conditions de réutilisation. Préserver les originaux ; créer une copie adaptée à Phaser seulement après validation.
