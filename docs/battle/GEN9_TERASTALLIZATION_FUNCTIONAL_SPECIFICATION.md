# Téracristallisation — mécanique exclue de Sunset Arise

**Décision de conception :** la Téracristallisation n'est pas retenue dans Pokémon Sunset Arise. Elle ne doit pas être proposée dans les combats, les menus, les rencontres ou les données de Pokémon.

Ce fichier est conservé uniquement comme trace de l'analyse technique antérieure de la mécanique Gen 9. Son contenu ci-dessous est une référence de recherche historique, et non une spécification applicable au jeu.


## 1. Portée et sources

Ce document formalise la Téracristallisation pour Pokémon Sunset Arise, selon la référence fonctionnelle Gen9 choisie. Il complète les documents sur l'initialisation des Pokémon, la résolution des attaques, le calcul des dégâts, les types et les interactions entre capacités et objets.

Snapshot technique inspecté : Pokémon Showdown `fffbaec21d70695badea6bdf6b6c2d2747c56954`, sous licence MIT. Fichiers principaux :
- `sim/battle-actions.ts` : disponibilité et exécution de la Téracristallisation ;
- `sim/pokemon.ts` : types, état Téra, informations du Pokémon et efficacité ;
- `sim/battle-actions.ts` : puissance, STAB et dégâts ;
- `data/moves.ts` : attaques particulières liées au type Stellaire ;
- `data/abilities.ts` et `data/conditions.ts` : interactions de capacités et conditions.

Cette référence technique n'est pas une preuve d'équivalence parfaite avec les cartouches. Les clauses et restrictions de formats compétitifs ne deviennent pas automatiquement des règles de l'aventure.

## 2. Données Téra d'un Pokémon

Chaque Pokémon possède un type Téra, même avant de se transformer. Le type Téra est une donnée individuelle de son instance :
- type Téra déterminé lors de la création ou de l'attribution de l'espèce ;
- état transformé ou non ;
- type Téra effectivement activé, s'il y a lieu ;
- informations nécessaires à la mécanique Stellaire, notamment les types déjà renforcés.

Si aucun type Téra explicite n'est fourni par les données d'équipe dans la source inspectée, le type initial est le premier type de l'espèce. Pour Sunset Arise, il faudra décider séparément si les types Téra sont fixes, prédéfinis par espèce, attribués par scénario ou obtenus via progression. Cette décision de conception n'est pas déduite du simulateur.

## 3. Disponibilité et limite d'utilisation

La Téracristallisation est une action de combat Gen9. Dans le modèle inspecté, elle est disponible lorsque :
- le combat utilise la génération 9 ;
- le Pokémon possède un type Téra utilisable ;
- il n'est pas dans un état qui rend l'action incompatible, notamment une incompatibilité avec une Méga-Évolution ou une capacité Z dans les formats qui les autorisent ;
- aucune restriction explicite du format ne l'interdit.

Lorsqu'un Pokémon d'un côté l'utilise, la disponibilité Téra est retirée aux autres Pokémon de ce même côté. La limite est donc une utilisation par équipe/côté au cours du combat, et non une utilisation indépendante pour chacun des six Pokémon.

Le simulateur expose cette disponibilité via l'état `canTerastallize`. Pour l'aventure, l'interface doit empêcher de sélectionner l'action une seconde fois pour la même équipe.

Le modèle compétitif contient aussi des clauses particulières, notamment autour de Terapagos. Ces clauses de format ne doivent pas être importées comme règles générales de l'aventure.

## 4. Résolution de l'action

Lorsque l'action est acceptée :
1. le jeu valide le type Téra du Pokémon ;
2. l'événement de Téracristallisation est inscrit dans le journal ;
3. le type Téra actif est enregistré sur l'instance ;
4. le type apparent est mis à jour ;
5. les types ajoutés temporairement sont retirés ;
6. les autres membres de l'équipe perdent la disponibilité Téra ;
7. les changements de forme propres à certaines espèces sont traités ;
8. l'événement `AfterTerastallization` est distribué aux effets concernés.

La Téracristallisation ne crée pas une nouvelle instance Pokémon. Elle modifie l'état de combat du Pokémon existant. Les PV, niveau, statistiques de base, IV, EV, nature, attaques, PP et objet ne sont pas remplacés par un nouveau jeu de données.

## 5. Changement de type défensif

### 5.1 Téra d'un type ordinaire

Pour un type Téra autre que Stellaire, le Pokémon devient défensivement de ce seul type. Ses anciens types ne s'ajoutent pas au nouveau type : ils cessent de déterminer les faiblesses, résistances et immunités ordinaires pendant la Téracristallisation.

Exemple de principe : un Pokémon Eau/Vol qui devient Téra Feu est défensivement Feu, et non Eau/Vol/Feu.

Les effets de capacité qui modifient les types doivent continuer à passer par le système d'événements, sous réserve des protections spéciales de la Téracristallisation.

### 5.2 Téra Stellaire

Le type Stellaire est une exception : la Téracristallisation Stellaire ne remplace pas le profil défensif ordinaire du Pokémon par un type Stellaire unique. Le Pokémon conserve ses types défensifs d'origine pour le calcul des faiblesses, résistances et immunités.

Il ne faut donc pas traiter Stellaire comme un dix-neuvième type défensif classique ajouté à la matrice 18 types, ni comme une immunité générale.

## 6. STAB après Téracristallisation

Le STAB doit être calculé à partir des types d'origine et du type Téra, sans additionner naïvement tous les multiplicateurs.

| Situation | STAB de référence |
|---|---:|
| Attaque correspondant à un type d'origine, sans Téra correspondante | 1,5× |
| Attaque correspondant au type Téra ordinaire, différent des types d'origine | 1,5× |
| Attaque correspondant à la fois à un type d'origine et au type Téra | 2× |
| Type Stellaire, attaque d'un type d'origine | 2× pour la première utilisation renforcée de ce type, puis STAB normal |
| Type Stellaire, attaque d'un type non présent à l'origine | bonus Stellaire ponctuel de 1,2× selon le suivi des types renforcés |

Les modifications de STAB provenant des capacités, comme Adaptabilité, doivent être appliquées via l'événement de modification du STAB lorsqu'il est applicable. La branche Stellaire possède un traitement spécifique dans la source : ne pas lui appliquer mécaniquement le même chemin que les autres types Téra.

Pour la Téra Stellaire, le système suit les types déjà renforcés. Le renforcement d'un type non Stellaire est consommé lors de sa première attaque concernée ; les attaques ultérieures de ce type reviennent au STAB correspondant à la situation. Le cas de Terapagos-Stellaire possède une exception de suivi dans le code de référence et doit être conservé dans les règles d'espèce dédiées.

## 7. Puissance minimale de certaines attaques

La source applique un plancher de puissance de 60 dans des cas précis lorsque le Pokémon est Téracristallisé :
- l'attaque correspond au type Téra actif ordinaire, ou satisfait la règle de type renforcé Stellaire ;
- la priorité de l'attaque n'est pas positive ;
- l'attaque n'est pas une attaque à coups multiples ;
- les attaques à puissance variable explicitement exclues par le contrôle ne sont pas artificiellement fixées à 60.

Ce plancher concerne la puissance utilisée dans le calcul de dégâts, pas la puissance affichée dans le catalogue de l'attaque. Il ne faut pas l'appliquer à toutes les attaques du Pokémon Téracristallisé.

## 8. Efficacité des types

Pour une Téra ordinaire, les attaques reçues sont évaluées contre le seul type Téra actif, avec les effets d'immunité et de modification d'efficacité applicables.

Pour une Téra Stellaire, l'efficacité défensive continue d'utiliser les types défensifs conservés. La règle offensive des attaques de type Stellaire contre une cible Téracristallisée est traitée séparément de la matrice élémentaire ordinaire ; le système d'efficacité doit donc recevoir l'état Téra de la cible et le type d'attaque.

Les capacités comme Tera Shell et les effets spécifiques d'espèce peuvent encore modifier le résultat après le calcul de base de l'efficacité. Ils ne doivent pas être intégrés directement dans la table générale des types.

## 9. Attaques de type Stellaire

Le type Stellaire est une donnée Gen9 distincte des 18 types élémentaires historiques.

Le traitement doit distinguer :
- type de l'attaque ;
- type Téra du lanceur ;
- état Téracristallisé de la cible ;
- STAB éventuel et renforcement ponctuel ;
- efficacité particulière de l'attaque Stellaire.

Une attaque Stellaire ne doit pas être traitée comme une attaque neutre ordinaire dans tous les cas. Les interactions contre les Pokémon Téracristallisés et les messages d'efficacité doivent utiliser la règle dédiée de la référence Gen9.

## 10. Interactions d'espèces et capacités particulières

La Téracristallisation peut déclencher des changements de forme et des callbacks spécifiques :
- Ogerpon change de forme selon son masque et son type Téra autorisé ; ses formes Téra ont leurs propres capacités et données ;
- Terapagos change de forme lorsqu'il atteint son état Téra prévu par les règles d'espèce ;
- les capacités qui réagissent à la Téracristallisation reçoivent l'événement correspondant ;
- Illusion et les informations visibles doivent être mises à jour selon les règles propres à l'espèce et à l'état Téra.

Les formes et capacités spéciales ne doivent pas être simulées par une simple modification de nom dans l'interface. Elles doivent mettre à jour les données d'espèce, de capacité, de type et les effets associés dans le modèle de combat.

## 11. État, sauvegarde et journal

L'état de combat doit pouvoir sérialiser et restaurer :
- type Téra de base du Pokémon ;
- type Téra activé, ou absence de transformation ;
- disponibilité Téra restante pour chaque côté ;
- types Stellaire déjà renforcés ;
- forme et capacité courantes si l'espèce change de forme ;
- événements et messages nécessaires à la reprise du combat.

Une sauvegarde/reprise ne doit jamais réinitialiser la disponibilité Téra ni réappliquer un bonus Stellaire déjà consommé.

Le journal de combat doit annoncer la Téracristallisation, le type choisi, les changements de forme éventuels et les effets particuliers déclenchés. L'affichage doit rester distinct du type d'origine conservé dans les données de l'espèce.

## 12. Contrat de l'interface

L'interface doit :
- afficher le type Téra disponible avant activation si cette information est connue ;
- proposer l'action uniquement si le côté dispose encore de son utilisation ;
- afficher clairement le type choisi et l'état Téracristallisé ;
- mettre à jour les icônes de types défensifs après activation ;
- distinguer Téra Stellaire des Téras ordinaires ;
- présenter les changements de forme sans confondre forme et type ;
- empêcher une seconde activation pour la même équipe ;
- refléter l'état du moteur après chargement d'une sauvegarde.

L'interface ne calcule pas elle-même les dégâts, le STAB ou l'efficacité : elle présente les résultats fournis par la résolution du combat.

## 13. Points de vigilance

- Une Téra ordinaire remplace les types défensifs d'origine ; elle ne les additionne pas.
- Une Téra Stellaire conserve le profil défensif d'origine.
- Le STAB de 2× s'applique lorsque le type d'origine et le type Téra ordinaire coïncident.
- Le STAB Stellaire possède un suivi par type et ne se réduit pas à un bonus permanent identique sur toutes les attaques.
- Le plancher de puissance 60 comporte plusieurs exceptions.
- La Téracristallisation est limitée à une utilisation par équipe/côté dans le modèle de référence.
- Les changements de forme d'Ogerpon et Terapagos nécessitent les règles d'espèce dédiées.
- Les clauses compétitives Showdown ne sont pas des règles d'aventure.
- Le type Stellaire exige un traitement d'efficacité distinct de la matrice classique.

## 14. Sources inspectées et limites

Snapshot amont : `fffbaec21d70695badea6bdf6b6c2d2747c56954`.

Sources inspectées :
- `sim/battle-actions.ts` : disponibilité, action Téra, plancher de puissance, STAB et dégâts ;
- `sim/pokemon.ts` : type Téra, types actifs, efficacité, état et sérialisation ;
- `data/moves.ts` : métadonnées d'attaques et exceptions ;
- `data/abilities.ts` : capacités particulières ;
- `data/conditions.ts` : conditions et formes liées aux mécaniques.

Documents Sunset Arise connexes :
- `docs/battle/GEN9_POKEMON_BATTLE_INSTANCE_INITIALIZATION.md`
- `docs/battle/GEN9_MOVE_RESOLUTION_FUNCTIONAL_SPECIFICATION.md`
- `docs/battle/GEN9_DAMAGE_POWER_AND_STAT_MODIFIERS.md`
- `docs/battle/GEN9_TYPE_EFFECTIVENESS.md`
- `docs/battle/GEN9_CROSS_SYSTEM_INTERACTIONS_AUDIT.md`
- `docs/battle/GEN9_ABILITIES_FUNCTIONAL_SPECIFICATION.md`

Analyse statique des sources uniquement. Aucun moteur n'a été programmé, aucun combat n'a été simulé exhaustivement et aucune équivalence exacte avec les jeux Nintendo n'est certifiée.


**Statut final : EXCLUE.** Les informations techniques ci-dessus ne doivent pas être implémentées dans Sunset Arise, sauf décision future explicite de l'utilisateur. La Méga-Évolution, documentée séparément, est la mécanique de transformation retenue.
