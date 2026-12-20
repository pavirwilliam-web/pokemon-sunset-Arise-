# Spécification fonctionnelle Gen9 — météo, durée et interactions

## 1. Objet et périmètre

Cette spécification détaille le système de météo de combat de la référence Gen9 choisie pour Pokémon Sunset Arise : pluie, soleil, tempête de sable, neige, météos spéciales, durée, remplacement, suppression et effets sur les attaques, statistiques, immunités et dégâts résiduels.

Elle complète le catalogue des conditions et la spécification des interactions croisées. Elle ne remplace pas les règles propres à chaque capacité ou attaque et ne constitue pas une implémentation.

Source technique : snapshot Pokémon Showdown épinglé `fffbaec21d70695badea6bdf6b6c2d2747c56954`. Les formats compétitifs ne déterminent pas automatiquement les règles de l'aventure.

## 2. État météo global

Le terrain de combat conserve un identifiant de météo courant et un état associé comprenant notamment :
- la météo active ;
- sa durée restante, lorsqu'elle est limitée ;
- la source qui l'a déclenchée ;
- l'emplacement de cette source ;
- les données internes propres à l'effet.

La météo est un état global du terrain, partagé par les Pokémon actifs des deux côtés. Elle ne constitue pas un statut individuel.

Il faut distinguer :
- météo enregistrée sur le terrain ;
- météo effective, après prise en compte des capacités qui la suppriment ;
- effets propres à la météo qui sont déclenchés par les événements du combat.

Une météo enregistrée peut donc rester présente tout en étant temporairement sans effet. La suppression ne doit pas être confondue avec son remplacement ou son expiration.

## 3. Météos ordinaires et durées

Les attaques de météo ordinaires installent une durée de cinq tours dans la référence Gen9. Les objets roche prolongent la durée à huit tours si le Pokémon source possède l'objet au moment où la durée est déterminée.

| Météo | Attaque représentative | Objet de prolongation | Durée de référence |
|---|---|---|---:|
| Pluie | Danse Pluie | Roche Humide | 5 ou 8 tours |
| Soleil intense | Zénith | Roche Chaude | 5 ou 8 tours |
| Tempête de sable | Tempête de Sable | Roche Lisse | 5 ou 8 tours |
| Neige | Chute de Neige | Roche Glace | 5 ou 8 tours |

La durée est attachée à l'effet météo, non au Pokémon qui l'a déclenché. Le départ ou le K.-O. de ce Pokémon ne suffit pas à arrêter une météo déjà installée.

La fin de durée provoque l'événement de fin météo et retire l'état global. Une météo identique ne doit pas être réinitialisée artificiellement à chaque tour ; le comportement exact de réapplication dépend de la source et des règles du simulateur.

## 4. Effets de la pluie

Lorsque la pluie est effective :
- les attaques offensives Eau infligent 1,5 fois leurs dégâts ;
- les attaques offensives Feu infligent 0,5 fois leurs dégâts ;
- les attaques et capacités ayant des effets dépendants de la pluie utilisent l'événement météo correspondant.

La pluie n'inflige pas de dégâts résiduels génériques. Les effets supplémentaires (précision, soin, vitesse, capacités, attaques particulières) restent attachés à leurs propres définitions et ne doivent pas être codés comme une règle universelle de pluie.

## 5. Effets du soleil intense

Lorsque le soleil intense est effectif :
- les attaques offensives Feu infligent 1,5 fois leurs dégâts ;
- les attaques offensives Eau infligent 0,5 fois leurs dégâts ;
- le statut Gel ne peut pas être appliqué par les contrôles d'immunité de cette météo ;
- Hydrocanon Solaire (Hydro Steam) reçoit son bonus propre sous le soleil, sans être réduit comme une attaque Eau ordinaire.

Les effets de soin, de vitesse, de précision et les interactions de capacités sont gérés par les effets qui les déclarent. La météo ne doit pas accorder automatiquement des bonus non déclarés.

## 6. Effets de la tempête de sable

Lorsque la tempête de sable est effective :
- les Pokémon de type Roche bénéficient d'une Défense Spéciale multipliée par 1,5 ;
- les Pokémon vulnérables aux dégâts de sable subissent des dégâts résiduels de 1/16 de leurs PV maximum de base à chaque événement météo de fin de tour ;
- les immunités et exceptions sont vérifiées par le système d'immunité et les capacités, et non par une liste d'espèces codée dans l'interface.

Le calcul de dégâts résiduels utilise les PV maximum de base du Pokémon. Il ne faut pas le remplacer par les PV courants ou par une fraction de PV maximum modifiée par un effet temporaire.

## 7. Effets de la neige

La neige remplace la grêle dans la référence Gen9 retenue. Elle :
- augmente de 50 % la Défense des Pokémon de type Glace ;
- ne cause pas de dégâts résiduels génériques ;
- déclenche les événements météo utilisés par les capacités et attaques qui réagissent à la neige.

La grêle (`hail`) est explicitement exclue du référentiel Gen9 de Sunset Arise. Elle ne doit pas être proposée comme météo ordinaire dans l'aventure.

## 8. Météos spéciales persistantes

Trois météos spéciales sont présentes dans les sources :
- Terre Finale (`desolateland`) ;
- Mer Primaire (`primordialsea`) ;
- Souffle Delta (`deltastream`).

Elles ont une durée nulle dans le modèle du simulateur, ce qui signifie qu'elles ne suivent pas le compte à rebours ordinaire. Elles sont maintenues par leur capacité source et cessent lorsque les règles de cette capacité les retirent ou qu'une autre météo valide les remplace.

### 8.1 Terre Finale

Tant qu'elle est effective :
- les attaques offensives Eau échouent avant l'impact ;
- les attaques Feu infligent 1,5 fois leurs dégâts ;
- le Gel ne peut pas être appliqué.

Le blocage concerne les attaques offensives Eau, pas toute action ou attaque de statut simplement associée au type Eau.

### 8.2 Mer Primaire

Tant qu'elle est effective :
- les attaques offensives Feu échouent avant l'impact ;
- les attaques Eau infligent 1,5 fois leurs dégâts.

Le blocage concerne les attaques offensives Feu ; il ne doit pas être étendu arbitrairement à toutes les capacités ou actions de statut.

### 8.3 Souffle Delta

Souffle Delta neutralise les faiblesses super efficaces infligées aux Pokémon de type Vol par les attaques offensives. Il ne supprime pas toutes les faiblesses de ces Pokémon et ne modifie pas globalement la matrice des types.

### 8.4 Concurrence entre les trois météos spéciales

Terre Finale, Mer Primaire et Souffle Delta sont les trois météos spéciales persistantes. Chacune peut remplacer les deux autres lorsqu'un Pokémon possédant la capacité correspondante l'active. Une météo spéciale active bloque les changements demandés par les météos ordinaires et les capacités ordinaires de météo ; elle n'est toutefois pas protégée contre les deux autres météos spéciales.

Lorsqu'un même événement d'entrée fait intervenir plusieurs capacités de météo, leur activation suit l'ordre normal des capacités d'entrée : en règle générale, du Pokémon le plus rapide au plus lent ; sous Distorsion, du plus lent au plus rapide. La dernière capacité spéciale acceptée détermine donc la météo finale. L'ordre ne doit pas être remplacé par l'ordre arbitraire des Pokémon dans les données d'équipe.

- Les attaques Eau offensives échouent sous Terre Finale.
- Les attaques Feu offensives échouent sous Mer Primaire.
- Sous Souffle Delta, les faiblesses super efficaces des Pokémon Vol aux attaques offensives sont neutralisées.
- Air Lock et Ciel Gris neutralisent les effets de météo sans effacer nécessairement la météo enregistrée.
- Le retrait, le K.-O., la suppression ou le remplacement de la capacité source doivent provoquer une réévaluation de la météo spéciale encore soutenue par les Pokémon actifs.

## 9. Remplacement et concurrence entre météos

Le terrain ne possède qu'une météo enregistrée à la fois. Lorsqu'une nouvelle météo est acceptée :
1. l'ancienne météo reçoit son événement de fin ;
2. son état et son compteur sont abandonnés ;
3. la nouvelle météo et son état de durée/source sont installés ;
4. son événement de début est distribué ;
5. les événements de changement météo sont déclenchés.

Une tentative refusée par une capacité ou un effet de format ne doit pas supprimer la météo actuelle.

Les météos spéciales peuvent bloquer certaines tentatives de changement. Les règles précises de priorité et de refus doivent passer par les événements de météo, plutôt que par une condition codée séparément dans chaque attaque.

## 10. Suppression et météo effective

Certaines capacités actives peuvent supprimer les effets météo sans effacer la météo enregistrée. La référence vérifie les Pokémon actifs, non K.-O., dont la capacité n'est pas ignorée, et dont l'effet déclare la suppression de météo.

Conséquences architecturales :
- la météo enregistrée et la météo effective sont deux notions distinctes ;
- lorsqu'un suppresseur entre, sort, est neutralisé ou perd sa capacité, les effets météo doivent être recalculés ;
- les effets dépendant de la météo consultent la météo effective ;
- l'état de durée continue d'être géré indépendamment de la suppression.

Les capacités qui déclenchent ou rétablissent une météo à l'entrée doivent passer par les événements de capacité et le mécanisme commun de changement météo. L'ordre d'activation doit être celui du répartiteur d'événements.

## 11. Ordre de fin de tour

Les effets météo de terrain sont traités dans la phase résiduelle de fin de tour. Les conditions météo ordinaires émettent un message d'entretien puis déclenchent l'événement `Weather`, qui distribue les effets résiduels associés à la météo effective.

La météo dispose d'un ordre résiduel de terrain distinct des statuts individuels. Les statuts, objets, capacités et conditions possèdent leurs propres priorités et ordres résiduels. Il ne faut donc pas coder un unique bloc « dégâts météo » avant ou après tous les autres effets sans respecter le répartiteur d'événements.

Le compteur de durée est géré par le cycle des effets de terrain. Le moment exact où le client affiche un tour restant doit refléter la durée interne après les événements, et non une décrémentation locale indépendante.

## 12. Attaques et capacités dépendantes de la météo

Plusieurs familles d'interactions doivent être prévues :
- modification de puissance des attaques Eau, Feu et attaques spéciales comme Hydrocanon Solaire ;
- attaques dont le type, la puissance ou les effets changent selon la météo ;
- capacités de vitesse, immunité, soin, récupération ou modification de statistiques ;
- capacités qui créent, remplacent, suppriment ou ignorent la météo ;
- objets de prolongation et objets qui réagissent à la météo ;
- attaques et capacités dont les conditions d'activation vérifient la météo effective.

La liste exhaustive des callbacks de chaque capacité et objet reste dans les catalogues fonctionnels correspondants. Cette spécification définit le contrat commun du champ météo et ses effets généraux.

## 13. Contrats de données et interface

Le modèle de combat doit conserver au minimum :
- identifiant de météo ;
- durée restante ou état persistant ;
- source et emplacement de la source ;
- état effectif/supprimé calculé depuis les capacités actives ;
- événements de début, entretien, changement et fin.

L'interface affiche la météo réellement active et sa durée si elle est limitée. Elle ne doit pas annoncer une météo comme active au sens mécanique lorsqu'elle est supprimée, même si son identifiant reste stocké. Les messages de début, prolongation, entretien, remplacement et fin doivent provenir du journal d'événements.

## 14. Points de vigilance pour Sunset Arise

- Ne pas confondre neige et grêle.
- Ne pas appliquer de dégâts résiduels à la pluie, au soleil ou à la neige.
- Ne pas oublier le bonus de Défense Spéciale Roche sous le sable et le bonus de Défense Glace sous la neige.
- Ne pas appliquer les bonus de puissance si la météo est supprimée.
- Ne pas confondre météo enregistrée et météo effective.
- Ne pas laisser une météo ordinaire écraser une météo spéciale lorsque la règle de cette dernière refuse le changement.
- Ne pas transformer les météos spéciales en effets temporaires de cinq tours.
- Ne pas déduire des règles d'aventure depuis les clauses de tournoi Showdown.

## 15. Sources inspectées et limites

Snapshot : `fffbaec21d70695badea6bdf6b6c2d2747c56954`.

Fichiers inspectés :
- `data/conditions.ts` : effets des météos, durées, modificateurs, résidus et événements de début/fin ;
- `sim/field.ts` : état global, installation, remplacement, suppression et météo effective ;
- `data/abilities.ts` : capacités de suppression et de création de météo ;
- `sim/battle.ts` et `sim/battle-actions.ts` : distribution des événements et phase résiduelle.

Documents Sunset Arise connexes :
- `docs/battle/GEN9_CONDITIONS_FUNCTIONAL_SPECIFICATION.md`
- `docs/battle/GEN9_TERRAINS_FUNCTIONAL_SPECIFICATION.md`
- `docs/battle/GEN9_DAMAGE_POWER_AND_STAT_MODIFIERS.md`
- `docs/battle/GEN9_CROSS_SYSTEM_INTERACTIONS_AUDIT.md`
- `docs/battle/GEN9_EVENT_DISPATCH_AND_TURN_FLOW.md`
- `docs/battle/GEN9_ABILITIES_FUNCTIONAL_SPECIFICATION.md`
- `docs/battle/GEN9_HELD_ITEMS_FUNCTIONAL_SPECIFICATION.md`

Analyse statique du snapshot uniquement. Aucun test exhaustif en simulation, aucune validation contre les cartouches Nintendo et aucune programmation du moteur n'ont été effectués.
