# P1.04 — Extraction des interactions concrètes depuis la bible du scénario

**Projet :** Pokémon Sunset Arise  
**Responsable :** IA2 — P1  
**Date de revue :** 22 décembre 2026  
**Statut :** extraction documentaire initiale ; les règles générales P1-04-A à H ne sont pas arbitrées par ce document.  
**Source primaire :** `docs/scenario/FAN_GAME_SCENARIO_BIBLE.md` (transcription propriétaire de 60 pages).  
**Règles transversales :** `docs/EXPLORATION_AND_OVERWORLD_SYSTEMS_SPECIFICATION.md` §§5.1–5.3 ; `docs/battle/GEN9_ADVENTURE_BATTLE_FLOW_AND_SAVE_STATE.md` (B2) §1.4.

## 1. Méthode et niveaux de preuve

Cette extraction identifie uniquement les interactions décrites explicitement dans la bible et les décisions canoniques qui la précèdent. Elle ne crée aucun PNJ, service, dialogue, objet, déclencheur ou effet.

Les statuts utilisés sont :
- **CANONICAL_DECISION** : règle expressément confirmée par une décision propriétaire intégrée à la bible.
- **SCENARIO_EXPLICIT** : action ou séquence écrite dans la transcription, sans que tous ses paramètres soient nécessairement arbitrés.
- **PARTIAL_CONTENT** : l'interaction est attestée, mais un ou plusieurs champs requis restent absents.
- **CROSS_SOURCE_RULE** : règle fonctionnelle établie dans une spécification P1/B2, à appliquer à l'interaction concernée.
- **OWNER_DECISION_PENDING** : dépend d'un arbitrage général P1.04-A à H ou d'une précision du propriétaire.

Les numéros de ligne ci-dessous désignent la version de la bible contrôlée le 22 décembre 2026. Les numéros de page de la transcription sont ajoutés lorsqu'ils sont visibles. Une mention narrative ne constitue pas une règle générique applicable à toutes les interactions.

## 2. Registre des interactions extraites

| ID de travail | Cible / famille | Interaction attestée | Conditions / déclencheur attestés | Résultat / effets attestés | Champs encore inconnus | Preuve |
|---|---|---|---|---|---|---|
| P1-04-EXT-01 | Watson — dialogue / quête d'histoire | Première audience : Watson explique la situation puis dirige le héros vers le professeur ; après le choix du partenaire, Cynthia renvoie le héros vers Watson ; seconde audience : Watson donne des informations sur la colonie et dirige le héros vers les échoppes. | Séquence d'ouverture ; le héros arrive sans Pokémon, puis revient après avoir choisi son partenaire. | Dialogue d'exposition, orientation vers le professeur, retour vers Watson et ouverture de l'exploration libre ; orientation vers les échoppes. | Portée exacte des déclencheurs, répétabilité des audiences, conséquences d'une revisite et état de dialogue après progression. | Bible, p. 10–11, lignes 554–577 ; détail de quête lignes 622–626. SCENARIO_EXPLICIT / PARTIAL_CONTENT. |
| P1-04-EXT-02 | Échoppes du centre-ville — service / commerce | La responsable présente l'artisanat, le commerce et l'introduction des quêtes. Les magasins achètent des ressources récoltées et des objets fabriqués, et vendent des biens. | Après la seconde audience avec Watson, qui envoie le héros au centre-ville. | Présentation des systèmes ; achats/ventes et échanges commerciaux sont décrits au niveau narratif. | Identité des commerces, catalogue, prix, stocks, conditions d'accès, transaction/refus/annulation, répétabilité. Ne pas déduire le catalogue de cette scène. | Bible, p. 10–11, lignes 575–590. SCENARIO_EXPLICIT / PARTIAL_CONTENT. |
| P1-04-EXT-03 | Cynthia — dialogue / transfert de Pokémon | Le joueur peut revenir voir Cynthia ; elle propose des listes de huit Pokémon à capturer et rapporter. Il peut aussi lui remettre librement des Pokémon capturés. | Retour volontaire auprès de Cynthia ; les listes sont proposées à chaque passage selon le texte. | Les Pokémon remis sont gardés par Cynthia et ne reviennent pas au joueur. La décision canonique DEC-SC-13 confirme le transfert définitif, la séparation de la collection de Cynthia et du PC du joueur, et l'absence de récupération ultérieure. | Déclenchement exact d'une liste, fréquence de renouvellement, validation des huit espèces, récompenses détaillées et procédure d'annulation avant remise. | Bible, p. 11, lignes 595–605 ; décision canonique DEC-SC-13, lignes 48–52. CANONICAL_DECISION pour le caractère définitif ; PARTIAL_CONTENT pour la transaction complète. |
| P1-04-EXT-04 | Soigneur du marché — service de soin | Le héros reçoit des soins au marché central d'Unovar au début ; après une défaite contre Luc à la sortie d'Unovar, il revient automatiquement au centre-ville et le soigneur soigne ses Pokémon contre des Poké $. | Début de l'aventure ; ou défaite dans la rencontre de Luc explicitement décrite. | Équipe soignée ; paiement en Poké $ dans le cas de défaite contre Luc. | Montant exact, interaction/confirmation, cas de solde insuffisant pour cette scène et généralisation à d'autres défaites (explicitement non autorisée par la décision). | Décision canonique du 21-12-2026, lignes 32–34 ; bible, p. 11, lignes 611–613. CANONICAL_DECISION / PARTIAL_CONTENT. |
| P1-04-EXT-05 | Dominants — rencontre spéciale / obstacle et capacité de terrain | Le joueur suit des pistes, fournit des objets ou réalise une épreuve propre à certains Dominants, puis les affronte ; les Dominants apaisés donnent les capacités qui ouvrent des chemins. Exemples : offrir des Baies Nanab à Zarude ; recharger Zeraora avec des pierres électriques ; retrouver les masques d'Ogerpon. | Prérequis de progression propres à chaque rencontre ; séquences et lieux décrits dans la route du Monde sauvage. | Combat, apaisement et obtention de la capacité correspondante ; ouverture des chemins selon les capacités. | Détection/proximité et cible d'interaction, modalité exacte d'activation, consommation des objets, état après échec/interruption et répétabilité. | Bible, p. 45, lignes 2226–2245 ; p. 48–49, lignes 2397–2455 ; décision canonique DEC-SC-11, lignes 41–42. SCENARIO_EXPLICIT / PARTIAL_CONTENT. |
| P1-04-EXT-06 | Mewcaf — remise des clés / recrutement de services | Après le monde des Hommes, Watson remet au héros la boutique Mewcaf. Cinq personnages cachés peuvent être retrouvés et recrutés ; chacun demande une somme d'argent et des ressources, puis ouvre son service après installation. | Fin du monde des Hommes ; découverte du personnage, écoute de ses conditions, réunion de l'argent et des ressources, retour à Mewcaf. | Cinq services nommés : maître des capacités, marchand des EV, vendeur de CT, vendeur d'objets à tenir, éleveur. Mewcaf donne aussi accès au PC du héros. | Positions des cinq personnages, sommes/ressources demandées, catalogues/prix, règles d'accès, séquence transactionnelle et interruptions. La bible indique que ces données seront complétées plus tard. | Bible, p. 36–37, lignes 1813–1857. SCENARIO_EXPLICIT / PARTIAL_CONTENT. |
| P1-04-EXT-07 | Watson — déclenchement de la jonction / Coliseum | Une décision canonique indique qu'après les trois barres à 70 % ou plus, le héros doit retourner parler à Watson ; cette interaction lance la quête du Coliseum. | Trois seuils atteints : huit badges, 17 plaques et tous les Dominants affrontés/apaisés une première fois. | Lancement de la quête du Coliseum et de l'histoire du tournoi. | La bible décrit aussi une lettre de Watson remise par un messager à Mewcaf lorsque les seuils sont atteints ; séquence exacte entre lettre, retour/parler à Watson et départ au Coliseum à réconcilier sans inventer une étape. | Décision canonique, lignes 28–30 ; bible, lignes 2496–2503. CANONICAL_DECISION / SOURCE_RECONCILIATION_REQUIRED. |
| P1-04-EXT-08 | Quêtes de recrutement Mewcaf — dialogue / service | Chaque recrutement constitue une quête : retrouver le personnage caché, écouter sa condition, réunir argent et ressources, le ramener à Mewcaf ; il s'installe et ouvre son service. | Conditions et ressources propres au personnage ; lieux non encore fixés dans la bible. | Service du personnage disponible après recrutement. | Répétabilité, refus, abandon, paiement partiel, interruption, échec et persistance détaillée. | Bible, p. 36–37, lignes 1820–1857. SCENARIO_EXPLICIT / PARTIAL_CONTENT. |

## 3. Règle spéciale à ne pas généraliser

B2 §1.4 établit que le combat contre un Pokémon Dominant commence uniquement après une interaction directe du joueur avec lui. Cette règle est un invariant de rencontre spécial (CROSS_SOURCE_RULE). Elle ne prouve pas que les autres rencontres, PNJ, services, objets ou transitions doivent utiliser le même déclencheur.

Les étapes propres aux Dominants (pister, offrir une baie, recharger, retrouver un masque, remonter des courants) restent les conditions de contenu écrites dans la bible. Le déclencheur de démarrage du combat doit rester conforme à B2 §1.4.

## 4. Contradiction / séquence à clarifier

La décision canonique en tête de la bible indique qu'une fois les trois barres à 70 %, le héros doit retourner parler à Watson et que cette interaction lance la quête du Coliseum (lignes 28–30). Le déroulé de la jonction précise qu'au même seuil le héros est averti par une lettre de Watson, portée par un messager à Mewcaf (lignes 2501–2503).

Ces deux éléments peuvent représenter deux étapes successives, mais la source contrôlée ne l'explicite pas dans le passage cité. Ne pas choisir silencieusement entre :
- lettre à Mewcaf puis interaction avec Watson ;
- retour direct auprès de Watson ;
- autre séquence explicitement confirmée par le propriétaire.

État : SOURCE_RECONCILIATION_REQUIRED ; aucun déclencheur n'est modifié.

## 5. Ce que cette extraction ne résout pas

Cette extraction ne tranche aucun des arbitrages P1-04-A à H :
- sélection et priorité entre plusieurs cibles ;
- distance, orientation et accessibilité ;
- activation automatique ou explicite ;
- répétition et état après interaction ;
- annulation et interruption ;
- persistance ;
- conflit interaction / transition ;
- hiérarchie entre invariants, exceptions scénaristiques, règles de famille et règles globales.

Elle ne fixe aucune distance, coordonnée, hitbox, modalité de contrôle, comportement d'interface, modèle de données ou mécanisme de persistance technique. Ces éléments relèvent des arbitrages propriétaires ou de P2/P4/P5 selon leur nature.

## 6. Dépendances et prochaines preuves

1. Les huit arbitrages P1-04-A à H restent en attente du propriétaire ou d'une source approuvée qui les tranche.
2. Les positions des cinq personnages Mewcaf, leurs coûts et ressources restent explicitement reportés à la section « Données de jeu » après les trois scénarios.
3. Les catalogues et prix des services Mewcaf restent à extraire d'une source propriétaire complémentaire ; les cinq types de services sont connus, pas leurs offres complètes.
4. Les interactions d'objets/décor et les transitions concrètes ne sont pas encore suffisamment spécifiées par les passages extraits ici ; elles doivent être ajoutées lorsqu'une source précise les décrit.
5. La séquence de déclenchement du Coliseum doit être clarifiée avec le propriétaire ou une version canonique complète.
6. Les champs d'interaction inconnus doivent rester « à confirmer » ; l'absence d'une valeur n'est pas une autorisation de l'inventer.

## 7. Sources croisées

- `docs/scenario/FAN_GAME_SCENARIO_BIBLE.md` — transcription propriétaire de 60 pages, lignes indiquées par interaction.
- `docs/EXPLORATION_AND_OVERWORLD_SYSTEMS_SPECIFICATION.md` §§5.1–5.3 — taxonomie, fiche minimale et arbitrages globaux.
- `docs/battle/GEN9_ADVENTURE_BATTLE_FLOW_AND_SAVE_STATE.md` (B2) §1.4 — déclenchement direct du combat contre un Dominant.
- `docs/P1_04_INTERACTION_RULES_DECISION_BRIEF.md` — options A–H et critères de clôture.
- `docs/P1_OWNER_DECISION_REGISTER.md` — état des décisions propriétaire.
