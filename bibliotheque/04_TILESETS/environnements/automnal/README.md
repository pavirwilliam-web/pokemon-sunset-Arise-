# Biome automnal — index des ressources candidates

**Biome retenu pour Pokémon Sunset Arise.** Les binaires restent dans leurs bibliothèques sources ; ce dossier les référence sans duplication.

## Ressources identifiées
- `assets/pokemon-z/world/Tilesets/ExteriorOtono.png` — ensemble extérieur automnal, explicitement identifié par le nom.
- `assets/pokemon-z/world/Tilesets/ExteriorOtono2.png`
- `assets/pokemon-z/world/Tilesets/ExteriorOtono3.png`

Les trois planches sont de grands spritesheets. Leur famille saisonnière est identifiée, mais le relevé détaillé des arbres, feuillages, sols, bâtiments et éléments décoratifs reste à faire à une échelle lisible.

## Candidat distinct : forêt sombre
- `assets/reunion-dx/library/Graphics/Tilesets/haunted_woods_by_ekat99_deof84x-fullview2.png` — forêt dense avec champignons, arbres verts et arbres bleutés, eau et éléments de ruines/bâtiments. C'est un décor de forêt hantée/sombre, pas une ressource automnale confirmée. À conserver comme thème spécial de forêt.

## Statut
Les trois tilesets Otono constituent les références principales du biome automnal. Le pack Haunted Woods est conservé dans l'inventaire des thèmes spéciaux.


## Première inspection visuelle — ExteriorOtono

La planche `ExteriorOtono.png` a été ouverte. Il s'agit d'un atlas vertical très dense de sprites d'extérieur, et non d'une carte ou d'un tileset immédiatement lisible à l'échelle d'aperçu. On y distingue des familles d'objets de décor, constructions/mobilier et éléments de végétation. La famille automnale est cohérente avec le nom et le dossier source, mais l'aperçu ne permet pas d'attribuer avec certitude chaque petit sprite à un arbre orange/rouge ou à une décoration précise.

**Décision de classement :** conserver la planche dans le biome automnal comme source composite à dépouiller par zones/cadres. Ne pas annoncer un nombre d'arbres automnaux ni extraire des objets individuels sans inspection agrandie. `ExteriorOtono2.png` et `ExteriorOtono3.png` restent à examiner individuellement.


## Inspection visuelle — ExteriorOtono2 et ExteriorOtono3

Les deux planches ont été ouvertes individuellement. Elles confirment le caractère composite de la famille Otono : sprites de constructions et mobilier, objets d'extérieur, éléments de végétation et plusieurs variantes de palette/décor. Certaines petites formes de végétation présentent des tons plus chauds, mais l'aperçu global reste trop réduit pour attribuer avec certitude chaque sprite à un arbre automnal précis ou dresser un inventaire exhaustif.

**État de la famille Otono :** les trois planches `ExteriorOtono.png`, `ExteriorOtono2.png` et `ExteriorOtono3.png` ont maintenant toutes été ouvertes. Elles sont confirmées comme sources composites d'extérieur de la famille automnale. Extraction et identification sprite par sprite restent à faire ; aucun décompte de décorations n'est annoncé.


## Candidat complémentaire : arene_plante.png

Inspection visuelle directe de `assets/reunion-dx/library/Graphics/Tilesets/arene_plante.png` : la planche représente un décor de jardin/arène végétale avec haies taillées, arbres arrondis, sol clair et amas de feuilles jaune-orangé. Plusieurs arbres restent verts/olive ; le feuillage orange visible est surtout au sol et en amas décoratifs.

**Classement :** candidat de décor végétal saisonnier aux couleurs automnales, utile comme complément de parc/jardin. Ce n'est pas une preuve suffisante d'une planche d'arbres automnaux isolés. Ne pas le confondre avec un environnement naturel complet ni avec la jungle.
