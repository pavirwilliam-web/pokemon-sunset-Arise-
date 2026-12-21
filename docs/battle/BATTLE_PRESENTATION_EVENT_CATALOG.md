# Catalogue normalisé des événements de présentation des combats

Date : 21 décembre 2026  
Statut : contrat documentaire proposé, à valider avant implémentation.  
Dépendances : [contrat de données des animations](BATTLE_PRESENTATION_ANIMATION_DATA_CONTRACT.md), [schéma JSON version 1](schemas/battle-presentation-event.schema.json), [règles de validation](BATTLE_PRESENTATION_EVENT_SCHEMA_VALIDATION.md), spécifications B2/B3 et architecture logique.  
Périmètre : événements affichables et audibles produits par un combat déjà résolu. Ce catalogue ne définit ni ne recalcule les règles Pokémon.

## 1. Règle d'autorité

Le domaine combat reste l'unique autorité sur les actions, les calculs, les effets, les PV/PP, les statuts, les statistiques, les changements de terrain et la fin du combat.

Le catalogue décrit **ce que l'interface peut présenter**, pas ce que le jeu doit décider. Un événement de présentation est publié seulement après que le domaine a validé le fait correspondant. Une animation manquante, coupée, accélérée ou désactivée ne change jamais le résultat.

Le lecteur consomme des événements immuables. Il ne renvoie aucune commande métier et n'a pas accès aux fonctions de calcul du combat.

## 2. Enveloppe commune d'un événement

Chaque événement destiné à la présentation utilise une enveloppe versionnée :

| Champ | Type conceptuel | Règle |
|---|---|---|
| `eventId` | chaîne opaque | Identifiant unique et stable pour la déduplication ; jamais réutilisé. |
| `eventType` | chaîne | Un identifiant de ce catalogue. |
| `schemaVersion` | entier | Version du format d'événement. |
| `battleId` | chaîne opaque | Identifie la rencontre, sans exposer de donnée de compte. |
| `sequence` | entier croissant | Ordre autoritaire dans le journal du combat. |
| `turn` | entier ou nul | Tour concerné ; nul pour les événements hors tour. |
| `actorId` | chaîne ou nul | Identifiant d'instance du Pokémon ou participant source. |
| `targetIds` | tableau | Zéro, une ou plusieurs cibles, dans l'ordre défini par le domaine. |
| `payload` | objet borné | Données minimales nécessaires à l'affichage, sans commande métier. |

Les noms de Pokémon, noms d'attaques, icônes et textes localisés sont résolus depuis les catalogues de contenu à partir d'identifiants stables. L'événement ne transporte pas de chemin de fichier, d'URL arbitraire, de script ou de texte HTML.

### 2.1 Données autorisées dans le payload

Selon le type, le payload peut contenir :
- un identifiant d'attaque, de capacité, d'objet, de statut, de météo ou de terrain ;
- un résultat déjà établi : réussite, échec, bloqué, immunisé, dégâts appliqués, soin appliqué, capture réussie ;
- une quantité déjà calculée à afficher (ex. variation de PV ou de statistique), sans formule ni données permettant de recalculer ;
- une catégorie visuelle, un identifiant de variante et des indices de cible ;
- un identifiant de ressource de présentation résolu par le catalogue.

Il ne contient jamais : graine RNG, formules, calculs intermédiaires secrets, commande d'action à exécuter, valeur de règle à appliquer, code, URL distante ou état persistant complet du Pokémon.

## 3. Catalogue des événements

Les identifiants ci-dessous sont les identifiants canoniques proposés. Les événements marqués « extension » complètent la liste initiale du contrat d'animation ; le contrat parent doit rester synchronisé avec ce catalogue.

### 3.1 Cycle global du combat

| Identifiant | Déclencheur autoritaire | Présentation attendue |
|---|---|---|
| `battle.started` | Le domaine a confirmé le démarrage de la rencontre et les participants actifs initiaux. | Transition d'entrée en combat, décor, interface et musique de combat. |
| `battle.turn.started` | Le domaine ouvre officiellement un nouveau tour. | Mise à jour du numéro de tour ou cue discret ; généralement sans animation lourde. |
| `battle.turn.completed` | Toutes les résolutions et vérifications du tour sont terminées. | Fin de séquence du tour, sans anticiper le tour suivant. |
| `battle.ended` | Le domaine a fixé l'état terminal et le résultat (victoire, défaite, égalité, fuite ou capture si le flux l'exige). | Transition de fin et écran de résultat. |
 
Le client ne déduit jamais la fin du combat de l'absence momentanée d'une demande d'action. Seul `battle.ended` annonce l'état terminal.

### 3.2 Attaques et résolution d'action

| Identifiant | Déclencheur autoritaire | Présentation attendue |
|---|---|---|
| `battle.move.started` | L'action d'attaque a été acceptée et son exécution commence. | Animation de préparation/lancement ; le lancement ne préjuge pas du succès. |
| `battle.move.resolved` | Le domaine a terminé la résolution de l'attaque et connaît son résultat. | Fin de l'attaque et éventuelle séquence spécifique au résultat. |
| `battle.move.missed` | Le domaine a établi que l'attaque a manqué sa cible. | Feedback de raté ; aucune déduction locale de précision. |
| `battle.move.blocked` | Le domaine a établi que l'action a été bloquée, protégée, annulée ou rendue impossible par un effet. | Feedback adapté à la raison déjà résolue. |

Une attaque multi-coups peut produire plusieurs événements d'impact/dégâts, chacun portant un ordinal de coup dans son payload. `battle.move.resolved` reste l'événement de clôture de la résolution de cette action. Une attaque qui échoue avant son lancement peut ne pas produire `battle.move.started`.

### 3.3 PV, dégâts, soins et K.-O.

| Identifiant | Déclencheur autoritaire | Présentation attendue |
|---|---|---|
| `battle.damage.applied` | Une variation négative de PV a effectivement été appliquée. | Impact, flash, animation de dégâts et mise à jour de la barre PV. |
| `battle.heal.applied` | Une variation positive de PV a effectivement été appliquée. | Effet de soin et mise à jour de la barre PV. |
| `battle.pokemon.fainted` | Le domaine a confirmé l'état K.-O. après résolution des effets qui doivent le précéder. | Animation de K.-O. et état visuel inactif. |

Le payload de dégâts/soins peut indiquer la variation affichable, la valeur avant/après déjà validée et la cause (attaque, météo, capacité, objet, effet résiduel). Ne pas présenter un dégât nul comme un événement `damage.applied`. Une même cible ne reçoit qu'un événement K.-O. par transition vers cet état ; les effets de résurrection et retour au combat sont gérés par leurs événements métier propres.

### 3.4 Capacités et effets déclenchés

| Identifiant | Déclencheur autoritaire | Présentation attendue |
|---|---|---|
| `battle.ability.activated` | Une capacité a réellement été activée par le domaine, au moment où son activation doit être annoncée. | Bandeau latéral de référence Gen8 Sword/Shield, nom/icône et éventuel effet visuel. |

Le payload peut préciser le détenteur, la capacité, la cible éventuelle, le contexte (entrée, attaque, impact, fin de tour) et si une annonce est requise. Les capacités passives sans annonce visible ne doivent pas générer artificiellement un bandeau. Une activation et son effet mécanique restent deux faits distincts : les effets de dégâts, soins ou statistiques produisent leurs propres événements.

### 3.5 Objets utilisés

| Identifiant | Déclencheur autoritaire | Présentation attendue |
|---|---|---|
| `battle.item.used` | Le domaine a validé l'utilisation et la consommation de l'objet. | Animation du dresseur/de l'objet, puis feedback correspondant à la cible. |

L'événement n'est émis que si l'objet a réellement été utilisé selon B3. Un choix invalide ou sans effet applicable, qui n'est pas consommé et ne fait pas perdre l'action, ne doit pas être présenté comme une utilisation réussie. Les effets obtenus (soin, statut retiré, statistique modifiée, Pokémon réanimé) sont annoncés par leurs événements dédiés.

### 3.6 Statistiques et statuts

| Identifiant | Déclencheur autoritaire | Présentation attendue |
|---|---|---|
| `battle.stat.changed` | Une ou plusieurs statistiques ont effectivement changé après application des limites et immunités. | Animation Gen5 Noir/Blanc et N2B2 de hausse/baisse, avec texte localisé. |
| `battle.status.applied` | Un statut principal ou une condition volatile a effectivement été appliqué(e). | Animation/icône/texte correspondant au statut. |
| `battle.status.cleared` | Un statut ou une condition affichée a effectivement été retiré(e). | Feedback de guérison ou de disparition de l'état. |

Pour les statistiques, le payload identifie chaque statistique, le sens et le nombre de crans déjà appliqués. Une tentative bloquée ou plafonnée sans changement ne produit pas `stat.changed`; si un message d'échec est nécessaire, il relève d'un événement de résultat de move ou d'un message de combat générique à définir. Pour les statuts, préciser la famille (principal/volatile) et l'identifiant de condition ; ne pas inférer une guérison à partir d'un simple changement d'icône.

### 3.7 Entrées, sorties et changements de Pokémon

| Identifiant | Déclencheur autoritaire | Présentation attendue |
|---|---|---|
| `battle.pokemon.entered` | Le Pokémon est officiellement placé sur un emplacement actif. | Envoi/entrée sur le terrain et apparition du sprite. |
| `battle.pokemon.withdrawn` | Le Pokémon quitte officiellement son emplacement actif. | Rappel/retrait du sprite. |

Le même couple d'événements sert à l'initialisation du combat et aux remplacements, avec un contexte `reason` borné (initial, switch volontaire, remplacement forcé, K.-O. ou effet). L'ordre des événements d'entrée doit respecter l'ordre autoritaire du domaine ; la présentation ne déclenche pas elle-même les capacités d'entrée. Une entrée ne doit pas être jouée deux fois à cause d'une initialisation et d'un changement dupliqués.

### 3.8 Méga-Évolution et transformations

| Identifiant | Déclencheur autoritaire | Présentation attendue |
|---|---|---|
| `battle.mega.started` | Le domaine a accepté l'activation de la Méga-Évolution. | Séquence dédiée de Méga-Évolution. |
| `battle.mega.completed` | Le domaine a confirmé la nouvelle forme et terminé la transformation mécanique. | Révélation de la forme finale et mise à jour du sprite. |

La séquence visuelle peut se terminer après que le résultat métier est déjà confirmé. Si elle est interrompue, le Pokémon reste dans sa forme autoritaire. La Téracristallisation est hors périmètre. Les autres changements de forme éventuels utilisent un événement générique seulement après spécification dédiée ; ils ne doivent pas être assimilés automatiquement à une Méga-Évolution.

### 3.9 Environnement du combat

| Identifiant | Déclencheur autoritaire | Présentation attendue |
|---|---|---|
| `battle.weather.changed` | Le domaine a appliqué un nouveau temps ou supprimé le temps actuel. | Transition météo et ambiance audio/visuelle. |
| `battle.terrain.changed` | Le domaine a appliqué ou retiré un terrain de combat. | Transition visuelle du terrain. |

Le payload indique l'identifiant de la météo/du terrain, la source si elle est pertinente et la durée déjà calculée si l'interface doit l'afficher. La présentation ne décrémente pas les durées et ne décide pas de leur expiration.

### 3.10 Capture et fuite

| Identifiant | Déclencheur autoritaire | Présentation attendue |
|---|---|---|
| `battle.capture.attempted` | Une tentative de capture a été acceptée et son résultat est en cours de résolution. | Lancer de Ball, absorption et séquence de secousses si applicable. |
| `battle.capture.failed` | Le domaine a confirmé l'échec de la tentative. | Ouverture/évasion du Pokémon et retour au combat. |
| `battle.capture.succeeded` | Le domaine a confirmé la capture et ses conséquences métier. | Fermeture réussie de la Ball et transition vers la suite du combat/résultat. |
| `battle.fled` | Le domaine a confirmé la fuite et la fin de la rencontre. | Animation/feedback de fuite et clôture. |

Les séquences de capture n'effectuent aucun calcul de probabilité. La consommation de la Ball, les restrictions de rencontre et la possibilité de fuite sont déjà décidées par le domaine conformément à B2/B6.

## 4. Ordre de présentation et causalité

1. Le domaine attribue un `sequence` strictement croissant à chaque fait publiable.
2. Le consommateur ignore un `eventId` déjà présenté ou un événement dont la séquence est déjà dépassée pour le même flux.
3. Les événements liés à une même action gardent leur ordre causal : démarrage, résultats par cible/coup, effets secondaires, K.-O./remplacements, puis clôture de l'action.
4. Les événements simultanés du point de vue du jeu sont ordonnés par le domaine ; le lecteur ne les réordonne pas selon la durée des animations.
5. Le résultat mécanique et la sauvegarde ne sont jamais bloqués par une file de présentation.
6. En multijoueur, les clients reçoivent le même journal autoritaire. La qualité, le volume et la durée locale des animations peuvent varier sans altérer l'ordre métier.
7. Un événement manquant dans un flux réseau ne doit pas être reconstitué à partir de l'animation précédente ; le client demande un état/journal cohérent via le protocole applicatif, à définir hors de ce catalogue.

La chronologie de présentation peut regrouper visuellement plusieurs événements adjacents, mais elle ne peut pas modifier leur ordre métier ni fusionner deux faits ayant des conséquences distinctes.

## 5. Fallbacks et accessibilité

- Chaque type d'événement possède une présentation générique minimale si son animation dédiée est absente.
- En mode réduction des mouvements, remplacer les déplacements/flashs intenses par un changement d'état statique et un texte clair.
- En mode muet, conserver les indices visuels et textuels.
- En mode performance réduite, diminuer particules, couches et durée ; ne jamais supprimer le feedback essentiel de résultat.
- Une annulation de séquence coupe uniquement la présentation ; elle ne revient pas sur les faits déjà confirmés.
- Les messages essentiels (raté, bloqué, dégâts, soin, K.-O., capture, fin) restent compréhensibles sans audio.

## 6. Événements non inclus volontairement

Ne pas publier un événement de présentation pour :
- une commande simplement sélectionnée mais pas encore acceptée ;
- une tentative d'effet qui n'a rien modifié, sauf si un événement de résultat textuel générique est défini séparément ;
- une animation anticipée qui pourrait laisser croire qu'un résultat non confirmé est acquis ;
- une opération interne du moteur sans conséquence visible ;
- une ressource manquante ou un échec de chargement (ce sont des diagnostics techniques, pas des événements de combat).

Les événements de dialogue, d'exploration, de capture directe hors combat et de présence multijoueur ne font pas partie de ce catalogue de combat. Ils auront leurs propres contrats si nécessaire.

## 7. Validation documentaire avant implémentation

- Vérifier la cohérence des identifiants avec le contrat d'animation, B2/B3 et les spécifications de combat.
- Valider les raisons et les payloads exacts avec les contrats de domaine ; cette étape ne doit pas inventer de règles de combat.
- Définir les limites de taille, le schéma JSON formel et la politique de version/migration.
- Définir les messages localisés et les ressources de fallback.
- Vérifier qu'un même journal donne le même résultat de combat avec animations activées, désactivées, ralenties ou interrompues.
- Tester les événements dupliqués, retardés et reçus dans le désordre au niveau du consommateur, sans déplacer l'autorité du domaine vers le client.

Aucun moteur de rendu, code d'exécution, ressource tierce ou média officiel n'est ajouté par ce document.


## 8. Schéma formel et validation

La structure exacte de l'enveloppe et les payloads autorisés par type sont définis dans [`schemas/battle-presentation-event.schema.json`](schemas/battle-presentation-event.schema.json). Les contrôles sémantiques, de sécurité, de version et les cas de test minimaux sont définis dans [`BATTLE_PRESENTATION_EVENT_SCHEMA_VALIDATION.md`](BATTLE_PRESENTATION_EVENT_SCHEMA_VALIDATION.md). Le schéma est version 1 et utilise JSON Schema Draft 2020-12.


## Correspondance des événements et des ressources

La matrice de correspondance entre événements, familles d'animations, bruitages et fallbacks est définie dans [`BATTLE_PRESENTATION_EVENT_ASSET_MAPPING.md`](BATTLE_PRESENTATION_EVENT_ASSET_MAPPING.md). Elle est documentaire : elle ne déclare aucun média acquis ou validé.


## Familles d'effets réutilisables

Les familles visuelles et sonores, leurs variantes et les règles de composition sont définies dans [`BATTLE_PRESENTATION_SHARED_EFFECT_FAMILIES.md`](BATTLE_PRESENTATION_SHARED_EFFECT_FAMILIES.md). Ce catalogue complète la matrice sans ajouter de nouveaux événements au schéma v1.