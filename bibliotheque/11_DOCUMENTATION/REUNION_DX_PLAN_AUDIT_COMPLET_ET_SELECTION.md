# Pokémon Re:Union DX — audit complet, sélection et destination dans Sunset Arise

Date de mise à jour : 22 décembre 2026  
Source : archive `Pokémon Reunion Trilogie.zip`, fournie par le propriétaire du projet.  
Dépôt cible : `pavirwilliam-web/pokemon-sunset-Arise-`.

## 1. État vérifié de la source

- Archive source : 3 656 694 992 octets.
- Inventaire source : 28 878 fichiers extraits, 28 879 entrées avec l'archive.
- Données d'extension relevées : 20 908 PNG, 2 201 OGG, 1 911 WAV, 955 RXDATA, 312 RB, 79 MP3, plus d'autres formats et binaires.
- Le staging public contient 19 171 ressources raster validées, pour 286 866 084 octets.
- Formats du staging : 19 168 PNG, 1 BMP, 1 GIF, 1 WebP.
- Le manifeste `assets/reunion-dx/staging/IMPORT_MANIFEST.json` conserve le chemin source, la catégorie, la taille et le SHA-256 de chaque fichier.

### Répartition du staging

| Catégorie | Fichiers |
|---|---:|
| Pokémon | 4 122 |
| Personnages / PNJ | 4 416 |
| Objets | 990 |
| Environnement / tilesets | 569 |
| Interface | 635 |
| Combats / effets | 8 439 |
| **Total** | **19 171** |

Ces nombres décrivent les fichiers classés automatiquement, pas les ressources approuvées pour le jeu. Les catégories contiennent déjà des erreurs concrètes : le dossier d'interface contient des fichiers BAGON, des empreintes et des suiveurs Pokémon ; le dossier combat contient aussi des autotiles, des tilesets et des images Pokémon ; le dossier objets contient des images de personnages. Il faudra donc corriger la catégorie de chaque fichier à partir du chemin source et de son contenu réel avant la promotion.

## 2. Autorisation et périmètre de réutilisation

Le propriétaire du projet a confirmé avoir obtenu l'autorisation de republier les ressources originales sélectionnées de Re:Union DX dans le dépôt public Sunset Arise. Le manifeste de staging consigne cette déclaration.

Conserver les crédits et avis de provenance associés. Cette autorisation ne transforme pas les scripts, plugins, exécutables, bibliothèques ou musiques en éléments à importer automatiquement. Aucun code source Re:Union ne doit être exécuté ou copié dans le moteur de Sunset Arise.

## 3. Règles de décision obligatoires

Chaque candidat reçoit trois décisions séparées :

1. **Bibliothèque** : conserver comme ressource de référence, avec provenance, chemin original, SHA-256, format et catégorie.
2. **Jeu** : intégrer seulement après contrôle visuel, technique, compatibilité navigateur/Android, doublons et conversion éventuelle.
3. **Exclusion** : ne pas intégrer si le fichier est redondant, incomplet, de qualité insuffisante, inutilisable, dépendant d'un moteur non compatible ou hors périmètre.

Une ressource peut être conservée dans la bibliothèque sans être utilisée directement dans le jeu. Ne jamais présenter le staging comme une validation finale.

## 4. Plan d'audit par famille et destinations

| Priorité | Famille | Destination bibliothèque | Contrôles et livrables |
|---|---|---|---|
| P1 | Pokémon | `bibliotheque/01_POKEMON/` | Espèces, formes, shiny, sprites avant/arrière, animations, icônes, empreintes, œufs, portraits. Détecter les formes manquantes et doublons par forme. |
| P1 | Personnages / PNJ | `bibliotheque/02_PERSONNAGES/` | Joueur, PNJ, dresseurs, portraits, animations, variantes et cohérence des dimensions/grilles. Séparer humains, Pokémon et éléments de décor. |
| P1 | Interface | `bibliotheque/03_INTERFACE/` | Menu racine, fenêtres, HUD, équipe, PC, sac, Pokédex, boutons, écrans et états. Comparer à Montmoguri et aux besoins réels ; ne pas remplacer une base validée sans raison. |
| P1 | Combat / effets | `bibliotheque/08_EFFETS_VISUELS/` | Arrière-plans, spritesheets d'attaques, impacts, statuts, transitions, évolution, Méga-Évolution et effets de terrain. Décoder les grilles et timings, pas seulement les dimensions globales. |
| P1 | Environnement / tilesets | `bibliotheque/04_TILESETS/` | Tilesets, autotiles, sols, murs, maisons, intérieurs, végétation, eau, grottes, décorations, panoramas, brouillards et objets de carte. Vérifier taille de tuile, atlas et règles de raccord. |
| P2 | Objets | `bibliotheque/06_OBJETS/` | Icônes, Poké Balls, soins, objets tenus, objets clés, Méga-Gemme et objets spécifiques. Comparaison visuelle avec PokéSprite pour éviter les doublons. |
| P2 | Cartes | `bibliotheque/05_CARTES/` | Cartes, connexions, métadonnées, rencontres, événements et organisation des zones. Examiner les données sans importer de cartes incompatibles telles quelles. |
| P2 | Audio | `bibliotheque/07_AUDIO/` | Musiques, bruitages, sons d'interface, cris et voix : inventaire et documentation seulement dans cette phase ; aucune copie automatique dans le jeu. |
| P2 | Données / mécaniques | `bibliotheque/09_DONNEES_ET_MECANIQUES/` | Attaques, capacités, types, évolutions, objets, rencontres, systèmes et règles. Lecture statique uniquement ; documenter le comportement sans importer les scripts Ruby/RXDATA. |
| P3 | Textes / polices | `bibliotheque/10_TEXTES_ET_POLICES/` | Textes, traductions, chaînes, polices et encodages. Inventorier les dépendances et conditions ; ne pas intégrer automatiquement. |
| P3 | Ambigu / non classé | `bibliotheque/11_DOCUMENTATION/a_verifier/` | Cas ambigus, images sans nom explicite, formats inconnus et dépendances non résolues. |

## 5. Vérifications techniques à réaliser

Pour chaque image sélectionnée :
- ouverture/décodage réel, dimensions, format, mode colorimétrique et transparence ;
- taille de tuile, grille, nombre de frames, cadence et ordre d'animation ;
- SHA-256 et détection des doublons exacts ;
- comparaison de noms normalisés et comparaison perceptuelle au sein de la même famille ;
- inspection des dépendances, noms de fichiers et conventions de chargement ;
- essai de conversion dans un espace de travail, sans écraser l'original ;
- aperçu visuel avant toute promotion vers un dossier de production.

La comparaison précédente de Re:Union avec la bibliothèque ne couvrait que `bibliotheque/`. Elle est insuffisante pour conclure qu'une ressource est absente du projet : l'audit suivant doit aussi comparer aux fichiers suivis dans `assets/` (notamment `assets/pokemon/`, `assets/items/`, `assets/ui/`, `assets/characters/` et `assets/tilesets/`).

## 6. Périmètre des ressources non raster

Les 19 171 fichiers du staging ne représentent pas l'ensemble de l'archive. Les ressources audio, scripts, données de jeu, RXDATA, polices, cartes et binaires ne sont pas dans ce staging.

Elles doivent faire l'objet d'un inventaire séparé et d'une lecture statique contrôlée :
- scripts Ruby/RGSS : lire uniquement comme documentation de comportement, jamais exécuter ni copier ;
- RXDATA et autres données binaires : identifier format, contenu et possibilité de décodage sûr avant toute interprétation ;
- audio : relever nom, durée, format et rôle présumé sans importer ;
- cartes et données de rencontres : relever les références, connexions et structures utiles sans transférer les cartes RPG Maker XP telles quelles ;
- plugins, exécutables, DLL et bibliothèques : exclus de l'intégration.

## 7. Ordre de travail

1. **P1 — audit des ressources Pokémon** : vérifier couverture, formes et animation ; comparer au fonds Pokémon déjà présent dans Sunset Arise.
2. **P1 — audit personnages/PNJ** : distinguer humains, Pokémon et éléments d'environnement ; évaluer l'usage top-down.
3. **P1 — audit interface** : commencer par le menu racine général et l'interface de combat ; comparer avec Montmoguri et ne pas fabriquer de maquette.
4. **P1 — audit combat/effets** : inventaire des animations EBDX, découpage et pertinence navigateur.
5. **P1 — audit environnement** : tilesets/autotiles, maisons, intérieurs, décorations et compatibilité de grille.
6. **P2 — objets** : comparer avec PokéSprite et retenir uniquement les apports réels.
7. **P2/P3 — cartes, audio, données, mécaniques, textes et polices** : inventaire statique, synthèse fonctionnelle et exclusions.
8. Pour chaque famille, publier un rapport de sélection avec trois listes : bibliothèque, usage en jeu, exclusion. Promouvoir les fichiers vers les dossiers de production uniquement après validation.

## 8. État au moment de cette mise à jour

- Les 19 171 fichiers raster sont conservés dans `assets/reunion-dx/staging/`.
- Le manifeste complet est disponible à `assets/reunion-dx/staging/IMPORT_MANIFEST.json`.
- Les rapports précédents ont identifié des faux positifs, notamment MEGANIUM et YANMEGA dans une recherche de mots-clés « mega ».
- Les 112 candidats de l'ancien audit Mega sont des candidats lexicaux, pas 112 ressources Mega confirmées.
- L'analyse visuelle ciblée des images Mega n'a pas encore été exécutée sur les sources.
- Les ressources staging ne sont pas encore promues dans les dossiers de production.
- Les fichiers temporaires d'audit et les rapports d'Actions doivent être conservés avant leur expiration lorsqu'ils sont encore disponibles.

**Conclusion :** l'objectif n'est pas de tout copier de Re:Union DX. Il est de produire une bibliothèque exhaustive et traçable de ce qui mérite d'être conservé, puis une sélection technique distincte de ce qui sera réellement utilisé dans Pokémon Sunset Arise.


## 9. Résultat du premier audit Pokémon — 22 décembre 2026

Le manifeste de staging a été relu directement. La catégorie automatique `01_POKEMON` contient 4 122 fichiers, mais elle n'est pas un inventaire des sprites de combat :

- 1 547 icônes standard ;
- 1 459 icônes shiny ;
- 1 030 empreintes ;
- 61 transitions EBDX ;
- 25 éléments annexes (Pokédex, œufs, ombres, overlays et autres).

**Correction essentielle :** les 7 224 fichiers du chemin source `Graphics/EBDX/Battlers/` sont classés à tort dans `07_COMBATS_EFFETS`. Ils doivent être audités dans la famille Pokémon, en séparant avant/arrière et variantes. Ce nombre ne correspond pas à 7 224 espèces ou formes complètes.

Le manifeste révèle aussi 104 groupes de SHA-256 identiques dans la catégorie Pokémon (629 fichiers) et 896 groupes sur tout le staging (2 536 fichiers). Les doublons exacts doivent être signalés, pas supprimés automatiquement : certains noms peuvent désigner des variantes, tandis que plusieurs empreintes distinctes peuvent partager une même image.

### État de décision

- **Bibliothèque :** conserver les icônes, shiny, empreintes, transitions et Battlers comme candidats avec leur chemin source et leur hash.
- **Usage jeu :** aucune promotion à ce stade. Les icônes seront comparées aux ressources Gen 9 déjà présentes ; les Battlers seront évalués après indexation des espèces/formes, des vues avant/arrière et des animations.
- **Exclusion :** aucun fichier n'est exclu uniquement sur son nom ou sur un doublon ; les dépendances EBDX (scripts/plugins) restent hors import.

Le contrôle de doublons avec le projet n'est pas encore terminé : il doit inclure tout `assets/` et `bibliotheque/`, en excluant `assets/reunion-dx/staging/` de la cible. La validation visuelle, dimensionnelle et la couverture officielle des formes restent ouvertes.

Rapport détaillé : [REUNION_DX_ANALYSE_INVENTAIRE_SOURCE_COMPLET.md](REUNION_DX_ANALYSE_INVENTAIRE_SOURCE_COMPLET.md), section 9.


## 8. Résultat de la première passe — personnages et PNJ (22 décembre 2026)

Les chemins source vérifiés révèlent 1 384 suiveurs Pokémon standards, 1 377 suiveurs shiny, 316 PNG dans `Graphics/Trainers/` et 1 473 PNG dans `Graphics/Characters/` hors dossiers de suiveurs. Ce dernier groupe mélange humains, Pokémon overworld et décorations ; il ne doit pas être importé comme un lot de personnages humains.

Le dépôt possède déjà 1 067 fichiers de personnages DS sous `assets/characters/overworld/ds/source-packs/` : 496 Gen 4 PurpleZaffre, 336 Gen 5 PurpleZaffre et 235 Gen 4 VanillaSunshine. Le corpus Re:Union doit donc être comparé à ces packs avant tout ajout. Les 316 images `Graphics/Trainers/` sont une famille distincte de portraits/planches de dresseurs de combat, et non un remplacement des sprites top-down.

**Décision :** aucun transfert vers les dossiers de production. Les suiveurs, portraits de combat, humains overworld et éléments de décor seront audités séparément. Les chiffres, limites et règles de sélection détaillés sont consignés dans la section 10 de l'analyse de l'inventaire source.
