> **Statut : étude différée.** Ce document est conservé comme référence historique. Il ne constitue pas une étape active de conception ou d'intégration. La priorité actuelle reste le remplissage et le classement de la bibliothèque.

# Propositions de compositions EBDX pour Phaser

Date : 23 décembre 2026  
Statut : pistes de prototype uniquement — aucune composition n'est validée ni activée.

## Principes

- Conserver les fonds et éléments EBDX originaux dans leur dossier source.
- Les associations ci-dessous sont des hypothèses visuelles, pas des dépendances confirmées du moteur EBDX.
- Ne pas appliquer les textures `base/` en plein écran sans test de perspective, raccord et échelle.
- Les Pokémon et leurs plateformes doivent rester lisibles au-dessus des couches de décor.
- Toute adaptation pixel-art se fait sur copie, après validation de la direction artistique.

## Compositions candidates

| Identifiant de prototype | Fond | Texture de surface à tester | Éléments complémentaires possibles | Réserves |
|---|---|---|---|---|
| `ebdx_field_day` | `battlebg/Field.png` | `base/Dirt.png` | `elements/skyDay.png`, `elements/cloud1.png`, `elements/tallGrass.png`, `elements/flower` si présent dans le décor | Fond lissé/3D ; vérifier que la texture de sol ne double pas déjà le sol peint du fond. |
| `ebdx_forest` | `battlebg/Forest.png` | `base/Dirt.png` | `elements/forestShade.png`, `elements/tree*.png`, `elements/rocks.png`, `elements/skyDay.png` | Vérifier que les arbres/ombres ne sont pas déjà intégrés au fond ; la scène Forest observée est sombre. |
| `ebdx_cave` | `battlebg/Cave.png` ou `CaveDark.png` | `base/Dirt.png` ou `base/Concrete.png` | `elements/rocks.png`, `elements/pillars*.png`, `elements/darkFog.png` avec intensité faible | Texture de sol à choisir seulement après comparaison des perspectives ; éviter la surcharge sombre. |
| `ebdx_snow` | `battlebg/Snow.png` | texture `base/` à définir après test (aucune texture neige dédiée dans `base/`) | `elements/snow.png`, `elements/skyDay.png`, `elements/cloud2.png` | Ne pas utiliser `base/Dirt.png` comme sol neigeux ; le fond contient déjà une grande surface claire. |
| `ebdx_water_surface` | `battlebg/Water.png` | `base/Water.png` ou `base/Puddle.png` | `elements/water0.png`, `water1.png`, `bubble*.png`, `seaWeed.png` | Le fond contient déjà une surface d'eau ; tester les couches animées sans répétition visuelle ni surcharge. |
| `ebdx_underwater` | `battlebg/Underwater.png` | pas de texture de base au premier essai | `elements/seaWeed.png`, `bubble*.png`, `elements/darkFog.png` très léger | Garder la profondeur et la lisibilité des Pokémon ; contrôler le coût des couches animées. |
| `ebdx_indoor` | `IndoorA.png`, `IndoorB.png` ou `IndoorC.png` | `base/Concrete.png` seulement si nécessaire | `elements/lightA/B/C*`, `lightDecor.png`, `shade.png` | Comparer les trois fonds et ne pas cumuler deux sols en perspective. |
| `ebdx_space` | `battlebg/Space.png` | aucune | `elements/star.png`, `starfield-39.png`, `Space-3.png` | `starfield-39.png` est volumineux ; vérifier s'il est animé ou statique et limiter les doublons. |

## Candidats mis en réserve

- `Area0.png` et `Cavern0.png` intègrent déjà des éléments cristallins. Ils peuvent servir de références de mise en scène, mais ne doivent pas remplacer la référence spéciale `Teracristal.png` pour les antres de Méga Férox sans décision distincte.
- `Champion.png`, `Net.png`, `Sapphire.png`, `Rocket.png` et `DanceFloor.png` sont des scènes thématiques. Leur usage dépendra des lieux et événements définis dans le scénario.
- `Darkness.png` et `Pitchblack.png` sont des fonds de scène spéciaux, pas des terrains génériques.
- `Test.gif` reste en `review_only`.
- `Teracristal.png` reste une référence visuelle spéciale pour les antres de Méga Férox ; il ne devient pas un fond de combat standard.

## Contrôles obligatoires avant validation

1. Vérifier les dimensions natives, la transparence et le profil couleur de chaque fichier.
2. Comparer le ratio et la ligne d'horizon du fond avec les plateformes Pokémon Z ou Re:Union DX.
3. Mesurer la zone libre prévue pour les sprites adversaire et joueur.
4. Vérifier la lisibilité des sprites sur fond clair, sombre et contrasté.
5. Tester la netteté en affichage mobile et desktop sans agrandissement flou.
6. Mesurer le poids mémoire et le temps de chargement, en particulier pour les grandes textures.
7. Si la composition doit être pixel-art, produire une copie convertie et la comparer à la source avant toute sélection.

## Structure de manifeste Phaser envisagée

Chaque prototype sera décrit plus tard par des propriétés distinctes : `background`, `surfaceTexture`, `farPlatform`, `nearPlatform`, `environmentLayers`, `lighting`, `weather`, `battleUi`, `scale`, `origin`, `depth` et `validationStatus`. Les chemins source ne seront jamais remplacés par des chemins de conversion.

**Aucune composition de ce document n'est prête pour l'intégration en jeu.** Ce fichier sert à organiser les essais visuels lorsque l'architecture Phaser sera prête.
