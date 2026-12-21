# Correspondance événements → animations, audio et fallbacks

Date : 21 décembre 2026  
Statut : matrice de conception documentaire ; aucune ressource média n'est déclarée intégrée par ce document.  
Références normatives : [catalogue des événements](BATTLE_PRESENTATION_EVENT_CATALOG.md), [schéma JSON](schemas/battle-presentation-event.schema.json), [contrat des animations](BATTLE_PRESENTATION_ANIMATION_DATA_CONTRACT.md), [audit d'acquisition](BATTLE_ANIMATIONS_AND_SFX_ACQUISITION_AUDIT.md).

## 1. Règles de lecture de cette matrice

Cette matrice définit quelle famille de présentation doit être recherchée pour chaque événement. Elle ne prétend pas qu'un fichier existe déjà ni que sa licence est validée.

- **Animation dédiée** : séquence propre à l'événement ou à son identifiant de contenu.
- **Animation partagée** : séquence générique réutilisée pour plusieurs contenus.
- **Audio dédié** : bruitage propre à l'action/au contenu lorsqu'il existe et que la source demandée le fournit.
- **Audio partagé** : cue générique commun à plusieurs événements.
- **Silence** : choix valide lorsqu'aucun son n'est nécessaire ou confirmé.
- **Fallback** : présentation minimale originale, stable et lisible si la ressource dédiée manque, échoue au chargement ou est désactivée.

Le domaine combat a déjà confirmé le fait avant que la présentation correspondante soit jouée. L'animation ne prédit pas un résultat et ne retarde ni la simulation, ni le réseau, ni la sauvegarde.

## 2. Profils et identifiants de présentation

Les clés ci-dessous sont des identifiants logiques proposés. Elles ne sont pas des chemins de fichiers ni des références à des médias déjà acquis.

| Profil / famille | Clé logique proposée | Règle |
|---|---|---|
| Transition d'ouverture | `common.battle-intro` | Entrée en scène et installation de l'interface. |
| Transition de fin | `common.battle-result` | Affiche uniquement le résultat autoritaire. |
| Départ d'attaque | `move.{moveId}.windup` | Préparation/lancement, si la séquence possède une phase distincte. |
| Impact d'attaque | `move.{moveId}.impact` | Effet d'impact propre à l'attaque ; variantes par cible si nécessaire. |
| Attaque générique | `fallback.move.{visualClass}` | Effet original classé par famille visuelle (contact, projectile, rayon, onde, statut, zone, etc.). |
| Dégâts | `common.damage.{visualClass}` | Feedback d'impact partagé ; ne remplace pas l'animation d'attaque. |
| Soin | `common.heal.{visualClass}` | Effet de soin original partagé. |
| K.-O. | `common.faint` | Transition visuelle de mise K.-O. |
| Capacité | `ability.activation-banner` | Bandeau latéral inspiré de Gen8 ; contenu texte/icône résolu par ID. |
| Objet | `item.use.{itemCategory}` | Animation de l'objet selon sa catégorie. |
| Statistiques | `common.stat-change.gen5` | Hausse/baisse dans le style de Noir/Blanc et N2B2. |
| Statut | `status.{statusId}.applied` / `status.{statusId}.cleared` | Effet et icône propres à la condition. |
| Entrée/retrait | `common.pokemon-enter` / `common.pokemon-withdraw` | Envoi, apparition, rappel et retrait. |
| Méga-Évolution | `mechanic.mega-evolution` | Séquence dédiée, puis révélation de la forme confirmée. |
| Météo/terrain | `environment.weather.{weatherId}` / `environment.terrain.{terrainId}` | Transition et ambiance persistante. |
| Capture | `capture.ball.{ballId}.{phase}` | Lancer, absorption, secousses, échec ou réussite selon le résultat. |
| Fuite | `common.battle-flee` | Clôture visuelle de la rencontre. |

`visualClass` et `itemCategory` sont des classifications de présentation calculées à partir des identifiants de contenu et d'une table de correspondance locale versionnée ; elles ne sont pas des champs supplémentaires de l'événement v1 et ne sont jamais fournies par un client distant. Elles ne changent pas les règles de combat.

## 3. Matrice complète des événements

| Événement | Animation principale | Audio attendu | Fallback |
|---|---|---|---|
| `battle.started` | `common.battle-intro` | Cue court d'entrée en combat, si validé | Transition simple + texte « Combat ! » |
| `battle.turn.started` | Aucun effet lourd ; mise à jour discrète de l'interface | Silence par défaut | Mise à jour textuelle du tour |
| `battle.turn.completed` | Aucun effet lourd ; fin de séquence de tour | Silence par défaut | Mise à jour d'interface |
| `battle.ended` | `common.battle-result` | Cue victoire/défaite/fuite/capture selon résultat | Écran de résultat statique avec texte |
| `battle.move.started` | `move.{moveId}.windup` si défini | Son de préparation propre au move si existant | Pose de préparation courte ; sinon aucune animation anticipée |
| `battle.move.resolved` | `move.{moveId}.impact` ou séquence complète si aucun départ séparé | Son d'attaque Gen9 Scarlet/Violet associé au move, si identifié et autorisé | `fallback.move.{visualClass}` + cue original partagé |
| `battle.move.missed` | Feedback de raté, sans impact sur la cible | Cue partagé de raté, si nécessaire | Texte de raté et bref mouvement de recul/évaporation |
| `battle.move.blocked` | Effet de protection/blocage correspondant à `reasonId` | Cue de blocage partagé, si nécessaire | Texte de blocage + indicateur statique |
| `battle.damage.applied` | `common.damage.{visualClass}` | Impact court partagé ou son de l'attaque déjà joué ; éviter la double lecture | Flash doux / déplacement bref + barre PV |
| `battle.heal.applied` | `common.heal.{visualClass}` | Cue de soin partagé | Barre PV animée + icône de soin |
| `battle.pokemon.fainted` | `common.faint` | Cue K.-O. partagé | Disparition douce + texte K.-O. |
| `battle.ability.activated` | `ability.activation-banner` ; style du bandeau latéral Gen8 | Son d'annonce Gen8 uniquement si identifié ; sinon cue original partagé ou silence | Bandeau statique avec nom et icône |
| `battle.item.used` | `item.use.{itemCategory}` | Son d'utilisation selon la catégorie, à identifier séparément | Icône d'objet + message d'utilisation |
| `battle.stat.changed` | `common.stat-change.gen5` ; variante hausse/baisse | Cue de hausse/baisse à déterminer ; ne pas supposer qu'il est Gen5 | Flèche/couleur + texte localisé |
| `battle.status.applied` | `status.{statusId}.applied` | Son propre au statut si confirmé, sinon cue partagé discret | Icône de statut + message |
| `battle.status.cleared` | `status.{statusId}.cleared` | Cue de guérison partagé ou silence | Retrait d'icône + message |
| `battle.pokemon.entered` | `common.pokemon-enter` ; animation d'envoi initial ou de remplacement selon `reason` | Son de Ball/envoi si identifié et autorisé | Apparition du sprite + nom du Pokémon |
| `battle.pokemon.withdrawn` | `common.pokemon-withdraw` | Son de rappel si identifié et autorisé | Retrait du sprite sans effet complexe |
| `battle.mega.started` | `mechanic.mega-evolution` : activation et transformation | Séquence sonore de Méga-Évolution si droits validés ; sinon cue original | Flash/silhouette originale puis révélation de la forme confirmée |
| `battle.mega.completed` | Fin de `mechanic.mega-evolution` et révélation de la forme | Pas de second son si déjà joué pendant la séquence | Mise à jour immédiate du sprite + nom de forme |
| `battle.weather.changed` | `environment.weather.{weatherId}` | Ambiance météo en boucle à volume bas, si disponible | Teinte/fond simple + texte météo |
| `battle.terrain.changed` | `environment.terrain.{terrainId}` | Cue de transition ponctuel ; boucle facultative si conçue | Indicateur de terrain + texte |
| `battle.capture.attempted` | `capture.ball.{ballId}.throw` puis phase d'absorption/oscillation si le résultat le permet | Son de lancer/aspiration, à valider | Ball générique originale + message |
| `battle.capture.failed` | `capture.ball.{ballId}.failed` | Son d'échec de capture si identifié | Ouverture de Ball simplifiée + message |
| `battle.capture.succeeded` | `capture.ball.{ballId}.succeeded` | Son de capture réussie si identifié | Ball fermée + confirmation texte |
| `battle.fled` | `common.battle-flee` | Cue de fuite partagé ou silence | Transition simple + message de fuite |

## 4. Éviter les doubles animations et les doubles sons

Un même fait peut produire plusieurs événements : attaque, dégâts, changement de statistique ou K.-O. Il faut éviter que le consommateur joue deux fois le même impact.

Règles :
1. `battle.move.started` ne joue que la préparation/lancement ; il ne joue jamais un impact ou un son de réussite anticipé.
2. `battle.move.resolved` déclenche l'animation d'attaque ou sa phase d'impact selon le profil choisi. Si le move est multi-cibles ou multi-coups, les sous-impacts sont liés à l'événement de résolution via les indices de cible/coup définis par le domaine.
3. `battle.damage.applied` anime la variation de PV et un feedback d'impact secondaire léger. Il ne rejoue pas automatiquement le son complet du move.
4. Un son d'attaque est attaché à l'action/move et non à chaque cible, sauf si la conception audio du move prévoit explicitement plusieurs impacts.
5. `battle.ability.activated` annonce l'activation ; les dégâts/soins/statistiques causés par la capacité utilisent leurs propres événements.
6. `battle.item.used` annonce l'objet ; les résultats (soin, statut retiré, réanimation, boost) utilisent leurs événements propres.
7. `battle.mega.started` joue la séquence ; `battle.mega.completed` ne rejoue pas la séquence et confirme visuellement la forme.
8. Les transitions météo/terrain ne rejouent pas à chaque tour si l'état n'a pas changé.
9. La déduplication par `eventId` s'applique avant toute lecture audio ou visuelle.

## 5. Priorités d'acquisition et statuts

Les statuts d'acquisition sont indépendants du niveau de conception :

- `not-searched` : aucune recherche ciblée effectuée.
- `candidate-found` : piste trouvée, contenu exact non inspecté.
- `inventoried` : fichiers et dépendances recensés.
- `rights-pending` : conditions d'utilisation/redistribution à confirmer.
- `rights-cleared-owner-reported` : autorisation rapportée par le propriétaire du projet, non vérifiée indépendamment dans ce dépôt.
- `converted` : conversion effectuée vers le format neutre.
- `visually-reviewed` : rendu contrôlé dans le style cible.
- `runtime-tested` : lecture testée dans le moteur cible.
- `approved` : revue finale et crédits/conditions enregistrés.

Ne jamais transformer `candidate-found` ou `inventoried` en `approved` par simple présence dans une archive. Les droits d'un outil d'extraction ne couvrent pas les médias extraits d'un jeu.

## 6. Priorité de réalisation documentaire

1. **Socle commun** : intro/fin, dégâts, soin, K.-O., entrée/retrait, raté/blocage.
2. **Attaques** : établir la table exhaustive par ID d'attaque, animation pixel art et son Gen9 ; les lacunes sont explicitement marquées.
3. **Effets de combat** : capacités, objets, statistiques, statuts, météo et terrain.
4. **Mécanique spéciale** : Méga-Évolution.
5. **Capture et fuite** : séquences Ball complètes, avec les différentes phases.

Cette priorité est un ordre de travail documentaire et d'acquisition, pas une priorité d'exécution du moteur.

## 7. Éléments explicitement non résolus

- L'inventaire exhaustif par ID d'attaque et la disponibilité réelle des sons Gen9 individuels.
- L'identification des sons Gen8 de navigation du sac, qui relève de l'interface et non de ce seul catalogue de combat.
- Les fichiers exacts pour les annonces de capacités Gen8, les variations de stats Gen5, les Balls et les objets.
- La validation des droits, conversions, crédits et dépendances pour chaque média.
- Les durées et timings exacts des séquences ; ils seront déterminés par tests visuels/audio et accessibilité, pas inventés dans cette matrice.

Aucun média tiers ou officiel n'est copié, converti ou publié par ce document. Aucun code de lecteur d'animation n'est implémenté.


## Familles d'effets réutilisables

Les familles visuelles et sonores, leurs variantes et les règles de composition sont définies dans [`BATTLE_PRESENTATION_SHARED_EFFECT_FAMILIES.md`](BATTLE_PRESENTATION_SHARED_EFFECT_FAMILIES.md). Ce catalogue complète la matrice sans ajouter de nouveaux événements au schéma v1.

## Classification des attaques par ID

La première classification de toutes les 685 entrées d'attaques de la base Gen9 disponible est publiée dans [`GEN9_MOVE_PRESENTATION_CLASSIFICATION.md`](GEN9_MOVE_PRESENTATION_CLASSIFICATION.md), avec la table détaillée `../../data/battle/gen9_move_presentation_classification.json`. Elle distingue les familles partagées, les candidates dédiées et les niveaux de confiance ; elle reste à revoir visuellement et ne prouve pas la disponibilité de chaque attaque dans Scarlet/Violet.
