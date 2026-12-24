# Index central — végétation et décorations naturelles

Ce dossier rassemble les index documentaires des éléments végétaux. Les binaires restent dans leurs chemins source sous assets/ ; aucune copie n'est créée ici. Les catégories vides sont conservées pour les futures découvertes et ne doivent pas être remplies par des éléments dont le type n'est pas confirmé.

## Éléments déjà inspectés

| Famille / source | Constat visuel | Classement actuel |
|---|---|---|
| Re:Union DX — Graphics/Characters/Object tree 1.png | Végétation feuillue verte, petite planche de plusieurs états | Arbre/feuillage générique |
| Re:Union DX — Graphics/Characters/Object tree 2.png | Petits conifères verts | Conifère générique ; candidat montagne/tempéré, sans variante enneigée confirmée |
| Re:Union DX — Graphics/Characters/berrytree* (135 fichiers) | Petites plantes à baies et états de croissance ; 131 variantes de baies et 4 états génériques | Végétation cultivable polyvalente, pas 135 arbres de grande taille |
| Re:Union DX — Graphics/Characters/Water-Tree*.png | Arbre ou îlot entouré d'eau ; plusieurs fichiers distincts | Réserve aquatique / côtière |
| Pack overworld Gen 4 — GrassDP1.png à GrassDP6.png | Touffes et herbes basses, certaines avec fleurs | Végétation basse générique |
| Pack overworld Gen 4 — Grass1.png à Grass6.png | Herbes hautes, touffes et petites pousses | Végétation générique |
| Pack overworld Gen 4 — Flowers1.png à Flowers7.png et FlowersHGSS.png | Fleurs bleues, mauves, roses, jaunes, violettes et orange | Décoration florale polyvalente |
| Pack overworld Gen 4 — Object_Ice1.png, Object_Ice2.png, Object_Snowball.png | Blocs de glace et boule de neige | Objets/obstacles d'environnement enneigé |
| Pack overworld Gen 5 — Object_Cut.png | Petit arbre en plusieurs états | Obstacle végétal interactif, pas décoration spécialisée |
| Re:Union DX — Crystal_tree_flowing_day/night_A/B.png | Feuillages stylisés lumineux avec variantes jour/nuit | Végétation magique/cristalline, thème secondaire |
| Re:Union DX — Egypt001 | Palmiers isolés et groupe de palmiers | Réserve aride/antique et éventuellement littorale ; pas preuve d'une jungle complète |
| Gen 4 — DistortionWorld_Tree.png | Arbre sombre déformé associé à un décor surnaturel | Végétation spéciale / monde distordu |

## Classement par les cinq biomes retenus

- **Neige :** blocs de glace et boule de neige confirmés ; aucun arbre enneigé individuel confirmé dans les lots de végétation inspectés.
- **Montagne :** conifères verts et rochers génériques candidats ; aucun ensemble complet d'arbres d'altitude ou de végétation alpine confirmé.
- **Automnal :** aucun arbre décoratif à feuillage automnal rouge/orange/brun confirmé dans les lots végétaux inspectés. Les sprites saisonniers de Cerfrousse sont des Pokémon, pas des décorations.
- **Jungle :** aucune canopée tropicale complète, liane, fougère ou grande feuille clairement confirmée dans les lots examinés. Les herbes, fleurs et arbres génériques ne suffisent pas à établir une jungle.
- **Désert :** palmiers présents dans Egypt001, mais cactus et végétation xérophyte distincte non confirmés.

## Réserves et thèmes secondaires

- Aquatique / côtier : Water-Tree et variantes, végétation des îlots.
- Cristallin / magique : Crystal_tree_flowing_*.
- Monde distordu / surnaturel : DistortionWorld_Tree.
- Cultures : famille des 135 fichiers berrytree*.
- Végétation générique : herbes, touffes, fleurs et arbres sans biome spécifique.

Ces catégories restent distinctes des cinq biomes principaux. Une même ressource polyvalente peut être référencée dans plusieurs index sans dupliquer le fichier source.

## Index détaillés

- arbres/README.md
- buissons/README.md
- fleurs/README.md
- herbes/README.md
- lianes/README.md
- plantes/README.md

## Prochaine passe de bibliothèque

1. Rechercher et examiner les sprites individuels de lianes, fougères, grandes feuilles, arbres automnaux et végétation aride.
2. Examiner par zones agrandies les atlas Hoenn et les autres planches composites avant d'en extraire des éléments végétaux.
3. Ne pas affecter les éléments à un biome sur la seule base du nom, de la couleur ou d'une ressemblance vague.
4. Conserver les originaux et leurs chemins ; ne pas déplacer, convertir ou intégrer les binaires à ce stade.

**Limite de vocabulaire :** le repère « taille 7 » employé dans la demande n'a pas de définition enregistrée dans les index consultés. Il est conservé comme libellé de la tâche, sans en déduire une dimension, une échelle ou une taille de sprite.


## Contrôle transversal des 133 ressources de assets/tilesets/vegetation

Le dossier source contient **133 fichiers** répartis entre aquatique (2), arbres (3), automnal (6), cristallin (4), fleurs (30), herbes (14), neige (3), tropical (3) et verger (68).

- 37 contenus sont déjà représentés dans 04_TILESETS par SHA Git.
- Les 96 autres ne sont pas recopiés dans 04, car leur contenu est déjà représenté dans d'autres catégories de la bibliothèque (notamment les sprites de personnages/décorations et les tilesets Pokémon Z/Re:Union DX).
- Contrôle transversal des catégories 01, 02, 03, 04, 06 et 08 : **133/133 contenus présents, 0 manque**.
- Aucun binaire n'a été dupliqué. Les fichiers source restent conservés dans `assets/tilesets/vegetation/` et leur provenance est indexée dans [VEGETATION_SOURCE_COVERAGE_MANIFEST.json](VEGETATION_SOURCE_COVERAGE_MANIFEST.json).
