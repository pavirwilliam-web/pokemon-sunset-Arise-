# Contrat de données — animations et présentation des combats

Date : 21 décembre 2026  
Statut : proposition d'architecture documentaire, à valider avant implémentation.  
Périmètre : présentation visuelle et audio des combats. Ce contrat ne calcule jamais les règles Pokémon.

## 1. Décision de séparation

Le moteur de combat demeure l'autorité sur les règles, les événements et les résultats. Le système de présentation reçoit des événements déjà résolus et les traduit en séquences visuelles/sonores.

Flux logique :

1. Le domaine combat émet un événement de présentation stable (ex. attaque confirmée, dégâts appliqués, capacité activée, changement de statistique).
2. L'adaptateur de présentation résout l'identifiant vers une définition d'animation.
3. Le lecteur de séquence charge les ressources référencées et joue les pistes visuelles/audio.
4. À la fin ou à l'interruption, il signale la fin de présentation ; il ne modifie jamais HP, PP, précision, statut, priorité, ordre des tours ou résultat du combat.

Les événements visuels peuvent être ignorés ou remplacés par une présentation simplifiée si les performances ou l'accessibilité l'exigent. Le résultat métier reste identique.

## 2. Format de définition proposé

Format canonique : JSON versionné, indépendant du moteur. Les durées sont exprimées en millisecondes. Les positions sont exprimées dans un repère logique de scène normalisé (0 à 1) ou relatif à un ancrage nommé ; aucune coordonnée d'écran physique ne doit être enregistrée dans les données de contenu.

Exemple illustratif (ressources fictives, non importées) :

```json
{
  "schemaVersion": 1,
  "id": "move.aura-sphere",
  "kind": "move",
  "presentationEvent": "battle.move.resolved",
  "styleProfile": "ds-pixel",
  "durationMs": 1800,
  "tracks": [
    {
      "id": "charge",
      "layer": "foreground",
      "anchor": "user",
      "startMs": 0,
      "durationMs": 650,
      "steps": [
        { "atMs": 0, "op": "show", "asset": "fx/aura/glow-blue" },
        { "atMs": 100, "op": "emit", "asset": "fx/particles/aura", "count": 8 },
        { "atMs": 600, "op": "hide" }
      ]
    },
    {
      "id": "impact",
      "layer": "effects",
      "anchor": "target",
      "startMs": 650,
      "durationMs": 450,
      "steps": [
        { "atMs": 0, "op": "show", "asset": "fx/aura/impact" },
        { "atMs": 350, "op": "fade", "to": 0 }
      ]
    }
  ],
  "audio": [
    { "atMs": 0, "asset": "sfx/moves/aura-sphere-charge", "bus": "battle-effects" },
    { "atMs": 650, "asset": "sfx/moves/aura-sphere-hit", "bus": "battle-effects" }
  ],
  "fallback": "generic.energy-projectile",
  "accessibility": {
    "reducedMotionFallback": "static-impact",
    "muteGroup": "battle-effects"
  },
  "provenance": {
    "status": "illustrative",
    "sourceId": null,
    "licenseStatus": "not-applicable-example",
    "credits": []
  }
}
```

Les opérations listées sont un vocabulaire conceptuel de départ, pas une API de moteur déjà implémentée. Le schéma définitif devra les valider strictement.

## 3. Champs obligatoires

| Champ | Rôle |
|---|---|
| `schemaVersion` | Version du contrat et migration |
| `id` | Identifiant stable et unique |
| `kind` | move, ability, stat-change, status, item, mechanic, environment, common |
| `presentationEvent` | Événement métier qui déclenche la présentation |
| `styleProfile` | Profil artistique compatible (ex. ds-pixel) |
| `durationMs` | Durée maximale nominale |
| `tracks` | Pistes visuelles ordonnées/temporisées |
| `audio` | Pistes sonores temporisées |
| `fallback` | Présentation générique si ressource indisponible |
| `provenance` | Source, droits, crédits et état de validation |

Chaque piste possède un identifiant, une couche, un ancrage, un début, une durée et des étapes. Une étape doit être une opération autorisée par le lecteur de séquence. Les ressources sont désignées par des identifiants de catalogue, jamais par des chemins absolus ou des URL arbitraires fournis par le contenu.

## 4. Catalogue de ressources

Les ressources sont décrites séparément des séquences afin qu'un effet partagé puisse être réutilisé.

Champs de catalogue recommandés :
- `assetId` : identifiant stable ;
- `type` : sprite, spritesheet, mask, background, particle, sound ;
- `uri` : chemin relatif dans le dépôt de ressources du jeu ;
- `format`, `width`, `height`, `frameCount`, `frameRate` si applicables ;
- `anchorDefaults` et `paletteProfile` ;
- `sourceId`, `author`, `licenseStatus`, `licenseEvidence`, `credits` ;
- `validationStatus` : inventoried, rights-cleared, converted, visually-reviewed, runtime-tested, approved.

Une animation ne peut être déclarée prête à intégrer que si toutes ses dépendances sont résolues, ses droits sont clarifiés et son rendu a été validé. Une simple présence dans un inventaire ne vaut pas validation.

## 5. Types d'événements de présentation

La liste initiale est désormais normalisée dans le [catalogue des événements de présentation](BATTLE_PRESENTATION_EVENT_CATALOG.md), qui fait foi pour les identifiants, les déclencheurs et les payloads.

Familles couvertes :
- cycle global : `battle.started`, `battle.turn.started`, `battle.turn.completed`, `battle.ended` ;
- attaques : `battle.move.started`, `battle.move.resolved`, `battle.move.missed`, `battle.move.blocked` ;
- PV et K.-O. : `battle.damage.applied`, `battle.heal.applied`, `battle.pokemon.fainted` ;
- capacités et objets : `battle.ability.activated`, `battle.item.used` ;
- statistiques et statuts : `battle.stat.changed`, `battle.status.applied`, `battle.status.cleared` ;
- entrée/sortie : `battle.pokemon.entered`, `battle.pokemon.withdrawn` ;
- transformations : `battle.mega.started`, `battle.mega.completed` ;
- environnement : `battle.weather.changed`, `battle.terrain.changed` ;
- capture et fuite : `battle.capture.attempted`, `battle.capture.failed`, `battle.capture.succeeded`, `battle.fled`.

Chaque événement transporte uniquement le contexte nécessaire à l'affichage : identifiants d'acteurs, cible, identifiant d'attaque/effet et résultat déjà calculé. L'enveloppe commune, les payloads autorisés, l'ordre causal, la déduplication et les fallbacks sont définis dans le catalogue. Aucun événement ne transporte une commande permettant de recalculer ou de modifier le résultat.

## 6. Règles de lecture et robustesse

- Le lecteur valide le schéma et refuse les opérations inconnues.
- Les durées, nombres de particules, tailles et volumes sont bornés.
- Les ressources manquantes déclenchent le fallback, jamais un blocage du combat.
- Les séquences ne peuvent pas appeler du code arbitraire, exécuter du script ou charger une URL externe.
- Le lecteur gère pause, accélération, annulation, réduction des animations et coupure audio.
- Le système de combat n'attend pas une animation pour confirmer un résultat réseau ou persister un état.
- En multijoueur, les clients présentent le même événement autoritaire, mais chaque client peut adapter localement la qualité graphique.
- Les événements reçus en retard ou en double doivent être ignorés ou dédupliqués à partir d'un identifiant d'événement stable.

## 7. Profils de présentation ciblés

- Attaques : priorité à des animations pixel-art adaptées DS ; références Gen1–9 lorsqu'une adaptation cohérente existe, sinon références de présentation jusqu'à Gen5.
- Sons d'attaques : cible de référence Gen9 Écarlate/Violet, sous réserve des droits et de la disponibilité.
- Sons de sac/navigation : référence Gen8 Épée/Bouclier.
- Activation des capacités : référence visuelle Gen8 (bandeau latéral).
- Hausse/baisse de statistiques : référence Gen5 Noir/Blanc et N2B2.
- Méga-Évolution : séquence dédiée, ressources et autorisations à valider.
- Téracristallisation : hors périmètre de Sunset Arise.

Ces références décrivent des objectifs artistiques/fonctionnels ; elles n'autorisent pas la copie des ressources des jeux officiels.

## 8. Validation avant implémentation

1. Valider le contrat JSON et les identifiants d'événements avec l'architecture logique et le contrat de combat.
2. Définir le vocabulaire fermé des opérations de piste et leurs limites.
3. Définir le catalogue des ressources et le processus de provenance/licence.
4. Construire une animation de démonstration originale (attaque, impact, son) dans le profil DS pixel-art.
5. Tester fallback, réduction de mouvement, interruption, audio désactivé, faible performance mobile et événements réseau dupliqués.
6. Vérifier que la simulation et les sauvegardes donnent exactement le même résultat avec animation activée, désactivée ou interrompue.

Aucun moteur de rendu ni code d'exécution n'est choisi par ce document. L'implémentation attend la validation de l'architecture technique générale.


## 9. Catalogue des événements

Les identifiants canoniques, leurs conditions de publication et les données autorisées sont définis dans [BATTLE_PRESENTATION_EVENT_CATALOG.md](BATTLE_PRESENTATION_EVENT_CATALOG.md). Le catalogue complète ce contrat sans déplacer l'autorité du domaine combat vers la présentation.


## 10. Schéma formel des événements

Le schéma JSON version 1 des événements et ses règles de validation sont publiés dans [`schemas/battle-presentation-event.schema.json`](schemas/battle-presentation-event.schema.json) et [`BATTLE_PRESENTATION_EVENT_SCHEMA_VALIDATION.md`](BATTLE_PRESENTATION_EVENT_SCHEMA_VALIDATION.md). Le catalogue fonctionnel des types reste la référence pour leur signification et leur déclenchement.


## Correspondance des événements et des ressources

La matrice de correspondance entre événements, familles d'animations, bruitages et fallbacks est définie dans [`BATTLE_PRESENTATION_EVENT_ASSET_MAPPING.md`](BATTLE_PRESENTATION_EVENT_ASSET_MAPPING.md). Elle est documentaire : elle ne déclare aucun média acquis ou validé.


## Familles d'effets réutilisables

Les familles visuelles et sonores, leurs variantes et les règles de composition sont définies dans [`BATTLE_PRESENTATION_SHARED_EFFECT_FAMILIES.md`](BATTLE_PRESENTATION_SHARED_EFFECT_FAMILIES.md). Ce catalogue complète la matrice sans ajouter de nouveaux événements au schéma v1.