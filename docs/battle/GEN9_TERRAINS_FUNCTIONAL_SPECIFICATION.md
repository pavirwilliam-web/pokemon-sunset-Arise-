# Spécification fonctionnelle — terrains de combat Gen 9

Date : 20 décembre 2026

## 1. Portée et méthode

Ce document décrit les quatre terrains présents dans la base centrale Gen 9 de Pokémon Sunset Arise : Champ Électrifié (electricterrain), Champ Herbu (grassyterrain), Champ Brumeux (mistyterrain) et Champ Psychique (psychicterrain).

Référence fonctionnelle : snapshot Pokémon Showdown épinglé au commit fffbaec21d70695badea6bdf6b6c2d2747c56954, sous licence MIT. Sources principales :

- data/battle/gen9_battle_database.json : catalogue statique filtré ;
- third_party/pokemon-showdown/snapshot/data/moves.ts : définitions des terrains et interactions d’attaques ;
- third_party/pokemon-showdown/snapshot/data/abilities.ts : capacités liées aux terrains ;
- third_party/pokemon-showdown/snapshot/data/items.ts : graines de terrain et Terrain Extender ;
- third_party/pokemon-showdown/snapshot/sim/field.ts : état, remplacement, durée et suppression du terrain ;
- third_party/pokemon-showdown/snapshot/sim/battle-actions.ts : application du terrain après une attaque.

Il s’agit d’une spécification issue d’un simulateur communautaire, pas d’une certification d’équivalence parfaite avec les jeux Nintendo. Les clauses, bans et formats compétitifs Showdown ne deviennent pas des règles de l’aventure.

## 2. Modèle commun des terrains

### 2.1 État global du terrain

Le terrain est un état du champ de bataille, commun aux deux camps ; ce n’est pas un effet attaché à un Pokémon ni un effet propre à un côté. Un seul terrain peut être actif à la fois.

Le système de référence :
1. reçoit une demande de changement de terrain et sa source ;
2. refuse de réappliquer le même identifiant de terrain (pas de renouvellement par une nouvelle application identique dans cette fonction) ;
3. mémorise le nouveau terrain, sa source et sa durée ;
4. calcule la durée via le callback éventuel ;
5. déclenche l’événement de début de terrain ;
6. notifie les capacités et objets de l’événement TerrainChange.

Un nouveau terrain différent remplace le précédent. La suppression du terrain déclenche son événement de fin, vide son état et notifie à nouveau TerrainChange. Les capacités et objets qui réagissent au changement peuvent donc s’activer ou se désactiver à l’installation, au remplacement et à la suppression.

### 2.2 Durée

- Durée normale : **5 tours**.
- Avec **Terrain Extender** : **8 tours**.
- Le callback de durée des quatre attaques de terrain vérifie cet objet.
- Les capacités de Surge posent leur terrain via le système de champ ; la durée par défaut de la condition s’applique.

Le moment exact du décompte d’un tour dépend du cycle global de combat déjà documenté.

### 2.3 Pokémon au sol

La plupart des effets ne s’appliquent qu’aux Pokémon considérés comme **au sol** (isGrounded). Les Pokémon en semi-invulnérabilité sont également exclus de plusieurs effets de puissance, de soin ou de statut.

Il faut conserver un test de statut « au sol » partagé, et ne pas assimiler automatiquement « au sol » à « de type Sol ». Le type Sol n’est pas la condition d’application.

### 2.4 Événements distincts

Les terrains ne sont pas des statuts majeurs : ils appartiennent à l’état global du champ. Leurs effets passent par plusieurs événements distincts : tentative d’infliger un statut, puissance, réception d’une attaque, résidus de fin de tour et changement de terrain. Les traiter comme un simple multiplicateur de dégâts ferait perdre des comportements essentiels.

## 3. Champ Électrifié

### 3.1 Effets généraux

- Les attaques de type Électrik lancées par un Pokémon au sol et non semi-invulnérable reçoivent le modificateur de puissance 5325 / 4096 (environ **×1,3**).
- Un Pokémon au sol ne peut pas être endormi par les sources de sommeil bloquées par le callback du terrain ; le cas de **Bâillement** est également intercepté.
- L’immunité au sommeil ne s’applique pas aux Pokémon qui ne sont pas au sol.
- Le terrain n’accorde pas d’immunité générale à tous les statuts.

### 3.2 Attaques particulières

- **Rising Voltage** : puissance de base doublée si la cible est au sol pendant le Champ Électrifié.
- **Terrain Pulse** : si l’utilisateur est au sol, devient de type Électrik et voit sa puissance doublée tant qu’un terrain est actif.
- **Psyblade** : reçoit un multiplicateur de puissance ×1,5 sous Champ Électrifié ; le callback de cette attaque ne teste pas l’état au sol de l’utilisateur.

### 3.3 Capacités

- **Electric Surge** : installe le Champ Électrifié à l’entrée du Pokémon.
- **Hadron Engine** : installe le Champ Électrifié à l’entrée ; lorsque ce terrain est actif, modifie l’Attaque Spéciale via le facteur interne 5461 / 4096 du snapshot.
- **Surge Surfer** : double la Vitesse lorsque le Champ Électrifié est actif.
- **Mimicry** : sous ce terrain, change le type du Pokémon en Électrik ; réagit également aux changements et à la suppression du terrain.
- **Quark Drive** : le Champ Électrifié déclenche son activation par terrain ; la logique de retrait/réactivation est gérée sur les événements de changement de terrain. Booster Energy peut aussi activer son effet selon sa propre logique.

### 3.4 Objet

- **Electric Seed** : consommée à l’entrée si le Champ Électrifié est déjà actif, ou lors de son installation ultérieure ; augmente la Défense d’un cran.

## 4. Champ Herbu

### 4.1 Effets généraux

- Les Pokémon au sol et non semi-invulnérables récupèrent à la fin du tour **1/16 de leurs PV maximum**.
- Les attaques **Séisme**, **Piétisol** et **Magnitude** infligent la moitié de leur puissance normale aux cibles au sol et non semi-invulnérables.
- Les attaques de type Plante lancées par un Pokémon au sol reçoivent le modificateur 5325 / 4096 (environ **×1,3**).

### 4.2 Attaques particulières

- **Gliss’Herbe** : gagne un cran de priorité lorsque son utilisateur est au sol et que le Champ Herbu est actif.
- **Terrain Pulse** : si l’utilisateur est au sol, devient de type Plante et voit sa puissance doublée tant qu’un terrain est actif.

### 4.3 Capacités

- **Grassy Surge** : installe le Champ Herbu à l’entrée du Pokémon.
- **Seed Sower** : installe le Champ Herbu lorsque le Pokémon subit une attaque qui inflige des dégâts.
- **Grass Pelt** : augmente la Défense via un facteur ×1,5 lorsque le Champ Herbu est actif.
- **Mimicry** : sous ce terrain, change le type du Pokémon en Plante et suit les changements/suppressions de terrain.

### 4.4 Objet

- **Grassy Seed** : consommée à l’entrée si le Champ Herbu est actif, ou lors de son installation ultérieure ; augmente la Défense d’un cran.

## 5. Champ Brumeux

### 5.1 Effets généraux

- Un Pokémon au sol ne peut pas recevoir les statuts infligés par les sources bloquées par le callback du terrain.
- Le terrain empêche également l’application de la confusion par les sources traitées par son callback dédié.
- Les Pokémon qui ne sont pas au sol ne bénéficient pas de ces protections.
- Les attaques de type Dragon infligent la moitié de leur puissance aux cibles au sol et non semi-invulnérables.

### 5.2 Attaques particulières

- **Terrain Pulse** : si l’utilisateur est au sol, devient de type Fée et voit sa puissance doublée tant qu’un terrain est actif.

### 5.3 Capacités

- **Misty Surge** : installe le Champ Brumeux à l’entrée du Pokémon.
- **Mimicry** : sous ce terrain, change le type du Pokémon en Fée et suit les changements/suppressions de terrain.

### 5.4 Objet

- **Misty Seed** : consommée à l’entrée si le Champ Brumeux est actif, ou lors de son installation ultérieure ; augmente la Défense Spéciale d’un cran.

## 6. Champ Psychique

### 6.1 Effets généraux

- Les attaques de type Psy lancées par un Pokémon au sol et non semi-invulnérable reçoivent le modificateur 5325 / 4096 (environ **×1,3**).
- Les attaques offensives de priorité positive dirigées contre un Pokémon adverse au sol sont bloquées.
- La protection de priorité ne bloque pas les attaques dirigées contre un allié ou contre soi-même ; elle ne s’applique pas aux cibles qui ne sont pas au sol ni aux cibles en semi-invulnérabilité.
- Le callback ignore les effets de priorité nulle ou quasi nulle.

### 6.2 Attaques particulières

- **Expanding Force** : sous Champ Psychique, si l’utilisateur est au sol, puissance multipliée par ×1,5 et cible élargie à tous les adversaires adjacents.
- **Terrain Pulse** : si l’utilisateur est au sol, devient de type Psy et voit sa puissance doublée tant qu’un terrain est actif.

### 6.3 Capacités

- **Psychic Surge** : installe le Champ Psychique à l’entrée du Pokémon.
- **Mimicry** : sous ce terrain, change le type du Pokémon en Psy et suit les changements/suppressions de terrain.

### 6.4 Objet

- **Psychic Seed** : consommée à l’entrée si le Champ Psychique est actif, ou lors de son installation ultérieure ; augmente la Défense Spéciale d’un cran.

## 7. Tableau comparatif

| Terrain | Bonus offensif général | Protection / réduction | Soin ou autre effet |
|---|---|---|---|
| Électrifié | Électrik × environ 1,3 (attaquant au sol) | Sommeil bloqué pour les cibles au sol | Rising Voltage doublée sur cible au sol |
| Herbu | Plante × environ 1,3 (attaquant au sol) | Séisme, Piétisol, Magnitude ×0,5 sur cible au sol | Soin 1/16 PV max ; Gliss’Herbe +1 priorité |
| Brumeux | Aucun bonus général de type | Statuts/confusion bloqués au sol ; Dragon ×0,5 sur cible au sol | — |
| Psychique | Psy × environ 1,3 (attaquant au sol) | Attaques adverses à priorité positive bloquées contre cibles au sol | Expanding Force ×1,5 et cible élargie |

Les modificateurs sont appliqués dans le pipeline d’événements de combat ; le tableau est un résumé fonctionnel et ne remplace pas l’ordre de calcul des dégâts.

## 8. Catalogue des interactions croisées

| Élément | Terrain concerné | Effet |
|---|---|---|
| Terrain Extender | Les quatre | Durée de 8 au lieu de 5 tours pour les attaques de terrain |
| Electric Seed | Électrifié | Consommation et +1 Défense |
| Grassy Seed | Herbu | Consommation et +1 Défense |
| Misty Seed | Brumeux | Consommation et +1 Défense Spéciale |
| Psychic Seed | Psychique | Consommation et +1 Défense Spéciale |
| Mimicry | Les quatre | Type du Pokémon adapté au terrain ; retour au type de base quand le terrain disparaît |
| Terrain Pulse | Les quatre | Type adapté au terrain et puissance doublée si l’utilisateur est au sol |
| Quark Drive | Électrifié | Activation liée au terrain |
| Teraform Zero | Tous | Après la Téracristallisation de Terapagos-Téracristal, supprime météo et terrain s’ils sont présents |

Les graines déclenchent leurs callbacks à l’entrée ou lors de TerrainChange. Les callbacks d’objet vérifient le terrain correspondant ; le code de ces callbacks ne contient pas de test explicite isGrounded. Il ne faut donc pas ajouter arbitrairement une condition « au sol » à leur déclenchement.

## 9. Remplacement, suppression et ordre des événements

- L’installation d’un terrain différent remplace le terrain courant.
- Réappliquer le terrain déjà actif ne le renouvelle pas via setTerrain : la fonction retourne avant de réinitialiser sa durée.
- La suppression déclenche FieldEnd, efface l’état du terrain, puis diffuse TerrainChange.
- Les capacités de type Surge s’exécutent à l’entrée ; Mimicry, Quark Drive et les graines réagissent aux changements de terrain selon leurs callbacks.
- Les attaques qui posent un terrain passent par l’action de combat et le système central de champ ; l’attaque et l’installation du terrain ne doivent pas être confondues avec un effet permanent.

## 10. Points de vigilance pour l’aventure

1. Les effets sont globaux aux deux camps ; ils ne doivent pas être appliqués seulement au camp qui a posé le terrain.
2. Les vérifications « au sol », « semi-invulnérable », « cible adverse » et « priorité positive » sont des conditions distinctes.
3. Ne pas appliquer les protections de statut à tous les Pokémon : elles sont conditionnées par l’état au sol et par le type de source de statut.
4. Ne pas réduire le Champ Herbu à un soin : il modifie aussi des attaques et la priorité de Gliss’Herbe.
5. Ne pas réduire le Champ Psychique à un bonus Psy : son effet de blocage de priorité est une règle de ciblage défensif.
6. Les graines sont des objets consommables, pas des bonus permanents tant que le terrain reste actif.
7. La durée, le remplacement et la suppression nécessitent un état central du champ et une diffusion d’événements aux capacités/objets.

## 11. Limites de l’audit

- Analyse statique des callbacks TypeScript du snapshot épinglé.
- Les branches et dépendances du simulateur ne constituent pas une preuve d’identité avec le moteur Nintendo.
- Les comportements compétitifs et les ratings Showdown ne sont pas des règles d’aventure.
- Aucune simulation individuelle, aucun test automatisé de combat et aucune implémentation de moteur n’ont été réalisés dans cette étape.
- Les noms français sont descriptifs ; ils devront être alignés sur le glossaire officiel retenu par le projet avant l’interface finale.

## 12. Sources techniques précises

- data/moves.ts : electricterrain, grassyterrain, mistyterrain, psychicterrain, risingvoltage, grassyglide, expandingforce, terrainpulse et psyblade.
- data/abilities.ts : electricsurge, grassysurge, mistysurge, psychicsurge, hadronengine, surgesurfer, grasspelt, seedsower, mimicry, quarkdrive et teraformzero.
- data/items.ts : electricseed, grassyseed, mistyseed, psychicseed et terrainextender.
- sim/field.ts : setTerrain, clearTerrain, effectiveTerrain, isTerrain.
- sim/battle-actions.ts : traitement de moveData.terrain.

Snapshot : fffbaec21d70695badea6bdf6b6c2d2747c56954.
