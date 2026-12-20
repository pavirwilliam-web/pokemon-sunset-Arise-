# Spécification fonctionnelle Gen9 — dégâts spéciaux, drain, recul et K.-O.

## 1. Portée et sources

Ce document complète la résolution des attaques et la formule des dégâts. Il formalise les voies de dégâts qui ne suivent pas simplement le calcul standard puissance/Attaque/Défense, ainsi que les conséquences après impact : drain, recul, échec avec dégâts, auto-sacrifice et K.-O. immédiat.

Référence : Gen9 / Pokémon Écarlate et Violet. Snapshot Pokémon Showdown épinglé : `fffbaec21d70695badea6bdf6b6c2d2747c56954`.

Sources inspectées : `sim/battle-actions.ts` (calcul, impacts, multi-coups, recul et OHKO), `sim/battle.ts` (dégâts, drain, soins et événements), `data/moves.ts` (métadonnées et callbacks), `sim/pokemon.ts` (PV et historique d'attaques).

## 2. Familles de dégâts à distinguer

| Famille | Principe |
|---|---|
| Dégâts standards | Formule Gen9 complète |
| Dégâts fixes | Valeur directe ou calculée par callback |
| Dégâts OHKO | Mise K.-O. immédiate si les contrôles réussissent |
| Dégâts de riposte | Dépendent d'un dégât antérieur reçu |
| Dégâts de recul | Le lanceur perd des PV après l'attaque |
| Dégâts d'échec | Pénalité après un échec réel de l'attaque |
| Auto-dégâts/coût | PV dépensés indépendamment des dégâts à la cible |
| Dégâts résiduels | Déclenchés plus tard par statut, météo ou condition |

Ces familles ne traversent pas nécessairement la formule standard ni les mêmes événements. La source et la nature de chaque dégât doivent rester identifiables.

## 3. Dégâts fixes et callbacks

La résolution inspectée vérifie l'immunité applicable, puis traite les cas spéciaux avant la formule standard : OHKO, callback personnalisé, valeur fixe, dégâts égaux au niveau du lanceur, puis formule normale.

Une attaque à dégâts fixes ne reçoit donc pas automatiquement les modificateurs de puissance, statistiques, STAB et efficacité de la formule standard. Les contrôles d'immunité et les conditions propres à l'attaque restent pertinents.

Les callbacks peuvent consulter l'historique de dégâts, les PV, le niveau et les états de combat. Ils ne peuvent pas être remplacés par une simple valeur dans la base JSON.

## 4. Ripostes et historique des dégâts

Les attaques de riposte consultent les données conservées sur les attaques reçues : source du dernier dégât admissible, quantité de dégâts et contexte nécessaire à la formule.

Cet historique n'est pas équivalent aux derniers PV perdus toutes causes confondues. Une riposte ne peut pas être calculée à partir des seuls PV actuels.

Le moteur doit préserver ces données pendant leur fenêtre de validité, puis les réinitialiser au moment approprié. Chaque attaque de riposte conserve ses propres conditions et callback.

## 5. Drain de PV

Une attaque avec propriété `drain` soigne son lanceur à partir des dégâts réellement appliqués à la cible.

Dans le chemin Gen9 inspecté :
- le montant est calculé depuis les dégâts appliqués ;
- le ratio déclaré par l'attaque est utilisé ;
- l'arrondi suit la branche de génération (pour Gen9, arrondi du produit) ;
- le soin passe par le système commun avec une source identifiée comme drain.

Le drain ne se calcule pas sur les dégâts théoriques avant protections, résistances ou limitation par les PV restants de la cible. Le soin obtenu reste soumis aux règles centrales de soin, aux PV manquants et aux événements `Heal`.

Il faut distinguer drain, soin direct d'une attaque et récupération résiduelle.

## 6. Recul après attaque

### 6.1 Recul proportionnel

Une attaque avec `recoil` inflige au lanceur une fraction des dégâts cumulés réellement infligés. La fraction est arrondie selon la règle source et bornée au minimum prévu.

Pour une attaque multi-coups, le recul est calculé après la séquence à partir des dégâts cumulés, pas comme une pénalité indépendante à chaque coup.

### 6.2 Coûts fixes particuliers

Certaines attaques utilisent un coût spécial :
- Lutte : fraction des PV maximum de base ;
- Déflagration Mentale : fraction des PV maximum courants ;
- Végé-Attaque : coût dédié fondé sur les PV maximum courants.

Ces catégories ne doivent pas être converties en un ratio générique des dégâts infligés.

### 6.3 Interactions et ordre

Le recul passe par le système de dégâts avec une source et un effet identifiables. Lutte utilise un chemin de dégâts directs spécifique. Capacités et objets peuvent modifier ou annuler certains reculs.

Un événement de sortie d'urgence peut être déclenché après le recul lorsque les PV franchissent le seuil correspondant. L'ordre précis des impacts, K.-O., recul et événements doit suivre la séquence source.

## 7. Dégâts lorsque l'attaque échoue

Certaines attaques déclarent `hasCrashDamage` et possèdent un callback `onMoveFail`. Il n'existe pas de fraction universelle applicable à toutes les attaques.

Le callback peut infliger une fraction des PV maximum au lanceur ou appliquer une pénalité particulière. Il doit être déclenché uniquement lorsque la résolution produit réellement l'événement d'échec correspondant.

Il faut distinguer échec de validation avant exécution, absence de cible, immunité, attaque qui touche sans dégâts et échec après les contrôles propres à l'attaque. Ces cas ne déclenchent pas nécessairement le même traitement.

## 8. Attaques OHKO

Les attaques OHKO suivent un chemin distinct :
- contrôles de niveau entre lanceur et cible ;
- restrictions de type propres à certaines attaques ;
- restrictions liées à l'état semi-invulnérable ;
- précision spécifique, non modifiée comme une précision ordinaire ;
- immunité et contrôles de cible ;
- dégâts égaux aux PV maximum de la cible dans le chemin Gen9 inspecté.

Une attaque OHKO ne doit pas être simulée avec une puissance immense dans la formule normale. Les contrôles sont validés avant le K.-O. et le journal distingue le résultat OHKO.

## 9. Auto-K.-O. et attaques sacrificielles

Certaines attaques mettent le lanceur K.-O. par leur propre règle, indépendamment des dégâts infligés à la cible.

Le snapshot contient une branche dédiée pour `selfdestruct: 'always'`, avec un traitement historique différent en génération 4. En Gen9, le sacrifice intervient dans la séquence d'exécution prévue avant la résolution de l'impact.

Il faut distinguer sacrifice volontaire, recul après impact, coût de PV et K.-O. causé par un effet secondaire ou une capacité. Cette distinction modifie l'ordre des événements et les effets déclenchés à la mise K.-O.

## 10. K.-O. et séquence après dégâts

L'application des dégâts ne signifie pas que tous les effets de l'attaque sont terminés. La séquence doit préserver :
1. application des dégâts à chaque cible ;
2. enregistrement des dégâts et des attaques reçues ;
3. résolution des K.-O. selon la génération et le contexte ;
4. événements de mise à jour ;
5. effets secondaires après attaque ;
6. recul éventuel du lanceur ;
7. événements de sortie d'urgence ;
8. clôture de l'action et contrôle de fin de combat.

Pour les attaques multi-coups, la poursuite ou l'arrêt des coups suivants dépend des règles de l'attaque et de l'état de la cible. Ne pas redémarrer une nouvelle attaque indépendante à chaque coup.

Les dégâts de zone sont suivis par cible. Un seul total global ne suffit pas pour calculer correctement drain, recul, capacités et objets.

## 11. Données à conserver et journal

Pour chaque attaque : identifiant et source, cibles touchées, dégâts effectivement appliqués, dégâts cumulés par cible, nombre de coups, nature des dégâts, historique utile aux ripostes, soin de drain obtenu, recul/crash, K.-O. et événements déclenchés, résultat final.

L'interface affiche les événements transmis par le moteur ; elle ne recalcule pas les dégâts, le drain ou le recul.

## 12. Points de vigilance

- Ne pas appliquer la formule standard aux dégâts fixes, callbacks et OHKO.
- Calculer le drain sur les dégâts réellement infligés.
- Calculer le recul proportionnel sur le total de l'attaque.
- Ne pas appliquer le recul une fois par coup multi-coups.
- Ne pas utiliser une fraction universelle pour les dégâts d'échec.
- Conserver l'historique nécessaire aux ripostes.
- Distinguer auto-K.-O., recul, coût de PV et dégâts d'échec.
- Préserver l'ordre des événements et contrôles de K.-O.

## 13. Sources inspectées et limites

Snapshot : `fffbaec21d70695badea6bdf6b6c2d2747c56954`.

Fichiers :
- `sim/battle-actions.ts` : calcul des dégâts, `applyRecoilDamage`, multi-coups et OHKO ;
- `sim/battle.ts` : `spreadDamage`, drain, soin et application des PV ;
- `data/moves.ts` : `drain`, `recoil`, `damage`, `damageCallback`, `ohko`, `hasCrashDamage`, `onMoveFail`, `selfdestruct` ;
- `sim/pokemon.ts` : état PV et historique des attaques reçues.

Documents connexes : `GEN9_MOVE_RESOLUTION_FUNCTIONAL_SPECIFICATION.md`, `GEN9_DAMAGE_POWER_AND_STAT_MODIFIERS.md`, `GEN9_STATUS_AND_VOLATILE_CONDITIONS.md`, `GEN9_POKEMON_BATTLE_INSTANCE_INITIALIZATION.md`, `GEN9_SWITCHING_ENTRY_HAZARDS_AND_FAINT_REPLACEMENT.md`.

Analyse statique du snapshot épinglé uniquement. Aucun combat n'a été simulé exhaustivement, aucune équivalence exhaustive avec les cartouches Nintendo n'est certifiée et aucun moteur Sunset Arise n'a été programmé.
