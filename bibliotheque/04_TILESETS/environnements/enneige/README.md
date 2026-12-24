# Biome enneigé — index des ressources candidates

**Biome retenu pour Pokémon Sunset Arise.** Les binaires restent dans leurs bibliothèques sources ; ce dossier les référence sans duplication.

## Ressources inspectées visuellement
- `assets/reunion-dx/library/Graphics/Tilesets/snowtileset.png` — ensemble de décor enneigé avec arbres chargés de neige, glace, éléments de bâtiments et clôtures ; candidat confirmé.
- `assets/reunion-dx/library/Graphics/Tilesets/Crystal - ice path.png` — environnement de glace/cristal, sol gelé et formations glacées ; confirmé pour une zone glacée/cristalline.
- `assets/pokemon-z/world/Tilesets/ExteriorInvierno.png` — tileset extérieur hivernal, famille explicitement identifiée par le nom ; fichier très grand, inspection détaillée des sous-éléments à poursuivre.
- `assets/pokemon-z/world/Tilesets/ExteriorInvierno2.png`
- `assets/pokemon-z/world/Tilesets/ExteriorInvierno3.png`
- `assets/pokemon-z/world/Tilesets/ExteriorInvierno4.png`

## Autotiles inspectés
- `assets/reunion-dx/library/Graphics/Autotiles/snow grass.png` — herbe enneigée.
- `Snow cave floor.png` et `Snow cave highlight.png` — sol et transition de grotte glacée.
- `Snow cave ice border.png` — bordure de glace à examiner dans le même sous-environnement.

## Statut
Le thème enneigé est bien représenté par plusieurs ressources. Les quatre tilesets Pokémon Z restent à inspecter plus finement pour relever les décorations individuelles et éviter de compter plusieurs fois des variantes d'une même planche.

## Objets overworld DS inspectés visuellement
- `gen4-purplezaffre/.../All Official Overworlds/Object_Ice1.png` et `Object_Ice2.png` : blocs de glace bleus en plusieurs états/frames. Ressources de décor interactif ou obstacle glacé ; utiles aux zones enneigées et grottes gelées, mais à ne pas confondre avec des arbres ou éléments naturels.
- `.../Object_Snowball.png` : boule de neige déclinée en plusieurs états, probablement objet/obstacle interactif.
- `.../Animations & Others/Snow1.png`, `Snow2.png`, `Snow3.png` : trois effets de particules/flocons de tailles et densités différentes ; effets météo/neige, pas objets fixes.


## Confirmation visuelle — bordure de glace

`assets/reunion-dx/library/Graphics/Autotiles/Snow cave ice border.png` a été ouverte : elle représente une bordure de glace/neige pâle avec reliefs irréguliers. **Élément confirmé pour les transitions de grotte glacée et les rebords enneigés**, à distinguer d'un sol enneigé complet.


## Première inspection visuelle — ExteriorInvierno

Les planches `ExteriorInvierno.png` et `ExteriorInvierno2.png` ont été ouvertes. Ce sont des atlas verticaux très denses de sprites d'extérieur. On y distingue plusieurs familles de petits objets, constructions/mobilier, éléments de décor et végétation ; certains éléments colorés/glacés sont visibles. À cette échelle d'aperçu, il n'est pas possible d'identifier sûrement chaque arbre, buisson, rocher ou objet hivernal, ni de conclure que deux entrées sont des doublons exacts.

**Décision de classement :** conserver ces planches comme sources composites hivernales confirmées par leur famille, sans compter les objets individuels ni déclarer des arbres enneigés précis avant inspection agrandie. `ExteriorInvierno3.png` et `ExteriorInvierno4.png` restent à examiner individuellement.


## Inspection visuelle — ExteriorInvierno3 et ExteriorInvierno4

Les deux planches ont été ouvertes individuellement. Elles confirment le caractère composite de la famille Invierno : mobilier/constructions, objets d'extérieur, décorations, éléments de végétation et variantes de sprites. Les planches partagent une organisation et plusieurs familles d'éléments proches ; l'aperçu ne permet toutefois pas d'affirmer qu'il s'agit de doublons exacts, ni d'identifier chaque plante ou arbre comme spécifiquement enneigé.

**État de la famille Invierno :** les quatre planches `ExteriorInvierno.png` à `ExteriorInvierno4.png` ont maintenant toutes été ouvertes. Elles restent des sources composites hivernales. Le relevé détaillé des objets et l'identification fiable des éléments enneigés nécessitent un examen agrandi, par zones de la planche.


## Décoration enneigée isolée confirmée — snowtileset.png

Inspection visuelle directe de `assets/reunion-dx/library/Graphics/Tilesets/snowtileset.png` :
- Plusieurs arbres à cime recouverte de neige sont clairement représentés en haut de la planche, avec différentes silhouettes/variantes.
- La planche contient aussi des rochers ou reliefs enneigés, des sols glacés/enneigés, des clôtures et éléments de construction hivernale.
- Un petit bâtiment avec toiture enneigée est également visible.

**Classement :** cette ressource confirme enfin des arbres enneigés individuels utilisables comme décor du biome Neige. Elle est plus probante pour la végétation hivernale que les grands atlas composites `ExteriorInvierno*`, qui restent à dépouiller par zones. Source conservée à son emplacement original ; aucun déplacement ni modification du PNG.

## Réserve complémentaire — toundra Analog Studios fantasy_ v2.0 (CC0)

- Source : `assets/tilesets/environment/candidates/cc0/analog-studios-fantasy-v2/tundra_/`.
- Licence/provenance : `PROVENANCE.md` du pack fantasy_ indique CC0 1.0 Universal (Kevin's Mom's House / Analog Studios), grille 16×16.
- `tundra_.png`, `ice_.png` et `igloo_.png` inspectées visuellement : sols/parois pâles de toundra, bordures glacées et bâtiments de type igloo en plusieurs orientations/états.
- Le dossier contient aussi chemin de toundra, ressources, clôtures/murs, fontaine et ponts statiques/animés.
- Classement : réserve toundra/glace distincte du biome enneigé principal. Les igloos et structures sont des éléments potentiels, non une validation d'intégration sur l'île.

### Inspection complémentaire — ressources de toundra CC0

- `tundra_ [resources].png` inspectée : petits objets de décor/ressources avec variantes pâles, éléments rocheux ou glacés stylisés et objets posés. Les formes précises doivent être vérifiées à plus grande échelle avant de leur attribuer une fonction.
- `tundra_ [fountain].png` : bassin/fontaine carré en pierre et eau bleue ; élément construit générique.
- `tundra_ [fencesAndWalls].png` : clôtures, murs, portes et structures architecturales en pierre/bois.
- Ces objets complètent la réserve de toundra mais ne remplacent pas l'inventaire des arbres enneigés déjà réalisé dans les autres packs.
