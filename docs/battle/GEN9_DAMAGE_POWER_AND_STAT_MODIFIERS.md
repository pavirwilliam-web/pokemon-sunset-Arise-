# Analyse fonctionnelle — dégâts, puissance et statistiques Gen9

## Statut et sources

Cette analyse décrit les chemins de calcul observés dans le snapshot Pokémon Showdown conservé dans Sunset Arise, révision amont `fffbaec21d70695badea6bdf6b6c2d2747c56954`.

Elle complète :
- `docs/battle/GEN9_EVENT_DISPATCH_AND_TURN_FLOW.md` — répartiteur d'événements et cycle d'un tour ;
- `docs/battle/GEN9_BATTLE_MECHANICS_REFERENCE.md` — référence fonctionnelle générale ;
- `data/battle/gen9_behavior_source_map.json` — liens entre hooks et callbacks des données.

C'est une documentation issue de l'inspection des sources, pas un moteur codé ou exécuté pour Sunset Arise. Showdown reste une simulation communautaire : ses implémentations sont une référence technique, pas une preuve que chaque détail reproduit exactement le logiciel officiel Nintendo.

## 1. Les couches de calcul à ne pas confondre

Le simulateur ne calcule pas les dégâts avec une multiplication unique. Il sépare plusieurs catégories de modifications :

1. **Puissance effective de l'attaque** : puissance de base, puissance conditionnelle, capacité, terrain et autres effets `BasePower`.
2. **Statistiques de combat** : statistique offensive et défensive retenues, rangs, effets qui modifient les rangs, capacités, objets, météo.
3. **Dégâts de base** : formule niveau × puissance × attaque / défense, avec troncatures intermédiaires.
4. **Modificateurs de dégâts** : attaques de zone, météo, critique, hasard, STAB, efficacité des types, brûlure, capacités, objets, écrans et effets finaux.
5. **Application des dégâts** : PV restants, coups multiples, effets déclenchés par le coup et conséquences après l'impact.

Un effet qui augmente une statistique n'est donc pas équivalent à un effet qui multiplie directement les dégâts. Leur emplacement dans le calcul change les résultats et les arrondis.

## 2. Puissance effective — événement `BasePower`

Dans `BattleActions.getDamage` (`sim/battle-actions.ts`, autour des lignes 1640–1790), le simulateur commence par déterminer la puissance :
- puissance définie dans les données de l'attaque ;
- `basePowerCallback` si l'attaque possède une puissance conditionnelle ;
- événement `BasePower`, qui permet aux effets actifs de modifier cette puissance ;
- contrôles spéciaux, dont certaines attaques Max et la règle de puissance minimale de 60 liée à la Téracristallisation.

Si la puissance calculée est nulle, le calcul ordinaire peut s'arrêter avec zéro dégât. Les attaques à dégâts fixes, à dégâts fondés sur le niveau ou dotées de `damageCallback` sont traitées par des branches particulières avant la formule ordinaire.

### Exemple : Technician

La capacité Technician intervient sur `onBasePower`. Elle vérifie la puissance après le multiplicateur courant ; si cette puissance est au plus 60, elle ajoute son multiplicateur de 1,5.

Cela montre pourquoi le moteur doit transmettre la puissance relais courante à l'événement : les effets peuvent examiner une puissance déjà modifiée, puis y ajouter leur propre multiplicateur.

### Puissances variables

Les attaques peuvent calculer leur puissance à partir des PV, du poids, de la Vitesse, des statistiques, du statut, de l'objet, de la météo ou d'autres états. Le callback `basePowerCallback` est parfois appelé directement par le calculateur : il ne faut pas supposer que tous les callbacks sont des événements `on...` distribués par `runEvent`.

## 3. Choix et calcul des statistiques

Pour une attaque ordinaire :
- physique : Attaque contre Défense ;
- spéciale : Attaque Spéciale contre Défense Spéciale.

Les données de l'attaque peuvent cependant demander une statistique ou un Pokémon différent, notamment avec `overrideOffensiveStat`, `overrideDefensiveStat`, `overrideOffensivePokemon` ou `overrideDefensivePokemon`. Des attaques comme Body Press et Foul Play illustrent pourquoi le moteur ne doit pas déduire les statistiques uniquement du libellé physique/spécial.

### Étapes de calcul d'une statistique

La méthode `Pokemon.calculateStat` (`sim/pokemon.ts`, lignes 588–613 environ) :
1. récupère la statistique calculée stockée ;
2. tient compte de Distorsion Room pour l'échange Défense/Défense Spéciale ;
3. déclenche `ModifyBoost`, qui peut changer les rangs pris en compte ;
4. borne le rang entre -6 et +6 ;
5. applique la table des rangs ;
6. applique le multiplicateur transmis.

La table des rangs utilisée est :

| Rang | Multiplicateur |
|---:|---:|
| -6 | 1/4 |
| -5 | 2/7 |
| -4 | 1/3 |
| -3 | 2/5 |
| -2 | 1/2 |
| -1 | 2/3 |
| 0 | 1 |
| +1 | 3/2 |
| +2 | 2 |
| +3 | 5/2 |
| +4 | 3 |
| +5 | 7/2 |
| +6 | 4 |

Après le calcul initial, `getDamage` déclenche encore `ModifyAtk`, `ModifyDef`, `ModifySpA` ou `ModifySpD`. Ces événements permettent aux capacités, objets et conditions de modifier les statistiques effectives avant la formule de dégâts.

### Exemples vérifiés dans les callbacks

- **Huge Power / Pure Power** : `onModifyAtk`, multiplicateur ×2.
- **Guts** : `onModifyAtk`, multiplicateur ×1,5 lorsque le Pokémon a un statut. La branche brûlure du calcul des dégâts ne divise pas ensuite les dégâts physiques de ce Pokémon.
- **Choice Band** : `onModifyAtk`, multiplicateur ×1,5 ; l'objet gère aussi le verrouillage sur une attaque.
- **Choice Specs** : `onModifySpA`, multiplicateur ×1,5 ; verrouillage associé.
- **Eviolite** : `onModifyDef` et `onModifySpD`, multiplicateur ×1,5 si l'espèce peut encore évoluer.
- **Assault Vest** : `onModifySpD`, multiplicateur ×1,5 ; l'objet impose également une restriction sur les attaques de statut.
- **Thick Fat** : callbacks `onSourceModifyAtk` et `onSourceModifySpA`, qui réduisent de moitié la statistique offensive adverse pour les attaques Feu et Glace.
- **Sandstorm** : `onModifySpD`, Défense Spéciale ×1,5 pour les Pokémon Roche sous la tempête de sable.
- **Snowscape** : `onModifyDef`, Défense ×1,5 pour les Pokémon Glace sous la neige.

Les multiplicateurs s'appliquent au bon événement et au bon détenteur. Le futur moteur doit préserver la distinction entre effet du côté attaquant (`ModifyAtk`) et effet provenant de la cible (`SourceModifyAtk`).

## 4. Rangs ignorés par les coups critiques et certaines attaques

Avant de calculer les statistiques, le simulateur examine les rangs offensifs et défensifs. Un coup critique standard ignore les rangs négatifs de l'attaquant et les rangs positifs du défenseur. Les propriétés de l'attaque peuvent également demander d'ignorer certains rangs ou tous les modificateurs concernés.

Cette règle ne signifie pas que le critique efface les capacités, objets ou multiplicateurs de statistiques : elle concerne les rangs visés par ces règles. Les événements de modification des statistiques continuent d'exister selon leurs propres conditions.

## 5. Dégâts de base

Pour une attaque standard, le code utilise une chaîne de troncatures intermédiaires équivalente à :

\[
D_{base}=\operatorname{trunc}\left(
\frac{\operatorname{trunc}\left(
\frac{\operatorname{trunc}\left(
\operatorname{trunc}(2L/5+2)\times P\times A
\right)}{D}\right)}{50}
\right)+2
\]

où :
- `L` = niveau de l'attaquant ;
- `P` = puissance effective ;
- `A` = statistique offensive retenue ;
- `D` = statistique défensive retenue.

La fonction de troncature et les opérations entières du moteur sont importantes. Une implémentation qui conserve toute l'expression en virgule flottante et n'arrondit qu'à la fin ne garantit pas le même résultat.

Les branches spéciales sont séparées :
- attaque à dégâts fixes ;
- dégâts égaux au niveau ;
- OHKO ;
- callback de dégâts dédié ;
- dégâts de confusion, qui utilisent un calcul spécifique et ne reprennent pas les modificateurs ordinaires tels que Life Orb ou les coups critiques.

## 6. Ordre des modificateurs de dégâts Gen9

Dans `BattleActions.modifyDamage` (`sim/battle-actions.ts`, lignes 1790–1900 environ), le code applique les grandes étapes suivantes :

1. ajoute le terme constant de la formule ;
2. applique le modificateur d'attaque touchant plusieurs cibles, le cas échéant ;
3. applique l'effet de météo via `WeatherModifyDamage` ;
4. applique le multiplicateur de coup critique (×1,5 en Gen9, sauf effet particulier) ;
5. applique le tirage aléatoire ;
6. applique le STAB ;
7. applique l'efficacité des types ;
8. applique la réduction de dégâts liée à la brûlure, si applicable ;
9. déclenche `ModifyDamage` pour les effets finaux ;
10. applique les règles de contournement de protection pertinentes ;
11. applique le minimum de dégâts et la troncature finale prévue par le code.

Les étapes ne sont pas interchangeables. L'ordre et les arrondis doivent être conservés, en particulier lorsque plusieurs capacités, objets et protections se combinent.

### Coups critiques

Le calcul Gen9 utilise une table de probabilités liée au rang critique : `[0, 24, 8, 2, 1]` pour les rangs autorisés dans ce code. Cela correspond aux chances usuelles 1/24, 1/8, 1/2 et 1 selon le rang. `ModifyCritRatio` peut changer le rang ; `CriticalHit` peut encore empêcher le critique.

Le multiplicateur standard Gen9 est ×1,5. Le code de référence distingue explicitement les anciennes générations ; ne pas reprendre leurs anciennes valeurs pour Sunset Arise.

### Facteur aléatoire

Le facteur aléatoire standard Gen9 est un tirage discret de 16 valeurs, de 85 à 100 %. Il intervient après le critique et avant le STAB dans ce pipeline.

### STAB et Téracristallisation

Le STAB standard est ×1,5 si l'attaque partage un type avec le Pokémon. L'événement `ModifySTAB` permet aux capacités de modifier ce bonus :
- **Adaptability** intervient via `onModifySTAB`.

La Téracristallisation change les règles :
- le type Téracristal correspondant à un type déjà possédé peut renforcer le STAB ;
- le type Stellaire a une logique propre, avec un bonus renforcé pour les types concernés et une gestion des types déjà renforcés ;
- le code conserve un état `stellarBoostedTypes`, ce qui montre que le bonus Stellaire ne se réduit pas à une constante globale.

Avant les dégâts, le code applique également la règle Gen9 de puissance minimale 60 pour certaines attaques de type correspondant au type Téracristal, sous conditions et avec des exclusions (priorité, multi-coups, puissance variable notamment). Il s'agit d'une règle de puissance, distincte du STAB.

### Efficacité des types

Le calcul consulte `target.runEffectiveness(move)`, borne le résultat, puis applique les doubles successifs ou divisions par deux correspondants. Les capacités et propriétés d'attaque peuvent modifier l'efficacité ou contourner certaines immunités ; il faut donc conserver le système d'événements plutôt que d'utiliser uniquement une matrice statique.

## 7. Météo, terrains et écrans

### Météo qui modifie directement les dégâts

Les callbacks `onWeatherModifyDamage` sont appelés par `WeatherModifyDamage` :
- **Soleil** : attaques Feu ×1,5 ; attaques Eau ×0,5. Hydro Steam possède une exception qui reçoit un bonus sous le soleil.
- **Pluie** : attaques Eau ×1,5 ; attaques Feu ×0,5.

La tempête de sable et la neige Gen9 ont aussi des effets sur les statistiques défensives :
- tempête de sable : Défense Spéciale ×1,5 pour les Pokémon Roche ;
- neige : Défense ×1,5 pour les Pokémon Glace.

Les effets de météo doivent être calculés en fonction de la météo effective : les capacités qui remplacent ou suppriment la météo peuvent donc changer le résultat.

### Écrans de protection

Les effets de côté de **Protection**, **Mur Lumière** et **Voile Aurore** utilisent `onAnyModifyDamage`.

- Protection réduit les dégâts physiques.
- Mur Lumière réduit les dégâts spéciaux.
- Voile Aurore réduit les dégâts physiques et spéciaux, sous réserve de la présence des écrans correspondants.
- En combat solo, le code applique un facteur de 0,5.
- Dans les formats à plusieurs Pokémon actifs par côté, le facteur est représenté par la fraction `2732/4096` (environ deux tiers).
- Un coup critique et les attaques qui infiltrent les écrans ignorent ces réductions.
- Voile Aurore vérifie également les conditions météorologiques requises pour son activation.
- Lumargile prolonge la durée des écrans de 5 à 8 tours dans ces callbacks.

Ces règles sont dans les conditions attachées aux attaques, pas dans un simple multiplicateur global de défense.

## 8. Capacités et objets qui modifient les dégâts

### Exemples de capacités

| Capacité | Événement | Effet observé |
|---|---|---|
| Technician | `onBasePower` | Augmente de 50 % certaines attaques de puissance effective ≤ 60. |
| Thick Fat | `onSourceModifyAtk` / `onSourceModifySpA` | Réduit de moitié l'attaque offensive adverse pour Feu/Glace. |
| Filter | `onSourceModifyDamage` | Réduit les dégâts super efficaces à 75 %. |
| Multiscale | `onSourceModifyDamage` | Réduit de moitié les dégâts reçus lorsque le détenteur est à ses PV maximum. |
| Tinted Lens | `onModifyDamage` | Double les dégâts d'une attaque résistée. |
| Adaptability | `onModifySTAB` | Modifie le STAB. |
| Guts | `onModifyAtk` | Augmente l'Attaque lorsque le Pokémon a un statut. |

### Exemples d'objets

| Objet | Événement | Effet observé |
|---|---|---|
| Choice Band | `onModifyAtk` | Attaque ×1,5, avec verrouillage sur une attaque. |
| Choice Specs | `onModifySpA` | Attaque Spéciale ×1,5, avec verrouillage sur une attaque. |
| Eviolite | `onModifyDef` / `onModifySpD` | Défense et Défense Spéciale ×1,5 pour une espèce pouvant évoluer. |
| Assault Vest | `onModifySpD` | Défense Spéciale ×1,5, avec restriction des attaques de statut. |
| Life Orb | `onModifyDamage` | Multiplie les dégâts par la fraction fixe `5324/4096` ; un callback distinct applique le recul après une attaque offensive réussie. |

Les callbacks de dégâts reçus et de dégâts infligés n'ont pas le même sens. Par exemple, Filter et Multiscale agissent du côté de la cible via `onSourceModifyDamage`, tandis que Tinted Lens et Life Orb agissent sur les dégâts produits via `onModifyDamage`.

## 9. Neutralisation et validité des effets

La présence d'un callback dans les données ne garantit pas son exécution :
- un statut peut avoir été retiré ou remplacé ;
- une capacité peut être neutralisée ;
- les capacités marquées comme supprimables peuvent être ignorées par les effets de type Mold Breaker ;
- les objets peuvent être ignorés par Embargo, Klutz ou Magic Room ;
- les conditions de la capacité/objet peuvent ne pas être satisfaites ;
- la priorité de l'événement peut faire qu'un effet soit exécuté avant un autre.

Le code du répartiteur filtre explicitement certains gestionnaires avant leur appel. Il faut donc reproduire les conditions de validité, pas seulement importer la liste des hooks.

## 10. Ce que cette analyse établit — et ce qu'elle n'établit pas

Établi par inspection :
- la formule standard et les troncatures sont dans `BattleActions.getDamage` ;
- les modificateurs sont séparés entre puissance, statistiques et dégâts finaux ;
- les événements `BasePower`, `ModifyAtk/Def/SpA/SpD`, `WeatherModifyDamage`, `ModifySTAB` et `ModifyDamage` sont des points d'extension centraux ;
- des exemples concrets de capacités, objets, météo et écrans sont raccordés à ces événements dans les sources ;
- la composition des multiplicateurs utilise une arithmétique fixe en base 4096 dans `chainModify` / `modify`.

Non établi par cette seule étape :
- la documentation individuelle de tous les callbacks de puissance et de statistiques ;
- la validation exhaustive de toutes les combinaisons de capacités, objets, attaques et terrains ;
- l'équivalence exacte de chaque comportement avec les jeux Nintendo ;
- l'exécution ou l'intégration d'un moteur dans Sunset Arise.

## 11. Références de code inspectées

Chemins relatifs à `third_party/pokemon-showdown/snapshot/` :

| Sujet | Fichier | Repères |
|---|---|---:|
| Calcul des dégâts | `sim/battle-actions.ts` | `getDamage`, env. 1640–1790 |
| Modificateurs de dégâts | `sim/battle-actions.ts` | `modifyDamage`, env. 1790–1900 |
| Statistiques et rangs | `sim/pokemon.ts` | `calculateStat`, env. 588–613 |
| Statistiques effectives | `sim/pokemon.ts` | `getStat`, env. 614–663 |
| Composition des multiplicateurs | `sim/battle.ts` | `chain`, `chainModify`, `modify`, env. 2338–2375 |
| Filtrage des gestionnaires | `sim/battle.ts` | env. 830–895 |
| Capacités | `data/abilities.ts` | Huge Power, Guts, Thick Fat, Technician, Filter, Multiscale, Tinted Lens |
| Objets | `data/items.ts` | Choice Band, Choice Specs, Eviolite, Assault Vest, Life Orb |
| Météo | `data/conditions.ts` | Sunny Day, Rain Dance, Sandstorm, Snowscape |
| Écrans | `data/moves.ts` | Reflect, Light Screen, Aurora Veil |

Aucun code du moteur de combat Sunset Arise n'a été écrit, exécuté ou intégré dans cette étape.
