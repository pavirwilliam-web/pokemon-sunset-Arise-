# P1.15 — Note de décision fonctionnelle sur le cycle de vie des quêtes

**Responsable :** IA2 — P1  
**Statut :** analyse préparatoire ; les options et exemples de ce document ne sont pas approuvés par le propriétaire.  
**Périmètre :** règles fonctionnelles générales des quêtes et progression du protagoniste ; aucun contenu narratif ou technique n'est créé.

## 1. Sources et invariants déjà établis

Sources contrôlées :
- `EXPLORATION_AND_OVERWORLD_SYSTEMS_SPECIFICATION.md` §§7.1–7.4 ;
- B2 `GEN9_ADVENTURE_BATTLE_FLOW_AND_SAVE_STATE.md` §§7.3 et 12.3 ;
- B4 `GEN9_ADVENTURE_REWARDS_AND_PROGRESSION.md` §8 ;
- P2 `ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md` §§4 et 6, uniquement pour la propriété et l'isolation des données de campagne.

Les règles déjà établies sont :
1. une quête attribuée apparaît dans un onglet dédié ;
2. le joueur choisit quand la réaliser ;
3. les objectifs et conditions nécessaires sont suivis ;
4. la validation peut être automatique, nécessiter un retour au PNJ donneur ou suivre une procédure propre à la quête ;
5. la récompense prévue est attribuée après validation ;
6. les quêtes peuvent attribuer des ressources, des Poképièces et de l'expérience au protagoniste, mais pas d'expérience directe aux Pokémon ;
7. les quêtes débloquées, en cours et terminées sont conservées dans l'état de campagne ;
8. le protagoniste possède une expérience distincte de celle des Pokémon et un niveau de Dresseur compris entre 1 et 5 maximum ; les seuils restent inconnus.

Le modèle P2 confirme que les quêtes, drapeaux de scénario et états de PNJ appartiennent à la campagne du profil. Il ne définit pas le cycle de vie des quêtes ni leurs règles de gameplay.

## 2. Décisions encore nécessaires

### P1-15-A — Échec, abandon, suspension et reprise

Les sources ne définissent pas :
- les conditions qui font échouer une quête ;
- si le joueur peut abandonner volontairement une quête ;
- si une quête interrompue reste en cours, est suspendue ou revient à un état antérieur ;
- si la progression des objectifs est conservée lors d'une suspension, d'un changement de zone, d'une défaite ou d'un rechargement ;
- si une quête échouée ou abandonnée peut être reprise.

**Question propriétaire :** quels états et transitions sont autorisés pour chaque type de quête ? Une quête ne doit pas être déclarée échouée, abandonnée ou réinitialisée sans règle explicite.

### P1-15-B — Sémantique et agrégation des objectifs

Les sources imposent le suivi des objectifs, mais ne disent pas :
- si les objectifs sont séquentiels, parallèles ou mixtes ;
- si tous les objectifs sont obligatoires ou si certains sont alternatifs/facultatifs ;
- comment sont évalués les groupes d'objectifs (tous, un parmi plusieurs, seuil, ordre) ;
- si des objectifs peuvent être cachés, révélés progressivement ou facultatifs ;
- comment les compteurs, répétitions d'événements et conditions d'échec sont évalués.

**Question propriétaire :** quelles règles générales existent et lesquelles doivent être déclarées individuellement dans chaque quête ? Le scénario peut définir la structure concrète sans qu'une règle universelle soit inventée.

### P1-15-C — Prérequis, branches et chaînes

Les sources ne fixent pas :
- les dépendances entre quêtes ;
- les conditions de déblocage et les branches exclusives ou cumulables ;
- la différence entre quête disponible, débloquée et attribuée, si ces états doivent être distincts ;
- les conséquences d'une quête prérequise échouée ou abandonnée.

**Question propriétaire :** les dépendances sont-elles uniquement scénaristiques ou existe-t-il des règles globales de chaîne et de branche ?

### P1-15-D — Quêtes simultanées et journal

Le joueur choisit quand réaliser les quêtes attribuées, mais aucune limite n'est documentée sur :
- le nombre de quêtes pouvant être en cours ;
- la coexistence de plusieurs quêtes avec objectifs suivis ;
- l'ordre d'affichage, les catégories ou les priorités du journal ;
- les conflits entre objectifs simultanés portant sur un même événement.

**Question propriétaire :** existe-t-il une limite ou une priorité générale, ou le scénario détermine-t-il ces aspects pour chaque quête ?

### P1-15-E — Répétition, expiration et réinitialisation

Les règles ne disent pas si une quête est unique, répétable, réinitialisable ou limitée dans le temps. Elles ne fixent ni délai, ni calendrier, ni fréquence de renouvellement.

**Question propriétaire :** pour chaque catégorie de quête, préciser si elle est unique ou répétable, si elle expire, et les conditions de réinitialisation. Ne pas transposer automatiquement les systèmes de quêtes quotidiennes d'autres jeux.

### P1-15-F — Progression du protagoniste

B2/B4 fixent un niveau de Dresseur de 1 à 5 maximum et une barre d'expérience distincte. Les seuils et les récompenses/déblocages restent inconnus.

À fournir ou arbitrer :
- seuil d'EXP requis pour atteindre les niveaux 2, 3, 4 et 5 ;
- règle de dépassement éventuel du seuil maximal ;
- récompenses ou déblocages associés à chaque niveau ;
- comportement si une récompense de quête fait franchir plusieurs seuils, si cela est possible selon les valeurs retenues.

Aucun seuil, bonus ou déblocage n'est proposé ici.

### P1-15-G — Services de gestion d'équipe et de PC

La revue précédente a identifié un manque de source sur les services de gestion d'équipe/PC et leurs interactions avec les quêtes. Il faut désigner les services réellement prévus, leurs conditions d'accès, leurs effets sur l'équipe et leur éventuel impact sur les objectifs ou états de quête.

Aucun service, lieu, PNJ ou règle d'accès n'est supposé par cette note.

## 3. Matrice de traçabilité des règles déjà établies

| Sujet | Source | Règle établie | Limite |
|---|---|---|---|
| Attribution / journal | Exploration §7.1 | Une quête attribuée apparaît dans un onglet dédié ; le joueur choisit quand la réaliser. | Déblocage et attribution concrète à extraire du scénario. |
| Objectifs | Exploration §7.1 | Objectifs et conditions suivis. | Agrégation, ordre, objectifs cachés/optionnels inconnus. |
| Validation | Exploration §7.2 | Automatique, retour au PNJ ou procédure spécifique. | Méthode à déclarer par quête. |
| Récompense | Exploration §7.2 et B4 §8 | Récompense attribuée après validation. | Contenu et montants à extraire du scénario/données. |
| EXP du protagoniste | B2 §7.3 ; B4 §8 | EXP indépendante ; niveaux 1 à 5 ; quêtes comme source d'EXP. | Seuils, récompenses et déblocages inconnus. |
| Persistance | B2 §12.3 ; P2 §4/§6 | États débloqué/en cours/terminé conservés dans la campagne du profil. | Détails de sauvegarde techniques P2 ; autres états de cycle non définis. |

## 4. Cas fonctionnels à vérifier après arbitrage

Ces cas sont des critères futurs de revue ; ils ne constituent pas des tests exécutés ni des règles approuvées.

1. **Validation automatique :** la quête n'est validée que lorsque les conditions documentées sont satisfaites.
2. **Validation par PNJ :** remplir les objectifs ne crédite pas la récompense avant le retour/validation exigé par la quête.
3. **Objectifs multiples :** l'agrégation respecte la règle approuvée (séquence, tous, alternatives ou conditions propres).
4. **Échec/abandon :** la transition et la conservation des objectifs suivent la politique approuvée ; aucun état n'est réinitialisé implicitement.
5. **Changement de zone/rechargement :** les états de quête suivent les règles de persistance de campagne approuvées.
6. **Quêtes simultanées :** un même événement ne satisfait que les objectifs auxquels il est effectivement applicable selon les règles et conditions déclarées.
7. **Répétition/expiration :** aucune réattribution, réinitialisation ou expiration n'intervient sans condition documentée.
8. **Récompense :** ressources, Poképièces et EXP protagoniste sont attribuées selon la définition de la quête ; aucune EXP Pokémon n'est ajoutée par défaut.
9. **Niveau maximal :** la progression respecte le plafond de niveau 5 et les seuils approuvés ; aucun niveau supplémentaire n'est créé.

## 5. Critères de clôture documentaire P1.15

P1.15 pourra être proposé à la clôture documentaire lorsque :
- les états et transitions de cycle de vie nécessaires sont définis ou explicitement déclarés non applicables ;
- la sémantique d'objectifs et les règles de validation sont cohérentes ;
- prérequis, branches, simultanéité, répétition et expiration sont définis ou explicitement renvoyés au scénario ;
- la courbe de progression du protagoniste jusqu'au niveau 5 est fournie ;
- les services d'équipe/PC retenus sont sourcés et leurs frontières avec les quêtes sont explicites ;
- les quêtes concrètes extraites du scénario ont une source, des objectifs, conditions, validation, récompenses et états traçables ;
- B2/B4, la spécification exploration et le modèle P2 ne se contredisent pas.

La validation technique de la persistance, de l'interface, des notifications et du suivi d'objectifs reste hors de la clôture documentaire P1.

## 6. Actions suivantes

1. Le propriétaire répond aux décisions P1-15-A à P1-15-G dans `P1_OWNER_DECISION_REGISTER.md`, ou fournit une source Sunset Arise approuvée qui les tranche.
2. À réception de la copie de référence du scénario, IA2 extrait les quêtes sans réécrire le scénario et identifie les règles propres à chaque quête.
3. IA2 réconcilie les règles confirmées dans la spécification exploration et B2/B4 si nécessaire, puis met à jour P1.17.
4. Aucune proposition de ce brief n'est active avant approbation explicite.

## 7. Hors périmètre

Aucun PNJ, dialogue, quête, objectif, récompense, montant, seuil d'EXP, service, lieu ou calendrier n'a été inventé. Aucun code, POC, test pratique, intégration ou choix technique n'a été effectué.
