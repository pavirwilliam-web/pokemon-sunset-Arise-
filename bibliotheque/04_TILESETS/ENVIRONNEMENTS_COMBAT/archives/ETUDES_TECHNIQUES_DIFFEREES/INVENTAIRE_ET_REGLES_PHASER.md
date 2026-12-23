> **Statut : étude différée.** Ce document est conservé comme référence historique. Il ne constitue pas une étape active de conception ou d'intégration. La priorité actuelle reste le remplissage et le classement de la bibliothèque.

# Inventaire des environnements de combat — Pokémon Sunset Arise

> **Mise à jour du 24 décembre 2026 :** les fichiers physiques retenus sont désormais dans `bibliotheque/04_TILESETS/fichiers/environnements-combat/`, et non dans `03_INTERFACE/fichiers/`. Le manifeste actif est [`04_TILESETS/ENVIRONNEMENTS_COMBAT_IMPORT.json`](../../../04_TILESETS/ENVIRONNEMENTS_COMBAT_IMPORT.json) : 401 fichiers retenus (149 Pokémon Z + 154 Re:Union DX Essentials + 98 PNG EBDX). Le 402e fichier du décompte historique est `Test.gif`, exclu car il s'agit d'une animation de test. Le présent document est conservé comme relevé historique ; il ne déclenche aucune étape de conception ou d'intégration.

État de l'inventaire : 23 décembre 2026. Branche : `main`.

## Périmètre et séparation

Ce dossier concerne exclusivement les environnements de combat : fonds, plateformes/sols, couches de sol, textures de plateforme et éléments de décor. Ces ressources ne font pas partie de l'interface utilisateur proprement dite (menus, sac, équipe, PC, fenêtres de dialogue, icônes).

Les deux bibliothèques doivent contribuer à la sélection active :
- Pokémon Z : fonds de combat et plateformes joueur/adversaire déjà réunis dans `assets/pokemon-z/interface/Battlebacks/`.
- Pokémon Re:Union DX : battlebacks Essentials et couches EBDX déjà réunis dans `assets/reunion-dx/library/Graphics/Battlebacks/` et `assets/reunion-dx/library/Graphics/EBDX/Battlebacks/`.

## Inventaire vérifié sur GitHub

| Source / sous-dossier | Fichiers directement listés | Rôle principal |
|---|---:|---|
| Pokémon Z — `interface/Battlebacks` | 149 | 50 fonds `battlebg*`, 50 plateformes joueur `playerbase*`, 49 plateformes adversaire `enemybase*` |
| Re:Union DX — `Graphics/Battlebacks` | 154 | 36 fonds `*_bg`, 94 couches `*_base0/*_base1`, 24 panneaux `*_message` |
| Re:Union DX EBDX — `Battlebacks/base` | 4 | textures de plateforme : Concrete, Dirt, Puddle, Water |
| Re:Union DX EBDX — `Battlebacks/battlebg` | 26 | 24 fonds PNG, 1 GIF de test (`Test.gif`) et `Teracristal.png` conservé comme référence spéciale pour les antres de Méga Férox |
| Re:Union DX EBDX — `Battlebacks/elements` | 69 | éléments de décor et effets environnementaux |

Les totaux sont des fichiers directement présents dans chacun des dossiers listés, pas une mesure de ressources uniques après déduplication. Le dossier `unused` présent dans Battlebacks Re:Union DX n'est pas inclus dans les 154 fichiers du dossier racine. Le total historique réconcilié est de **402 fichiers** : 149 Pokémon Z + 154 Re:Union DX + 4 textures EBDX + 26 fichiers EBDX `battlebg` + 69 éléments EBDX. Parmi ces 402 fichiers, `Teracristal.png` est classé comme référence spéciale pour les antres et non comme fond de combat actif.

## Premier contrôle visuel (23 décembre 2026)

Un échantillon représentatif des trois familles a été ouvert depuis les copies physiques de la bibliothèque.

- **Pokémon Z** : les fonds observés (forêt, grotte) sont des scènes complètes, avec perspective et rendu lissé/peint. Les plateformes joueur/adversaire sont des images séparées à fond transparent. La famille comporte 50 fonds, 50 plateformes joueur et 49 plateformes adversaire. **Écart détecté :** `battlebgMolino.png` et `playerbaseMolino.png` existent, mais `enemybaseMolino.png` est absent. Ne pas inventer cette plateforme ni considérer cette composition comme complète.
- **Re:Union DX — `Graphics/Battlebacks`** : les fichiers suivent une construction en couches (`*_bg`, `*_base0`, `*_base1`, variantes de saison/heure et `*_message`). Les aperçus de grotte montrent un fond séparé et des plateformes transparentes. Il faut reconstituer chaque famille par nom commun et vérifier visuellement les correspondances ; ne pas supposer le rôle de `base0`/`base1` sans contrôle.
- **EBDX** : les dossiers `base/` et `elements/` fournissent des textures et couches isolées. Les aperçus `Field.png`, `Cave.png`, `Dirt.png` et `skyDay.png` confirment qu'une composition Phaser en profondeur est possible, mais les fonds EBDX observés ont un rendu lissé/3D qui devra être harmonisé avec la direction pixel-art du jeu avant sélection active.
- **`Test.gif`** : aperçu d'une animation de champ d'étoiles. Son nom et son contenu indiquent une ressource de test ; elle reste inventoriée, mais passe en `review_only` et ne doit pas être intégrée à une scène active avant validation de son utilité, de sa boucle et de ses performances.
- **`Teracristal.png`** : l'aperçu confirme qu'il s'agit d'une scène de grotte avec cristaux lumineux. Son rôle reste strictement celui de référence visuelle des antres de Méga Férox ; ne pas l'activer comme fond de combat ni ajouter la Téracristallisation.

Ce contrôle est **préliminaire** : seuls des échantillons ont été inspectés visuellement. Les 402 fichiers ne sont pas encore tous classés individuellement par esthétique, résolution, transparence, défauts ou adéquation à une composition finale.

## Règles de sélection

1. Conserver Pokémon Z ET Re:Union DX comme sources actives candidates ; ne pas choisir une seule bibliothèque au détriment de l'autre.
2. Associer un fond à ses couches de sol/plateformes lorsque la nomenclature et l'aperçu visuel le permettent.
3. Garder les variantes de moment de journée (jour, soir, nuit) comme variantes distinctes, sans supposer qu'elles sont interchangeables.
4. Les panneaux `*_message` sont des éléments de présentation du combat, pas des fonds de terrain.
5. Les éléments EBDX (`elements/`) sont des couches décoratives/effets à évaluer séparément ; ils ne doivent pas être fusionnés automatiquement au fond.
6. Conserver `Teracristal.png` comme référence visuelle pour les antres de Méga Férox. Il ne fait pas partie des compositions de combat actives ; créer une copie adaptée sous un nom propre à Sunset Arise et documenter sa nouvelle fonction, sans modifier l'original.
7. Aucune conversion ni modification destructive des autres fichiers sources n'est autorisée.

## Réutilisation spéciale de `Teracristal.png` pour les antres de Méga Férox

Le fichier source `assets/reunion-dx/library/Graphics/EBDX/Battlebacks/battlebg/Teracristal.png` a été restauré depuis l'historique Git après son retrait antérieur. L'original est conservé intact. Sa nouvelle fonction est de servir de base visuelle aux antres de Méga Férox, inspirés des antres de Zelda. Il ne sera pas utilisé comme fond de combat actif. Une copie dédiée, avec un nom propre au jeu et les adaptations nécessaires, sera créée séparément lorsque le travail visuel des antres commencera. Aucun système de Téracristallisation ne sera ajouté au jeu.

## Contrat d'adaptation Phaser

Les formats d'origine RPG Maker / Essentials / EBDX ne sont pas le format de chargement final imposé au jeu. Ils sont des sources à adapter.

- Charger les images via le Loader Phaser (ou un atlas/spritesheet généré si l'analyse le justifie).
- Composer les scènes de combat en couches explicites : arrière-plan, éléments distants, sol/plateforme joueur, sol/plateforme adverse, éléments avant-plan et UI de combat.
- Définir les ancres, échelles et positions dans une configuration de scène, jamais en modifiant les originaux.
- Ne pas supposer que `base0` et `base1` signifient universellement joueur/adversaire : vérifier visuellement chaque famille avant le mapping.
- Vérifier dimensions, transparence, bords, lisibilité des Pokémon et cohérence de perspective avant validation.
- Créer les éventuels fichiers adaptés dans un espace de build dédié, distinct des archives sources.

## Fichiers associés

- `PHASER_ADAPTATION/PLAN_ADAPTATION_PHASER.md` : contrat commun pour adapter les ressources UI et combat.
- `INVENTAIRE_ENVIRONNEMENTS_COMBAT.csv` : inventaire fichier par fichier, avec rôle préliminaire et statut.

Le classement du CSV est une classification par nom et dossier. Il ne remplace pas une validation visuelle des compositions.
