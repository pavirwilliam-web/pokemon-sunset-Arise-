# Validation du schéma des événements de présentation

Date : 21 décembre 2026  
Statut : règles documentaires à appliquer lors de l'implémentation.  
Schéma normatif : [`schemas/battle-presentation-event.schema.json`](schemas/battle-presentation-event.schema.json)  
Catalogue normatif : [`BATTLE_PRESENTATION_EVENT_CATALOG.md`](BATTLE_PRESENTATION_EVENT_CATALOG.md)

## 1. Version et périmètre

Le schéma utilise JSON Schema Draft 2020-12 et décrit la version `schemaVersion: 1` de l'enveloppe d'événement. Il couvre les 26 identifiants canoniques du catalogue.

La validation structurelle vérifie la forme et les types des données. Elle ne prouve ni la véracité d'un résultat de combat ni la validité d'une transition métier. Seul le domaine combat peut publier un événement comme fait confirmé.

## 2. Règles structurelles

Tout événement doit respecter les règles suivantes :

- Tous les champs de l'enveloppe sont obligatoires : `eventId`, `eventType`, `schemaVersion`, `battleId`, `sequence`, `turn`, `actorId`, `targetIds` et `payload`.
- `schemaVersion` vaut exactement `1`.
- `eventType` doit correspondre à l'un des identifiants canoniques du catalogue.
- Les identifiants opaques sont des chaînes non vides ; les noms affichés et traductions sont résolus par les catalogues de contenu.
- `sequence` est un entier strictement positif.
- `turn` est un entier positif ou `null` lorsqu'aucun tour ne s'applique.
- `actorId` est un identifiant ou `null` pour un événement global sans acteur.
- `targetIds` est un tableau d'identifiants uniques ; un événement global peut avoir une liste vide.
- `payload` doit respecter le schéma propre à son `eventType`.
- Les propriétés inconnues sont refusées dans l'enveloppe et dans les payloads versionnés.

Un champ optionnel absent n'est pas équivalent à `null`. Lorsqu'un champ accepte explicitement `null`, cette valeur conserve le sens défini par le catalogue.

## 3. Contrôles sémantiques complémentaires

Ces contrôles dépassent les capacités du JSON Schema et doivent être effectués par le validateur de journal ou le domaine émetteur :

1. **Identité du combat** : `battleId` correspond au flux courant ; aucun événement d'un autre combat ne peut y être injecté.
2. **Identité des participants** : acteur, cibles et emplacements référencent des instances présentes ou historiquement valides dans ce combat.
3. **Ordre** : `sequence` augmente strictement pour un même journal. Une séquence déjà consommée est un doublon ; une séquence reçue en avance est mise en attente dans une limite bornée ou déclenche une resynchronisation. Le lecteur ne réordonne jamais les faits selon la durée des animations.
4. **Idempotence** : un `eventId` déjà traité ne déclenche aucune seconde présentation. Le domaine garantit son unicité dans le journal du combat.
5. **Cohérence des variations de PV** : pour les événements de dégâts/soins, `amount` représente la variation effective des PV, pas une puissance brute ou un calcul intermédiaire. Si `hpBefore` et `hpAfter` sont fournis, leur différence doit correspondre à `amount` et au sens de l'événement.
6. **Statistiques** : chaque `stagesDelta` est non nul et respecte les plafonds de paliers déjà appliqués par le domaine. Une tentative sans changement réel ne produit pas `battle.stat.changed`.
7. **Statuts** : `statusId` et `statusClass` correspondent au catalogue de statuts ; l'événement décrit une transition réellement appliquée ou retirée.
8. **Ressources** : les identifiants de capacités, attaques, objets, Ball, espèces, météo et terrain existent dans la version de contenu compatible avec le combat.
9. **Transitions** : entrée, retrait, K.-O., capture et fin de combat concordent avec l'état autoritaire du domaine.
10. **Confidentialité** : les identifiants opaques ne contiennent pas de nom, adresse, courriel, jeton, identifiant de compte ou autre donnée personnelle.

## 4. Contrôles de sécurité

Le validateur et le lecteur doivent :

- refuser les types d'événements inconnus et les propriétés supplémentaires ;
- imposer des limites de taille au message JSON, à la profondeur, aux tableaux et aux chaînes avant traitement ;
- refuser tout script, expression exécutable, HTML, URL externe, chemin absolu ou chemin de ressource libre dans les payloads ;
- résoudre les médias uniquement via le catalogue de ressources approuvé ;
- ne jamais interpréter les données d'événement comme une commande métier ;
- isoler les erreurs d'animation : une donnée invalide peut supprimer ou remplacer sa présentation, jamais interrompre ou annuler la simulation ;
- journaliser les erreurs techniques sans exposer de données privées.

Les limites opérationnelles (taille maximale d'un message, profondeur JSON, durée de conservation des identifiants dédupliqués) seront fixées lors de la conception du protocole réseau. Elles ne sont pas inventées ici.

## 5. Évolution du contrat

- Toute modification incompatible des champs, types, contraintes ou identifiants exige une nouvelle version de schéma.
- Un nouveau type d'événement exige une entrée au catalogue, une branche de schéma et des tests de validation.
- Un consommateur ne doit pas supposer qu'un événement inconnu est équivalent à un événement connu.
- Les migrations doivent être explicites ; aucune conversion silencieuse d'un résultat métier n'est autorisée.
- Le producteur et le consommateur négocient ou vérifient une version compatible avant d'échanger des événements.

## 6. Cas de test minimaux

| Cas | Résultat attendu |
|---|---|
| Événement valide pour chacun des 26 types | Accepté par le schéma. |
| Champ obligatoire absent | Refusé. |
| `schemaVersion` différente de 1 | Refusé. |
| `eventType` inconnu | Refusé. |
| Propriété supplémentaire dans l'enveloppe | Refusée. |
| Propriété supplémentaire dans un payload | Refusée. |
| `sequence` égal à zéro ou négatif | Refusé. |
| Identifiant vide | Refusé. |
| `targetIds` contenant un doublon | Refusé. |
| `stagesDelta` égal à zéro ou hors limites | Refusé. |
| Dégâts avec `amount` nul ou négatif | Refusés. |
| Événement déjà consommé | Ignoré par la déduplication, sans seconde animation. |
| Événement reçu dans le désordre | Mis en attente de façon bornée ou resynchronisé ; jamais appliqué comme résultat métier. |
| Ressource de présentation manquante | Fallback visuel/audio ; combat inchangé. |
| Animation interrompue | Combat et sauvegarde inchangés. |

## 7. Limite de cette étape

Le schéma et ces règles constituent un contrat documentaire testable, pas un validateur exécuté. Aucun moteur de combat, lecteur d'animation, code de validation, média officiel ou ressource tierce n'est intégré par cette étape.
