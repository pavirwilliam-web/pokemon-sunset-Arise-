# Pokémon Réminiscence — inventaire des personnages (première passe)

## Provenance et périmètre
- Jeu audité : Pokémon Réminiscence V2.3 + DLC 1.
- Workflow : `.github/workflows/projet-x-reminiscencia-audit.yml`.
- Exécution : GitHub Actions Run 17, succès, 25 décembre 2026.
- Commit de correction du workflow : `bcea5ff16586d71a9be7aff770f84749d51f9637`.
- Archive analysée : 16 346 fichiers, environ 408 MiB extraits.
- Contrôle humain : 1 551 entrées candidates dans 78 planches. Ce lot est mixte (personnages, Pokémon, objets, ombres, effets, illustrations) : il ne faut pas le considérer comme 1 551 personnages.
- Artefact de rapport récupéré : `reminiscencia-audit-report`. L'archive source et les fichiers extraits étaient des artefacts distincts et ne sont pas présents dans le dépôt.
- Aucun asset source de Réminiscence n'est copié dans ce dépôt par cet inventaire.

## Choix de personnage jouable envisagés pour Projet X
Le choix de départ souhaité par le projet est Athan, Lucius ou Kyle.

| Personnage | Fichiers de déplacement repérés | État |
|---|---|---|
| Athan | `Graphics/Characters/Athan.png`, `athan_run.png`; variantes shiny dans `AthanShiny/` | Base de marche/course repérée. D'autres poses, états et GIF de combat/portrait existent. |
| Lucius | `Graphics/Characters/Lucius.png`, `LuciusRun.png`; variantes dans `LuciusShiny/` | Base de marche/course repérée. Nombreuses poses de scène et images de personnage. |
| Kyle | `Graphics/Characters/Kyle_run.png`, `KyleJoven.png` | Base de déplacement repérée ; poses assise/réveil également présentes. |

Les dimensions relevées dans l'index sont Athan 512×384, Lucius 512×384 et LuciusRun 512×384, Kyle_run 768×384 et KyleJoven 512×384. Les dimensions seules ne déterminent pas la grille ni les directions : celles-ci restent à confirmer dans le moteur et par inspection image complète.

## Personnages nommés repérés dans les ressources humaines
Les noms ci-dessous sont présents dans les dossiers de sprites et/ou de portraits. « Portrait » signifie qu'une famille d'images de dialogue existe ; cela ne prouve pas que le personnage soit un PNJ parlant dans tous les scénarios.

| Personnage / famille | Ressources repérées | Fonction technique démontrée |
|---|---|---|
| Anthony | `Characters/Anthony*`, `Pictures/Mugshots/Anthony/`, illustrations `Pictures/Anthony*` | Poses et portraits ; feuilles de personnage candidates. Déplacement standard à valider. |
| Artica | `Characters/Artica*`, `Pictures/Mugshots/Artica/` | Plusieurs poses/scènes et portraits. Déplacement standard à valider. |
| Bernadette | `Characters/Bernadette.png`, `Pictures/Mugshots/Bernadette/` | Sprite candidat et portrait. Grille/déplacement à valider. |
| Celtaya | `Characters/Celtaya.gif`, `Pictures/Mugshots/Celtaya/` | GIF 5 images et portraits. Ne pas classer comme marcheur sans preuve. |
| Enju | `Characters/Enju*`, `Characters/EnjuShiny/`, `Pictures/Mugshots/Enju/` | Sprites de personnage, états/poses et portraits ; déplacement standard à valider. |
| Eva | `Characters/Eva.png`, `Pictures/Mugshots/Eva/` | Sprite candidat et portrait ; déplacement à valider. |
| Flint | `Characters/Flint.png`, `FlintPatada.png`, `Pictures/Mugshots/Flint/` | Sprite et pose d'action ; portrait. |
| Fuuo | `Characters/Fuuo*`, `FuuoShiny/`, `Pictures/Mugshots/Fuuo/` | Plusieurs poses/variantes et portraits ; déplacement à valider. |
| Gin | `Characters/Gin.png`, `Pictures/Mugshots/Gin/` | Sprite candidat et portrait ; déplacement à valider. |
| Helen | `Pictures/Mugshots/Helen/` | Portrait repéré ; sprite de carte non confirmé. |
| Kameron | `Characters/Kameron.png`, `Pictures/Mugshots/Kameron/` | Sprite candidat et portrait ; déplacement à valider. |
| Kin | `Characters/Kin.png`, `Pictures/Mugshots/Kin/` | Sprite candidat et portrait ; déplacement à valider. |
| Liria | `Characters/Liria.png`, `Pictures/Mugshots/Liria/` | Sprite candidat et portrait ; déplacement à valider. |
| Lomau | `Characters/Lomau.png`, `Pictures/Mugshots/Lomau/` | Sprite candidat et portrait ; déplacement à valider. |
| Lumeria | `Characters/Lumeria.png`, `Pictures/Mugshots/Lumeria/` | Sprite candidat et portrait ; déplacement à valider. |
| Lyssa | `Characters/Lyssa.png`, `Pictures/Mugshots/Lyssa/` | Sprite candidat et portrait ; déplacement à valider. |
| Mahina | `Characters/Mahina*`, `Pictures/Mugshots/Mahina/` | Sprite(s) et portrait ; déplacement à valider. |
| Mina | `Characters/Mina.png`, `Pictures/Mugshots/Mina/` | Sprite candidat et portrait ; déplacement à valider. |
| Minos | `Characters/MinosPose.png`, `Pictures/Mugshots/Minos/` et `MinosNoGafas/` | Pose et portraits ; déplacement standard non confirmé. |
| Moira | `Characters/Moira*`, `Pictures/Mugshots/Moira/` | Plusieurs poses et portraits ; déplacement à valider. |
| Oliver | `Characters/Oliver.png`, `OliverFloating.png`, `Pictures/Mugshots/Oliver/` | Sprite et variante flottante ; portraits. |
| Petra / Preta | `Characters/Petra.png`, `PetraMono.png`, dossier de portraits `Pictures/Mugshots/Preta/` | Sprite(s) et portrait ; vérifier l'écart d'orthographe avant de fusionner les identités. |
| Raiu | `Characters/Raiu.png`, `RaiuHurt.png`, `RaiuShiny/`, `Pictures/Mugshots/Raiu/` | Sprite, état blessé et portraits/expressions. |
| Rivas | `Characters/Rivas.png`, `Pictures/Mugshots/Rivas/` | Sprite candidat et portrait ; déplacement à valider. |
| Suine | `Characters/Suine.png`, `SuineHurt.png`, `SuineShiny/`, `Pictures/Mugshots/Suine/` | Sprite, état blessé et nombreux portraits/expressions. |
| Zaza | `Characters/Zaza.png`, `ZazaShy.png`, `Pictures/Mugshots/Zaza/` | Sprites et portraits/expressions. |

Autres fichiers de personnages ou familles à identifier visuellement : `Chunleaf`, `Hilda`, `Rojo`, `Sectario`, `Sek`, les séries `NPC1–NPC14`, `NPCa*`, `NPCj*`, `NPCm*`, `NPCz*`, `PORT1–PORT12`, ainsi que `trchar*`, `trainer*`, `trback*`. Certains peuvent être des Pokémon, des silhouettes, des adversaires de combat, des personnages génériques ou des ressources de scène : ne pas attribuer de nom/rôle sans examen visuel et référence de scénario.

## Rôles à distinguer dans la base de données
- **Jouable confirmé / candidat** : sprite de déplacement utilisable sur la carte avec directions et cycle de marche identifiables.
- **PNJ de carte** : sprite de déplacement ou d'idle pouvant être placé sur une carte ; dialogue à établir séparément.
- **Portrait de dialogue** : ressource d'expression dans `Graphics/Pictures/Mugshots`; ne prouve pas à elle seule l'existence d'un PNJ interactif.
- **Adversaire / dresseur** : ressources `trainer*`, `trchar*`, `trback*` candidates à l'affichage de combat ; leur rôle dépend des scripts/événements.
- **Pose / cinématique / illustration** : sprite fixe ou animation liée à une scène ; pas nécessairement réutilisable en déplacement.
- **Objet / effet / Pokémon / ombre** : exclu du registre des personnages humains, même si présent dans `Graphics/Characters`.

## Points importants pour la suite
1. Ne pas confondre portrait, pose, sprite de déplacement et sprite de combat.
2. Athan, Lucius et Kyle sont les trois choix jouables prévus dans Projet X ; cela ne signifie pas que tous les autres personnages sont jouables.
3. Anthony possède plusieurs ressources nommées, mais son cycle de marche doit encore être isolé et validé.
4. Vérifier la correspondance Petra/Preta avant de réunir les fichiers.
5. Examiner les planches 1 à 78 et les scripts/événements pour relier les personnages aux usages réels (dialogue, combat, cinématique).
6. Le contrôle précédent avait identifié 23 GIF et 243 frames dans le lot de GIF audité ; les GIF ne sont pas tous des animations de personnages humains.

## Sources internes de l'audit
- `.github/workflows/projet-x-reminiscencia-audit.yml`
- Run 17 : `51848846357`
- Commit du correctif : `bcea5ff16586d71a9be7aff770f84749d51f9637`
- Artefact du rapport : `reminiscencia-audit-report` (comprend `human-sprite-review/candidate-index.csv` et les 78 planches de contact).
