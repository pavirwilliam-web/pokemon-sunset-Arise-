# P1.04 — Note de décision fonctionnelle sur les interactions du monde

**Responsable :** IA2 — P1  
**Statut :** analyse préparatoire ; aucune règle de ce document n'est approuvée tant que le propriétaire ne l'a pas confirmée.  
**Périmètre :** règles fonctionnelles communes aux interactions hors combat, sans spécifier le moteur, les collisions, les contrôles physiques ou l'interface technique.

## 1. Sources et invariants conservés

La référence fonctionnelle est `EXPLORATION_AND_OVERWORLD_SYSTEMS_SPECIFICATION.md` §§5.1–5.3. Elle distingue six familles : dialogue/PNJ, service, objet/décor, passage/transition, obstacle/capacité de terrain, rencontre spéciale par interaction directe.

B2 §1.4 impose que le combat contre un Pokémon dominant commence uniquement après une interaction directe du joueur. Cette règle spéciale est conservée et ne doit pas être remplacée par une activation automatique générique.

Les dialogues, personnages, services, objets, obstacles, conditions et conséquences concrètes doivent provenir du scénario ou d'une décision explicite. La présente note n'en crée aucun.

## 2. Analyse des décisions ouvertes

### P1-04-A — Sélection et priorité des cibles

| Modèle | Avantage fonctionnel | Risque / question à trancher |
|---|---|---|
| Cible choisie explicitement par le joueur | Évite qu'un objet ou PNJ voisin soit activé par erreur. | Suppose une affordance de sélection et doit définir comment la cible est indiquée. |
| Cible la plus proche | Règle facile à expliquer. | La proximité seule peut sélectionner une cible non souhaitée lorsque plusieurs éléments sont groupés. |
| Priorité par famille | Permet de privilégier certains types de cibles. | Peut surprendre et exige une table de priorité approuvée, notamment près d'une porte et d'un PNJ. |
| Règle par interaction/scénario | Fidèle aux situations particulières. | Augmente le volume de données et nécessite une valeur explicite pour chaque interaction. |

**Question propriétaire :** quelle règle est globale et quelles exceptions sont permises ? Une priorité ne doit pas être inférée de l'ordre de déclaration des objets.

### P1-04-B — Distance, orientation et accessibilité

| Modèle | Avantage fonctionnel | Risque / question à trancher |
|---|---|---|
| Règle commune | Comportement prévisible et homogène. | Peut ne pas convenir à toutes les familles d'interaction. |
| Paramètres par famille | Distingue naturellement PNJ, objets, passages et obstacles. | Requiert des paramètres fonctionnels par famille. |
| Conditions par interaction | Reproduit exactement les cas scénarisés. | Nécessite une source explicite et rend la configuration plus détaillée. |

**Question propriétaire :** faut-il une exigence d'orientation pour toutes les interactions ou seulement certaines ? Les distances numériques relèvent du réglage technique P2/P4/P5 et ne sont pas proposées ici.

### P1-04-C — Déclenchement

| Modèle | Avantage fonctionnel | Risque / question à trancher |
|---|---|---|
| Action explicite du joueur | Réduit les déclenchements accidentels et rend l'intention claire. | Ajoute une action à effectuer pour chaque interaction concernée. |
| Activation automatique au contact | Peut fluidifier les passages ou événements simples. | Risque de lancer un dialogue, service ou événement non souhaité. |
| Modèle hybride par famille | Peut réserver l'automatisme aux transitions et garder les autres actions explicites. | La liste des familles automatiques doit être approuvée ; aucune n'est présumée. |

**Invariant :** la rencontre de Dominant reste explicitement initiée par interaction directe du joueur, conformément à B2.

### P1-04-D — Répétition et état après interaction

Les options sont : toujours répétable ; consommée après réussite ; répétabilité déclarée pour chaque interaction ; ou état conditionnel lié au scénario.

Le système de contenu doit au minimum pouvoir distinguer les états documentaires suivants : disponible, indisponible/verrouillé, en cours, résolu/consommé, réinitialisé. Cette liste est un vocabulaire de description, pas une machine à états imposée ni la preuve que toutes les interactions utilisent tous ces états.

**Question propriétaire :** la répétabilité est-elle définie globalement, par famille ou uniquement par interaction ? Une interaction terminée ne doit pas être déclarée répétable sans règle ou source.

### P1-04-E — Annulation et interruption

| Modèle | Conséquence | Question à trancher |
|---|---|---|
| Annulable avant le premier effet | Le joueur peut renoncer avant engagement. | Quels événements constituent le premier effet ? |
| Reprise après interruption | Une interaction peut être suspendue et reprise. | Quels états et effets sont conservés ? |
| Atomique, non annulable après démarrage | Évite les états partiels. | À quel moment exact l'engagement commence-t-il ? |
| Règle par famille / scénario | S'adapte au dialogue, service, transition ou événement. | Chaque interaction doit déclarer la règle et les effets déjà appliqués. |

Aucun remboursement, rollback, duplication ou répétition automatique n'est supposé.

### P1-04-F — Persistance

| Modèle | Conséquence | Question à trancher |
|---|---|---|
| État local à la zone | L'état peut être recalculé ou réinitialisé en quittant la zone. | Est-ce acceptable pour un objet consommé ou un événement ? |
| État de campagne sauvegardé | L'état survit au changement de zone et au chargement de campagne. | Quels états doivent être persistés ? |
| Persistance par interaction | La source précise la durée et les conditions de réinitialisation. | Nécessite une définition explicite pour chaque élément. |

Les drapeaux de scénario et états de quête déjà sauvegardés par B2 restent soumis à leurs propres règles ; cette décision n'autorise pas à modifier leur portée.

### P1-04-G — Conflit interaction / transition

Les modèles sont : interaction prioritaire ; transition prioritaire ; sélection explicite du joueur ; ou priorité définie par famille. Le propriétaire doit confirmer notamment le cas d'une cible interactive placée dans l'emprise d'une porte ou d'une sortie. Aucun ordre implicite n'est ajouté.

### P1-04-H — Hiérarchie entre règle globale, famille et scénario

Plusieurs niveaux de règles sont possibles : une règle générale commune, une exception applicable à une famille (par exemple les services ou les passages), puis une exception propre à une interaction définie par le scénario. La documentation actuelle autorise ces niveaux mais ne dit pas lequel prévaut en cas de contradiction.

**Hiérarchie candidate à confirmer par le propriétaire :**
1. invariant fonctionnel explicitement approuvé et identifié comme non dérogeable (notamment B2 §1.4 pour l'interaction directe avec un Dominant) ;
2. règle explicite propre à une interaction/scène, si elle est autorisée à déroger aux règles générales ;
3. règle approuvée de la famille concernée ;
4. règle globale par défaut.

**Question propriétaire :** approuver cette hiérarchie, en proposer une autre, ou interdire les dérogations entre niveaux. Toute dérogation doit être explicite, sourcée et limitée à son périmètre ; l'ordre de déclaration dans un fichier ne constitue jamais une priorité. Cette hiérarchie est une proposition de gouvernance fonctionnelle, pas une règle actuellement adoptée.


## 3. Matrice minimale de cohérence par famille

| Famille | Source du comportement concret | Déclencheur à documenter | Résultat à documenter | Répétition / persistance |
|---|---|---|---|---|
| Dialogue / PNJ | Scénario et dialogue | Action, contact ou condition sourcée | Dialogue et conséquences prévues | À extraire ou arbitrer |
| Service PNJ | Spécification du service et scénario | Ouverture/accès au service | Opération, coûts et effets prévus | À extraire ou arbitrer |
| Objet / décor | Scénario ou fiche d'objet | Examiner, utiliser ou condition prévue | Texte, objet, drapeau ou effet prévu | À extraire ou arbitrer |
| Passage / transition | Données de carte et scénario | Activation du passage | Zone/point d'arrivée source | À extraire ou arbitrer |
| Obstacle / capacité | Liste approuvée des capacités et obstacles | Action et prérequis sourcés | Passage, changement d'état ou refus | À extraire ou arbitrer |
| Rencontre spéciale | B2 et données de rencontre | Interaction directe requise pour Dominant | Démarrage du combat défini par B2 | Règles B2 ; ne pas remplacer par un déclencheur générique |

## 4. Cas fonctionnels d'acceptation à couvrir après arbitrage

Ces cas sont des exigences de vérification documentaire/fonctionnelle ; ils ne prétendent pas décrire des comportements déjà implémentés.

1. **Deux cibles voisines :** lorsque PNJ et objet sont simultanément accessibles, le choix de cible suit la politique approuvée et n'active pas silencieusement l'autre cible.
2. **Cible inaccessible :** une cible qui ne satisfait pas les conditions de portée/orientation approuvées ne produit pas son effet.
3. **Interaction répétée :** une interaction consommée/résolue suit son état déclaré ; aucune récompense ou conséquence ne peut être dupliquée par une répétition non autorisée.
4. **Interruption :** quitter ou fermer une interaction respecte la politique d'annulation approuvée ; les effets déjà appliqués et les coûts sont cohérents avec cette politique.
5. **Changement de zone / chargement :** l'état suit la règle de persistance approuvée et les drapeaux de campagne définis par B2.
6. **Dominant :** aucun combat de Dominant ne commence sans interaction directe du joueur (B2 §1.4).
7. **Passage et cible voisine :** le conflit suit la priorité ou le choix explicite approuvé ; aucune transition involontaire.
8. **Service indisponible :** les conditions de service proviennent de sa source et le refus ne crée pas de coût ou d'effet non documenté.
9. **Conflit entre niveaux de règle :** lorsqu'une règle générale, une règle de famille et une exception scénaristique divergent, le résultat suit la hiérarchie explicitement approuvée ; aucune dérogation implicite n'est appliquée et l'invariant B2 §1.4 reste respecté.

## 5. Critères de clôture documentaire P1.04

P1.04 pourra être proposé à la clôture documentaire seulement lorsque :

- les décisions P1-04-A à P1-04-H ont une réponse explicite du propriétaire ou une source Sunset Arise approuvée qui les tranche ;
- la hiérarchie entre invariants, exceptions scénaristiques, règles par famille et règles globales est explicite ;
- les exceptions par famille sont listées sans contradiction ;
- les interactions concrètes extraites du scénario ont une source, une cible/famille, des conditions, un déclencheur, un résultat, les effets/coûts, l'état après interaction et la règle d'interruption/persistance ;
- les renvois vers B2 (notamment les Dominants), les quêtes, services, objets et transitions sont cohérents ;
- les cas fonctionnels ci-dessus sont traçables à des règles approuvées.

La validation moteur, contrôles, collisions, interfaces et tests pratiques reste hors de la clôture documentaire P1 et relève des phases techniques appropriées.

## 5.1 État du travail IA2 et dépendances externes

**Travail documentaire IA2 effectué :**
- classification des six familles d'interaction et invariants B2 recensés ;
- fiche minimale et contrôles de complétude par famille établis dans la spécification d'exploration ;
- huit arbitrages A–H formulés avec options, impacts et limites ;
- matrice de cohérence et huit cas d'acceptation définis ;
- critères de clôture documentaire explicités.

**Ce qui ne peut pas être clôturé par IA2 seul :**
- arbitrages A–H non encore approuvés par le propriétaire ou sourcés dans une règle Sunset Arise existante ;
- extraction initiale de huit interactions concrètes réalisée depuis la bible intégrée ; les détails manquants, les données de contenu reportées et la séquence du Coliseum restent à compléter ou clarifier ;
- coordonnées, collisions, détection, hitboxes, contrôles et interface technique réservés aux phases P2/P4/P5.

Aucun test d'exécution n'est revendiqué. Le fait que les cas d'acceptation soient rédigés signifie qu'ils sont prêts à être vérifiés après arbitrage ; cela ne signifie pas qu'ils ont été exécutés ni validés.

## 6. Actions suivantes

1. Le propriétaire répond aux identifiants P1-04-A à P1-04-H dans `P1_OWNER_DECISION_REGISTER.md`, ou fournit une source existante qui tranche les points.
2. IA2 reporte uniquement les décisions explicitement approuvées dans la spécification hors combat.
3. Compléter l'extraction des interactions concrètes depuis la bible et résoudre les séquences contradictoires avec le propriétaire, sans réécrire le scénario.
4. IA2 réconcilie ensuite P1.04 et l'audit consolidé P1.17. Aucun statut de clôture n'est anticipé.


## 7. Extraction initiale depuis la bible du scénario — 22 décembre 2026

La copie de référence de la bible étant désormais intégrée dans `docs/scenario/FAN_GAME_SCENARIO_BIBLE.md`, IA2 a publié `docs/P1_04_SCENARIO_INTERACTION_EXTRACTION.md`. Cette extraction recense huit interactions concrètes : audiences de Watson, échoppes, transferts de Pokémon à Cynthia, soins au marché, séquences de Dominants, remise/recrutement Mewcaf, services ouverts par les recrues et déclenchement de la jonction/Coliseum. Chaque entrée distingue décision canonique, séquence explicitement racontée, champs absents et dépendances d'arbitrage.

Un point de séquence reste à clarifier : la décision canonique indique un retour/parler à Watson lorsque les trois barres atteignent 70 %, tandis que le déroulé de la jonction mentionne une lettre de Watson remise à Mewcaf. Les deux événements peuvent être successifs, mais l'ordre n'est pas établi par le passage contrôlé. Aucun choix n'a été inventé. Les arbitrages P1-04-A à H restent ouverts ; P1.04 n'est pas clôturée.
