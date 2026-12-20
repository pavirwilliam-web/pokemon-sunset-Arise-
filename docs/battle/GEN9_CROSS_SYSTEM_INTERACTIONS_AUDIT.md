# Audit fonctionnel — interactions croisées du combat Gen 9

Date : 20 décembre 2026

## 1. Objet et périmètre

Ce document établit une carte des interactions entre les quatre familles de données du combat :

- attaques ;
- capacités ;
- objets tenus ;
- conditions de combat (statuts, effets volatils, météo, terrains et effets de champ).

Il complète les spécifications individuelles déjà publiées. Il ne cherche pas à recopier les 799 callbacks un par un : il identifie les points de jonction communs, donne des exemples vérifiables et précise les dépendances à préserver lors d'une future implémentation.

Référence : snapshot Pokémon Showdown épinglé au commit fffbaec21d70695badea6bdf6b6c2d2747c56954. Les règles retenues restent le périmètre Gen9 choisi pour Sunset Arise ; les clauses et formats compétitifs ne sont pas automatiquement des règles d'aventure.

## 2. Base mesurée

Le fichier data/battle/gen9_behavior_source_map.json a été relu depuis le dépôt. Il recense les callbacks de données et leurs correspondances textuelles dans les sources TypeScript.

| Famille | Entrées possédant des hooks | Types de hooks distincts dans la famille |
|---|---:|---:|
| Attaques | 284 | 79 |
| Capacités | 297 | 109 |
| Objets | 162 | 56 |
| Conditions | 34 | 35 |

Sur l'union des quatre familles, l'audit recense **200 noms de hooks distincts**. **57** apparaissent dans au moins deux familles. Certains hooks sont présents dans les quatre familles, notamment onBasePower, onModifyMove, onDisableMove et onEffectiveness.

Ces chiffres mesurent les noms de points d'entrée déclarés dans les données. Ils ne mesurent ni le nombre de combinaisons possibles en combat, ni la couverture de tous les comportements codés directement dans sim/.

## 3. Principe central : un événement, plusieurs participants

Un même événement de combat peut recevoir des contributions de plusieurs sources :

- l'attaque utilisée peut modifier sa propre puissance, son type, sa cible ou sa priorité ;
- la capacité de l'attaquant peut modifier l'attaque ou ses dégâts ;
- la capacité de la cible peut bloquer, absorber, réduire ou transformer l'effet ;
- l'objet de l'attaquant ou de la cible peut intervenir sur la puissance, les dégâts, les statistiques ou les conséquences ;
- une condition active (statut, météo, terrain, protection, effet volatile) peut modifier le même événement.

Le nom d'un hook commun ne signifie pas que tous ses callbacks font la même chose. Il désigne un point d'intervention partagé. Le résultat dépend du contexte, de la priorité des handlers, des filtres de cible, des valeurs retournées et de l'ordre de résolution.

## 4. Carte des principaux points de jonction

| Point d'intervention | Familles qui le déclarent | Rôle transversal |
|---|---|---|
| onBasePower | Attaques, capacités, objets, conditions | Modifier la puissance effective avant les dégâts |
| onModifyMove | Attaques, capacités, objets, conditions | Transformer propriétés, cible ou comportement de l'attaque |
| onTryHit | Attaques, capacités, objets | Autoriser, bloquer ou modifier l'impact sur une cible |
| onDamagingHit | Capacités, objets, conditions | Réagir après avoir subi des dégâts |
| onResidual | Capacités, objets, conditions | Effets périodiques de fin de tour |
| onModifySpe | Capacités, objets, conditions | Modifier la Vitesse effective |
| onSourceModifyDamage | Capacités, objets, conditions | Modifier les dégâts du point de vue de la source |
| onImmunity | Capacités, objets, conditions | Ajouter ou retirer des immunités |
| onTryAddVolatile | Capacités, conditions | Autoriser ou empêcher l'ajout d'un effet volatile |
| onTerrainChange | Capacités, objets | Réagir à l'installation, au remplacement ou à la suppression d'un terrain |
| onModifyType | Attaques, capacités | Modifier le type final d'une attaque |
| onModifyPriority | Attaques, capacités | Modifier la priorité avant l'ordre d'action |

Le catalogue complet contient d'autres jonctions, dont onModifyAtk, onModifyDef, onModifySpA, onModifySpD, onModifyAccuracy, onTryBoost, onTryHeal, onTakeItem, onTryEatItem, onAfterMoveSecondary et onWeather.

## 5. Interactions représentatives vérifiées

### 5.1 Puissance d'une attaque : attaque + capacité + objet + condition

Le point onBasePower est déclaré dans les quatre familles.

Exemples repérés dans les données :

- Attaques : Solarbeam, Facade, Brine, Venoshock et Expanding Force possèdent des règles de puissance conditionnelles.
- Capacités : Technician, Iron Fist, Rivalry, Reckless, Sheer Force, Strong Jaw et Sand Force modifient la puissance dans des contextes différents.
- Objets : Choice Band, Life Orb et les objets de renforcement d'un type interviennent dans le calcul des dégâts ou de la puissance selon leur callback.
- Conditions : Gem et Rollout Storage sont également reliés à des callbacks de puissance.

Conséquence : il faut conserver les étapes séparées entre puissance de base, puissance conditionnelle propre à l'attaque, événement BasePower, calcul des statistiques et modificateurs de dégâts. Additionner tous les bonus dans une seule formule simplifiée serait incorrect.

### 5.2 Modification de l'attaque avant son impact

onModifyMove est déclaré dans les quatre familles.

Exemples :
- Attaques : Weather Ball adapte son type selon la météo ; les attaques Pledge possèdent des interactions conditionnelles ; Blizzard et Thunder ont des propriétés particulières.
- Capacités : Normalize, Refrigerate, Pixilate, Aerilate, Liquid Voice et Galvanize transforment le type d'attaques dans des conditions définies ; Mold Breaker et ses équivalents interviennent dans les règles d'interaction avec les capacités adverses.
- Objets : Choice Band, Choice Scarf et Choice Specs participent aux contraintes ou modifications liées au choix d'attaque ; King's Rock, Razor Fang, Punching Glove et Loaded Dice ont des effets associés aux attaques.
- Conditions : le gel (frz) possède notamment des callbacks liés aux actions et à la modification d'attaque.

Conséquence : le type, la cible, la priorité, les propriétés et les restrictions de l'attaque doivent être stabilisés au bon moment avant les contrôles d'impact.

### 5.3 Blocage, absorption et immunités : attaque + capacité + objet + condition

onTryHit est partagé par les attaques, capacités et objets ; onImmunity relie capacités, objets et conditions.

Exemples de capacités défensives : Volt Absorb, Water Absorb, Flash Fire, Wonder Guard, Lightning Rod, Storm Drain, Soundproof, Sturdy et Telepathy. Safety Goggles intervient également dans les contrôles de réception d'effets.

Conséquence : une attaque ne doit pas infliger ses dégâts avant que les contrôles d'invulnérabilité, de blocage, de type, d'immunité spéciale et de précision aient été résolus dans leur ordre prévu. Une immunité n'est pas nécessairement un simple multiplicateur de dégâts nul : elle peut déclencher un soin, une hausse de statistique ou un autre effet.

### 5.4 Réactions après dégâts : capacité + objet + condition

onDamagingHit est déclaré par les capacités, objets et conditions.

Exemples :
- Capacités : Static, Rough Skin, Effect Spore, Poison Point, Flame Body, Aftermath, Cursed Body et Weak Armor.
- Objets : Rocky Helmet, Jaboca Berry, Rowap Berry, Weakness Policy, Absorb Bulb et Cell Battery.
- Conditions : certains états comme le gel ont également des callbacks dans cette famille.

Conséquence : le système doit distinguer dégâts réellement reçus, dégâts absorbés ou bloqués, dégâts de substitution et déclencheurs « après coup ». Une simple réaction générique après toute tentative d'attaque provoquerait de faux déclenchements.

### 5.5 Effets périodiques : capacité + objet + condition

onResidual est partagé par ces trois familles.

Exemples :
- Capacités : Speed Boost, Shed Skin, Hydration, Slow Start, Bad Dreams, Harvest et Moody.
- Objets : Leftovers, Black Sludge, Toxic Orb, Flame Orb, Sticky Barb et White Herb.
- Conditions : brûlure, poison, toxique, piégeage partiel et effets temporaires disposent de traitements périodiques.

Conséquence : le traitement de fin de tour doit suivre l'ordre d'événements du simulateur, tenir compte des changements de Pokémon et éviter de traiter tous les effets périodiques comme une seule catégorie indifférenciée.

### 5.6 Terrain : capacité + objet + attaques + conditions

onTerrainChange est déclaré par Mimicry, Quark Drive et les quatre graines de terrain. Les attaques de terrain, Terrain Pulse, Rising Voltage, Grassy Glide et Expanding Force ont par ailleurs des règles propres.

Conséquence : l'installation, le remplacement et la suppression d'un terrain doivent diffuser un événement partagé. Les effets liés au terrain ne sont pas tous des effets de fin de tour et ne doivent pas être confondus avec la météo.

### 5.7 Statistiques : capacité + objet + condition

onModifySpe est déclaré dans les capacités, objets et conditions.

Exemples :
- Capacités : Swift Swim, Chlorophyll, Quick Feet, Sand Rush, Slush Rush et Surge Surfer.
- Objets : Choice Scarf, Iron Ball et les objets de puissance.
- Conditions : la paralysie intervient sur la Vitesse.

Conséquence : la Vitesse finale doit être calculée en fonction de l'état de combat au moment où elle est demandée. Il ne faut pas figer la Vitesse une fois pour toutes au début du combat.

## 6. Chaînes de résolution à préserver

Ces chaînes sont une synthèse fonctionnelle des systèmes documentés ; elles ne constituent pas un nouvel ordre universel remplaçant les priorités propres à chaque événement.

### 6.1 Attaque offensive

1. Choix de l'attaque et sélection initiale de la cible.
2. Modifications de l'attaque : type, puissance conditionnelle, cible, priorité et propriétés.
3. Contrôles avant mouvement et avant impact : restrictions, capacités, conditions et protections.
4. Contrôles d'invulnérabilité, de blocage, d'immunité et de précision.
5. Calcul de puissance, statistiques, dégâts et modificateurs.
6. Application des dégâts et traitement des substitutions ou effets spéciaux.
7. Réactions de la cible, de la source, des objets et des capacités après impact.
8. Effets secondaires, changements de statut/statistiques et effets de fin de tour.

### 6.2 Application d'un statut ou effet volatile

1. Déterminer la source et la cible.
2. Vérifier les restrictions propres à l'effet et à l'attaque.
3. Vérifier les protections de terrain, capacités, objets et immunités.
4. Tenter d'appliquer l'effet.
5. Déclencher les réactions après application, si l'effet a réellement été posé.
6. Résoudre ensuite sa durée, ses compteurs et ses effets périodiques.

### 6.3 Changement de terrain ou météo

1. Identifier l'effet qui demande le changement.
2. Vérifier si le changement est autorisé.
3. Terminer l'ancien effet si un remplacement a lieu.
4. Installer le nouvel effet et calculer sa durée.
5. Déclencher les événements de début et de changement.
6. Laisser capacités et objets réagir à l'état nouvellement actif.
7. Traiter les effets persistants et résidus au moment approprié du tour.

## 7. Risques d'implémentation identifiés

| Risque | Erreur à éviter |
|---|---|
| Ordre d'événements | Déclencher une capacité avant un contrôle qui devrait empêcher l'attaque |
| Source et cible | Appliquer un bonus de l'attaquant à la cible ou inversement |
| Cible valide | Déclencher une réaction après une attaque bloquée ou sans dégâts |
| Substitution | Confondre dégâts sur un clone et dégâts reçus par le Pokémon |
| Statuts | Appliquer les réactions après statut alors que l'application a échoué |
| Priorité | Calculer l'ordre d'action avant les modifications de priorité pertinentes |
| Statistiques | Réutiliser une valeur mise en cache après un changement de terrain, statut ou capacité |
| Terrain et météo | Fusionner deux états globaux qui possèdent des événements distincts |
| Objets consommables | Déclencher un objet plusieurs fois ou le consommer sans respecter ses conditions |
| Capacités neutralisées | Ignorer les règles qui empêchent une capacité de participer à un événement |
| Effets de champ | Oublier que certains effets s'appliquent aux deux camps |
| Valeurs de retour | Traiter tous les callbacks comme des booléens alors que certains modifient une valeur ou interrompent une chaîne |

## 8. Ce que la carte des hooks ne prouve pas

- Deux éléments déclarant le même hook ne sont pas nécessairement en interaction directe dans chaque combat.
- Une entrée sans hook déclaré dans le JSON peut encore avoir un comportement géré directement dans sim/ ou par un système commun.
- Les callbacks peuvent appeler d'autres fonctions, déclencher des événements imbriqués ou dépendre d'états calculés ailleurs.
- Le source map établit une correspondance textuelle avec des définitions ; il ne prouve pas à lui seul que chaque branche, dépendance ou interaction est comprise.
- La simulation compétitive Showdown n'est pas une certification officielle des jeux Nintendo.

## 9. État de l'étape

Réalisé :
- relecture de la base centrale et de la carte de correspondance ;
- mesure des hooks partagés entre familles ;
- identification des principaux points de jonction ;
- exemples d'attaques, capacités, objets et conditions ;
- synthèse des chaînes de résolution et des risques d'implémentation.

Non réalisé :
- exécution de combats de test ;
- validation exhaustive de toutes les combinaisons possibles ;
- programmation du moteur ;
- traduction complète de tous les noms et textes du catalogue.

## 10. Sources du dépôt

- data/battle/gen9_battle_database.json
- data/battle/gen9_behavior_source_map.json
- docs/battle/GEN9_BEHAVIOR_SOURCE_MAP_AUDIT.md
- docs/battle/GEN9_EVENT_DISPATCH_AND_TURN_FLOW.md
- docs/battle/GEN9_DAMAGE_POWER_AND_STAT_MODIFIERS.md
- docs/battle/GEN9_ACCURACY_IMMUNITIES_PROTECT_REDIRECTION.md
- docs/battle/GEN9_STATUS_AND_VOLATILE_CONDITIONS.md
- docs/battle/GEN9_TERRAINS_FUNCTIONAL_SPECIFICATION.md

Snapshot Showdown : fffbaec21d70695badea6bdf6b6c2d2747c56954.
