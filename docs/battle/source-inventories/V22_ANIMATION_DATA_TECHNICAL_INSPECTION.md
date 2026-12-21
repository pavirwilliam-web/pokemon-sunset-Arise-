# Inspection technique des données d'animation — Essentials V22 Gen9

Date de vérification : 21 décembre 2026  
Dépôt source : https://github.com/HazyCrazy/Essen-V22-Gen9-Animation-Pack  
Commit épinglé : `fa8b85a103dd712af8818029c645f1c506715dd1`

## 1. Structure réelle du pack

L'arbre Git complet a été inspecté (725 entrées au total, sans troncature). Il contient :

| Élément | Nombre / constat |
|---|---:|
| Définitions d'animation PBS (`PBS/Animations/**/*.txt`) | 213 fichiers |
| Ressources graphiques dans `Graphics/Battle animations/` | 239 fichiers |
| Effets sonores dans `Audio/SE/Anim/` | 207 fichiers |
| Script Ruby de compatibilité | 1 fichier |
| Fichier de métadonnées du plugin | 1 fichier |

Répartition des 213 définitions PBS par dossier :

| Dossier | Fichiers |
|---|---:|
| Bug | 15 |
| Common | 30 |
| Dark | 11 |
| Dragon | 6 |
| Electric | 4 |
| Fairy | 5 |
| Fighting | 11 |
| Fire | 5 |
| Flying | 9 |
| Ghost | 7 |
| Grass | 8 |
| Ground | 7 |
| Ice | 7 |
| Normal | 40 |
| Poison | 8 |
| Psychic | 11 |
| Rock | 5 |
| Shadow | 5 |
| Steel | 4 |
| Struggle (fichier à la racine de PBS/Animations) | 1 |
| Water | 14 |

**Important :** 213 fichiers PBS ne signifient pas 213 attaques uniques. Le dossier Common contient des animations d'états, de météo, d'objets et de mécanismes de combat. Plusieurs fichiers correspondent à des états partagés plutôt qu'à des attaques.

## 2. Comment les animations sont réellement construites

Les fichiers PBS sont des séquences déclaratives. Ils décrivent notamment :

- les couches et cibles (`<User>`, `<Target>`, `<Background>`) ;
- les images et effets graphiques à afficher ;
- les positions, angles, tailles, couleurs, opacités et durées ;
- les particules et émetteurs ;
- les instants de lecture des effets sonores (`<SE>`).

Exemple vérifié : `PBS/Animations/Fighting/Aura Sphere.txt` utilise plusieurs couches, une image de fond `Screens/AuraSphereDP`, des effets lumineux et des émetteurs de particules, puis déclenche deux sons distincts (charge et impact). Cela confirme que la simple présence d'un fichier audio ou d'une image portant le nom d'une attaque ne suffit pas à décrire son animation complète.

Exemple vérifié : `PBS/Animations/Common/Mega Evolution.txt` définit une séquence dédiée à la Méga-Évolution avec particules, halo, symbole graphique, fond et son `Common/MegaEvo`.

Exemple vérifié : `PBS/Animations/Common/StatUp.txt` réutilise le masque partagé `Masks/stat up` et le son `Common/StatUp`. Le principe est donc celui d'un effet d'état générique, pas d'une animation distincte par statistique.

## 3. Dépendances et compatibilité

Le pack ne constitue pas un moteur autonome. Il dépend du système d'animations de Pokémon Essentials V22 et de ses commandes PBS. Le plugin Ruby fourni contient des scripts de mise à jour pour les effets `earthquake` et `bulldoze`, qui déplacent temporairement les sprites de combat et le fond, puis restaurent leurs positions.

Le script annonce une compatibilité V22 et BES. Cela ne démontre pas une compatibilité directe avec le moteur web de Sunset Arise. Une conversion devra traduire les séquences PBS en données indépendantes du moteur (timeline, couches, sprites, particules, sons, événements), puis implémenter les comportements spécifiques en JavaScript/TypeScript.

Les fichiers PBS font référence à des ressources par chemins relatifs. Toute extraction technique devra conserver un graphe de dépendances : définition PBS → graphiques/masques → sons → éventuel script Ruby. Copier uniquement le fichier PBS produirait des animations incomplètes.

## 4. Couverture et éléments explicitement incomplets

Le fichier `Pending Gen 9 Move Animations.txt` liste encore de nombreux mouvements canoniques non réalisés dans ce pack. Les sections « Pending » comprennent notamment des attaques des types Ténèbres, Dragon, Électrik, Fée, Combat, Feu, Vol, Spectre, Plante, Sol, Glace, Normal, Poison, Psy, Roche, Acier et Eau.

Les états en attente comprennent entre autres certains statuts, pièges, états d'attaque, animations de mécanismes et animations d'objets. Le document de suivi indique que les effets météo stock V22 sont animés, mais la liste signale aussi des effets spécifiques ou absents de stock qui ne sont pas inclus.

Les listes « Finished » restent des déclarations de contribution. Elles ne remplacent pas un test en jeu. Une définition PBS existante peut aussi être incomplète, nécessiter des ressources particulières ou ne pas correspondre à l'esthétique cible.

## 5. Décisions de conception pour Pokémon Sunset Arise

1. **Ne pas intégrer directement le plugin Ruby.** Il dépend de Pokémon Essentials et n'est pas le moteur cible du projet.
2. **Conserver le PBS comme référence de séquençage**, sous réserve des droits d'utilisation : durée, couches, trajectoires, effets, sons et transitions peuvent inspirer un format de données neutre.
3. **Recréer les effets dans un style pixel-art DS cohérent**, avec priorité aux références Gen5/B2W2 pour les mouvements et aux choix déjà établis pour les états de combat.
4. **Méga-Évolution :** garder cette animation dans le périmètre d'étude ; exclure Téracristallisation.
5. **Ne pas adopter automatiquement les sons du pack** : la cible audio définie pour les attaques reste Scarlet/Violet, et le pack V22 n'est qu'une source candidate à examiner.
6. **Prévoir un manifeste de dépendances par animation** avec les champs : identifiant de mouvement/état, fichier PBS source, ressources graphiques, sons, scripts requis, statut de test, compatibilité pixel-art, autorisation et crédits.

## 6. Limites et droits

Le dépôt source inspecté ne contient pas de fichier de licence identifié dans l'inventaire précédent. L'inspection technique n'accorde aucun droit de copie, modification ou redistribution. Le pack reste donc en **référence/inventaire uniquement** tant que les conditions d'utilisation et de redistribution des différents éléments ne sont pas confirmées.

Aucun média tiers n'a été copié dans le dépôt Pokémon Sunset Arise pendant cette inspection.
