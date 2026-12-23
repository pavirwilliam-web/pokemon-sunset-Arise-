# Audit visuel préliminaire — environnements de combat

> **Mise à jour du 24 décembre 2026 :** les copies physiques sont maintenant centralisées dans `bibliotheque/04_TILESETS/fichiers/environnements-combat/`. Le total retenu est de **401 fichiers** ; l'ancien total de 402 comptait `Test.gif`, qui reste dans la source Re:Union DX comme animation de test et n'est pas importé. Le présent audit est conservé comme relevé visuel préliminaire, sans promotion automatique de ressources.

Date : 23 décembre 2026  
Projet : Pokémon Sunset Arise  
Branche : `main`

## Résultat du contrôle physique

Les copies physiques sont présentes et non vides dans la bibliothèque 04_TILESETS. Le lot sélectionné contient 401 fichiers :

| Famille | Nombre |
|---|---:|
| Pokémon Z — fonds + plateformes | 149 |
| Re:Union DX — fonds/couches Essentials | 154 |
| EBDX — textures de base | 4 |
| EBDX — dossier battlebg | 26 |
| EBDX — éléments | 69 |
| **Total** | **401** |

Ce total est un décompte de fichiers, pas un décompte de compositions finales. `Teracristal.png` est conservé comme référence spéciale pour les antres de Méga Férox ; `Test.gif` est exclu du lot importé comme animation de test.

## Échantillons visuellement inspectés

### Pokémon Z
- `battlebgBosque.png` : fond complet de forêt, rendu lissé/peint.
- `battlebgCueva.png` : fond complet de grotte, rendu lissé/peint.
- `enemybaseBosque.png` et `playerbaseBosque.png` : plateformes séparées, avec transparence.
- `battlebgMolino.png` et `playerbaseMolino.png` présents ; `enemybaseMolino.png` absent.

### Re:Union DX — Essentials
- `cave1_bg.png` : couche de fond séparée.
- `cave1_base0.png` et `cave1_base1.png` : plateformes distinctes avec transparence.
- Les noms montrent plusieurs familles de terrain, variantes jour/soir/nuit et couches de message.

### Re:Union DX — EBDX
- `Field.png`, `Cave.png` : fonds complets.
- `Dirt.png` : texture de sol.
- `skyDay.png`, `forestShade.png` : couches/effets environnementaux.
- `Teracristal.png` : grotte avec cristaux lumineux ; réservé aux futures antres de Méga Férox.
- `Test.gif` : animation de champ d'étoiles, classée `review_only`.

## Points à traiter

1. Résoudre l'écart de plateforme Pokémon Z pour Molino : rechercher une ressource autorisée compatible, ou documenter une adaptation depuis une autre plateforme après validation visuelle. Ne pas créer un faux fichier vide.
2. Définir les correspondances des couches Re:Union DX par famille et par variante temporelle.
3. Évaluer la cohérence esthétique des fonds lissés/3D avec la direction pixel-art Rouge/Bleu de Sunset Arise. Les ressources restent candidates tant que cette décision n'est pas prise.
4. Classer individuellement les éléments EBDX (décor, météo, lumière, effets, éléments de premier plan) avant toute composition.
5. Vérifier dimensions, ratio, transparence, bords, ancrages et lisibilité des sprites pour les compositions retenues.
6. Conserver tous les originaux intacts ; toute conversion, palette, recadrage, assemblage ou correction se fait sur copie.

## Règle Phaser

Les compositions finales doivent être décrites dans des manifests de scène, avec des couches explicites : fond distant, décor arrière, sol/plateforme adverse, sol/plateforme joueur, décor avant-plan et interface. Les ancres, profondeurs, échelles et positions sont configurées séparément des fichiers source.

## Limite de cet audit

Il s'agit d'un premier contrôle par échantillonnage, pas encore d'une validation visuelle exhaustive des 402 fichiers. Aucun fichier n'est promu automatiquement en ressource de combat active sur la seule base de cet audit.

## Analyse de la nomenclature Re:Union DX

Le tri automatique des 154 noms de fichiers par suffixe donne :
- 36 fonds `*_bg.png` ;
- 47 couches `*_base0.png` ;
- 47 couches `*_base1.png` ;
- 24 panneaux `*_message.png` ;
- 51 familles/variantes distinctes identifiées par leur préfixe commun.

Plusieurs familles n'ont que des couches `base0/base1` (par exemple certaines bases herbe, glace et sable), tandis que des variantes de moment de journée n'ont parfois qu'un fond. Ces différences ne sont pas automatiquement des erreurs : elles peuvent dépendre d'un fond partagé ou d'une composition définie par le moteur source. Elles doivent être rapprochées des règles Re:Union DX avant de déclarer un fichier manquant.

Les familles avec un fond, deux bases et un panneau message peuvent servir de premiers cas de test pour la reconstruction Phaser. Les variantes et couches seules seront cartographiées séparément, sans compléter artificiellement les combinaisons.


## Matrice des associations de fichiers

Le relevé complet des noms a ensuite permis d'établir la matrice `MATRICE_COMPOSITIONS_REUNION_Z.md` : Re:Union DX compte 32 ensembles avec fond + base0 + base1 et 19 groupes partiels ; Pokémon Z compte 50 clés de terrain, dont 49 complètes et une seule incomplète (`Molino`). Les rôles spatiaux de `base0` et `base1` restent volontairement non attribués jusqu'à validation visuelle et vérification du moteur source. Les variantes de fond et les couches glace/eau ne sont pas déclarées orphelines sans examen de leur logique de réutilisation.
