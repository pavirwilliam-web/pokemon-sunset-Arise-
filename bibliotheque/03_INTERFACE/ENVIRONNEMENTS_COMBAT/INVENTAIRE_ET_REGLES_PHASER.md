# Inventaire des environnements de combat — Pokémon Sunset Arise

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
| Re:Union DX EBDX — `Battlebacks/battlebg` | 25 | fonds EBDX (après retrait de `Teracristal.png` de la sélection du projet) |
| Re:Union DX EBDX — `Battlebacks/elements` | 69 | éléments de décor et effets environnementaux |

Les totaux sont des fichiers directement présents dans chacun des dossiers listés, pas une mesure de ressources uniques après déduplication. Le dossier `unused` présent dans Battlebacks Re:Union DX n'est pas inclus dans les 154 fichiers du dossier racine.

## Règles de sélection

1. Conserver Pokémon Z ET Re:Union DX comme sources actives candidates ; ne pas choisir une seule bibliothèque au détriment de l'autre.
2. Associer un fond à ses couches de sol/plateformes lorsque la nomenclature et l'aperçu visuel le permettent.
3. Garder les variantes de moment de journée (jour, soir, nuit) comme variantes distinctes, sans supposer qu'elles sont interchangeables.
4. Les panneaux `*_message` sont des éléments de présentation du combat, pas des fonds de terrain.
5. Les éléments EBDX (`elements/`) sont des couches décoratives/effets à évaluer séparément ; ils ne doivent pas être fusionnés automatiquement au fond.
6. Ne pas retenir `Teracristal.png` pour les antres : le fichier provient du dossier des décors de combat EBDX et ne correspond pas au cristal d'overworld recherché. La recherche doit continuer dans les ressources de cartes/overworld de Re:Union DX.
7. Aucune conversion ni modification destructive des autres fichiers sources n'est autorisée.

## Recherche du cristal d'overworld pour les antres de Méga Férox

Le fichier `Teracristal.png` du dossier EBDX `Battlebacks/battlebg/` a été supprimé du dépôt et retiré de la sélection : son emplacement indiquait un usage de décor de combat, pas un objet de carte. La recherche continue dans les ressources d'overworld de Re:Union DX. Première piste repérée : `assets/reunion-dx/library/Graphics/Characters/Terapagos_Stone.png`, dans le dossier des sprites d'événements/personnages. Son nom en fait un candidat pertinent à examiner visuellement, mais son identité exacte et son adéquation avec le cristal/point d'accès recherché ne sont pas encore confirmées. Voir `../OVERWORLD/RECHERCHE_CRISTAL_MEGA_FEROX.md`. Aucun système de Teracristallisation ne sera ajouté au jeu.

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
