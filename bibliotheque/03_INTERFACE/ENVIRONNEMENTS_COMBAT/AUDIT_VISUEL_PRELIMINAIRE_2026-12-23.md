# Audit visuel préliminaire — environnements de combat

Date : 23 décembre 2026  
Projet : Pokémon Sunset Arise  
Branche : `main`

## Résultat du contrôle physique

Les copies physiques sont présentes et non vides dans la bibliothèque. L'inventaire vérifié contient 402 fichiers sélectionnés :

| Famille | Nombre |
|---|---:|
| Pokémon Z — fonds + plateformes | 149 |
| Re:Union DX — fonds/couches Essentials | 154 |
| EBDX — textures de base | 4 |
| EBDX — dossier battlebg | 26 |
| EBDX — éléments | 69 |
| **Total** | **402** |

Ce total est un décompte de fichiers, pas un décompte de compositions finales. `Teracristal.png` est une référence spéciale hors combat actif ; `Test.gif` est une animation de test en révision.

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
