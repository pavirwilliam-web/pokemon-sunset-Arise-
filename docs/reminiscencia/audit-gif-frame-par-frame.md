# Audit des GIF référencés — examen frame par frame

## Exécution

- Workflow : [run 51837141974](https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/51837141974)
- Commit du workflow : `6bd4dc5cc44a812d1485bbeeaa739384c32bc912`
- Artefact : `reminiscencia-audit-report`, temporaire (rétention jusqu'au 8 janvier 2027).
- Source : GIF de l'archive Réminiscence V2.3 reliés à des scripts par le rapprochement de la passe précédente.

## Résumé technique

- 29 références de scripts pointent vers **23 fichiers GIF distincts**.
- **243 frames** examinées dans leur ordre chronologique.
- 22 GIF ont plusieurs frames ; `SkillTree/selector.gif` n'a qu'une frame et ne constitue donc pas une animation effective.
- 22 GIF indiquent `loop=0` (boucle infinie). Le GIF statique n'a pas de paramètre de boucle exploitable.
- La plupart des frames durent 100 ms ; `RayitoTOTAL.gif` utilise 300 ms par frame.
- La plupart utilisent disposal 2 ; `Titulo/Bubbles.gif` et `Titulo/Bubbles_EN.gif` alternent disposal 1 et 2.
- 12 dimensions distinctes sont présentes. Les tailles vont de petits éléments d'interface (28×40) à des fonds de 640×480, ainsi que des images verticales et larges.
- Les planches de l'artefact montrent toutes les frames ; `gif-metadata.csv` conserve les dimensions, nombre de frames, paramètres de boucle, durées, disposal et index de transparence.

La somme des durées d'une lecture de chaque GIF est de 25 secondes, mais ce total ne représente pas une scène du jeu : les animations sont indépendantes et ne sont pas nécessairement jouées simultanément.

## Classification visuelle par fichier

| Fichier | Frames / dimensions | Observation visuelle | Classement pour Sunset Arise |
|---|---:|---|---|
| `AthanIntro/AthanIdle.gif` | 24 / 778×480 | Illustration animée d'un personnage humain bleu, cadrage de scène/portrait | Personnage humain / illustration ; pas un sprite overworld prêt à l'emploi |
| `Blessings/downarrow.gif` | 8 / 28×40 | Flèche animée de navigation | UI générique candidate, à adapter |
| `CeltayaGif.gif` | 18 / 304×222 | Portrait chibi d'un personnage humain avec bulle d'interrogation et pièce | Portrait humain / UI spécifique au système de bénédictions ou récompenses |
| `Countdown/background.gif` | 18 / 640×480 | Ciel, mer et particules rouges animés | Fond d'environnement candidat ; contexte Countdown à confirmer |
| `Countdown/backgroundNight.gif` | 8 / 640×480 | Variante nocturne avec lune, nuages et mer | Fond d'environnement candidat ; contexte Countdown à confirmer |
| `DatingSimStuff/Mugs_Mini/Arrows.gif` | 4 / 104×50 | Petites flèches d'interface | UI candidate, mais issue du Dating Sim |
| `DatingSimStuff/background.gif` | 18 / 640×480 | Fond de scène du Dating Sim | UI/scène spécifique au mini-jeu ; ne pas classer comme fond de carte |
| `DatingSimStuff/downarrow.gif` | 8 / 28×40 | Flèche de navigation | UI candidate, dépendance Dating Sim à vérifier |
| `FinalEscena/background.gif` | 8 / 1152×1814 | Scène verticale nocturne, horizon marin et lune | Illustration d'environnement de scène ; pas une tileset ni un panorama de carte validé |
| `Gacha/Fires.gif` | 19 / 640×480 | Petites particules/cercles lumineux roses | Effet visuel ; fonction liée au Gacha |
| `Gacha/Ring.gif` | 10 / 640×480 | Anneau circulaire sombre bordé d'or | Cadre/effet du Gacha, système spécifique |
| `Main Menu/LuciusAnimatedShiny.gif` | 6 / 456×480 | Personnage humain animé, variante Lucius | Personnage humain / illustration de menu ; suffixe Shiny ne désigne pas un Pokémon shiny |
| `Mapa/arrow.gif` | 8 / 30×42 | Flèche/repère animé de carte | UI de navigation candidate |
| `NightSea.gif` | 8 / 640×1134 | Mer nocturne verticale avec lune | Fond d'environnement candidat, mais format/scène source à adapter |
| `RayitoTOTAL.gif` | 4 / 640×480 | Éclair lumineux | Effet météo/éclair candidat ; vérifier transparence et composition sur fond |
| `SkillTree/selector.gif` | 1 / 350×40 | Image statique de sélection | Élément UI du Skill Tree ; fichier GIF sans animation |
| `SuineFires/Fires.gif` | 12 / 256×224 | Flamme violette animée | Effet environnemental candidat ; origine scène Suine à dissocier |
| `SuineFires/FiresLight.gif` | 12 / 256×224 | Halo circulaire violet pulsant | Effet lumineux candidat ; origine scène Suine à dissocier |
| `Titulo/Bubbles.gif` | 8 / 640×480 | Bulles portant des mots/éléments du titre espagnol | Écran de chargement/titre spécifique ; identité visuelle source |
| `Titulo/Bubbles_EN.gif` | 8 / 640×480 | Variante anglaise des bulles de titre | Même classement ; ne pas transférer le branding |
| `Titulo/big_bubble_0.gif` | 8 / 640×480 | Grande bulle contenant le logo/visuel Pokémon Réminiscence | Branding du jeu source ; exclu de la réutilisation directe |
| `evolutionbg.gif` | 9 / 640×480 | Fond d'interface d'évolution Pokémon | Interface Pokémon spécifique ; hors UI générique |
| `megaCutIn/KyleMega.gif` | 16 / 436×260 | Séquence animée d'un personnage humain activant une Méga-Évolution | Cut-in humain lié à une mécanique Pokémon ; hors UI générique |

## Conclusions et règles de tri

### Candidats génériques à conserver pour étude

- Flèches de navigation : `Blessings/downarrow.gif`, `DatingSimStuff/Mugs_Mini/Arrows.gif`, `DatingSimStuff/downarrow.gif`, `Mapa/arrow.gif`.
- Fonds/effets environnementaux : `Countdown/background.gif`, `Countdown/backgroundNight.gif`, `FinalEscena/background.gif`, `NightSea.gif`, `RayitoTOTAL.gif`, `SuineFires/Fires.gif`, `SuineFires/FiresLight.gif`.
- Personnages humains animés : `AthanIdle.gif`, `CeltayaGif.gif`, `LuciusAnimatedShiny.gif`, `KyleMega.gif`. Ils restent des illustrations/cut-ins/portraits, et ne sont pas déclarés compatibles avec les sprites overworld du projet.

### Ressources à isoler comme mécaniques ou branding de Réminiscence

- Gacha : `Gacha/Fires.gif`, `Gacha/Ring.gif`.
- Dating Sim : `DatingSimStuff/background.gif` et les flèches du dossier.
- Skill Tree : `SkillTree/selector.gif`.
- Écrans de titre/chargement : les trois GIF de `Titulo/`.
- Évolution et Méga-Évolution : `evolutionbg.gif`, `megaCutIn/KyleMega.gif`.

Le fait de conserver un candidat pour étude ne signifie pas qu'il sera intégré. Le contexte du dossier, la présence d'un personnage humain, ou un nom de fichier générique ne suffisent pas à prouver qu'une animation est indépendante des systèmes du jeu source.

## Vérifications techniques encore nécessaires

1. Lire le code de chargement des GIF pour vérifier si le moteur source s'appuie sur des délais, des boucles ou des événements particuliers.
2. Tester le décodage et le rendu des GIF dans le moteur cible, notamment le disposal 1/2 et les frames transparentes.
3. Vérifier le cadrage, la résolution et l'ancrage des personnages/effets sur les scènes cibles.
4. Pour les fonds d'environnement, décider s'ils sont des illustrations de scène ou des éléments répétables/panoramiques ; ne pas les transformer en tilesets par supposition.
5. Vérifier les droits et la portée des autorisations avant toute réutilisation.

**Conclusion :** l'examen frame par frame confirme 23 GIF distincts et 243 frames. Il révèle des candidats intéressants pour les effets météo, les fonds marins nocturnes, les flèches et quelques animations humaines. Il identifie aussi les GIF propres au Gacha, Dating Sim, Skill Tree, à l'évolution, à la Méga-Évolution et au branding, qui doivent rester isolés. Aucune intégration n'est autorisée par cet audit seul.
