# Spécification fonctionnelle — objets de combat Gen 9

Date : 20 décembre 2026

## 1. Objet et portée

Ce document spécifie les objets de la base centrale de Pokémon Sunset Arise à partir du snapshot Pokémon Showdown épinglé `fffbaec21d70695badea6bdf6b6c2d2747c56954`. Il croise :
- `data/battle/gen9_battle_database.json` : catalogue statique filtré ;
- `third_party/pokemon-showdown/snapshot/data/items.ts` : définitions exécutables des objets ;
- `third_party/pokemon-showdown/snapshot/sim/pokemon.ts` : portage, activation, consommation et retrait ;
- `third_party/pokemon-showdown/snapshot/sim/battle.ts` et les dispatchers d’événements : orchestration des événements.

Il s’agit d’une spécification de référence fonctionnelle issue du simulateur, pas d’une preuve d’équivalence parfaite avec les jeux Écarlate/Violet. Pokémon Showdown reste un simulateur de combat compétitif. Ses règles de format, clauses et tiers ne deviennent pas des règles de l’aventure.

## 2. Résultat de l’inventaire

| Mesure | Résultat |
|---|---:|
| Objets dans le catalogue Gen 9 | 249 |
| Objets avec au moins un hook de comportement sérialisé | 162 |
| Objets sans hook sérialisé | 87 |
| Baies (`isBerry`) | 53 |
| Poké Balls (`isPokeball`) | 25 |
| Objets ayant des données Dégommage | 217 |
| Objets de génération d’origine 9 | 17 |
| Objets marqués non standards dans ce catalogue filtré | 0 |

Les 249 définitions du catalogue ont été retrouvées par identifiant dans le fichier TypeScript source. Le fichier source contient davantage de définitions que le sous-ensemble de 249 objets retenu par le générateur ; seules les entrées présentes dans le JSON constituent le périmètre de ce document.

**Interprétation essentielle :** `behaviorHooks` est une liste de noms de points d’accroche, pas le code de leur comportement. L’absence de hook n’implique pas l’absence de fonction de jeu : les Poké Balls, pierres d’évolution, objets de progression ou certains effets génériques sont traités par d’autres systèmes ou ne sont pas des effets d’objet tenu en combat.

## 3. Cycle de vie d’un objet tenu

### 3.1 Vérification de disponibilité

La méthode `Pokemon.ignoringItem()` montre qu’un objet tenu peut être ignoré dans plusieurs cas :
- Pokémon inactif en combat (à partir de la génération 5) ;
- effet Embargo ;
- salle magique (`Magic Room`) ;
- capacité Maladresse (`Klutz`), sauf si l’objet porte `ignoreKlutz` ;
- les orbes primordiaux ont une exception explicite et ne sont pas ignorés par cette vérification.

La présence de l’objet dans le champ `item` ne suffit donc pas à garantir son effet. Les vérifications doivent passer par la logique de disponibilité du moteur, et non par une simple lecture de l’inventaire.

### 3.2 Consommation par ingestion — `eatItem()`

Séquence observée dans `sim/pokemon.ts` :
1. Refuser si le Pokémon ne porte aucun objet, n’est pas actif ou est K.-O. (avec exceptions explicites Jaboca et Rowap).
2. Vérifier l’événement global `UseItem`.
3. Vérifier `TryEatItem`, sauf consommation forcée.
4. Émettre la fin de l’objet avec le marqueur d’ingestion.
5. Exécuter l’événement individuel `Eat` puis l’événement global `EatItem`.
6. Retenir le dernier objet, vider le slot, nettoyer l’état de l’objet, marquer l’objet utilisé ce tour et la baie mangée.
7. Déclencher `AfterUseItem`.

Cela sépare le déclencheur, l’autorisation de consommer, l’effet de l’ingestion et les réactions après consommation. Une baie qui restaure PV/PP participe aussi au suivi interne de « staleness » du simulateur ; ce suivi est une règle de simulation compétitive, à ne pas importer automatiquement dans l’aventure.

### 3.3 Utilisation — `useItem()`

Séquence :
1. Refuser l’usage si le Pokémon est inactif, n’a plus de PV (sauf exception des Gemmes) ou ne porte aucun objet.
2. Vérifier `UseItem`.
3. Consommer l’objet ; les Gemmes et la Carte Rouge ont des messages de fin spécifiques.
4. Appliquer les boosts statiques `boosts`, s’ils existent.
5. Exécuter l’événement individuel `Use`.
6. Vider le slot et nettoyer l’état de l’objet.
7. Marquer l’utilisation du tour puis déclencher `AfterUseItem`.

### 3.4 Retrait, échange et pose

- `takeItem()` passe par l’événement `TakeItem`. Si le retrait est accepté, l’objet est retiré, son événement `End` est appelé et `AfterTakeItem` est déclenché.
- `setItem()` termine l’ancien objet via `End`, initialise l’état du nouvel objet, puis appelle son événement `Start`.
- `hasItem()` vérifie aussi que l’objet n’est pas ignoré ; ce n’est pas un simple test de chaîne.
- Les hooks `onTakeItem` peuvent donc protéger un objet contre le retrait ou limiter son retrait à certaines espèces/conditions.

## 4. Familles fonctionnelles à prendre en charge

### 4.1 Baies

Le catalogue compte 53 baies. Les données indiquent `isBerry`, `naturalGift` pour les baies concernées et, selon les cas, des hooks de détection ou d’ingestion.

Les grands déclencheurs à distinguer :
- seuil de PV atteint (`onUpdate`) ;
- statut présent (ex. baie de guérison de statut) ;
- dégâts super efficaces d’un type précis (`onSourceModifyDamage`) ;
- modification de stats ou déclencheur après une baisse/hausse ;
- consommation forcée ou conditionnelle ;
- effet réellement appliqué à l’ingestion (`onEat`).

Ne pas coder « toutes les baies se déclenchent à 25 % » : les seuils varient, certaines baies réagissent à un type d’attaque, à un statut ou à une variation de stats. Les baies Figy/Wiki/Mago/Aguav/Iapapa ont aussi une interaction avec la nature et la confusion, ainsi qu’un seuil modifié par Gloutonnerie. Les baies de réduction de dégâts doivent vérifier l’efficacité du coup et les règles de clone/substitute avant consommation.

### 4.2 Objets modifiant les attaques et les dégâts

Les hooks `onBasePower`, `onModifyDamage`, `onSourceModifyDamage`, `onModifyMove`, `onModifyAccuracy`, `onSourceModifyAccuracy`, `onEffectiveness`, `onModifyCritRatio` et `onModifySecondaries` sont des étapes différentes du pipeline. Elles ne sont pas interchangeables :
- puissance de base modifiée avant calcul final ;
- dégâts finaux ou reçus modifiés à un stade distinct ;
- précision côté attaquant ou défenseur ;
- efficacité de type ;
- taux de critique ;
- effets secondaires.

Les multiplicateurs doivent respecter les priorités d’événement et l’arithmétique du moteur source (notamment les arrondis et `chainModify`). Ne pas remplacer cette chaîne par une multiplication unique approximative.

### 4.3 Objets réactifs aux dégâts, statuts et boosts

Les hooks `onDamagingHit`, `onAfterSetStatus`, `onDamage`, `onAfterBoost`, `onFoeAfterBoost`, `onTryBoost`, `onTryHeal` et `onImmunity` interviennent à des moments différents. Les objets peuvent :
- se déclencher après un coup reçu ;
- prévenir une baisse de statistique ;
- déclencher une hausse de Vitesse ou une autre statistique ;
- réduire les dégâts d’une attaque d’un type donné ;
- réagir à un statut ;
- bloquer ou modifier une tentative de soin ;
- modifier une immunité.

Le déclenchement doit tenir compte de la source de l’événement, de l’attaque, du clone, de la capacité et de la disponibilité de l’objet.

### 4.4 Objets de terrain, météo et durée

Les hooks `onTerrainChange`, `onResidual`, `onAnyPseudoWeatherChange`, `onStart` et `onEnd` couvrent l’activation, la durée, les tours résiduels et le nettoyage. Les extensions de durée (météo/terrain) doivent être traitées par les systèmes de terrain/météo, et non par une simple modification de la durée de tous les effets.

### 4.5 Priorité, piégeage, changement et capacités

- `onFractionalPriority` modifie la priorité effective, sans être une modification ordinaire de Vitesse.
- `onMaybeTrapPokemon` et `onTrapPokemon` participent au contrôle du changement.
- `onDisableMove` agit sur les attaques disponibles.
- `onSetAbility` et les hooks associés peuvent protéger une capacité.
- `onTakeItem` intervient dans le retrait/vol/échange d’objet.
- `onAnyAfterTerastallization` réagit à la Téracristallisation.
- `onAnyAfterMega` est activé dans Sunset Arise parce que la Méga-Évolution est explicitement retenue comme extension. Ce hook doit être déclenché après chaque Méga-Évolution réussie et exécuter les effets d'objet qui l'utilisent (par exemple Herbe Miroir, Herbe Blanche et Sac Fuite) selon leurs conditions propres. Il ne doit pas être confondu avec un hook de Téracristallisation, qui reste désactivée.

### 4.5.1 Objets protégés par les transformations

Les Méga-Gemmes et les Orbes de Primo-Résurgence sont des objets tenus spéciaux. Leur présence doit être interprétée avec l'espèce et la forme qui leur correspondent.

- Une Méga-Gemme compatible ne peut pas être retirée, volée, échangée, transférée ou consommée par les effets ordinaires d'objets et d'attaques pendant le combat. Les effets tels que Sabotage, Larcin, Passe-Passe, Tour de Magie, Dégommage, Don Naturel ou Symbiose ne doivent pas contourner cette protection.
- Les effets Maladresse, Embargo et Zone Magique ne doivent pas empêcher une Méga-Évolution valide d'utiliser sa Méga-Gemme.
- L'Orbe Bleu porté par Kyogre et l'Orbe Rouge porté par Groudon ne peuvent pas être transférés vers ou depuis leur porteur correspondant par les manipulations ordinaires d'objet. Les effets de neutralisation d'objet comme Maladresse ou Embargo ne bloquent pas leur Primo-Résurgence.
- Ces protections ne signifient pas que l'objet est universellement verrouillé sur toute espèce : la condition de correspondance espèce/objet doit être vérifiée. Rayquaza reste l'exception à la Méga-Gemme, et doit connaître Draco-Ascension.

### 4.6 Poké Balls et objets hors combat

Les 25 Poké Balls sont marquées par `isPokeball`. Leur effet de capture relève du système de capture/rencontre, pas du cycle normal des objets tenus. Les pierres d’évolution, objets d’évolution par échange, objets de vente/progression et objets d’apparence doivent être reliés aux systèmes d’évolution, inventaire, économie ou progression. Leur absence de hook de combat est normale.

## 5. Inventaire des hooks

Les comptes ci-dessous sont le nombre d’objets déclarant chaque hook ; un même objet peut compter dans plusieurs lignes.

| Hook | Objets | Rôle fonctionnel |
|---|---:|---|
| `onBasePower` | 48 | modification de puissance |
| `onEat` | 47 | effet d’ingestion |
| `onTakeItem` | 26 | contrôle du retrait / vol / échange |
| `onUpdate` | 25 | contrôle périodique / déclenchement conditionnel |
| `onSourceModifyDamage` | 18 | réduction/modification des dégâts reçus |
| `onStart` | 13 | initialisation à l’activation / entrée |
| `onResidual` | 9 | effet périodique de fin de tour |
| `onDamagingHit` | 9 | réaction après dégâts directs |
| `onTryEatItem` | 8 | validation ou refus de consommation |
| `onModifySpe` | 8 | modification de Vitesse |
| `onModifyMove` | 7 | modification des propriétés d’attaque |
| `onAfterMoveSecondary` | 4 | réaction après effets secondaires d’attaque |
| `onTerrainChange` | 4 | réaction à un changement de terrain |
| `onAnyAfterMega` | 3 | événement post-Méga-Évolution |
| `onAnyAfterMove` | 3 | réaction après attaque |
| `onAnySwitchIn` | 3 | réaction à l’entrée en combat |
| `onUse` | 3 | effet d’utilisation |
| `onAfterMoveSecondarySelf` | 3 | réaction après effets secondaires de sa propre attaque |
| `onEnd` | 3 | nettoyage / fin d’effet |
| `onHit` | 2 | réaction à une attaque |
| `onFractionalPriority` | 2 | priorité fractionnaire |
| `fling.effect` | 2 | effet de Dégommage |
| `onModifyAtk` | 2 | modification d’Attaque |
| `onDamage` | 2 | réaction à la perte de PV |
| `onModifyCritRatio` | 2 | modification du taux de critique |
| `onModifySpA` | 2 | Hook spécialisé ; consulter la définition source. |
| `onSourceModifyAccuracy` | 2 | modification de précision côté attaquant |
| `onModifyDamage` | 2 | modification des dégâts |
| `onModifySpD` | 2 | modification de Défense Spéciale |
| `onAfterBoost` | 2 | réaction à une variation de stats |
| `onAfterSetStatus` | 1 | réaction après statut |
| `condition.onSourceAccuracy` | 1 | précision depuis une condition attachée à l’objet |
| `onModifyAccuracy` | 1 | modification de précision |
| `onChargeMove` | 1 | intervention pendant la préparation d’une attaque |
| `condition.onModifyDamage` | 1 | modification des dégâts par condition |
| `condition.onStart` | 1 | initialisation de condition |
| `condition.onTryMove` | 1 | contrôle avant mouvement |
| `onEffectiveness` | 1 | modification de l’efficacité des types |
| `onAttract` | 1 | contrôle de l’attraction |
| `onMaybeTrapPokemon` | 1 | détection de piégeage |
| `onTrapPokemon` | 1 | contrôle du changement |
| `onTryHeal` | 1 | contrôle d’une tentative de soin |
| `onModifyDef` | 1 | modification de Défense |
| `onModifyWeight` | 1 | modification du poids |
| `onAfterSubDamage` | 1 | réaction aux dégâts sur clone |
| `onSourceTryPrimaryHit` | 1 | contrôle du coup primaire |
| `onDisableMove` | 1 | désactivation d’attaques |
| `onImmunity` | 1 | modification d’immunité |
| `onTryHit` | 1 | contrôle avant impact |
| `onUseItem` | 1 | réaction à l’utilisation d’objet |
| `onAnyPseudoWeatherChange` | 1 | réaction à un changement de pseudo-météo |
| `onSetAbility` | 1 | contrôle d’un changement de capacité |
| `onTryBoost` | 1 | contrôle d’une variation de stats |
| `onAnyAfterTerastallization` | 1 | réaction après Téracristallisation |
| `onFoeAfterBoost` | 1 | réaction à une variation de stats adverse |
| `onModifySecondaries` | 1 | modification des effets secondaires |

## 6. Objets de génération 9 — vérification ciblée

Les 17 objets dont la génération d’origine est 9 dans le catalogue :

| Objet | ID | Hooks déclarés | Donnée complémentaire |
|---|---|---|---|
| Malicious Armor | `maliciousarmor` | Aucun hook | Dégommage 30 |
| Booster Energy | `boosterenergy` | `onStart`, `onTakeItem`, `onUpdate` | Dégommage 30 |
| Ability Shield | `abilityshield` | `onSetAbility` | Dégommage 30 |
| Clear Amulet | `clearamulet` | `onTryBoost` | Dégommage 30 |
| Mirror Herb | `mirrorherb` | `onAnyAfterMega`, `onAnyAfterMove`, `onAnyAfterTerastallization`, `onAnySwitchIn`, `onEnd`, `onFoeAfterBoost`, `onResidual`, `onUse` | Dégommage 30 |
| Punching Glove | `punchingglove` | `onBasePower`, `onModifyMove` | Dégommage 30 |
| Covert Cloak | `covertcloak` | `onModifySecondaries` | Dégommage 30 |
| Loaded Dice | `loadeddice` | `onModifyMove` | Dégommage 30 |
| Auspicious Armor | `auspiciousarmor` | Aucun hook | Dégommage 30 |
| Fairy Feather | `fairyfeather` | `onBasePower` | Dégommage 10 |
| Syrupy Apple | `syrupyapple` | Aucun hook | Dégommage 30 |
| Unremarkable Teacup | `unremarkableteacup` | Aucun hook | Dégommage 80 |
| Masterpiece Teacup | `masterpieceteacup` | Aucun hook | Dégommage 80 |
| Cornerstone Mask | `cornerstonemask` | `onBasePower`, `onTakeItem` | Dégommage 60 |
| Wellspring Mask | `wellspringmask` | `onBasePower`, `onTakeItem` | Dégommage 60 |
| Hearthflame Mask | `hearthflamemask` | `onBasePower`, `onTakeItem` | Dégommage 60 |
| Metal Alloy | `metalalloy` | Aucun hook | — |

Points de vigilance :
- **Booster Energy** : activation conditionnelle liée à la capacité Paléosynthèse/Charge Quantique ; hooks de début, mise à jour et retrait. Il faut distinguer activation en présence des conditions de terrain/météo et consommation pour activer l’effet en l’absence de celles-ci.
- **Ability Shield** : protège certaines capacités contre la suppression/remplacement ; une partie de la protection est aussi explicitement implémentée dans `sim/pokemon.ts` / `sim/battle.ts`, pas uniquement dans son hook.
- **Clear Amulet** : protège les statistiques du porteur contre les baisses provoquées par l’adversaire ; le contrôle passe par `onTryBoost`.
- **Herbe Miroir** : copie certaines hausses de statistiques adverses. Si une hausse admissible est en attente, le hook post-Méga-Évolution peut déclencher sa consommation après une Méga-Évolution réussie, comme le prévoit la définition de l'objet.
- **Punching Glove** : interaction avec les attaques de poing et le contact ; séparer le bonus de puissance et la modification des propriétés de l’attaque.
- **Covert Cloak** : protège le porteur de certains effets secondaires ; cela ne signifie pas immunité à tous les effets secondaires ou aux effets principaux.
- **Loaded Dice** : modifie la distribution des coups multiples pour certaines attaques ; ne pas le traiter comme un bonus uniforme de dégâts.
- **Masques d’Ogerpon** : associés à une forme spécifique, protégés contre le retrait et modifient la puissance de certaines attaques. La forme, le type et l’interaction Téra doivent être spécifiés ensemble.
- **Malicious Armor, Auspicious Armor, Syrupy Apple, Unremarkable Teacup, Masterpiece Teacup, Metal Alloy** : objets de progression/évolution ou de forme ; ne leur attribuer aucun effet de combat direct non présent dans les sources.
- **Fairy Feather** : modificateur de puissance lié au type Fée.

## 7. Catalogue exhaustif des 249 objets

Les hooks sont les noms exacts conservés dans le JSON. « — » signifie qu’aucun hook n’est déclaré dans le champ sérialisé ; cela ne prouve pas que l’objet n’a aucune fonction hors combat ou qu’aucun traitement générique du simulateur ne le concerne.

| Objet | ID | Gén. | Famille | Hooks | Propriétés statiques utiles |
|---|---|---:|---|---|---|
| Master Ball | `masterball` | 1 | Poké Ball / capture | — | capture |
| Ultra Ball | `ultraball` | 1 | Poké Ball / capture | — | capture |
| Great Ball | `greatball` | 1 | Poké Ball / capture | — | capture |
| Poke Ball | `pokeball` | 1 | Poké Ball / capture | — | capture |
| Safari Ball | `safariball` | 1 | Poké Ball / capture | — | capture |
| Net Ball | `netball` | 3 | Poké Ball / capture | — | capture |
| Dive Ball | `diveball` | 3 | Poké Ball / capture | — | capture |
| Nest Ball | `nestball` | 3 | Poké Ball / capture | — | capture |
| Repeat Ball | `repeatball` | 3 | Poké Ball / capture | — | capture |
| Timer Ball | `timerball` | 3 | Poké Ball / capture | — | capture |
| Luxury Ball | `luxuryball` | 3 | Poké Ball / capture | — | capture |
| Premier Ball | `premierball` | 3 | Poké Ball / capture | — | capture |
| Dusk Ball | `duskball` | 4 | Poké Ball / capture | — | capture |
| Heal Ball | `healball` | 4 | Poké Ball / capture | — | capture |
| Quick Ball | `quickball` | 4 | Poké Ball / capture | — | capture |
| Sun Stone | `sunstone` | 2 | Objet tenu / Dégommage | — | Dégommage 30 |
| Moon Stone | `moonstone` | 1 | Objet tenu / Dégommage | — | Dégommage 30 |
| Fire Stone | `firestone` | 1 | Objet tenu / Dégommage | — | Dégommage 30 |
| Thunder Stone | `thunderstone` | 1 | Objet tenu / Dégommage | — | Dégommage 30 |
| Water Stone | `waterstone` | 1 | Objet tenu / Dégommage | — | Dégommage 30 |
| Leaf Stone | `leafstone` | 1 | Objet tenu / Dégommage | — | Dégommage 30 |
| Rare Bone | `rarebone` | 4 | Objet tenu / Dégommage | — | Dégommage 100 |
| Shiny Stone | `shinystone` | 4 | Objet tenu / Dégommage | — | Dégommage 80 |
| Dusk Stone | `duskstone` | 4 | Objet tenu / Dégommage | — | Dégommage 80 |
| Dawn Stone | `dawnstone` | 4 | Objet tenu / Dégommage | — | Dégommage 80 |
| Oval Stone | `ovalstone` | 4 | Objet tenu / Dégommage | — | Dégommage 80 |
| Griseous Orb | `griseousorb` | 4 | Objet lié à une espèce | `onBasePower` | Dégommage 60; utilisateur Giratina |
| Adamant Orb | `adamantorb` | 4 | Objet lié à une espèce | `onBasePower` | Dégommage 60; utilisateur Dialga |
| Lustrous Orb | `lustrousorb` | 4 | Objet lié à une espèce | `onBasePower` | Dégommage 60; utilisateur Palkia |
| Cheri Berry | `cheriberry` | 3 | Baie | `onEat`, `onUpdate` | Dégommage 10; Don Naturel Fire/80; baie |
| Chesto Berry | `chestoberry` | 3 | Baie | `onEat`, `onUpdate` | Dégommage 10; Don Naturel Water/80; baie |
| Pecha Berry | `pechaberry` | 3 | Baie | `onEat`, `onUpdate` | Dégommage 10; Don Naturel Electric/80; baie |
| Rawst Berry | `rawstberry` | 3 | Baie | `onEat`, `onUpdate` | Dégommage 10; Don Naturel Grass/80; baie |
| Aspear Berry | `aspearberry` | 3 | Baie | `onEat`, `onUpdate` | Dégommage 10; Don Naturel Ice/80; baie |
| Leppa Berry | `leppaberry` | 3 | Baie | `onEat`, `onUpdate` | Dégommage 10; Don Naturel Fighting/80; baie |
| Oran Berry | `oranberry` | 3 | Baie | `onEat`, `onTryEatItem`, `onUpdate` | Dégommage 10; Don Naturel Poison/80; baie |
| Persim Berry | `persimberry` | 3 | Baie | `onEat`, `onUpdate` | Dégommage 10; Don Naturel Ground/80; baie |
| Lum Berry | `lumberry` | 3 | Baie | `onAfterSetStatus`, `onEat`, `onUpdate` | Dégommage 10; Don Naturel Flying/80; baie |
| Sitrus Berry | `sitrusberry` | 3 | Baie | `onEat`, `onTryEatItem`, `onUpdate` | Dégommage 10; Don Naturel Psychic/80; baie |
| Figy Berry | `figyberry` | 3 | Baie | `onEat`, `onTryEatItem`, `onUpdate` | Dégommage 10; Don Naturel Bug/80; baie |
| Wiki Berry | `wikiberry` | 3 | Baie | `onEat`, `onTryEatItem`, `onUpdate` | Dégommage 10; Don Naturel Rock/80; baie |
| Mago Berry | `magoberry` | 3 | Baie | `onEat`, `onTryEatItem`, `onUpdate` | Dégommage 10; Don Naturel Ghost/80; baie |
| Aguav Berry | `aguavberry` | 3 | Baie | `onEat`, `onTryEatItem`, `onUpdate` | Dégommage 10; Don Naturel Dragon/80; baie |
| Iapapa Berry | `iapapaberry` | 3 | Baie | `onEat`, `onTryEatItem`, `onUpdate` | Dégommage 10; Don Naturel Dark/80; baie |
| Pomeg Berry | `pomegberry` | 3 | Baie | — | Dégommage 10; Don Naturel Ice/90; baie |
| Kelpsy Berry | `kelpsyberry` | 3 | Baie | — | Dégommage 10; Don Naturel Fighting/90; baie |
| Qualot Berry | `qualotberry` | 3 | Baie | — | Dégommage 10; Don Naturel Poison/90; baie |
| Hondew Berry | `hondewberry` | 3 | Baie | — | Dégommage 10; Don Naturel Ground/90; baie |
| Grepa Berry | `grepaberry` | 3 | Baie | — | Dégommage 10; Don Naturel Flying/90; baie |
| Tamato Berry | `tamatoberry` | 3 | Baie | — | Dégommage 10; Don Naturel Psychic/90; baie |
| Occa Berry | `occaberry` | 4 | Baie | `onEat`, `onSourceModifyDamage` | Dégommage 10; Don Naturel Fire/80; baie |
| Passho Berry | `passhoberry` | 4 | Baie | `onEat`, `onSourceModifyDamage` | Dégommage 10; Don Naturel Water/80; baie |
| Wacan Berry | `wacanberry` | 4 | Baie | `onEat`, `onSourceModifyDamage` | Dégommage 10; Don Naturel Electric/80; baie |
| Rindo Berry | `rindoberry` | 4 | Baie | `onEat`, `onSourceModifyDamage` | Dégommage 10; Don Naturel Grass/80; baie |
| Yache Berry | `yacheberry` | 4 | Baie | `onEat`, `onSourceModifyDamage` | Dégommage 10; Don Naturel Ice/80; baie |
| Chople Berry | `chopleberry` | 4 | Baie | `onEat`, `onSourceModifyDamage` | Dégommage 10; Don Naturel Fighting/80; baie |
| Kebia Berry | `kebiaberry` | 4 | Baie | `onEat`, `onSourceModifyDamage` | Dégommage 10; Don Naturel Poison/80; baie |
| Shuca Berry | `shucaberry` | 4 | Baie | `onEat`, `onSourceModifyDamage` | Dégommage 10; Don Naturel Ground/80; baie |
| Coba Berry | `cobaberry` | 4 | Baie | `onEat`, `onSourceModifyDamage` | Dégommage 10; Don Naturel Flying/80; baie |
| Payapa Berry | `payapaberry` | 4 | Baie | `onEat`, `onSourceModifyDamage` | Dégommage 10; Don Naturel Psychic/80; baie |
| Tanga Berry | `tangaberry` | 4 | Baie | `onEat`, `onSourceModifyDamage` | Dégommage 10; Don Naturel Bug/80; baie |
| Charti Berry | `chartiberry` | 4 | Baie | `onEat`, `onSourceModifyDamage` | Dégommage 10; Don Naturel Rock/80; baie |
| Kasib Berry | `kasibberry` | 4 | Baie | `onEat`, `onSourceModifyDamage` | Dégommage 10; Don Naturel Ghost/80; baie |
| Haban Berry | `habanberry` | 4 | Baie | `onEat`, `onSourceModifyDamage` | Dégommage 10; Don Naturel Dragon/80; baie |
| Colbur Berry | `colburberry` | 4 | Baie | `onEat`, `onSourceModifyDamage` | Dégommage 10; Don Naturel Dark/80; baie |
| Babiri Berry | `babiriberry` | 4 | Baie | `onEat`, `onSourceModifyDamage` | Dégommage 10; Don Naturel Steel/80; baie |
| Chilan Berry | `chilanberry` | 4 | Baie | `onEat`, `onSourceModifyDamage` | Dégommage 10; Don Naturel Normal/80; baie |
| Liechi Berry | `liechiberry` | 3 | Baie | `onEat`, `onUpdate` | Dégommage 10; Don Naturel Grass/100; baie |
| Ganlon Berry | `ganlonberry` | 3 | Baie | `onEat`, `onUpdate` | Dégommage 10; Don Naturel Ice/100; baie |
| Salac Berry | `salacberry` | 3 | Baie | `onEat`, `onUpdate` | Dégommage 10; Don Naturel Fighting/100; baie |
| Petaya Berry | `petayaberry` | 3 | Baie | `onEat`, `onUpdate` | Dégommage 10; Don Naturel Poison/100; baie |
| Apicot Berry | `apicotberry` | 3 | Baie | `onEat`, `onUpdate` | Dégommage 10; Don Naturel Ground/100; baie |
| Lansat Berry | `lansatberry` | 3 | Baie | `onEat`, `onUpdate` | Dégommage 10; Don Naturel Flying/100; baie |
| Starf Berry | `starfberry` | 3 | Baie | `onEat`, `onUpdate` | Dégommage 10; Don Naturel Psychic/100; baie |
| Enigma Berry | `enigmaberry` | 3 | Baie | `onEat`, `onHit`, `onTryEatItem` | Dégommage 10; Don Naturel Bug/100; baie |
| Micle Berry | `micleberry` | 4 | Baie | `condition.onSourceAccuracy`, `onEat`, `onResidual` | Dégommage 10; Don Naturel Rock/100; baie |
| Custap Berry | `custapberry` | 4 | Baie | `onEat`, `onFractionalPriority` | Dégommage 10; Don Naturel Ghost/100; baie |
| Jaboca Berry | `jabocaberry` | 4 | Baie | `onDamagingHit`, `onEat` | Dégommage 10; Don Naturel Dragon/100; baie |
| Rowap Berry | `rowapberry` | 4 | Baie | `onDamagingHit`, `onEat` | Dégommage 10; Don Naturel Dark/100; baie |
| Bright Powder | `brightpowder` | 2 | Objet tenu / Dégommage | `onModifyAccuracy` | Dégommage 10 |
| White Herb | `whiteherb` | 3 | Objet tenu / Dégommage | `fling.effect`, `onAnyAfterMega`, `onAnyAfterMove`, `onAnySwitchIn`, `onResidual`, `onStart`, `onUse` | Dégommage 10 |
| Quick Claw | `quickclaw` | 2 | Objet tenu / Dégommage | `onFractionalPriority` | Dégommage 80 |
| Mental Herb | `mentalherb` | 3 | Objet tenu / Dégommage | `fling.effect`, `onUpdate` | Dégommage 10 |
| Choice Band | `choiceband` | 3 | Objet choix | `onModifyAtk`, `onModifyMove`, `onStart` | Dégommage 10; objet choix |
| King's Rock | `kingsrock` | 2 | Objet tenu / Dégommage | `onModifyMove` | Dégommage 30 |
| Silver Powder | `silverpowder` | 2 | Objet tenu / Dégommage | `onBasePower` | Dégommage 10 |
| Soul Dew | `souldew` | 3 | Objet lié à une espèce | `onBasePower` | Dégommage 30; utilisateur Latios/Latias |
| Focus Band | `focusband` | 2 | Objet tenu / Dégommage | `onDamage` | Dégommage 10 |
| Scope Lens | `scopelens` | 2 | Objet tenu / Dégommage | `onModifyCritRatio` | Dégommage 30 |
| Metal Coat | `metalcoat` | 2 | Objet tenu / Dégommage | `onBasePower` | Dégommage 30 |
| Leftovers | `leftovers` | 2 | Objet tenu / Dégommage | `onResidual` | Dégommage 10 |
| Dragon Scale | `dragonscale` | 2 | Objet tenu / Dégommage | — | Dégommage 30 |
| Light Ball | `lightball` | 2 | Objet lié à une espèce | `onModifyAtk`, `onModifySpA` | Dégommage 30; utilisateur Pikachu/Pikachu-Cosplay/Pikachu-Rock-Star/Pikachu-Belle/Pikachu-Pop-Star/Pikachu-PhD/Pikachu-Libre/Pikachu-Original/Pikachu-Hoenn/Pikachu-Sinnoh/Pikachu-Unova/Pikachu-Kalos/Pikachu-Alola/Pikachu-Partner/Pikachu-Starter/Pikachu-World |
| Soft Sand | `softsand` | 2 | Objet tenu / Dégommage | `onBasePower` | Dégommage 10 |
| Hard Stone | `hardstone` | 2 | Objet tenu / Dégommage | `onBasePower` | Dégommage 100 |
| Miracle Seed | `miracleseed` | 2 | Objet tenu / Dégommage | `onBasePower` | Dégommage 30 |
| Black Glasses | `blackglasses` | 2 | Objet tenu / Dégommage | `onBasePower` | Dégommage 30 |
| Black Belt | `blackbelt` | 2 | Objet tenu / Dégommage | `onBasePower` | Dégommage 30 |
| Magnet | `magnet` | 2 | Objet tenu / Dégommage | `onBasePower` | Dégommage 30 |
| Mystic Water | `mysticwater` | 2 | Objet tenu / Dégommage | `onBasePower` | Dégommage 30 |
| Sharp Beak | `sharpbeak` | 2 | Objet tenu / Dégommage | `onBasePower` | Dégommage 50 |
| Poison Barb | `poisonbarb` | 2 | Objet tenu / Dégommage | `onBasePower` | Dégommage 70 |
| Never-Melt Ice | `nevermeltice` | 2 | Objet tenu / Dégommage | `onBasePower` | Dégommage 30 |
| Spell Tag | `spelltag` | 2 | Objet tenu / Dégommage | `onBasePower` | Dégommage 30 |
| Twisted Spoon | `twistedspoon` | 2 | Objet tenu / Dégommage | `onBasePower` | Dégommage 30 |
| Charcoal | `charcoal` | 2 | Objet tenu / Dégommage | `onBasePower` | Dégommage 30 |
| Dragon Fang | `dragonfang` | 2 | Objet tenu / Dégommage | `onBasePower` | Dégommage 70 |
| Silk Scarf | `silkscarf` | 3 | Objet tenu / Dégommage | `onBasePower` | Dégommage 10 |
| Up-Grade | `upgrade` | 2 | Objet tenu / Dégommage | — | Dégommage 30 |
| Shell Bell | `shellbell` | 3 | Objet tenu / Dégommage | `onAfterMoveSecondarySelf` | Dégommage 30 |
| Wide Lens | `widelens` | 4 | Objet tenu / Dégommage | `onSourceModifyAccuracy` | Dégommage 10 |
| Muscle Band | `muscleband` | 4 | Objet tenu / Dégommage | `onBasePower` | Dégommage 10 |
| Wise Glasses | `wiseglasses` | 4 | Objet tenu / Dégommage | `onBasePower` | Dégommage 10 |
| Expert Belt | `expertbelt` | 4 | Objet tenu / Dégommage | `onModifyDamage` | Dégommage 10 |
| Light Clay | `lightclay` | 4 | Objet tenu / Dégommage | — | Dégommage 30 |
| Life Orb | `lifeorb` | 4 | Objet tenu / Dégommage | `onAfterMoveSecondarySelf`, `onModifyDamage` | Dégommage 30 |
| Power Herb | `powerherb` | 4 | Objet tenu / Dégommage | `onChargeMove` | Dégommage 10 |
| Toxic Orb | `toxicorb` | 4 | Objet tenu / Dégommage | `onResidual` | Dégommage 30 |
| Flame Orb | `flameorb` | 4 | Objet tenu / Dégommage | `onResidual` | Dégommage 30 |
| Focus Sash | `focussash` | 4 | Objet tenu / Dégommage | `onDamage` | Dégommage 10 |
| Zoom Lens | `zoomlens` | 4 | Objet tenu / Dégommage | `onSourceModifyAccuracy` | Dégommage 10 |
| Metronome | `metronome` | 4 | Objet tenu / Dégommage | `condition.onModifyDamage`, `condition.onStart`, `condition.onTryMove`, `onStart` | Dégommage 30 |
| Iron Ball | `ironball` | 4 | Objet tenu / Dégommage | `onEffectiveness`, `onModifySpe` | Dégommage 130 |
| Lagging Tail | `laggingtail` | 4 | Objet tenu / Dégommage | — | Dégommage 10 |
| Destiny Knot | `destinyknot` | 4 | Objet tenu / Dégommage | `onAttract` | Dégommage 10 |
| Black Sludge | `blacksludge` | 4 | Objet tenu / Dégommage | `onResidual` | Dégommage 30 |
| Icy Rock | `icyrock` | 4 | Objet tenu / Dégommage | — | Dégommage 40 |
| Smooth Rock | `smoothrock` | 4 | Objet tenu / Dégommage | — | Dégommage 10 |
| Heat Rock | `heatrock` | 4 | Objet tenu / Dégommage | — | Dégommage 60 |
| Damp Rock | `damprock` | 4 | Objet tenu / Dégommage | — | Dégommage 60 |
| Grip Claw | `gripclaw` | 4 | Objet tenu / Dégommage | — | Dégommage 90 |
| Choice Scarf | `choicescarf` | 4 | Objet choix | `onModifyMove`, `onModifySpe`, `onStart` | Dégommage 10; objet choix |
| Sticky Barb | `stickybarb` | 4 | Objet tenu / Dégommage | `onHit`, `onResidual` | Dégommage 80 |
| Power Bracer | `powerbracer` | 4 | Objet tenu / Dégommage | `onModifySpe` | Dégommage 70 |
| Power Belt | `powerbelt` | 4 | Objet tenu / Dégommage | `onModifySpe` | Dégommage 70 |
| Power Lens | `powerlens` | 4 | Objet tenu / Dégommage | `onModifySpe` | Dégommage 70 |
| Power Band | `powerband` | 4 | Objet tenu / Dégommage | `onModifySpe` | Dégommage 70 |
| Power Anklet | `poweranklet` | 4 | Objet tenu / Dégommage | `onModifySpe` | Dégommage 70 |
| Power Weight | `powerweight` | 4 | Objet tenu / Dégommage | `onModifySpe` | Dégommage 70 |
| Shed Shell | `shedshell` | 4 | Objet tenu / Dégommage | `onMaybeTrapPokemon`, `onTrapPokemon` | Dégommage 10 |
| Big Root | `bigroot` | 4 | Objet tenu / Dégommage | `onTryHeal` | Dégommage 10 |
| Choice Specs | `choicespecs` | 4 | Objet choix | `onModifyMove`, `onModifySpA`, `onStart` | Dégommage 10; objet choix |
| Flame Plate | `flameplate` | 4 | Forme / masque | `onBasePower`, `onTakeItem` | Dégommage 90; forme Arceus-Fire; type Fire |
| Splash Plate | `splashplate` | 4 | Forme / masque | `onBasePower`, `onTakeItem` | Dégommage 90; forme Arceus-Water; type Water |
| Zap Plate | `zapplate` | 4 | Forme / masque | `onBasePower`, `onTakeItem` | Dégommage 90; forme Arceus-Electric; type Electric |
| Meadow Plate | `meadowplate` | 4 | Forme / masque | `onBasePower`, `onTakeItem` | Dégommage 90; forme Arceus-Grass; type Grass |
| Icicle Plate | `icicleplate` | 4 | Forme / masque | `onBasePower`, `onTakeItem` | Dégommage 90; forme Arceus-Ice; type Ice |
| Fist Plate | `fistplate` | 4 | Forme / masque | `onBasePower`, `onTakeItem` | Dégommage 90; forme Arceus-Fighting; type Fighting |
| Toxic Plate | `toxicplate` | 4 | Forme / masque | `onBasePower`, `onTakeItem` | Dégommage 90; forme Arceus-Poison; type Poison |
| Earth Plate | `earthplate` | 4 | Forme / masque | `onBasePower`, `onTakeItem` | Dégommage 90; forme Arceus-Ground; type Ground |
| Sky Plate | `skyplate` | 4 | Forme / masque | `onBasePower`, `onTakeItem` | Dégommage 90; forme Arceus-Flying; type Flying |
| Mind Plate | `mindplate` | 4 | Forme / masque | `onBasePower`, `onTakeItem` | Dégommage 90; forme Arceus-Psychic; type Psychic |
| Insect Plate | `insectplate` | 4 | Forme / masque | `onBasePower`, `onTakeItem` | Dégommage 90; forme Arceus-Bug; type Bug |
| Stone Plate | `stoneplate` | 4 | Forme / masque | `onBasePower`, `onTakeItem` | Dégommage 90; forme Arceus-Rock; type Rock |
| Spooky Plate | `spookyplate` | 4 | Forme / masque | `onBasePower`, `onTakeItem` | Dégommage 90; forme Arceus-Ghost; type Ghost |
| Draco Plate | `dracoplate` | 4 | Forme / masque | `onBasePower`, `onTakeItem` | Dégommage 90; forme Arceus-Dragon; type Dragon |
| Dread Plate | `dreadplate` | 4 | Forme / masque | `onBasePower`, `onTakeItem` | Dégommage 90; forme Arceus-Dark; type Dark |
| Iron Plate | `ironplate` | 4 | Forme / masque | `onBasePower`, `onTakeItem` | Dégommage 90; forme Arceus-Steel; type Steel |
| Protector | `protector` | 4 | Objet tenu / Dégommage | — | Dégommage 80 |
| Electirizer | `electirizer` | 4 | Objet tenu / Dégommage | — | Dégommage 80 |
| Magmarizer | `magmarizer` | 4 | Objet tenu / Dégommage | — | Dégommage 80 |
| Dubious Disc | `dubiousdisc` | 4 | Objet tenu / Dégommage | — | Dégommage 50 |
| Reaper Cloth | `reapercloth` | 4 | Objet tenu / Dégommage | — | Dégommage 10 |
| Razor Claw | `razorclaw` | 4 | Objet tenu / Dégommage | `onModifyCritRatio` | Dégommage 80 |
| Razor Fang | `razorfang` | 4 | Objet tenu / Dégommage | `onModifyMove` | Dégommage 30 |
| Fast Ball | `fastball` | 2 | Poké Ball / capture | — | capture |
| Level Ball | `levelball` | 2 | Poké Ball / capture | — | capture |
| Lure Ball | `lureball` | 2 | Poké Ball / capture | — | capture |
| Heavy Ball | `heavyball` | 2 | Poké Ball / capture | — | capture |
| Love Ball | `loveball` | 2 | Poké Ball / capture | — | capture |
| Friend Ball | `friendball` | 2 | Poké Ball / capture | — | capture |
| Moon Ball | `moonball` | 2 | Poké Ball / capture | — | capture |
| Sport Ball | `sportball` | 2 | Poké Ball / capture | — | capture |
| Prism Scale | `prismscale` | 5 | Objet tenu / Dégommage | — | Dégommage 30 |
| Eviolite | `eviolite` | 5 | Objet tenu / Dégommage | `onModifyDef`, `onModifySpD` | Dégommage 40 |
| Float Stone | `floatstone` | 5 | Objet tenu / Dégommage | `onModifyWeight` | Dégommage 30 |
| Rocky Helmet | `rockyhelmet` | 5 | Objet tenu / Dégommage | `onDamagingHit` | Dégommage 60 |
| Air Balloon | `airballoon` | 5 | Objet tenu / Dégommage | `onAfterSubDamage`, `onDamagingHit`, `onStart` | Dégommage 10 |
| Red Card | `redcard` | 5 | Objet tenu / Dégommage | `onAfterMoveSecondary` | Dégommage 10 |
| Ring Target | `ringtarget` | 5 | Objet tenu / Dégommage | — | Dégommage 10 |
| Binding Band | `bindingband` | 5 | Objet tenu / Dégommage | — | Dégommage 30 |
| Absorb Bulb | `absorbbulb` | 5 | Objet tenu / Dégommage | `onDamagingHit` | Dégommage 30; boosts spa+1 |
| Cell Battery | `cellbattery` | 5 | Objet tenu / Dégommage | `onDamagingHit` | Dégommage 30; boosts atk+1 |
| Eject Button | `ejectbutton` | 5 | Objet tenu / Dégommage | `onAfterMoveSecondary` | Dégommage 30 |
| Normal Gem | `normalgem` | 5 | Objet utilitaire / évolution / données | `onSourceTryPrimaryHit` | — |
| Pretty Feather | `prettyfeather` | 5 | Objet tenu / Dégommage | — | Dégommage 20 |
| Dream Ball | `dreamball` | 5 | Poké Ball / capture | — | capture |
| Big Nugget | `bignugget` | 5 | Objet tenu / Dégommage | — | Dégommage 130 |
| Weakness Policy | `weaknesspolicy` | 6 | Objet tenu / Dégommage | `onDamagingHit` | Dégommage 80; boosts atk+2,spa+2 |
| Assault Vest | `assaultvest` | 6 | Objet tenu / Dégommage | `onDisableMove`, `onModifySpD` | Dégommage 80 |
| Pixie Plate | `pixieplate` | 6 | Forme / masque | `onBasePower`, `onTakeItem` | Dégommage 90; forme Arceus-Fairy; type Fairy |
| Luminous Moss | `luminousmoss` | 6 | Objet tenu / Dégommage | `onDamagingHit` | Dégommage 30; boosts spd+1 |
| Snowball | `snowball` | 6 | Objet tenu / Dégommage | `onDamagingHit` | Dégommage 30; boosts atk+1 |
| Safety Goggles | `safetygoggles` | 6 | Objet tenu / Dégommage | `onImmunity`, `onTryHit` | Dégommage 80 |
| Roseli Berry | `roseliberry` | 6 | Baie | `onEat`, `onSourceModifyDamage` | Dégommage 10; Don Naturel Fairy/80; baie |
| Kee Berry | `keeberry` | 6 | Baie | `onAfterMoveSecondary`, `onEat` | Dégommage 10; Don Naturel Fairy/100; baie |
| Maranga Berry | `marangaberry` | 6 | Baie | `onAfterMoveSecondary`, `onEat` | Dégommage 10; Don Naturel Dark/100; baie |
| Bottle Cap | `bottlecap` | 7 | Objet tenu / Dégommage | — | Dégommage 30 |
| Gold Bottle Cap | `goldbottlecap` | 7 | Objet tenu / Dégommage | — | Dégommage 30 |
| Adrenaline Orb | `adrenalineorb` | 7 | Objet tenu / Dégommage | `onAfterBoost` | Dégommage 30; boosts spe+1 |
| Ice Stone | `icestone` | 7 | Objet tenu / Dégommage | — | Dégommage 30 |
| Beast Ball | `beastball` | 7 | Poké Ball / capture | — | capture |
| Terrain Extender | `terrainextender` | 7 | Objet tenu / Dégommage | — | Dégommage 60 |
| Protective Pads | `protectivepads` | 7 | Objet tenu / Dégommage | — | Dégommage 30 |
| Electric Seed | `electricseed` | 7 | Objet tenu / Dégommage | `onStart`, `onTerrainChange` | Dégommage 10; boosts def+1 |
| Psychic Seed | `psychicseed` | 7 | Objet tenu / Dégommage | `onStart`, `onTerrainChange` | Dégommage 10; boosts spd+1 |
| Misty Seed | `mistyseed` | 7 | Objet tenu / Dégommage | `onStart`, `onTerrainChange` | Dégommage 10; boosts spd+1 |
| Grassy Seed | `grassyseed` | 7 | Objet tenu / Dégommage | `onStart`, `onTerrainChange` | Dégommage 10; boosts def+1 |
| Rusted Sword | `rustedsword` | 8 | Objet lié à une espèce | `onTakeItem` | utilisateur Zacian-Crowned |
| Rusted Shield | `rustedshield` | 8 | Objet lié à une espèce | `onTakeItem` | utilisateur Zamazenta-Crowned |
| Strawberry Sweet | `strawberrysweet` | 8 | Objet tenu / Dégommage | — | Dégommage 10 |
| Love Sweet | `lovesweet` | 8 | Objet tenu / Dégommage | — | Dégommage 10 |
| Berry Sweet | `berrysweet` | 8 | Objet tenu / Dégommage | — | Dégommage 10 |
| Clover Sweet | `cloversweet` | 8 | Objet tenu / Dégommage | — | Dégommage 10 |
| Flower Sweet | `flowersweet` | 8 | Objet tenu / Dégommage | — | Dégommage 0 |
| Star Sweet | `starsweet` | 8 | Objet tenu / Dégommage | — | Dégommage 10 |
| Ribbon Sweet | `ribbonsweet` | 8 | Objet tenu / Dégommage | — | Dégommage 10 |
| Sweet Apple | `sweetapple` | 8 | Objet tenu / Dégommage | — | Dégommage 30 |
| Tart Apple | `tartapple` | 8 | Objet tenu / Dégommage | — | Dégommage 30 |
| Throat Spray | `throatspray` | 8 | Objet tenu / Dégommage | `onAfterMoveSecondarySelf` | Dégommage 30; boosts spa+1 |
| Eject Pack | `ejectpack` | 8 | Objet tenu / Dégommage | `onAfterBoost`, `onAnyAfterMega`, `onAnyAfterMove`, `onAnySwitchIn`, `onEnd`, `onResidual`, `onUse`, `onUseItem` | Dégommage 50 |
| Heavy-Duty Boots | `heavydutyboots` | 8 | Objet tenu / Dégommage | — | Dégommage 80 |
| Blunder Policy | `blunderpolicy` | 8 | Objet tenu / Dégommage | — | Dégommage 80 |
| Room Service | `roomservice` | 8 | Objet tenu / Dégommage | `onAnyPseudoWeatherChange`, `onStart` | Dégommage 100; boosts spe-1 |
| Utility Umbrella | `utilityumbrella` | 8 | Objet tenu / Dégommage | `onEnd`, `onStart`, `onUpdate` | Dégommage 60 |
| Cracked Pot | `crackedpot` | 8 | Objet tenu / Dégommage | — | Dégommage 80 |
| Chipped Pot | `chippedpot` | 8 | Objet tenu / Dégommage | — | Dégommage 80 |
| Galarica Cuff | `galaricacuff` | 8 | Objet tenu / Dégommage | — | Dégommage 30 |
| Galarica Wreath | `galaricawreath` | 8 | Objet tenu / Dégommage | — | Dégommage 30 |
| Adamant Crystal | `adamantcrystal` | 8 | Forme / masque | `onBasePower`, `onTakeItem` | forme Dialga-Origin; utilisateur Dialga-Origin |
| Lustrous Globe | `lustrousglobe` | 8 | Forme / masque | `onBasePower`, `onTakeItem` | forme Palkia-Origin; utilisateur Palkia-Origin |
| Griseous Core | `griseouscore` | 8 | Forme / masque | `onBasePower`, `onTakeItem` | forme Giratina-Origin; utilisateur Giratina-Origin |
| Malicious Armor | `maliciousarmor` | 9 | Objet tenu / Dégommage | — | Dégommage 30 |
| Booster Energy | `boosterenergy` | 9 | Objet tenu / Dégommage | `onStart`, `onTakeItem`, `onUpdate` | Dégommage 30 |
| Ability Shield | `abilityshield` | 9 | Objet tenu / Dégommage | `onSetAbility` | Dégommage 30 |
| Clear Amulet | `clearamulet` | 9 | Objet tenu / Dégommage | `onTryBoost` | Dégommage 30 |
| Mirror Herb | `mirrorherb` | 9 | Objet tenu / Dégommage | `onAnyAfterMega`, `onAnyAfterMove`, `onAnyAfterTerastallization`, `onAnySwitchIn`, `onEnd`, `onFoeAfterBoost`, `onResidual`, `onUse` | Dégommage 30 |
| Punching Glove | `punchingglove` | 9 | Objet tenu / Dégommage | `onBasePower`, `onModifyMove` | Dégommage 30 |
| Covert Cloak | `covertcloak` | 9 | Objet tenu / Dégommage | `onModifySecondaries` | Dégommage 30 |
| Loaded Dice | `loadeddice` | 9 | Objet tenu / Dégommage | `onModifyMove` | Dégommage 30 |
| Auspicious Armor | `auspiciousarmor` | 9 | Objet tenu / Dégommage | — | Dégommage 30 |
| Fairy Feather | `fairyfeather` | 9 | Objet tenu / Dégommage | `onBasePower` | Dégommage 10 |
| Syrupy Apple | `syrupyapple` | 9 | Objet tenu / Dégommage | — | Dégommage 30 |
| Unremarkable Teacup | `unremarkableteacup` | 9 | Objet tenu / Dégommage | — | Dégommage 80 |
| Masterpiece Teacup | `masterpieceteacup` | 9 | Objet tenu / Dégommage | — | Dégommage 80 |
| Cornerstone Mask | `cornerstonemask` | 9 | Forme / masque | `onBasePower`, `onTakeItem` | Dégommage 60; forme Ogerpon-Cornerstone; utilisateur Ogerpon-Cornerstone |
| Wellspring Mask | `wellspringmask` | 9 | Forme / masque | `onBasePower`, `onTakeItem` | Dégommage 60; forme Ogerpon-Wellspring; utilisateur Ogerpon-Wellspring |
| Hearthflame Mask | `hearthflamemask` | 9 | Forme / masque | `onBasePower`, `onTakeItem` | Dégommage 60; forme Ogerpon-Hearthflame; utilisateur Ogerpon-Hearthflame |
| Metal Alloy | `metalalloy` | 9 | Objet utilitaire / évolution / données | — | — |

## 8. Objets sans hook sérialisé

Les 87 entrées suivantes n’ont aucun `behaviorHooks` dans le JSON :
Master Ball (`masterball`), Ultra Ball (`ultraball`), Great Ball (`greatball`), Poke Ball (`pokeball`), Safari Ball (`safariball`), Net Ball (`netball`), Dive Ball (`diveball`), Nest Ball (`nestball`), Repeat Ball (`repeatball`), Timer Ball (`timerball`), Luxury Ball (`luxuryball`), Premier Ball (`premierball`), Dusk Ball (`duskball`), Heal Ball (`healball`), Quick Ball (`quickball`), Sun Stone (`sunstone`), Moon Stone (`moonstone`), Fire Stone (`firestone`), Thunder Stone (`thunderstone`), Water Stone (`waterstone`), Leaf Stone (`leafstone`), Rare Bone (`rarebone`), Shiny Stone (`shinystone`), Dusk Stone (`duskstone`), Dawn Stone (`dawnstone`), Oval Stone (`ovalstone`), Pomeg Berry (`pomegberry`), Kelpsy Berry (`kelpsyberry`), Qualot Berry (`qualotberry`), Hondew Berry (`hondewberry`), Grepa Berry (`grepaberry`), Tamato Berry (`tamatoberry`), Dragon Scale (`dragonscale`), Up-Grade (`upgrade`), Light Clay (`lightclay`), Lagging Tail (`laggingtail`), Icy Rock (`icyrock`), Smooth Rock (`smoothrock`), Heat Rock (`heatrock`), Damp Rock (`damprock`), Grip Claw (`gripclaw`), Protector (`protector`), Electirizer (`electirizer`), Magmarizer (`magmarizer`), Dubious Disc (`dubiousdisc`), Reaper Cloth (`reapercloth`), Fast Ball (`fastball`), Level Ball (`levelball`), Lure Ball (`lureball`), Heavy Ball (`heavyball`), Love Ball (`loveball`), Friend Ball (`friendball`), Moon Ball (`moonball`), Sport Ball (`sportball`), Prism Scale (`prismscale`), Ring Target (`ringtarget`), Binding Band (`bindingband`), Pretty Feather (`prettyfeather`), Dream Ball (`dreamball`), Big Nugget (`bignugget`), Bottle Cap (`bottlecap`), Gold Bottle Cap (`goldbottlecap`), Ice Stone (`icestone`), Beast Ball (`beastball`), Terrain Extender (`terrainextender`), Protective Pads (`protectivepads`), Strawberry Sweet (`strawberrysweet`), Love Sweet (`lovesweet`), Berry Sweet (`berrysweet`), Clover Sweet (`cloversweet`), Flower Sweet (`flowersweet`), Star Sweet (`starsweet`), Ribbon Sweet (`ribbonsweet`), Sweet Apple (`sweetapple`), Tart Apple (`tartapple`), Heavy-Duty Boots (`heavydutyboots`), Blunder Policy (`blunderpolicy`), Cracked Pot (`crackedpot`), Chipped Pot (`chippedpot`), Galarica Cuff (`galaricacuff`), Galarica Wreath (`galaricawreath`), Malicious Armor (`maliciousarmor`), Auspicious Armor (`auspiciousarmor`), Syrupy Apple (`syrupyapple`), Unremarkable Teacup (`unremarkableteacup`), Masterpiece Teacup (`masterpieceteacup`), Metal Alloy (`metalalloy`).

Elles ne doivent pas être automatiquement supprimées : les Poké Balls sont des objets de capture ; les pierres et objets d’évolution relèvent du système d’évolution ; les objets passifs ou de durée peuvent être interprétés par un système générique ou un autre fichier ; certains objets n’ont qu’une propriété statique ou une donnée utilisée par une attaque.

## 9. Règles d’architecture à retenir pour Sunset Arise

1. **Un slot d’objet tenu par Pokémon**, avec identifiant, état d’effet, dernier objet, indicateurs d’utilisation du tour et de consommation.
2. **Séparer les commandes** : manger, utiliser, retirer, poser, échanger, lancer (Dégommage) et vérifier la présence ne sont pas une seule opération.
3. **Passer par un dispatcher d’événements ordonné** : validation, déclencheur, effet, consommation, puis événements après consommation.
4. **Séparer données et comportement** : le JSON peut fournir identifiants, flags, puissance Dégommage, Don Naturel, boosts, utilisateur/formes et hooks ; les callbacks restent du code à spécifier puis implémenter.
5. **Appliquer les restrictions de retrait** via un événement dédié ; ne pas coder une exception globale pour toutes les pierres/masques.
6. **Vérifier la disponibilité** de l’objet (Pokémon actif, K.-O., Maladresse, Embargo, Salle magique, exceptions) avant chaque effet.
7. **Tracer la source** : attaque, capacité, autre objet, adversaire, allié, terrain ou effet résiduel.
8. **Ne pas appliquer les objets compétitifs de manière universelle** : les objets d’équipe, de capture, d’évolution, de vente et de progression doivent avoir des systèmes distincts.
9. **Localiser les noms et descriptions** en français dans une couche séparée ; ne pas modifier les IDs internes.
10. **Tests de non-régression par famille** : consommation/refus, seuils de baies, clone, immunités, retrait/vol, changement de forme, météo/terrain, priorité, coups multiples, Téra.

## 10. Limites et points restant à vérifier

- Les noms de hooks et propriétés du JSON ne décrivent pas à eux seuls toutes les branches du callback. Les définitions TypeScript restent la source nécessaire pour les conditions exactes.
- Certains comportements sont codés directement dans `sim/pokemon.ts`, `sim/battle.ts`, les actions de combat, ou des conditions plutôt que dans `data/items.ts`.
- Ce document ne prétend pas avoir exécuté 249 tests individuels en simulation ; il s’agit d’un rapprochement statique des 249 entrées avec les définitions et les chemins génériques de gestion des objets.
- Les détails de capture, évolution, économie et inventaire hors combat devront être raccordés aux spécifications de ces systèmes.
- Les noms anglais sont conservés comme identifiants de référence ; la localisation française reste à faire.
- Aucun moteur de combat n’a été programmé ou modifié dans cette étape.

## 11. Sources du dépôt

- Base : `data/battle/gen9_battle_database.json`
- Définitions : `third_party/pokemon-showdown/snapshot/data/items.ts`
- Cycle de vie : `third_party/pokemon-showdown/snapshot/sim/pokemon.ts`
- Orchestration : `third_party/pokemon-showdown/snapshot/sim/battle.ts`
- Modèle de données : `third_party/pokemon-showdown/snapshot/sim/dex-items.ts`
- Snapshot amont : https://github.com/smogon/pokemon-showdown/commit/fffbaec21d70695badea6bdf6b6c2d2747c56954
- Licence amont : MIT ; voir `docs/third-party/pokemon-showdown/LICENSE.md`.
