# Re:Union DX — sélection et compatibilité des ressources candidates

Date : 21 décembre 2026  
Base : artifacts des audits GitHub Actions des runs 50891967812 et 50898750547.  
Statut : analyse des rapports existants uniquement ; aucun asset source copié.

## 1. Correction importante du premier tri

Le rapport automatique avait identifié 112 candidats Mega : 68 images, 27 fichiers code/données, 15 fichiers audio et 2 fichiers binaires. Le détail du CSV montre que le mot-clé `mega` produit des faux positifs :

- `MEGANIUM` contient la chaîne « mega », mais Meganium n'est pas une Méga-Évolution.
- `YANMEGA` contient aussi cette chaîne, mais Yanmega n'est pas une Méga-Évolution.
- Plusieurs candidats sont des cris, musiques, fichiers de scripts ou éléments génériques d'évolution, et non des assets Mega dédiés.

Il ne faut donc pas annoncer 68 sprites de Méga-Évolution : ce sont 68 images candidates repérées par mot-clé, pas 68 formes Mega.

## 2. Candidats visuels à examiner en premier

### A. Potentiellement spécifiques à une forme Mega

| Chemin dans l'archive | Dimensions | Lecture provisoire |
|---|---:|---|
| `Graphics/Characters/Mega_Rayquaza_Idle_OW.png` | 1024×768 | Animation/planche overworld à examiner ; format et découpage inconnus |
| `Graphics/Characters/Mega_Rayquaza_Roaring_OW.png` | 896×768 | Variante roaring ; format et découpage inconnus |
| `Graphics/Characters/mega blastoise.png` | 256×256 | Image de personnage/overworld ; pas un sprite de combat confirmé |
| `Graphics/Pictures/Megaman.png` | 400×384 | Nom ambigu ; ne pas assimiler à Mega Man ou Méga-Évolution sans inspection |

Ces quatre éléments sont les seuls candidats de personnage dont le nom désigne clairement une forme Mega ou reste ambigu. Le contenu visuel n'a pas pu être examiné depuis le seul rapport CSV.

### B. Sprites de combat EBDX — faux positifs de nom à ne pas importer comme Mega

Les chemins suivants concernent Meganium et Yanmega, pas des formes Mega :

- `Graphics/EBDX/Battlers/Front/MEGANIUM.png` (3690×82)
- `Graphics/EBDX/Battlers/Front/MEGANIUM_female.png` (3690×82)
- `Graphics/EBDX/Battlers/Back/MEGANIUM.png` (3520×80)
- `Graphics/EBDX/Battlers/Back/MEGANIUM_female.png` (3520×80)
- `Graphics/EBDX/Battlers/Front/YANMEGA.png` (5264×94)
- `Graphics/EBDX/Battlers/Back/YANMEGA.png` (5264×94)
- variantes shiny correspondantes dans `FrontShiny/` et `BackShiny/`.

Les bandes de plusieurs milliers de pixels de large suggèrent des spritesheets animées horizontales, mais le nombre réel de frames, le découpage et les conventions EBDX restent à vérifier. Les petites images 96×96 de dossiers `Female/` sont probablement des icônes/portraits et non les sprites de combat animés attendus.

### C. Interface et effets d'évolution — candidats génériques réutilisables seulement après adaptation

- `Graphics/EBDX/Pictures/UI/megaButton.png` (88×44)
- `Graphics/EBDX/Pictures/UI/megaButton_en.png` (88×44)
- `Graphics/EBDX/Pictures/UI/symMega.png` (26×34)
- `Graphics/EBDX/Pictures/mega_sym.png` (30×30)
- `Graphics/UI/Battle/cursor_mega.png` (150×92)
- `Graphics/UI/Battle/icon_mega.png` (14×22)
- `Graphics/EBDX/Animations/Moves/ebMega001.png` à `ebMega007.png`
- `Graphics/EBDX/Animations/Moves/ebMegaBg.png` (512×384)
- `Graphics/EBDX/Pictures/Evolution/evobg.png`, `line.png`, `overlay.png`, `ray.png`, `shine1.png` à `shine5.png`.

Ces ressources ont des dimensions compatibles avec de petites textures UI ou des effets 2D, mais leur format d'animation, leur palette, leur transparence, leurs dépendances et leur licence ne sont pas établis. Elles ne sont pas prêtes à être intégrées telles quelles.

### D. Objets / icônes

- `Graphics/Items/KEYSTONE.png` (64×64)
- `Graphics/Items/MEGARING.png` (48×48)
- `Graphics/Items/ODDKEYSTONE.png` (48×48)

Le dépôt Sunset Arise possède déjà des icônes PokéSprite de Mega Ring/bracelet/charmes et un ensemble de pierres Mega. Ces images Re:Union ne doivent pas être dupliquées sans comparaison visuelle et vérification des droits.

## 3. Comparaison avec le dépôt Sunset Arise

L'arbre GitHub `main` a été interrogé après le commit de l'audit. Il contient déjà notamment :

- `assets/items/pokesprite/items/key-item/mega-ring.png`
- `assets/items/pokesprite/items/key-item/mega-bracelet.png`
- `assets/items/pokesprite/items/mega-stone/` avec plusieurs pierres Mega
- `assets/pokemon/box/pokesprite/gen8/regular/*-mega.png`
- `assets/pokemon/battle/mega/animated/README.md`

Conséquence : les icônes d'objets et sprites chibi Mega de Re:Union ne constituent pas une priorité d'import. Le répertoire de sprites de combat Mega de Sunset Arise est déjà prévu, mais le README seul ne prouve pas que les sprites animés y sont présents.

## 4. Éléments exclus du transfert automatique

- Les 22 fichiers Ruby et autres scripts/données repérés par mots-clés : aucune copie de code Re:Union DX.
- Les fichiers RXDATA, DAT, PYС, TCL, bibliothèques et binaires : exclus.
- Les musiques, effets sonores et cris : exclus de l'import sur la base de cet audit ; droits spécifiques non documentés.
- Les tilesets très hauts (par ex. `Graphics/Tilesets/MEGA TILESET.png`, 256×20000) : exclus tant que la licence, l'atlas, le format de tuiles et la compatibilité navigateur ne sont pas vérifiés.
- Les fonds de combat/évolution et images génériques : à examiner manuellement, pas à copier automatiquement.

## 5. Décision et prochaine étape technique

1. Ne pas importer les 112 candidats en bloc.
2. Ne pas importer les sprites Meganium/Yanmega comme formes Mega.
3. Prioriser une inspection visuelle et un découpage contrôlé de Mega Rayquaza overworld, Mega Blastoise, des boutons Mega et des effets génériques, si les droits de republication sont confirmés.
4. Comparer chaque fichier sélectionné aux ressources déjà présentes dans Sunset Arise, puis produire hashes SHA-256, dimensions, transparence, nombre de frames et aperçu.
5. Toute conversion vers les formats navigateur/DS doit être documentée et testée dans un bac à sable avant placement dans les dossiers de production.
6. Les permissions rapportées pour d'autres packs ne valent pas permission pour Re:Union DX. Tant qu'une autorisation explicite de modification et de republication de ces fichiers n'est pas établie, les sources restent non intégrées.

**Conclusion :** l'audit a permis de repérer des pistes, mais aucun sprite Mega de combat directement exploitable et juridiquement validé n'est confirmé par les rapports disponibles. Le dépôt contient déjà les icônes de Mega Ring et de pierres Mega ; l'intérêt éventuel de Re:Union se situe plutôt dans quelques éléments d'animation/UI et les deux images overworld candidates.
