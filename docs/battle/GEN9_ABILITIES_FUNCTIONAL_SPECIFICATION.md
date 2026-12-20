# Capacités Pokémon Gen 9 — audit fonctionnel et catalogue des comportements

## Statut et périmètre

Cette spécification analyse les **310 capacités** présentes dans la base Gen 9 de Pokémon Sunset Arise, issue du snapshot Pokémon Showdown épinglé à `fffbaec21d70695badea6bdf6b6c2d2747c56954` (licence MIT). La référence de jeu retenue reste Pokémon Écarlate/Violet avec DLC représentés dans ce snapshot. Les formats compétitifs, bans et classements Showdown ne sont pas des règles d'aventure.

Le JSON central est une base statique : il conserve les noms des hooks mais pas les fonctions exécutables. Le présent document décrit les familles de comportement, les règles d'architecture et les cas représentatifs. L'annexe donne la liste exhaustive des 310 capacités, leurs hooks et les localisations source rapprochées par l'audit statique.

**Ce document n'est pas un moteur de combat.** Les callbacks source doivent être lus avec leurs dépendances dans `sim/`; une correspondance textuelle de hook ne prouve pas seule que le comportement complet a été reproduit.

## 1. Résultat de l'audit de couverture

- Capacités dans la base : **310**.
- Capacités ayant au moins un hook dans le JSON : **297**.
- Capacités sans hook déclaré dans l'entrée JSON : **13**.
- Références de hooks rapprochées : **499**.
- Capacités dont tous les hooks ont une correspondance textuelle : **297/297**.
- Hooks non résolus dans cet audit statique : **0**.
- Fichier source principal : `third_party/pokemon-showdown/snapshot/data/abilities.ts`.

Les 13 capacités sans hook déclaré dans leur entrée JSON sont : `Battle Armor`, `Levitate`, `Early Bird`, `Run Away`, `Shell Armor`, `Stall`, `Honey Gather`, `Multitype`, `Corrosion`, `Dancer`, `RKS System`, `Ball Fetch`, `Tera Shell`. Leur absence de hook dans le JSON ne signifie pas absence d'effet : certaines règles sont implémentées directement dans les méthodes de `sim/`, ou reposent sur des propriétés spéciales de données.

## 2. Comment une capacité doit fonctionner dans le moteur

Une capacité n'est pas simplement un bonus permanent. Elle peut intervenir à plusieurs moments :

1. **Entrée sur le terrain / début de combat** : activation immédiate, changement de météo, copie d'effets, modification de statistiques, annonce ou initialisation d'état.
2. **Avant une action** : empêcher une attaque, empêcher un changement, modifier la priorité, interdire l'usage d'un objet ou déclencher un contrôle.
3. **Préparation et ciblage** : modifier le type, la puissance, la précision, la cible, l'invulnérabilité ou les possibilités de redirection.
4. **Impact** : annuler ou réduire des dégâts, bloquer un coup critique, protéger d'un statut, modifier l'efficacité ou déclencher une réaction au contact.
5. **Après l'impact / après l'action** : augmenter ou baisser des statistiques, appliquer un statut, infliger des dégâts de réaction, consommer un objet ou copier des boosts.
6. **Événements résiduels** : soin, dégâts, météo, croissance d'une statistique ou compteur différé à la fin du tour.
7. **Sortie du terrain / suppression** : retirer une météo ou un état, transférer une source d'effet à un allié, restaurer des valeurs ou réinitialiser un état interne.

Les événements sont prioritaires et contextuels. Une capacité peut écouter les événements concernant son porteur (`on...`), un adversaire (`onFoe...`), un allié (`onAlly...`) ou l'ensemble du combat (`onAny...`). Les versions `Source` distinguent souvent le Pokémon qui a lancé l'action de celui qui la reçoit.

## 3. Grandes familles fonctionnelles

### 3.1 Capacités offensives

Elles modifient les propriétés de l'attaque ou les dégâts : puissance, type, STAB, catégorie de dégâts, priorité, précision, coups critiques ou dégâts infligés après un événement.

Exemples à traiter dans le pipeline :
- **Adaptabilité** : renforce le bonus STAB.
- **Téméraire** : renforce certaines attaques avec recul.
- **Technicien** : renforce les attaques de faible puissance de base.
- **Poing de Fer**, **Peau Dure**, **Méga Blaster**, **Lentiteintée**, **Protéen** et **Libéro** : modificateurs de puissance/type conditionnels, chacun avec ses propres critères.
- **Ailes Bourrasque** : modifie la priorité des attaques Vol sous condition de PV.
- **Analyste** : puissance accrue si la cible a déjà agi dans le tour.
- **Sniper** : augmente les dégâts des coups critiques.
- **Colérique** : réaction à un coup critique reçu.
- **Aura Ténébreuse**, **Aura Féérique** et **Brise-Aura** : modificateurs partagés qui peuvent concerner plusieurs combattants.

Ne pas fusionner ces effets dans un multiplicateur unique. L'ordre de priorité, la cible du hook et les arrondis du pipeline de dégâts comptent.

### 3.2 Capacités défensives et annulation

Elles agissent sur les coups critiques, l'efficacité, les dégâts, les attaques à toucher, les statuts ou les effets secondaires.

Exemples :
- **Armurbaston** et **Coque Armure** : empêchent les coups critiques.
- **Fermeté** : empêche certaines mises K.-O. en un coup selon ses conditions Gen9.
- **Peau Miracle** : modifie la précision des attaques de statut qui ciblent le porteur.
- **Corps Sain**, **Écran Poudre**, **Miroir Magik**, **Corps Coloré**, **Corps Gel** et **Corps Ardent** : protections ou réactions différentes ; elles ne sont pas interchangeables.
- **Isograisse**, **Filtre**, **Solide Roc**, **Écailles Spéciales**, **Multécaille** et **Peau Céleste** : réductions contextuelles selon attaque, état ou PV.
- **Inconscient** : modifie la prise en compte des changements de statistiques adverses dans des calculs précis.

Le moteur doit distinguer « attaque échoue », « dégâts réduits », « statut refusé », « effet secondaire bloqué » et « dégâts annulés ». Ce sont des résultats mécaniques différents.

### 3.3 Immunités et altérations de statut

Les capacités peuvent accorder une immunité à un type d'attaque, un statut ou un effet indirect :
- **Lévitation** : immunité aux attaques Sol selon les règles et exceptions qui neutralisent cette capacité.
- **Absorb Eau**, **Absorb Volt**, **Paratonnerre**, **Lavabo**, **Moteur à Sable**, **Peau Électrique** et capacités analogues : réponse à une attaque d'un type précis ; certaines annulent les dégâts, d'autres soignent ou augmentent une statistique.
- **Immunité**, **Vaccin**, **Insomnia**, **Esprit Vital**, **Armumagma**, **Ignifu-Voile** et **Corrosion** : règles relatives aux statuts ; leurs exceptions doivent être conservées.
- **Anti-Bruit**, **Pare-Balles**, **Isograisse** et **Envelocape** : filtrent des familles d'attaques ou de dégâts, pas une immunité universelle.

Les immunités doivent être interrogées par l'événement commun correspondant et permettre les exceptions comme Brise Moule, Téra-Vol ou les attaques ayant un indicateur de contournement.

### 3.4 Capacités liées aux statistiques

Elles modifient les statistiques, leurs rangs ou leur calcul final :
- **Cran**, **Défaitiste**, **Coloforce**, **Force Pure**, **Début Calme**, **Farceur** (priorité plutôt que statistique), **Pied Véloce**, **Glissade**, **Chlorophylle**, **Baigne Sable**, **Tempo Perso** et **Simple**.
- **Acharné** et **Téméraire** réagissent aux baisses de statistiques.
- **Contestation** inverse les changements de statistiques.
- **Impudence**, **Moxie**, **Envelocape** et les capacités de type Neigh déclenchent des changements après K.-O. ou impact, selon leurs règles propres.
- **Co-Star** copie les rangs de statistiques d'un allié et certains états de critique spécifiquement listés.

Il faut séparer les rangs (-6 à +6), les statistiques calculées, les multiplicateurs directs et les conditions de priorité. Une capacité ne doit pas modifier définitivement la statistique de base si son effet est un modificateur temporaire.

### 3.5 Capacités de météo et de terrain

Certaines capacités créent ou modifient un effet global :
- **Crachin**, **Sécheresse**, **Sable Volant**, **Alerte Neige** : déclenchent la météo à l'entrée sur le terrain.
- **Ciel Gris** et **Air Lock** : neutralisent les effets de météo sans nécessairement supprimer l'état météo.
- **Mer Primaire**, **Terre Finale** et **Souffle Delta** : météos fortes, avec règles de priorité et de remplacement.
- **Créa-Élec**, **Créa-Herbe**, **Créa-Brume** et **Créa-Psy** : créent un terrain à l'entrée sur le terrain.
- **Force Sable**, **Glissade**, **Chlorophylle**, **Peau Miracle** et autres capacités météo-dépendantes : consultent l'état météo effectif.

L'état météo déclaré et la météo effective ne sont pas toujours identiques : une capacité peut en masquer les effets. Les capacités de météo forte ont des règles de priorité propres ; ne pas appliquer un simple « dernière météo gagne ».

### 3.5.1 Activation d'un talent après un changement de forme

Lorsqu'une Méga-Évolution réussit, le talent de la forme Méga remplace immédiatement le talent précédent. Le moteur termine proprement les effets qui dépendaient de l'ancien talent, installe le nouveau talent, puis déclenche les événements correspondant réellement à l'acquisition ou à l'activation de ce nouveau talent.

Il ne faut ni rejouer indistinctement tous les effets d'entrée sur le terrain, ni laisser l'ancien talent actif après la transformation. Les talents dont l'effet se déclenche lorsqu'ils sont obtenus ou activés doivent fonctionner selon leur règle canonique. Exemples importants :
- Intimidation peut se déclencher lorsqu'un Pokémon acquiert ce talent par un changement de capacité ou une Méga-Évolution.
- Un talent de météo porté par la forme Méga, notamment Souffle Delta pour Méga-Rayquaza, installe ou tente d'installer sa météo au moment prévu.
- Les talents continus ou modificateurs de calcul (par exemple Griffes Dures) s'appliquent aux actions résolues après la transformation, sans message artificiel d'entrée.

La Primo-Résurgence remplace également le talent de la forme normale par le talent de la forme Primo au déclenchement automatique. Son timing spécifique est défini dans la spécification Primo-Résurgence et la matrice de compatibilité.

Le hook `onAnyAfterMega` est un événement global distinct de l'activation du talent propre à la forme Méga. Il doit être distribué une fois après une Méga-Évolution réussie pour les capacités qui le déclarent, notamment Opportuniste. Il ne doit pas être déclenché lors d'une Primo-Résurgence ni lors d'un changement de forme ordinaire.

### 3.6 Capacités de contact et réactions

Elles se déclenchent lors d'un contact, d'un coup reçu, d'un K.-O. ou d'un changement :
- **Statik**, **Point Poison**, **Corps Ardent**, **Peau Dure**, **Épine de Fer**, **Envelocape** et **Boom Final**.
- **Corps Maudit** peut entraver l'attaque utilisée par l'adversaire.
- **Joli Sourire** peut provoquer Attraction.
- **Suintement**, **Momie**, **Main de Fer** et d'autres capacités modifient ou réagissent au contact selon leurs critères.
- **Aftermath** n'agit que si son porteur est mis K.-O. dans les conditions prévues.
- **Retour de Flamme**, **Rage Brûlure**, **Rage Poison**, **Rage Glace** et **Rage Vol** peuvent réagir à un type d'attaque ou à une perte de PV.

La vérification du contact doit passer par la fonction de référence, qui tient compte des propriétés de l'attaque, des capacités et des exceptions. Un simple booléen « attaque physique » ne suffit pas.

### 3.7 Capacités de changement, piégeage et contrôle

Elles influencent la possibilité de quitter le terrain, les changements forcés, la redirection ou la priorité :
- **Piège Sable**, **Marque Ombre**, **Magnépiège**, **Ventouse** et **Fuite**.
- **Corps Ardent** (réaction au contact) et **Armure Miroir**, **Corps Coloré**, **Corps Dodu** (selon leur comportement précis) ne doivent pas être confondus avec le piégeage.
- **Paratonnerre** et **Lavabo** peuvent aussi rediriger une attaque en plus de leurs effets d'immunité/boost.
- **Attention**, **Corps Coloré** et **Armure Caudale** bloquent certaines attaques prioritaires selon leurs conditions.
- **Aroma-Voile** protège les alliés contre un groupe précis d'états volatils.

Le moteur doit distinguer piégeage confirmé, possibilité de piégeage encore inconnue, changement volontaire, changement forcé et redirection de cible.

### 3.8 Capacités d'objets et d'économie de ressources

Elles peuvent empêcher, consommer, récupérer, voler ou modifier les effets d'objets :
- **Fouille** révèle certains objets.
- **Insomnia** n'est pas une capacité d'objet ; ne pas mélanger les catégories.
- **Pickpocket**, **Magicien**, **Délestage**, **Récolte**, **Gloutonnerie**, **Mûrissement**, **Ramassage**, **Cherche Miel** et **Phobique** impliquent des événements d'objet ou de ressources.
- **Inconscient** et **Corps Sain** ne sont pas des capacités d'objet.
- Certaines capacités spécifiques peuvent bloquer la consommation ou la prise d'objet ; se référer aux hooks `TryEatItem`, `FoeTryEatItem`, `TakeItem` et `AfterUseItem`.

Les opérations « porter », « activer », « consommer », « voler », « retirer », « récupérer » et « empêcher de consommer » doivent rester séparées.

### 3.9 Capacités spéciales de forme ou de règles

Certaines capacités sont liées à une forme, à une mécanique particulière ou à plusieurs effets réunis :
- **Multitype** et **Système Alpha** déterminent le type selon l'objet porté.
- **Déclic Téracristal** et **Téra-Carapace** interviennent dans des règles propres aux formes ou à la Téracristallisation.
- **Déguisement** change la forme lors de sa rupture et bloque le premier impact dans les conditions prévues.
- **Déclic** et capacités de changement de forme peuvent dépendre d'un état de PV ou d'un objet.
- **Commandant**, **Tandem**, **Synchro-Énergie** et **As One** combinent plusieurs sous-effets ou interactions entre alliés.
- **Danseuse** est traitée dans la routine d'exécution des attaques dans le simulateur, plutôt que par un simple hook de données.

Ces capacités nécessitent des états internes explicites et des événements de changement de forme ; ne pas les traiter comme des bonus passifs génériques.

## 4. Suppression, copie et remplacement d'une capacité

Le moteur doit prendre en compte :
- capacités supprimées ou neutralisées ;
- capacités qui ne peuvent pas être supprimées/copier/échangées, selon leurs propriétés ;
- échange de capacités, copie temporaire et transmission ;
- capacités composées (par exemple As One) ;
- changement de forme qui remplace une capacité ;
- capacité active différente de la capacité de base ;
- source et propriétaire de chaque activation.

Une capacité supprimée ne doit pas continuer à écouter les événements. À l'inverse, certaines propriétés spéciales peuvent interdire la suppression ou l'échange. Les flags dans la source sont des règles, pas de simples annotations décoratives.

## 5. Architecture de traitement recommandée

Pour Sunset Arise, chaque capacité devrait être décrite par une fiche de données stable :
- `id`, nom FR, nom source, numéro et générations d'origine ;
- famille(s) fonctionnelle(s) ;
- événements écoutés et priorités ;
- cible : porteur, allié, adversaire, source d'attaque, cible d'attaque, côté ou combat entier ;
- conditions d'activation ;
- effet exact, ordre d'application et arrondis ;
- durée/état interne éventuel ;
- conditions de suppression, échange, copie et retrait ;
- exceptions et interactions ;
- références au callback source et aux fonctions `sim/` appelées ;
- tests unitaires attendus.

Le dispatcher doit appeler les événements dans leur ordre de priorité documenté. Une capacité qui écoute `onStart` n'est pas équivalente à une capacité qui écoute `onSwitchIn`, et `onDamagingHit` n'est pas interchangeable avec `onAfterMoveSecondary`.

## 6. Points d'attention et limites

- Les évaluations `rating` dans la base Showdown sont des appréciations d'utilité compétitive, **pas** des valeurs de puissance, de rareté ou d'équilibrage pour l'aventure.
- Les capacités cachées et leur disponibilité dans les jeux ne doivent pas être déduites du seul catalogue des 310 capacités ; les Pokémon et leurs slots d'aptitude déterminent les associations.
- La présence d'une capacité dans la base ne signifie pas qu'elle doit être obtenable par le joueur ou par chaque espèce.
- Les noms source sont anglais. L'interface française devra s'appuyer sur la table de localisation du projet.
- Certaines capacités n'ont pas de hook visible parce que leur effet est implémenté dans `sim/`, via un drapeau ou dans la routine de déplacement. La liste des capacités sans hook est donnée en section 1.
- Cette spécification ne prétend pas remplacer l'analyse de chaque interaction rare ni les tests de conformité aux jeux Nintendo.

## 7. Sources du dépôt

- `data/battle/gen9_battle_database.json` — catalogue statique des 310 capacités et champs `behaviorHooks`.
- `data/battle/gen9_behavior_source_map.json` — correspondance statique des hooks vers les lignes source.
- `third_party/pokemon-showdown/snapshot/data/abilities.ts` — définitions des capacités et callbacks.
- `third_party/pokemon-showdown/snapshot/sim/battle.ts`, `battle-actions.ts`, `pokemon.ts`, `field.ts`, `side.ts` — dispatch, combatants, terrain et côtés.
- `docs/battle/GEN9_EVENT_DISPATCH_AND_TURN_FLOW.md` — ordre des événements.
- `docs/battle/GEN9_DAMAGE_POWER_AND_STAT_MODIFIERS.md` — puissance, statistiques et dégâts.
- `docs/battle/GEN9_ACCURACY_IMMUNITIES_PROTECT_REDIRECTION.md` — précision, immunités, protections et redirections.
- `docs/battle/GEN9_STATUS_AND_VOLATILE_CONDITIONS.md` — statuts et états temporaires.

## 8. Annexe exhaustive — 310 capacités

Les chemins et lignes ci-dessous proviennent de l'audit statique de correspondance. Ils servent de navigation vers la définition du callback ; ils ne prouvent pas à eux seuls que toutes les fonctions appelées ont été analysées.

| N° | Capacité (nom source) | ID | Hooks déclarés | Callback(s) source |
|---:|---|---|---|---|
| 1 | Stench | `stench` | `onModifyMove` | data/abilities.ts:4614 |
| 2 | Drizzle | `drizzle` | `onStart` | data/abilities.ts:1079 |
| 3 | Speed Boost | `speedboost` | `onResidual` | data/abilities.ts:4456 |
| 4 | Battle Armor | `battlearmor` | Aucun hook dans l'entrée JSON | À examiner dans sim/ |
| 5 | Sturdy | `sturdy` | `onDamage`, `onTryHit` | data/abilities.ts:4691<br>data/abilities.ts:4684 |
| 6 | Damp | `damp` | `onAnyDamage`, `onAnyTryMove` | data/abilities.ts:819<br>data/abilities.ts:812 |
| 7 | Limber | `limber` | `onSetStatus`, `onUpdate` | data/abilities.ts:2375<br>data/abilities.ts:2369 |
| 8 | Sand Veil | `sandveil` | `onImmunity`, `onModifyAccuracy` | data/abilities.ts:4007<br>data/abilities.ts:4011 |
| 9 | Static | `static` | `onDamagingHit` | data/abilities.ts:4547 |
| 10 | Volt Absorb | `voltabsorb` | `onTryHit` | data/abilities.ts:5352 |
| 11 | Water Absorb | `waterabsorb` | `onTryHit` | data/abilities.ts:5375 |
| 12 | Oblivious | `oblivious` | `onImmunity`, `onTryBoost`, `onTryHit`, `onUpdate` | data/abilities.ts:3021<br>data/abilities.ts:3030<br>data/abilities.ts:3024<br>data/abilities.ts:3009 |
| 13 | Cloud Nine | `cloudnine` | `onEnd`, `onStart`, `onSwitchIn` | data/abilities.ts:553<br>data/abilities.ts:549<br>data/abilities.ts:544 |
| 14 | Compound Eyes | `compoundeyes` | `onSourceModifyAccuracy` | data/abilities.ts:668 |
| 15 | Insomnia | `insomnia` | `onSetStatus`, `onTryAddVolatile`, `onUpdate` | data/abilities.ts:2175<br>data/abilities.ts:2182<br>data/abilities.ts:2169 |
| 16 | Color Change | `colorchange` | `onAfterMoveSecondary` | data/abilities.ts:564 |
| 17 | Immunity | `immunity` | `onSetStatus`, `onUpdate` | data/abilities.ts:2103<br>data/abilities.ts:2097 |
| 18 | Flash Fire | `flashfire` | `condition.onEnd`, `condition.onModifyAtk`, `condition.onModifySpA`, `condition.onStart`, `onEnd`, `onTryHit` | data/abilities.ts:1374<br>data/abilities.ts:1361<br>data/abilities.ts:1368<br>data/abilities.ts:1357<br>data/abilities.ts:1352<br>data/abilities.ts:1343 |
| 19 | Shield Dust | `shielddust` | `onModifySecondaries` | data/abilities.ts:4230 |
| 20 | Own Tempo | `owntempo` | `onHit`, `onTryAddVolatile`, `onTryBoost`, `onUpdate` | data/abilities.ts:3154<br>data/abilities.ts:3151<br>data/abilities.ts:3159<br>data/abilities.ts:3145 |
| 21 | Suction Cups | `suctioncups` | `onDragOut` | data/abilities.ts:4704 |
| 22 | Intimidate | `intimidate` | `onStart` | data/abilities.ts:2194 |
| 23 | Shadow Tag | `shadowtag` | `onFoeMaybeTrapPokemon`, `onFoeTrapPokemon` | data/abilities.ts:4162<br>data/abilities.ts:4157 |
| 24 | Rough Skin | `roughskin` | `onDamagingHit` | data/abilities.ts:3940 |
| 25 | Wonder Guard | `wonderguard` | `onTryHit` | data/abilities.ts:5566 |
| 26 | Levitate | `levitate` | Aucun hook dans l'entrée JSON | À examiner dans sim/ |
| 27 | Effect Spore | `effectspore` | `onDamagingHit` | data/abilities.ts:1162 |
| 28 | Synchronize | `synchronize` | `onAfterSetStatus` | data/abilities.ts:4869 |
| 29 | Clear Body | `clearbody` | `onTryBoost` | data/abilities.ts:524 |
| 30 | Natural Cure | `naturalcure` | `onCheckShow`, `onSwitchOut` | data/abilities.ts:2812<br>data/abilities.ts:2875 |
| 31 | Lightning Rod | `lightningrod` | `onAnyRedirectTarget`, `onTryHit` | data/abilities.ts:2352<br>data/abilities.ts:2344 |
| 32 | Serene Grace | `serenegrace` | `onModifyMove` | data/abilities.ts:4130 |
| 33 | Swift Swim | `swiftswim` | `onModifySpe` | data/abilities.ts:4820 |
| 34 | Chlorophyll | `chlorophyll` | `onModifySpe` | data/abilities.ts:513 |
| 35 | Illuminate | `illuminate` | `onModifyMove`, `onTryBoost` | data/abilities.ts:2048<br>data/abilities.ts:2039 |
| 36 | Trace | `trace` | `onStart`, `onUpdate` | data/abilities.ts:5130<br>data/abilities.ts:5146 |
| 37 | Huge Power | `hugepower` | `onModifyAtk` | data/abilities.ts:1889 |
| 38 | Poison Point | `poisonpoint` | `onDamagingHit` | data/abilities.ts:3345 |
| 39 | Inner Focus | `innerfocus` | `onTryAddVolatile`, `onTryBoost` | data/abilities.ts:2154<br>data/abilities.ts:2157 |
| 40 | Magma Armor | `magmaarmor` | `onImmunity`, `onUpdate` | data/abilities.ts:2508<br>data/abilities.ts:2502 |
| 41 | Water Veil | `waterveil` | `onSetStatus`, `onUpdate` | data/abilities.ts:5447<br>data/abilities.ts:5441 |
| 42 | Magnet Pull | `magnetpull` | `onFoeMaybeTrapPokemon`, `onFoeTrapPokemon` | data/abilities.ts:2522<br>data/abilities.ts:2517 |
| 43 | Soundproof | `soundproof` | `onAllyTryHitSide`, `onTryHit` | data/abilities.ts:4443<br>data/abilities.ts:4437 |
| 44 | Rain Dish | `raindish` | `onWeather` | data/abilities.ts:3760 |
| 45 | Sand Stream | `sandstream` | `onStart` | data/abilities.ts:3998 |
| 46 | Pressure | `pressure` | `onDeductPP`, `onStart` | data/abilities.ts:3441<br>data/abilities.ts:3438 |
| 47 | Thick Fat | `thickfat` | `onSourceModifyAtk`, `onSourceModifySpA` | data/abilities.ts:5027<br>data/abilities.ts:5034 |
| 48 | Early Bird | `earlybird` | Aucun hook dans l'entrée JSON | À examiner dans sim/ |
| 49 | Flame Body | `flamebody` | `onDamagingHit` | data/abilities.ts:1318 |
| 50 | Run Away | `runaway` | Aucun hook dans l'entrée JSON | À examiner dans sim/ |
| 51 | Keen Eye | `keeneye` | `onModifyMove`, `onTryBoost` | data/abilities.ts:2270<br>data/abilities.ts:2261 |
| 52 | Hyper Cutter | `hypercutter` | `onTryBoost` | data/abilities.ts:1942 |
| 53 | Pickup | `pickup` | `onResidual` | data/abilities.ts:3265 |
| 54 | Truant | `truant` | `onBeforeMove`, `onStart` | data/abilities.ts:5200<br>data/abilities.ts:5193 |
| 55 | Hustle | `hustle` | `onModifyAtk`, `onSourceModifyAccuracy` | data/abilities.ts:1912<br>data/abilities.ts:1916 |
| 56 | Cute Charm | `cutecharm` | `onDamagingHit` | data/abilities.ts:799 |
| 57 | Plus | `plus` | `onModifySpA` | data/abilities.ts:3319 |
| 58 | Minus | `minus` | `onModifySpA` | data/abilities.ts:2645 |
| 59 | Forecast | `forecast` | `onStart`, `onWeatherChange` | data/abilities.ts:1473<br>data/abilities.ts:1476 |
| 60 | Sticky Hold | `stickyhold` | `onTakeItem` | data/abilities.ts:4633 |
| 61 | Shed Skin | `shedskin` | `onResidual` | data/abilities.ts:4190 |
| 62 | Guts | `guts` | `onModifyAtk` | data/abilities.ts:1773 |
| 63 | Marvel Scale | `marvelscale` | `onModifyDef` | data/abilities.ts:2536 |
| 64 | Liquid Ooze | `liquidooze` | `onSourceTryHeal` | data/abilities.ts:2403 |
| 65 | Overgrow | `overgrow` | `onModifyAtk`, `onModifySpA` | data/abilities.ts:3126<br>data/abilities.ts:3133 |
| 66 | Blaze | `blaze` | `onModifyAtk`, `onModifySpA` | data/abilities.ts:462<br>data/abilities.ts:469 |
| 67 | Torrent | `torrent` | `onModifyAtk`, `onModifySpA` | data/abilities.ts:5059<br>data/abilities.ts:5066 |
| 68 | Swarm | `swarm` | `onModifyAtk`, `onModifySpA` | data/abilities.ts:4779<br>data/abilities.ts:4786 |
| 69 | Rock Head | `rockhead` | `onDamage` | data/abilities.ts:3907 |
| 70 | Drought | `drought` | `onStart` | data/abilities.ts:1089 |
| 71 | Arena Trap | `arenatrap` | `onFoeMaybeTrapPokemon`, `onFoeTrapPokemon` | data/abilities.ts:203<br>data/abilities.ts:197 |
| 72 | Vital Spirit | `vitalspirit` | `onSetStatus`, `onTryAddVolatile`, `onUpdate` | data/abilities.ts:5333<br>data/abilities.ts:5340<br>data/abilities.ts:5327 |
| 73 | White Smoke | `whitesmoke` | `onTryBoost` | data/abilities.ts:5485 |
| 74 | Pure Power | `purepower` | `onModifyAtk` | data/abilities.ts:3610 |
| 75 | Shell Armor | `shellarmor` | Aucun hook dans l'entrée JSON | À examiner dans sim/ |
| 76 | Air Lock | `airlock` | `onEnd`, `onStart`, `onSwitchIn` | data/abilities.ts:100<br>data/abilities.ts:96<br>data/abilities.ts:91 |
| 77 | Tangled Feet | `tangledfeet` | `onModifyAccuracy` | data/abilities.ts:4903 |
| 78 | Motor Drive | `motordrive` | `onTryHit` | data/abilities.ts:2736 |
| 79 | Rivalry | `rivalry` | `onBasePower` | data/abilities.ts:3883 |
| 80 | Steadfast | `steadfast` | `onFlinch` | data/abilities.ts:4560 |
| 81 | Snow Cloak | `snowcloak` | `onImmunity`, `onModifyAccuracy` | data/abilities.ts:4371<br>data/abilities.ts:4375 |
| 82 | Gluttony | `gluttony` | `onDamage`, `onStart` | data/abilities.ts:1623<br>data/abilities.ts:1620 |
| 83 | Anger Point | `angerpoint` | `onHit` | data/abilities.ts:132 |
| 84 | Unburden | `unburden` | `condition.onModifySpe`, `onAfterUseItem`, `onEnd`, `onTakeItem` | data/abilities.ts:5258<br>data/abilities.ts:5247<br>data/abilities.ts:5254<br>data/abilities.ts:5251 |
| 85 | Heatproof | `heatproof` | `onDamage`, `onSourceModifyAtk`, `onSourceModifySpA` | data/abilities.ts:1849<br>data/abilities.ts:1836<br>data/abilities.ts:1843 |
| 86 | Simple | `simple` | `onChangeBoost` | data/abilities.ts:4285 |
| 87 | Dry Skin | `dryskin` | `onSourceBasePower`, `onTryHit`, `onWeather` | data/abilities.ts:1108<br>data/abilities.ts:1099<br>data/abilities.ts:1113 |
| 88 | Download | `download` | `onStart` | data/abilities.ts:1018 |
| 89 | Iron Fist | `ironfist` | `onBasePower` | data/abilities.ts:2238 |
| 90 | Poison Heal | `poisonheal` | `onDamage` | data/abilities.ts:3333 |
| 91 | Adaptability | `adaptability` | `onModifySTAB` | data/abilities.ts:44 |
| 92 | Skill Link | `skilllink` | `onModifyMove` | data/abilities.ts:4298 |
| 93 | Hydration | `hydration` | `onResidual` | data/abilities.ts:1929 |
| 94 | Solar Power | `solarpower` | `onModifySpA`, `onWeather` | data/abilities.ts:4398<br>data/abilities.ts:4403 |
| 95 | Quick Feet | `quickfeet` | `onModifySpe` | data/abilities.ts:3749 |
| 96 | Normalize | `normalize` | `onBasePower`, `onModifyType` | data/abilities.ts:3000<br>data/abilities.ts:2988 |
| 97 | Sniper | `sniper` | `onModifyDamage` | data/abilities.ts:4359 |
| 98 | Magic Guard | `magicguard` | `onDamage` | data/abilities.ts:2466 |
| 99 | No Guard | `noguard` | `onAnyAccuracy`, `onAnyInvulnerability` | data/abilities.ts:2975<br>data/abilities.ts:2972 |
| 100 | Stall | `stall` | Aucun hook dans l'entrée JSON | À examiner dans sim/ |
| 101 | Technician | `technician` | `onBasePower` | data/abilities.ts:4929 |
| 102 | Leaf Guard | `leafguard` | `onSetStatus`, `onTryAddVolatile` | data/abilities.ts:2292<br>data/abilities.ts:2300 |
| 103 | Klutz | `klutz` | `onStart` | data/abilities.ts:2283 |
| 104 | Mold Breaker | `moldbreaker` | `onModifyMove`, `onStart` | data/abilities.ts:2693<br>data/abilities.ts:2690 |
| 105 | Super Luck | `superluck` | `onModifyCritRatio` | data/abilities.ts:4714 |
| 106 | Aftermath | `aftermath` | `onDamagingHit` | data/abilities.ts:80 |
| 107 | Anticipation | `anticipation` | `onStart` | data/abilities.ts:175 |
| 108 | Forewarn | `forewarn` | `onStart` | data/abilities.ts:1506 |
| 109 | Unaware | `unaware` | `onAnyModifyBoost` | data/abilities.ts:5226 |
| 110 | Tinted Lens | `tintedlens` | `onModifyDamage` | data/abilities.ts:5046 |
| 111 | Filter | `filter` | `onSourceModifyDamage` | data/abilities.ts:1285 |
| 112 | Slow Start | `slowstart` | `onEnd`, `onModifyAtk`, `onModifySpe`, `onResidual`, `onStart` | data/abilities.ts:4338<br>data/abilities.ts:4328<br>data/abilities.ts:4333<br>data/abilities.ts:4318<br>data/abilities.ts:4312 |
| 113 | Scrappy | `scrappy` | `onModifyMove`, `onTryBoost` | data/abilities.ts:4081<br>data/abilities.ts:4088 |
| 114 | Storm Drain | `stormdrain` | `onAnyRedirectTarget`, `onTryHit` | data/abilities.ts:4655<br>data/abilities.ts:4647 |
| 115 | Ice Body | `icebody` | `onImmunity`, `onWeather` | data/abilities.ts:1962<br>data/abilities.ts:1957 |
| 116 | Solid Rock | `solidrock` | `onSourceModifyDamage` | data/abilities.ts:4415 |
| 117 | Snow Warning | `snowwarning` | `onStart` | data/abilities.ts:4388 |
| 118 | Honey Gather | `honeygather` | Aucun hook dans l'entrée JSON | À examiner dans sim/ |
| 119 | Frisk | `frisk` | `onStart` | data/abilities.ts:1547 |
| 120 | Reckless | `reckless` | `onBasePower` | data/abilities.ts:3801 |
| 121 | Multitype | `multitype` | Aucun hook dans l'entrée JSON | À examiner dans sim/ |
| 122 | Flower Gift | `flowergift` | `onAllyModifyAtk`, `onAllyModifySpD`, `onStart`, `onWeatherChange` | data/abilities.ts:1402<br>data/abilities.ts:1409<br>data/abilities.ts:1385<br>data/abilities.ts:1388 |
| 123 | Bad Dreams | `baddreams` | `onResidual` | data/abilities.ts:323 |
| 124 | Pickpocket | `pickpocket` | `onAfterMoveSecondary` | data/abilities.ts:3240 |
| 125 | Sheer Force | `sheerforce` | `onBasePower`, `onModifyMove` | data/abilities.ts:4214<br>data/abilities.ts:4203 |
| 126 | Contrary | `contrary` | `onChangeBoost` | data/abilities.ts:679 |
| 127 | Unnerve | `unnerve` | `onEnd`, `onFoeTryEatItem`, `onStart` | data/abilities.ts:5276<br>data/abilities.ts:5279<br>data/abilities.ts:5271 |
| 128 | Defiant | `defiant` | `onAfterEachBoost` | data/abilities.ts:902 |
| 129 | Defeatist | `defeatist` | `onModifyAtk`, `onModifySpA` | data/abilities.ts:885<br>data/abilities.ts:891 |
| 130 | Cursed Body | `cursedbody` | `onDamagingHit` | data/abilities.ts:785 |
| 131 | Healer | `healer` | `onResidual` | data/abilities.ts:1821 |
| 132 | Friend Guard | `friendguard` | `onAnyModifyDamage` | data/abilities.ts:1535 |
| 133 | Weak Armor | `weakarmor` | `onDamagingHit` | data/abilities.ts:5460 |
| 134 | Heavy Metal | `heavymetal` | `onModifyWeight` | data/abilities.ts:1861 |
| 135 | Light Metal | `lightmetal` | `onModifyWeight` | data/abilities.ts:2335 |
| 136 | Multiscale | `multiscale` | `onSourceModifyDamage` | data/abilities.ts:2761 |
| 137 | Toxic Boost | `toxicboost` | `onBasePower` | data/abilities.ts:5091 |
| 138 | Flare Boost | `flareboost` | `onBasePower` | data/abilities.ts:1332 |
| 139 | Harvest | `harvest` | `onResidual` | data/abilities.ts:1804 |
| 140 | Telepathy | `telepathy` | `onTryHit` | data/abilities.ts:4943 |
| 141 | Moody | `moody` | `onResidual` | data/abilities.ts:2704 |
| 142 | Overcoat | `overcoat` | `onImmunity`, `onTryHit` | data/abilities.ts:3109<br>data/abilities.ts:3113 |
| 143 | Poison Touch | `poisontouch` | `onSourceDamagingHit` | data/abilities.ts:3371 |
| 144 | Regenerator | `regenerator` | `onSwitchOut` | data/abilities.ts:3834 |
| 145 | Big Pecks | `bigpecks` | `onTryBoost` | data/abilities.ts:446 |
| 146 | Sand Rush | `sandrush` | `onImmunity`, `onModifySpe` | data/abilities.ts:3980<br>data/abilities.ts:3975 |
| 147 | Wonder Skin | `wonderskin` | `onModifyAccuracy` | data/abilities.ts:5586 |
| 148 | Analytic | `analytic` | `onBasePower` | data/abilities.ts:112 |
| 149 | Illusion | `illusion` | `onBeforeSwitchIn`, `onDamagingHit`, `onEnd`, `onFaint` | data/abilities.ts:2057<br>data/abilities.ts:2071<br>data/abilities.ts:2076<br>data/abilities.ts:2088 |
| 150 | Imposter | `imposter` | `onSwitchIn` | data/abilities.ts:2116 |
| 151 | Infiltrator | `infiltrator` | `onModifyMove` | data/abilities.ts:2132 |
| 152 | Mummy | `mummy` | `onDamagingHit` | data/abilities.ts:2780 |
| 153 | Moxie | `moxie` | `onSourceAfterFaint` | data/abilities.ts:2750 |
| 154 | Justified | `justified` | `onDamagingHit` | data/abilities.ts:2250 |
| 155 | Rattled | `rattled` | `onAfterBoost`, `onDamagingHit` | data/abilities.ts:3777<br>data/abilities.ts:3772 |
| 156 | Magic Bounce | `magicbounce` | `onAllyTryHitSide`, `onTryHit` | data/abilities.ts:2449<br>data/abilities.ts:2439 |
| 157 | Sap Sipper | `sapsipper` | `onAllyTryHitSide`, `onTryHit` | data/abilities.ts:4033<br>data/abilities.ts:4025 |
| 158 | Prankster | `prankster` | `onModifyPriority` | data/abilities.ts:3426 |
| 159 | Sand Force | `sandforce` | `onBasePower`, `onImmunity` | data/abilities.ts:3958<br>data/abilities.ts:3966 |
| 160 | Iron Barbs | `ironbarbs` | `onDamagingHit` | data/abilities.ts:2226 |
| 161 | Zen Mode | `zenmode` | `condition.onEnd`, `condition.onStart`, `onEnd`, `onResidual` | data/abilities.ts:5626<br>data/abilities.ts:5619<br>data/abilities.ts:5610<br>data/abilities.ts:5599 |
| 162 | Victory Star | `victorystar` | `onAnyModifyAccuracy` | data/abilities.ts:5316 |
| 163 | Turboblaze | `turboblaze` | `onModifyMove`, `onStart` | data/abilities.ts:5217<br>data/abilities.ts:5214 |
| 164 | Teravolt | `teravolt` | `onModifyMove`, `onStart` | data/abilities.ts:4993<br>data/abilities.ts:4990 |
| 165 | Aroma Veil | `aromaveil` | `onAllyTryAddVolatile` | data/abilities.ts:235 |
| 166 | Flower Veil | `flowerveil` | `onAllySetStatus`, `onAllyTryAddVolatile`, `onAllyTryBoost` | data/abilities.ts:1436<br>data/abilities.ts:1446<br>data/abilities.ts:1421 |
| 167 | Cheek Pouch | `cheekpouch` | `onEatItem` | data/abilities.ts:493 |
| 168 | Protean | `protean` | `onPrepareHit` | data/abilities.ts:3498 |
| 169 | Fur Coat | `furcoat` | `onModifyDef` | data/abilities.ts:1581 |
| 170 | Magician | `magician` | `onAfterMoveSecondarySelf` | data/abilities.ts:2478 |
| 171 | Bulletproof | `bulletproof` | `onTryHit` | data/abilities.ts:481 |
| 172 | Competitive | `competitive` | `onAfterEachBoost` | data/abilities.ts:646 |
| 173 | Strong Jaw | `strongjaw` | `onBasePower` | data/abilities.ts:4673 |
| 174 | Refrigerate | `refrigerate` | `onBasePower`, `onModifyType` | data/abilities.ts:3825<br>data/abilities.ts:3814 |
| 175 | Sweet Veil | `sweetveil` | `onAllySetStatus`, `onAllyTryAddVolatile` | data/abilities.ts:4798<br>data/abilities.ts:4806 |
| 176 | Stance Change | `stancechange` | `onModifyMove` | data/abilities.ts:4535 |
| 177 | Gale Wings | `galewings` | `onModifyPriority` | data/abilities.ts:1590 |
| 178 | Mega Launcher | `megalauncher` | `onBasePower` | data/abilities.ts:2548 |
| 179 | Grass Pelt | `grasspelt` | `onModifyDef` | data/abilities.ts:1700 |
| 180 | Symbiosis | `symbiosis` | `onAllyAfterUseItem` | data/abilities.ts:4849 |
| 181 | Tough Claws | `toughclaws` | `onBasePower` | data/abilities.ts:5079 |
| 182 | Pixilate | `pixilate` | `onBasePower`, `onModifyType` | data/abilities.ts:3309<br>data/abilities.ts:3298 |
| 183 | Gooey | `gooey` | `onDamagingHit` | data/abilities.ts:1644 |
| 184 | Aerilate | `aerilate` | `onBasePower`, `onModifyType` | data/abilities.ts:70<br>data/abilities.ts:59 |
| 185 | Parental Bond | `parentalbond` | `onPrepareHit`, `onSourceModifySecondaries` | data/abilities.ts:3171<br>data/abilities.ts:3178 |
| 186 | Dark Aura | `darkaura` | `onAnyBasePower`, `onStart` | data/abilities.ts:842<br>data/abilities.ts:837 |
| 187 | Fairy Aura | `fairyaura` | `onAnyBasePower`, `onStart` | data/abilities.ts:1273<br>data/abilities.ts:1268 |
| 188 | Aura Break | `aurabreak` | `onAnyTryPrimaryHit`, `onStart` | data/abilities.ts:301<br>data/abilities.ts:298 |
| 189 | Primordial Sea | `primordialsea` | `onAnySetWeather`, `onEnd`, `onStart` | data/abilities.ts:3454<br>data/abilities.ts:3458<br>data/abilities.ts:3451 |
| 190 | Desolate Land | `desolateland` | `onAnySetWeather`, `onEnd`, `onStart` | data/abilities.ts:950<br>data/abilities.ts:954<br>data/abilities.ts:947 |
| 191 | Delta Stream | `deltastream` | `onAnySetWeather`, `onEnd`, `onStart` | data/abilities.ts:926<br>data/abilities.ts:930<br>data/abilities.ts:923 |
| 192 | Stamina | `stamina` | `onDamagingHit` | data/abilities.ts:4525 |
| 193 | Wimp Out | `wimpout` | `onEmergencyExit` | data/abilities.ts:5505 |
| 194 | Emergency Exit | `emergencyexit` | `onEmergencyExit` | data/abilities.ts:1251 |
| 195 | Water Compaction | `watercompaction` | `onDamagingHit` | data/abilities.ts:5430 |
| 196 | Merciless | `merciless` | `onModifyCritRatio` | data/abilities.ts:2573 |
| 197 | Shields Down | `shieldsdown` | `onResidual`, `onSetStatus`, `onStart`, `onTryAddVolatile` | data/abilities.ts:4254<br>data/abilities.ts:4266<br>data/abilities.ts:4241<br>data/abilities.ts:4273 |
| 198 | Stakeout | `stakeout` | `onModifyAtk`, `onModifySpA` | data/abilities.ts:4488<br>data/abilities.ts:4495 |
| 199 | Water Bubble | `waterbubble` | `onModifyAtk`, `onModifySpA`, `onSetStatus`, `onSourceModifyAtk`, `onSourceModifySpA`, `onUpdate` | data/abilities.ts:5401<br>data/abilities.ts:5406<br>data/abilities.ts:5417<br>data/abilities.ts:5390<br>data/abilities.ts:5396<br>data/abilities.ts:5411 |
| 200 | Steelworker | `steelworker` | `onModifyAtk`, `onModifySpA` | data/abilities.ts:4581<br>data/abilities.ts:4588 |
| 201 | Berserk | `berserk` | `onAfterMoveSecondary`, `onDamage`, `onTryEatItem` | data/abilities.ts:430<br>data/abilities.ts:415<br>data/abilities.ts:421 |
| 202 | Slush Rush | `slushrush` | `onModifySpe` | data/abilities.ts:4348 |
| 203 | Long Reach | `longreach` | `onModifyMove` | data/abilities.ts:2429 |
| 204 | Liquid Voice | `liquidvoice` | `onModifyType` | data/abilities.ts:2418 |
| 205 | Triage | `triage` | `onModifyPriority` | data/abilities.ts:5184 |
| 206 | Galvanize | `galvanize` | `onBasePower`, `onModifyType` | data/abilities.ts:1611<br>data/abilities.ts:1600 |
| 207 | Surge Surfer | `surgesurfer` | `onModifySpe` | data/abilities.ts:4767 |
| 208 | Schooling | `schooling` | `onResidual`, `onStart` | data/abilities.ts:4059<br>data/abilities.ts:4046 |
| 209 | Disguise | `disguise` | `onCriticalHit`, `onDamage`, `onEffectiveness`, `onUpdate` | data/abilities.ts:979<br>data/abilities.ts:972<br>data/abilities.ts:990<br>data/abilities.ts:1002 |
| 210 | Battle Bond | `battlebond` | `onModifyMove`, `onSourceAfterFaint` | data/abilities.ts:373<br>data/abilities.ts:363 |
| 211 | Power Construct | `powerconstruct` | `onResidual` | data/abilities.ts:3387 |
| 212 | Corrosion | `corrosion` | Aucun hook dans l'entrée JSON | À examiner dans sim/ |
| 213 | Comatose | `comatose` | `onSetStatus`, `onStart` | data/abilities.ts:592<br>data/abilities.ts:589 |
| 214 | Queenly Majesty | `queenlymajesty` | `onFoeTryMove` | data/abilities.ts:3717 |
| 215 | Innards Out | `innardsout` | `onDamagingHit` | data/abilities.ts:2142 |
| 216 | Dancer | `dancer` | Aucun hook dans l'entrée JSON | À examiner dans sim/ |
| 217 | Battery | `battery` | `onAllyBasePower` | data/abilities.ts:344 |
| 218 | Fluffy | `fluffy` | `onSourceModifyDamage` | data/abilities.ts:1460 |
| 219 | Dazzling | `dazzling` | `onFoeTryMove` | data/abilities.ts:865 |
| 220 | Soul-Heart | `soulheart` | `onAnyFaint` | data/abilities.ts:4428 |
| 221 | Tangling Hair | `tanglinghair` | `onDamagingHit` | data/abilities.ts:4916 |
| 222 | Receiver | `receiver` | `onAllyFaint` | data/abilities.ts:3788 |
| 223 | Power of Alchemy | `powerofalchemy` | `onAllyFaint` | data/abilities.ts:3401 |
| 224 | Beast Boost | `beastboost` | `onSourceAfterFaint` | data/abilities.ts:403 |
| 225 | RKS System | `rkssystem` | Aucun hook dans l'entrée JSON | À examiner dans sim/ |
| 226 | Electric Surge | `electricsurge` | `onStart` | data/abilities.ts:1180 |
| 227 | Psychic Surge | `psychicsurge` | `onStart` | data/abilities.ts:3581 |
| 228 | Misty Surge | `mistysurge` | `onStart` | data/abilities.ts:2681 |
| 229 | Grassy Surge | `grassysurge` | `onStart` | data/abilities.ts:1709 |
| 230 | Full Metal Body | `fullmetalbody` | `onTryBoost` | data/abilities.ts:1560 |
| 231 | Shadow Shield | `shadowshield` | `onSourceModifyDamage` | data/abilities.ts:4145 |
| 232 | Prism Armor | `prismarmor` | `onSourceModifyDamage` | data/abilities.ts:3475 |
| 233 | Neuroforce | `neuroforce` | `onModifyDamage` | data/abilities.ts:2895 |
| 234 | Intrepid Sword | `intrepidsword` | `onStart` | data/abilities.ts:2214 |
| 235 | Dauntless Shield | `dauntlessshield` | `onStart` | data/abilities.ts:854 |
| 236 | Libero | `libero` | `onPrepareHit` | data/abilities.ts:2319 |
| 237 | Ball Fetch | `ballfetch` | Aucun hook dans l'entrée JSON | À examiner dans sim/ |
| 238 | Cotton Down | `cottondown` | `onDamagingHit` | data/abilities.ts:726 |
| 239 | Propeller Tail | `propellertail` | `onModifyMove` | data/abilities.ts:3488 |
| 240 | Mirror Armor | `mirrorarmor` | `onTryBoost` | data/abilities.ts:2658 |
| 241 | Gulp Missile | `gulpmissile` | `onDamagingHit`, `onSourceTryPrimaryHit` | data/abilities.ts:1747<br>data/abilities.ts:1760 |
| 242 | Stalwart | `stalwart` | `onModifyMove` | data/abilities.ts:4515 |
| 243 | Steam Engine | `steamengine` | `onDamagingHit` | data/abilities.ts:4569 |
| 244 | Punk Rock | `punkrock` | `onBasePower`, `onSourceModifyDamage` | data/abilities.ts:3591<br>data/abilities.ts:3597 |
| 245 | Sand Spit | `sandspit` | `onDamagingHit` | data/abilities.ts:3989 |
| 246 | Ice Scales | `icescales` | `onSourceModifyDamage` | data/abilities.ts:2028 |
| 247 | Ripen | `ripen` | `onChangeBoost`, `onEatItem`, `onSourceModifyDamage`, `onTryEatItem`, `onTryHeal` | data/abilities.ts:3850<br>data/abilities.ts:3869<br>data/abilities.ts:3859<br>data/abilities.ts:3866<br>data/abilities.ts:3843 |
| 248 | Ice Face | `iceface` | `onCriticalHit`, `onDamage`, `onEffectiveness`, `onStart`, `onUpdate`, `onWeatherChange` | data/abilities.ts:1987<br>data/abilities.ts:1980<br>data/abilities.ts:1994<br>data/abilities.ts:1972<br>data/abilities.ts:2004<br>data/abilities.ts:2009 |
| 249 | Power Spot | `powerspot` | `onAllyBasePower` | data/abilities.ts:3414 |
| 250 | Mimicry | `mimicry` | `onStart`, `onTerrainChange` | data/abilities.ts:2583<br>data/abilities.ts:2586 |
| 251 | Screen Cleaner | `screencleaner` | `onStart` | data/abilities.ts:4100 |
| 252 | Steely Spirit | `steelyspirit` | `onAllyBasePower` | data/abilities.ts:4601 |
| 253 | Perish Body | `perishbody` | `onDamagingHit` | data/abilities.ts:3228 |
| 254 | Wandering Spirit | `wanderingspirit` | `onDamagingHit` | data/abilities.ts:5366 |
| 255 | Gorilla Tactics | `gorillatactics` | `onBeforeMove`, `onDisableMove`, `onEnd`, `onModifyAtk`, `onModifyMove`, `onStart` | data/abilities.ts:1659<br>data/abilities.ts:1681<br>data/abilities.ts:1690<br>data/abilities.ts:1675<br>data/abilities.ts:1670<br>data/abilities.ts:1656 |
| 256 | Neutralizing Gas | `neutralizinggas` | `onEnd`, `onSwitchIn` | data/abilities.ts:2933<br>data/abilities.ts:2908 |
| 257 | Pastel Veil | `pastelveil` | `onAllySetStatus`, `onAnySwitchIn`, `onSetStatus`, `onStart`, `onUpdate` | data/abilities.ts:3214<br>data/abilities.ts:3204<br>data/abilities.ts:3207<br>data/abilities.ts:3190<br>data/abilities.ts:3198 |
| 258 | Hunger Switch | `hungerswitch` | `onResidual` | data/abilities.ts:1899 |
| 259 | Quick Draw | `quickdraw` | `onFractionalPriority` | data/abilities.ts:3737 |
| 260 | Unseen Fist | `unseenfist` | `onModifyMove` | data/abilities.ts:5288 |
| 261 | Curious Medicine | `curiousmedicine` | `onStart` | data/abilities.ts:773 |
| 262 | Transistor | `transistor` | `onModifyAtk`, `onModifySpA` | data/abilities.ts:5165<br>data/abilities.ts:5172 |
| 263 | Dragon's Maw | `dragonsmaw` | `onModifyAtk`, `onModifySpA` | data/abilities.ts:1060<br>data/abilities.ts:1067 |
| 264 | Chilling Neigh | `chillingneigh` | `onSourceAfterFaint` | data/abilities.ts:502 |
| 265 | Grim Neigh | `grimneigh` | `onSourceAfterFaint` | data/abilities.ts:1718 |
| 266 | As One (Glastrier) | `asoneglastrier` | `onEnd`, `onFoeTryEatItem`, `onSourceAfterFaint`, `onStart` | data/abilities.ts:257<br>data/abilities.ts:260<br>data/abilities.ts:263<br>data/abilities.ts:251 |
| 267 | As One (Spectrier) | `asonespectrier` | `onEnd`, `onFoeTryEatItem`, `onSourceAfterFaint`, `onStart` | data/abilities.ts:281<br>data/abilities.ts:284<br>data/abilities.ts:287<br>data/abilities.ts:275 |
| 268 | Lingering Aroma | `lingeringaroma` | `onDamagingHit` | data/abilities.ts:2388 |
| 269 | Seed Sower | `seedsower` | `onDamagingHit` | data/abilities.ts:4120 |
| 270 | Thermal Exchange | `thermalexchange` | `onDamagingHit`, `onSetStatus`, `onUpdate` | data/abilities.ts:5002<br>data/abilities.ts:5013<br>data/abilities.ts:5007 |
| 271 | Anger Shell | `angershell` | `onAfterMoveSecondary`, `onDamage`, `onTryEatItem` | data/abilities.ts:159<br>data/abilities.ts:144<br>data/abilities.ts:150 |
| 272 | Purifying Salt | `purifyingsalt` | `onSetStatus`, `onSourceModifyAtk`, `onSourceModifySpA`, `onTryAddVolatile` | data/abilities.ts:3619<br>data/abilities.ts:3632<br>data/abilities.ts:3639<br>data/abilities.ts:3625 |
| 273 | Well-Baked Body | `wellbakedbody` | `onTryHit` | data/abilities.ts:5471 |
| 274 | Wind Rider | `windrider` | `onSideConditionStart`, `onStart`, `onTryHit` | data/abilities.ts:5553<br>data/abilities.ts:5540<br>data/abilities.ts:5545 |
| 275 | Guard Dog | `guarddog` | `onDragOut`, `onTryBoost` | data/abilities.ts:1730<br>data/abilities.ts:1735 |
| 276 | Rocky Payload | `rockypayload` | `onModifyAtk`, `onModifySpA` | data/abilities.ts:3920<br>data/abilities.ts:3927 |
| 277 | Wind Power | `windpower` | `onDamagingHit`, `onSideConditionStart` | data/abilities.ts:5523<br>data/abilities.ts:5528 |
| 278 | Zero to Hero | `zerotohero` | `onSwitchIn`, `onSwitchOut` | data/abilities.ts:5645<br>data/abilities.ts:5638 |
| 279 | Commander | `commander` | `onAnySwitchIn`, `onStart`, `onUpdate` | data/abilities.ts:606<br>data/abilities.ts:609<br>data/abilities.ts:612 |
| 280 | Electromorphosis | `electromorphosis` | `onDamagingHit` | data/abilities.ts:1190 |
| 281 | Protosynthesis | `protosynthesis` | `condition.onEnd`, `condition.onModifyAtk`, `condition.onModifyDef`, `condition.onModifySpA`, `condition.onModifySpD`, `condition.onModifySpe`, `condition.onStart`, `onEnd`, `onStart`, `onWeatherChange` | data/abilities.ts:3571<br>data/abilities.ts:3543<br>data/abilities.ts:3549<br>data/abilities.ts:3555<br>data/abilities.ts:3561<br>data/abilities.ts:3566<br>data/abilities.ts:3532<br>data/abilities.ts:3526<br>data/abilities.ts:3515<br>data/abilities.ts:3518 |
| 282 | Quark Drive | `quarkdrive` | `condition.onEnd`, `condition.onModifyAtk`, `condition.onModifyDef`, `condition.onModifySpA`, `condition.onModifySpD`, `condition.onModifySpe`, `condition.onStart`, `onEnd`, `onStart`, `onTerrainChange` | data/abilities.ts:3707<br>data/abilities.ts:3679<br>data/abilities.ts:3685<br>data/abilities.ts:3691<br>data/abilities.ts:3697<br>data/abilities.ts:3702<br>data/abilities.ts:3668<br>data/abilities.ts:3662<br>data/abilities.ts:3652<br>data/abilities.ts:3655 |
| 283 | Good as Gold | `goodasgold` | `onTryHit` | data/abilities.ts:1632 |
| 284 | Beads of Ruin | `beadsofruin` | `onAnyModifySpD`, `onStart` | data/abilities.ts:389<br>data/abilities.ts:385 |
| 284 | Tablets of Ruin | `tabletsofruin` | `onAnyModifyAtk`, `onStart` | data/abilities.ts:4888<br>data/abilities.ts:4884 |
| 284 | Vessel of Ruin | `vesselofruin` | `onAnyModifySpA`, `onStart` | data/abilities.ts:5301<br>data/abilities.ts:5297 |
| 285 | Sword of Ruin | `swordofruin` | `onAnyModifyDef`, `onStart` | data/abilities.ts:4835<br>data/abilities.ts:4831 |
| 288 | Orichalcum Pulse | `orichalcumpulse` | `onModifyAtk`, `onStart` | data/abilities.ts:3097<br>data/abilities.ts:3089 |
| 289 | Hadron Engine | `hadronengine` | `onModifySpA`, `onStart` | data/abilities.ts:1790<br>data/abilities.ts:1784 |
| 290 | Opportunist | `opportunist` | `onAnyAfterMega`, `onAnyAfterMove`, `onAnyAfterTerastallization`, `onAnySwitchIn`, `onEnd`, `onFoeAfterBoost`, `onResidual` | data/abilities.ts:3059<br>data/abilities.ts:3069<br>data/abilities.ts:3064<br>data/abilities.ts:3054<br>data/abilities.ts:3080<br>data/abilities.ts:3042<br>data/abilities.ts:3075 |
| 291 | Cud Chew | `cudchew` | `onEatItem`, `onResidual` | data/abilities.ts:743<br>data/abilities.ts:753 |
| 292 | Sharpness | `sharpness` | `onBasePower` | data/abilities.ts:4176 |
| 293 | Supreme Overlord | `supremeoverlord` | `onBasePower`, `onEnd`, `onStart` | data/abilities.ts:4754<br>data/abilities.ts:4749<br>data/abilities.ts:4741 |
| 294 | Costar | `costar` | `onStart` | data/abilities.ts:700 |
| 295 | Toxic Debris | `toxicdebris` | `onDamagingHit` | data/abilities.ts:5116 |
| 296 | Armor Tail | `armortail` | `onFoeTryMove` | data/abilities.ts:216 |
| 297 | Earth Eater | `eartheater` | `onTryHit` | data/abilities.ts:1134 |
| 298 | Mycelium Might | `myceliummight` | `onFractionalPriority`, `onModifyMove` | data/abilities.ts:2796<br>data/abilities.ts:2801 |
| 299 | Hospitality | `hospitality` | `onStart` | data/abilities.ts:1877 |
| 300 | Mind's Eye | `mindseye` | `onModifyMove`, `onTryBoost` | data/abilities.ts:2630<br>data/abilities.ts:2620 |
| 301 | Embody Aspect (Teal) | `embodyaspectteal` | `onStart` | data/abilities.ts:1225 |
| 302 | Embody Aspect (Wellspring) | `embodyaspectwellspring` | `onStart` | data/abilities.ts:1238 |
| 303 | Embody Aspect (Hearthflame) | `embodyaspecthearthflame` | `onStart` | data/abilities.ts:1212 |
| 304 | Embody Aspect (Cornerstone) | `embodyaspectcornerstone` | `onStart` | data/abilities.ts:1199 |
| 305 | Toxic Chain | `toxicchain` | `onSourceDamagingHit` | data/abilities.ts:5102 |
| 306 | Supersweet Syrup | `supersweetsyrup` | `onStart` | data/abilities.ts:4723 |
| 307 | Tera Shift | `terashift` | `onSwitchIn` | data/abilities.ts:4977 |
| 308 | Tera Shell | `terashell` | Aucun hook dans l'entrée JSON | À examiner dans sim/ |
| 309 | Teraform Zero | `teraformzero` | `onAfterTerastallization` | data/abilities.ts:4955 |
| 310 | Poison Puppeteer | `poisonpuppeteer` | `onAnyAfterSetStatus` | data/abilities.ts:3358 |

## 9. Référence des hooks par fréquence

Nombre d'entrées de capacité qui déclarent chaque hook (une capacité peut en déclarer plusieurs) :

| Hook | Capacités |
|---|---:|
| `onStart` | 64 |
| `onDamagingHit` | 31 |
| `onModifyMove` | 20 |
| `onTryHit` | 20 |
| `onBasePower` | 20 |
| `onEnd` | 19 |
| `onModifyAtk` | 18 |
| `onResidual` | 16 |
| `onUpdate` | 15 |
| `onModifySpA` | 15 |
| `onTryBoost` | 14 |
| `onSetStatus` | 12 |
| `onDamage` | 10 |
| `onSourceModifyDamage` | 9 |
| `onImmunity` | 8 |
| `onTryAddVolatile` | 7 |
| `onModifySpe` | 7 |
| `onSourceAfterFaint` | 7 |
| `onSwitchIn` | 6 |
| `onModifyType` | 6 |
| `onModifyAccuracy` | 4 |
| `onAfterMoveSecondary` | 4 |
| `condition.onEnd` | 4 |
| `condition.onStart` | 4 |
| `onWeather` | 4 |
| `onSourceModifyAtk` | 4 |
| `onSourceModifySpA` | 4 |
| `onWeatherChange` | 4 |
| `condition.onModifyAtk` | 3 |
| `condition.onModifySpA` | 3 |
| `onFoeMaybeTrapPokemon` | 3 |
| `onFoeTrapPokemon` | 3 |
| `onSwitchOut` | 3 |
| `onAllyTryHitSide` | 3 |
| `onModifyDef` | 3 |
| `condition.onModifySpe` | 3 |
| `onChangeBoost` | 3 |
| `onModifyDamage` | 3 |
| `onFoeTryEatItem` | 3 |
| `onModifyPriority` | 3 |
| `onAllyTryAddVolatile` | 3 |
| `onAllySetStatus` | 3 |
| `onEatItem` | 3 |
| `onPrepareHit` | 3 |
| `onAnySetWeather` | 3 |
| `onTryEatItem` | 3 |
| `onFoeTryMove` | 3 |
| `onAllyBasePower` | 3 |
| `onAnySwitchIn` | 3 |
| `onSourceModifyAccuracy` | 2 |
| `onHit` | 2 |
| `onDragOut` | 2 |
| `onAnyRedirectTarget` | 2 |
| `onBeforeMove` | 2 |
| `onTakeItem` | 2 |
| `onModifyCritRatio` | 2 |
| `onAfterEachBoost` | 2 |
| `onModifyWeight` | 2 |
| `onSourceDamagingHit` | 2 |
| `onAnyBasePower` | 2 |
| `onEmergencyExit` | 2 |
| `onCriticalHit` | 2 |
| `onEffectiveness` | 2 |
| `onAllyFaint` | 2 |
| `onTerrainChange` | 2 |
| `onFractionalPriority` | 2 |
| `onSideConditionStart` | 2 |
| `condition.onModifyDef` | 2 |
| `condition.onModifySpD` | 2 |
| `onAnyDamage` | 1 |
| `onAnyTryMove` | 1 |
| `onModifySecondaries` | 1 |
| `onAfterSetStatus` | 1 |
| `onCheckShow` | 1 |
| `onDeductPP` | 1 |
| `onSourceTryHeal` | 1 |
| `onFlinch` | 1 |
| `onAfterUseItem` | 1 |
| `onSourceBasePower` | 1 |
| `onModifySTAB` | 1 |
| `onAnyAccuracy` | 1 |
| `onAnyInvulnerability` | 1 |
| `onAnyModifyBoost` | 1 |
| `onAllyModifyAtk` | 1 |
| `onAllyModifySpD` | 1 |
| `onAnyModifyDamage` | 1 |
| `onBeforeSwitchIn` | 1 |
| `onFaint` | 1 |
| `onAfterBoost` | 1 |
| `onAnyModifyAccuracy` | 1 |
| `onAllyTryBoost` | 1 |
| `onAfterMoveSecondarySelf` | 1 |
| `onAllyAfterUseItem` | 1 |
| `onSourceModifySecondaries` | 1 |
| `onAnyTryPrimaryHit` | 1 |
| `onAnyFaint` | 1 |
| `onSourceTryPrimaryHit` | 1 |
| `onTryHeal` | 1 |
| `onDisableMove` | 1 |
| `onAnyModifySpD` | 1 |
| `onAnyModifyAtk` | 1 |
| `onAnyModifySpA` | 1 |
| `onAnyModifyDef` | 1 |
| `onAnyAfterMega` | 1 |
| `onAnyAfterMove` | 1 |
| `onAnyAfterTerastallization` | 1 |
| `onFoeAfterBoost` | 1 |
| `onAfterTerastallization` | 1 |
| `onAnyAfterSetStatus` | 1 |

