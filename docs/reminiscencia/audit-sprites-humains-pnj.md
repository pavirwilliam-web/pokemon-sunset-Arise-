# Audit visuel des sprites humains et PNJ — Pokémon Réminiscence V2.3 (+ DLC 1)

## Exécution vérifiée

- Workflow manuel : run **51839729292**, terminé avec succès le 25 décembre 2026.
- Étape `Préparer les planches des sprites humains et PNJ` : succès.
- Artefact : `reminiscencia-audit-report`, ID `17869821840`.
- Index : `human-sprite-review/candidate-index.csv`.
- Planches temporaires : 78 fichiers JPEG de contrôle visuel.
- Index : 1 551 entrées candidates réunissant le dossier `Graphics/Characters` et une sélection nominative de `Graphics/Pictures`. Ce nombre n'est pas un décompte de sprites humains : le corpus est volontairement mélangé.

## Constats visuels confirmés

### 1. Dossier `Graphics/Characters`

Le dossier est effectivement hétérogène. Les planches montrent :
- des sprites humains de personnages nommés, notamment Anthony, Artica, Athan et d'autres personnages ;
- des variantes d'animation ou de pose pour certains personnages ;
- des éléments de décor, objets et effets (ballons, coffres, barrières, etc.) ;
- des sprites Pokémon, qui doivent rester exclus de cet audit de réutilisation.

Exemples contrôlés :
- `Anthony Levantandose.png`, `Anthony Sentado.png`, `AnthonyBurocratra.png`, `AnthonyLibro.png`, `AnthonyMINIidle.png`, `AnthonyMINIleft.png`, `AnthonyMINIright.png`, `AnthonySlam.png`, `AnthonySleep.png` : ressources représentant un personnage humain dans plusieurs poses.
- `Artica.png`, `ArticaAnim1.png`, `ArticaGavel.png`, `ArticaScroll.png`, `ArticaScrollDown.png`, `ArticaTirada.png` : variations de pose/action d'un personnage humain.
- `Athan.png`, `athan_run.png`, `AthanIdleFront.png`, `AthanRaiseHand.png`, `AthanRaiseHandLeft.png`, `AthanHurt.png`, `AthanLaugh.png`, `AthanSentado.png` : ressources humaines distinctes ; elles ne sont pas toutes nécessairement des sprites d'exploration.
- `AthanShiny/` contient des variantes de personnage humain, mais aussi des ressources Pokémon (par exemple Kyogre) : ne jamais traiter le dossier entier comme un pack humain.

### 2. Différencier les usages

Les planches montrent plusieurs familles qu'il faut maintenir séparées :
- **Sprites de personnage / événements** : images en grille ou en poses multiples, candidates pour une étude du format d'animation.
- **Animations de scène ou de pose** : GIFs et images de personnages en action ; à ne pas classer automatiquement comme sprites d'exploration.
- **Sprites de dresseur de combat** : ressources `trchar` / `trback` à traiter comme visuels de combat humain, pas comme sprites overworld.
- **Portraits et illustrations** : fichiers de `Graphics/Pictures`, notamment mugshots et illustrations de scène ; ils ne constituent pas des sprites de déplacement.
- **Ressources non humaines** : objets, effets, ombres et Pokémon ; hors du pool humain.

### 3. Dimensions observées

Les dimensions sont conservées entrée par entrée dans `candidate-index.csv`. Exemples confirmés :
- `Athan.png` : 512×384.
- `AthanFlyingCapeIdle.gif` : 256×384, 16 frames.
- `AthanIdle.gif` et `AthanIdlePrimigenio.gif` : 160×160, 8 frames chacun.
- `trbackATHAN.gif` et variantes : 274×326, 8 frames.
- `Anthony Levantandose.png` et `Anthony Sentado.png` : 256×384.
- `AnthonyBurocratra.png` : 512×384.

Ces dimensions ne suffisent pas à établir la taille des cellules, le nombre de directions, l'ordre des poses ou le point d'ancrage.

## Décision provisoire pour Sunset Arise

- **À conserver comme candidats d'étude** : ressources humaines identifiées individuellement dans `Graphics/Characters`, en commençant par Anthony, Artica et Athan.
- **À séparer** : portraits/mugshots, illustrations de scène, GIFs de pose, sprites de dresseur de combat et ressources d'exploration.
- **À exclure** : Pokémon, leurs variantes, les éléments d'objets/décor sans usage humain, et tout fichier dont le sujet n'est pas confirmé.
- **Aucune intégration ni copie de fichier source** n'est autorisée par cet audit.

## Limites et prochaine vérification

Cette passe confirme la présence de plusieurs ressources humaines, mais ne valide pas encore leur compatibilité avec le moteur de Sunset Arise. Les planches affichent les images à échelle réduite et la première frame des GIFs. Il reste à :
1. relever les dimensions natives et les limites de cellules sur chaque candidat humain prioritaire ;
2. lire uniquement les parties nécessaires de `Game_Character.rb`, `Sprite_Character.rb` et des scripts d'événements pour comprendre le format réellement chargé ;
3. vérifier les directions, cycles, ordre des frames, transparence et ancrage ;
4. relier les fichiers à leurs usages réels dans les cartes/événements, sans explorer les mécaniques Pokémon hors périmètre ;
5. examiner séparément les portraits et les sprites de dresseurs.

Les permissions de réutilisation, modification, conversion et redistribution publique/mobile/web ne sont pas établies par la présence des fichiers dans l'archive. Elles doivent être vérifiées séparément.
