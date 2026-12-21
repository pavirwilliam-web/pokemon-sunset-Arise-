# Classification des attaques Gen9 pour la présentation

Date : 21 décembre 2026  
Statut : première classification automatique, à revoir visuellement et à compléter par l'audit audio.  
Données détaillées : [gen9_move_presentation_classification.json](../../data/battle/gen9_move_presentation_classification.json)  
Base source : [gen9_battle_database.json](../../data/battle/gen9_battle_database.json)  
Bibliothèque des effets : [BATTLE_PRESENTATION_SHARED_EFFECT_FAMILIES.md](BATTLE_PRESENTATION_SHARED_EFFECT_FAMILIES.md)  
Matrice des événements : [BATTLE_PRESENTATION_EVENT_ASSET_MAPPING.md](BATTLE_PRESENTATION_EVENT_ASSET_MAPPING.md)

## 1. Résultat de la première passe

La base Gen9 déjà présente dans le dépôt contient **685 entrées d'attaques standard** dans son snapshot Pokémon Showdown épinglé. La classification associe chacune à une famille de mouvement, une famille élémentaire, une famille audio de recherche et un statut de revue.

| Classe de résultat | Nombre |
|---|---:|
| Attaques classées | **685** |
| Fallbacks/familles partagées | **612** |
| Candidates à une animation dédiée | **73** |
| Classification à faible confiance | **0** |
| Classification à confiance moyenne | **101** |
| Classification à confiance élevée | **584** |

Les niveaux de confiance indiquent la solidité de la classification, pas une validation artistique. Les 101 entrées de confiance moyenne restent à vérifier ; les 584 entrées à confiance élevée ont une famille plus solidement étayée, mais doivent également être vérifiées au regard du rendu cible DS pixel art.

## 2. Sources et limites

La classification utilise le fichier data/battle/gen9_battle_database.json, extrait depuis le snapshot Pokémon Showdown suivant :

- Dépôt : https://github.com/smogon/pokemon-showdown
- Commit épinglé : fffbaec21d70695badea6bdf6b6c2d2747c56954
- Champs exploités : identifiant, nom, génération d'introduction, type, catégorie, cible, puissance, drapeaux structurés.
- Licence du logiciel/de la base Showdown : MIT, selon les notices du dépôt ; cette licence ne confère aucun droit sur les marques Pokémon, les médias des jeux ou les sons officiels.

**Limite importante :** la génération d'introduction d'une attaque ne prouve pas qu'elle est disponible dans Pokémon Écarlate/Violet. La base regroupe les attaques standard du Dex Gen9 et n'est pas un manifeste d'inclusion exact du jeu commercial. La disponibilité dans SV et la présence d'un son propre à chaque attaque doivent être confirmées séparément.

## 3. Première revue des anciennes classifications faibles

Les 101 entrées initialement classées avec un fallback projectile générique ont été repassées une par une. La nouvelle proposition distingue notamment les jets et rayons, les ondes psychiques, les drains, les effets de zone, les explosions, les projectiles multiples et les mouvements de contact. Les drapeaux de contact priment désormais sur la catégorie spéciale lorsque le jeu de données les indique (par exemple certaines attaques à contact).

Cette passe fait passer les 101 entrées de faible à moyenne confiance ; elle ne les déclare pas validées. Une deuxième passe a ensuite révisé les 57 classifications heuristiques de confiance moyenne héritées de la première génération du catalogue : familles précisées, motifs explicités et quelques profils corrigés (par exemple Surf, Toile Élek, Lame de Roc, Pluie de Diamants et Marteau Mastoc). Il reste 101 entrées à confiance moyenne pour une revue ultérieure. Le détail de chaque décision et son motif est conservé dans le JSON.

## 4. Règles de classification

Ordre de décision :
1. Liste d'exceptions candidates pour les attaques à chorégraphie, état ou séquence différée particulière.
2. Drapeaux structurés Showdown : punch, bite, slicing, sound, bullet, pulse, powder, wind, dance et contact.
3. Indices de nom pour les rayons, explosions, ondes, lames, coups, projectiles et effets persistants.
4. Catégorie de l'attaque comme fallback.
5. Type élémentaire utilisé comme modificateur visuel distinct de la forme du mouvement.

Les familles de mouvement et élémentaires sont séparées. Exemple : une attaque peut utiliser un profil de projectile avec une palette électrique ; elle ne devient pas une animation entièrement différente uniquement parce que son type change.

## 5. Candidats dédiés

Les 73 entrées marquées dedicatedAnimation: true sont des candidates à une revue dédiée, pas 73 ressources existantes. Les attaques Tera Blast et Tera Starstorm sont conservées dans la source pour traçabilité, mais portent projectCompatibility: excluded-terastallization et ne doivent pas être activées dans le projet. Les motifs comprennent notamment :

- mouvements en deux phases ou disparition/réapparition : Vol, Tunnel, Plongée, Rebond, Force Fantôme, Ombre Portée ;
- charge puis attaque : Lance-Soleil, Lame Solaire, Rayon Météore, Électro Tir, Laser Glace, Éclair Gelé ;
- ripostes et séquences conditionnelles : Riposte, Voile Miroir, Métalaser, Mitra-Poing ;
- transformation, copie ou sélection contextuelle : Morphing, Imitation, Métronome, Blabla Dodo, Photocopie ;
- protections et écrans persistants : Abri, Détection, Bouclier Épineux, Bouclier Royal, Mur Lumière, Protection ;
- effets de terrain, météo et pièges : Danse Pluie, Zénith, Tempête de Sable, Champ Herbu, Piège de Roc, Pics Toxik ;
- sacrifice, soin différé et réanimation : Vœu, Vœu Soin, Danse Lune, Fontaine de Vie, Dernier Recours ;
- forçage de changement et transfert : Hurlement, Cyclone, Projection, Draco-Queue, Relais.

La liste exacte et les motifs par identifiant sont conservés dans le JSON afin de ne pas tronquer le détail.

## 6. Familles partagées détectées

| Famille de mouvement | Nombre |
|---|---:|
| Contact | 189 |
| Projectile | 136 |
| Effet de zone/persistant | 147 |
| Poing | 18 |
| Lame/tranchant | 26 |
| Onde sonore | 28 |
| Rayon/faisceau | 18 |
| Vent | 13 |
| Danse | 10 |
| Onde/jet | 11 |
| Explosion | 7 |
| Morsure | 8 |
| Coup de pied | 1 |

Ces nombres sont des résultats de la classification initiale et peuvent changer après revue manuelle. Les mouvements classés field comprennent des effets de statut et de terrain ; ils ne sont pas tous des attaques de zone visuellement similaires.

## 7. Audio : aucune correspondance confirmée à ce stade

Chaque entrée porte une audioClass (famille de recherche/fallback), audioMatchStatus: not-matched et audioSourceTarget : cible Gen9 Scarlet/Violet.

Aucun identifiant de son officiel n'est associé automatiquement à un mouvement. L'étape suivante devra établir, pour chaque attaque :
1. si le son dédié existe dans la source Gen9 consultée ;
2. si le fichier exact correspond bien à l'attaque ;
3. si les droits couvrent l'usage, la conversion et la redistribution visés ;
4. sinon, quel cue original du projet sert de fallback.

Un cue générique ne doit pas être présenté comme le son officiel de l'attaque.

## 8. Statuts de revue

- auto-classified-review-required : proposition issue des règles de classification ; revue manuelle requise.
- dedicated-review-required : candidate à un profil dédié ; ne pas créer une ressource avant revue.
- Confiance high, medium, low : indique le degré d'appui sur les données structurées et les heuristiques, jamais le niveau de finition.

Aucune entrée n'est runtime-tested ou approved. Aucun média officiel n'est importé par cette classification.

## 9. Prochaine revue

Ordre conseillé :
1. Vérifier les 101 entrées à confiance moyenne, notamment les effets de zone et les formes ambiguës.
2. Revoir les 73 candidates dédiées pour confirmer quelles attaques méritent réellement une séquence unique.
3. Croiser la liste avec les attaques réellement présentes et apprenables dans Écarlate/Violet.
4. Réaliser ensuite l'appariement audio Gen9 et consigner les droits par fichier.

La classification est une base de travail exhaustive pour les 685 IDs disponibles dans ce snapshot, pas une validation finale de couverture d'animations.


## 10. Exclusion de la Téracristallisation

Les entrées Tera Blast et Tera Starstorm restent référencées dans la classification source afin de préserver la couverture et la traçabilité du snapshot Showdown. Elles sont explicitement marquées `projectCompatibility: excluded-terastallization` et ne doivent pas être implémentées dans Pokémon Sunset Arise. Cette présence documentaire ne réintroduit pas la Téracristallisation dans les mécaniques du jeu.
