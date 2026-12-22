# P1 — Registre consolidé des décisions attendues du propriétaire

**Projet :** Pokémon Sunset Arise  
**Responsable de préparation :** IA2 — P1  
**Date de consolidation :** 21 décembre 2026  
**Statut :** registre consolidé ; les décisions explicitement approuvées sont signalées comme telles et les autres demandes restent ouvertes.

## 1. Objet et règles de lecture

Ce registre rassemble les décisions qui ne peuvent pas être prises par IA2 sans autorisation du propriétaire. Il vise à éviter les contradictions entre documents et à permettre une réponse point par point.

- **Établi** : règle déjà présente dans une source approuvée ou dans une spécification existante.
- **À arbitrer** : choix de conception dont la source ne fixe pas la réponse.
- **Proposition** : option de travail possible, non activée et non approuvée.
- Une réponse du propriétaire doit identifier le choix retenu ou fournir une règle alternative. Une absence de réponse ne vaut jamais approbation.
- Les valeurs et exemples ci-dessous n'ajoutent aucun contenu narratif, personnage, Pokémon ou asset au jeu.

## 2. Décisions P1.04 — interactions du monde

**Détail de l'analyse et cas d'acceptation :** voir `P1_04_INTERACTION_RULES_DECISION_BRIEF.md`. Cette note explicite les options, impacts et critères de clôture sans approuver de règle à la place du propriétaire. L'extraction initiale des interactions explicitement décrites dans la bible est consignée dans `P1_04_SCENARIO_INTERACTION_EXTRACTION.md` ; elle ne tranche pas les décisions A–H.



La spécification distingue dialogue/PNJ, service, objet/décor, passage, obstacle/capacité et rencontre spéciale. Le déclenchement direct d'un combat de Dominant décrit dans B2 reste inchangé.

| ID | Décision attendue | Choix à confirmer | État en attendant |
|---|---|---|---|
| P1-04-A | Sélection quand plusieurs cibles sont proches | Cible indiquée par le joueur ; cible la plus proche ; priorité définie par famille ; autre règle. | Aucune priorité globale inventée. |
| P1-04-B | Portée et orientation | Portée/orientation uniformes ; paramètres par famille ; règles propres à chaque interaction scénarisée. | Dépend du contenu et du moteur, aucune distance chiffrée fixée. |
| P1-04-C | Déclenchement | Action explicite ; contact automatique ; combinaison selon famille. | Aucun déclencheur générique présumé. |
| P1-04-D | Interactions répétées | Toujours répétable ; consommée après succès ; répétabilité définie par interaction. | Chaque interaction devra déclarer son état ; pas de répétition présumée. |
| P1-04-E | Annulation / interruption | Annulation libre avant effet ; interruption avec reprise ; interaction atomique non annulable ; règles par famille. | Aucun retour arrière ou effet partiel présumé. |
| P1-04-F | Persistance | État local à la zone ; état de campagne sauvegardé ; durée/condition propre à l'interaction. | Seuls les états déjà spécifiés dans les systèmes concernés sont conservés. |
| P1-04-G | Conflit entre interaction et transition | Interaction prioritaire ; transition prioritaire ; choix explicite du joueur ; priorité par famille. | Aucun ordre générique inventé. |
| P1-04-H | Hiérarchie entre niveaux de règles | Confirmer ou remplacer la hiérarchie candidate : invariant approuvé non dérogeable (dont B2 §1.4) ; exception explicite d'interaction/scénario ; règle de famille ; règle globale par défaut. | Proposition non approuvée ; aucune dérogation implicite ni priorité par ordre de déclaration. |

**Impact :** ces réponses déterminent le contrat général des interactions. La bible du scénario est désormais intégrée et une première extraction sourcée des interactions concrètes est disponible ; elle ne remplace pas les détails absents ni les arbitrages généraux. Voir `P1_04_SCENARIO_INTERACTION_EXTRACTION.md`.

## 3. Décisions P1.10 — Multi Exp (B4)

**Principe déjà établi dans B4 :** 100 % de l'EXP individuelle normale pour chaque participant admissible lorsque le Multi Exp personnalisé est actif, plus une enveloppe unique de 60 % de l'EXP du participant ayant porté le K.-O., distribuée aux Pokémon admissibles n'ayant jamais participé. Les réservistes ne reçoivent pas d'EV.

| ID | Décision attendue | Proposition actuelle à accepter ou remplacer | État en attendant |
|---|---|---|---|
| P1-10-A | Arrondi de l'enveloppe | E = floor(0,60 × X) puis division entière floor(E/n) ; reliquat non distribué. | Calcul proposé, non approuvé. |
| P1-10-B | Diviseur individuel s avec Multi Exp actif | s = 1 pour chaque participant admissible ; aucun partage Exp. Share Gen V parallèle. | Interprétation proposée, non approuvée. |
| P1-10-C | K.-O. sans auteur identifiable ou simultané | Aucune enveloppe si aucun participant de référence admissible ne peut être identifié ; autre règle possible à préciser. | Aucun bénéficiaire ou auteur fictif. |
| P1-10-D | Réserviste niveau 100 | Exclure le Pokémon niveau 100 du dénominateur n des réservistes admissibles. | Exclusion proposée, non approuvée. |
| P1-10-E | Portée temporelle de la participation et de la réserve pour chaque K.-O. | Confirmer que le statut participant et l'admissibilité à la réserve sont évalués séparément à l'instant du K.-O. : entrée ultérieure sans EXP individuelle rétroactive, mais part de réserve possible si le Pokémon était déjà membre de l'équipe et admissible à cet instant ; tout Pokémon ajouté après le K.-O. est exclu de ce calcul. | Proposition clarifiée dans B4 §2.2.1, décision propriétaire requise ; aucun statut participant rétroactif. |

**Coordination :** toute décision acceptée doit être répercutée dans B4 puis examinée par le responsable P2 dans le contrat P2.10. IA2 ne modifie pas le contrat P2.

## 4. Décision P1.11 — informations accessibles à l'IA adverse

B5 §1.4 est harmonisé avec §§8.2 et 10. La décision P1-11-A du 22 décembre 2026 remplace l'état conservatoire antérieur pour le seul profil fidèle documentaire.

| ID | Décision | Choix / portée | État |
|---|---|---|---|
| P1-11-A | Connaissance préalable de l'équipe complète | Le profil `Run&Bun-1.07-Documented-Fidelity` connaît la composition complète de l'équipe du joueur dès le début du combat ; le profil `Run&Bun-Inspired` ne reçoit pas cet accès par cette décision. | **APPROVED_WITH_SCOPE** — décision propriétaire du 22-12-2026. |
| P1-11-B | Étendue du scouting additionnel | Aucune donnée supplémentaire ; espèces seulement ; équipe complète ; champs précis définis par scénario/événement. | **À arbitrer** — aucun scouting additionnel n'est supposé. |

**Impact :** équité et difficulté tactique. Cela ne modifie pas les règles de combat ni ne permet d'accéder aux commandes futures ou aux tirages cachés.

## 5. Décisions P1.12 — roster, Primo et ressources Méga

| ID | Décision / entrée | Choix ou pièce attendue | État en attendant |
|---|---|---|---|
| P1-12-A | Roster des formes Méga | Pokédex régional / liste des formes réellement disponibles dans Sunset Arise, y compris variantes et exclusions. | Le catalogue Z-A/PokeAPI est une référence, pas le roster du jeu. |
| P1-12-B | Disponibilité Primo | Joueur, adversaires, les deux, ou aucune disponibilité jouable ; rencontres concernées. | La règle mécanique existe, mais son usage dans le contenu n'est pas présumé. |
| P1-12-C | Provenance des sprites EBDX | Autorisations écrites par artiste/fichier, droits d'adaptation, republication et distribution, crédits et restrictions. | Aucun import EBDX sans preuves traçables. |
| P1-12-D | Sprites Showdown existants | Confirmation/trace des autorisations rapportées, périmètre exact des fichiers et crédits. | La déclaration antérieure n'est pas une vérification indépendante ni une extension de droits. |
| P1-12-E | Animations Méga et Primo | Assets originaux autorisés, prestataire/source et licence, ou décision d'une présentation sans cinématique dédiée. | Aucun effet, son ou cinématique tiers présumé autorisé. |
| P1-12-F | Validation de la couverture | Validation du roster et des assets retenus, après contrôle visuel et technique dans le runtime cible. | Les inventaires techniques ne valent ni validation artistique ni test d'intégration. |

**Faits techniques à conserver (inventaire mis à jour) :** 57 formes Méga × 4 GIF Showdown sont présentes dans le dépôt ; 40 lignes techniques manquantes ont 4 PNG EBDX chacune dans le dépôt source externe. Les 160 PNG EBDX sont des strips d'animation, non des APNG ; le contrôle complémentaire établit 160/160 largeurs divisibles par la hauteur, mais Pyroar face shiny (69 frames contre 61) et Golurk face/dos (22/60) demandent de préserver les planches sans normalisation arbitraire. Le doublon Meowstic et les variantes shiny identiques de certaines formes doivent rester visibles dans le manifeste. Les deux formes Primo disposent chacune de 4 GIF de combat (Kyogre ID 10077, Groudon ID 10078) ; les icônes normales/contour des deux Orbes sont présentes. Sur 92 Méga-Gemmes, 47 icônes historiques existent en normal/contour, tandis que les 45 icônes Z-A / Mega Dimension sont absentes des deux variantes. Aucun asset de cinématique Méga/Primo n'a été identifié. Ces constats ne prouvent ni les droits, ni la qualité artistique complète, ni la compatibilité runtime.

## 6. Décisions P1.14 — économie et Mew Caf

| ID | Décision / entrée | Choix ou pièce attendue | État en attendant |
|---|---|---|---|
| P1-14-A | Source faisant autorité pour le Mew Caf | Fournir/désigner le document approuvé ou confirmer que la vente des six objets Pouvoir est sa seule fonction retenue. | Seule la vente des six objets Pouvoir est précisément attestée par B4. |
| P1-14-B | Catalogue et services du Mew Caf | Pour chaque article/service : catalogue, prix, conditions d'accès, stocks/limites et effets. | Aucun service supplémentaire ni prix n'est supposé. |
| P1-14-C | Fabrication, récolte et ressources | Direction approuvée le 21/12/2026 : nombreuses ressources récoltables/obtenables, avec une utilité pour presque toutes ; référence Z utilisée pour la variété des matériaux, pas pour prétendre connaître ses recettes non documentées ; exclusion des effets dépendant d'une mise en scène 3D (ex. fumigènes). | Direction générale enregistrée dans `CRAFTING_AND_HARVESTABLE_RESOURCES_SPECIFICATION.md` ; catalogue final, recettes/quantités, stations et emplacements restent à compléter. |
| P1-14-D | Marché central et commerce joueur | Fournir catalogues, prix, disponibilité, stocks, achats, ventes, remboursements, limites et restrictions de progression. | Aucune vente, limite, remise ou règle de remboursement inventée. |
| P1-14-E | Marchand bazar | Fournir liste éligible, taille des tirages, fréquence/déclencheur de renouvellement, prix et conditions d'accès. | Le tirage aléatoire depuis une liste dédiée est établi ; ses paramètres restent inconnus. |
| P1-14-F | Inventaire général hors combat | Désigner la spécification globale ou confirmer le périmètre, catégories, limites, empilement, stockage et usage hors combat. | B3 couvre le sac de combat, pas l'inventaire complet hors combat. |

## 7. Décisions P1.15 — quêtes et progression du protagoniste

| ID | Décision / entrée | Choix ou pièce attendue | État en attendant |
|---|---|---|---|
| P1-15-A | Échec, abandon, suspension et reprise | Définir les états/transitions applicables, les conditions d'échec/abandon et la conservation de progression. | Aucun état ou reset non documenté n'est appliqué. |
| P1-15-B | Sémantique des objectifs | Définir séquence/parallélisme, règles tous/alternatifs, objectifs facultatifs/cachés et conditions d'échec, ou les laisser propres à chaque quête sourcée. | Seuls le suivi des objectifs et des conditions sont établis ; agrégation inconnue. |
| P1-15-C | Prérequis, branches et chaînes | Fournir les conditions de déblocage, dépendances et règles de branches. | Aucune chaîne de quête inventée. |
| P1-15-D | Quêtes simultanées et journal | Confirmer une limite de quêtes en cours, la coexistence des objectifs et les règles de priorité/affichage si elles existent. | Le joueur choisit quand réaliser les quêtes attribuées ; aucune limite n'est présumée. |
| P1-15-E | Répétition, expiration et réinitialisation | Définir les quêtes uniques/répétables, fenêtres temporelles éventuelles et conditions de reset. | Aucun délai, calendrier ou renouvellement inventé. |
| P1-15-F | Niveaux du protagoniste | Seuils d'EXP, récompenses et déblocages pour les niveaux 1 à 5. | Le plafond de niveau 5 est établi ; seuils et récompenses restent inconnus. |
| P1-15-G | Gestion d'équipe/PC | Source décrivant les services, conditions d'accès et effets sur la campagne/les quêtes. | Aucun service supplémentaire présumé. |

## 8. Entrées requises pour P1.16

Ces éléments sont des sources à intégrer/identifier, non des choix de conception. Le scénario existe déjà côté propriétaire et ne doit pas être réécrit :

1. copie de référence du scénario déjà préparé par le propriétaire, avec version/date et annexes ;
2. Pokédex régional autorisé, espèces et formes comprises ;
3. cartes, lieux et connexions ;
4. PNJ, dialogues, branches et conditions ;
5. quêtes, objectifs, déclencheurs et récompenses ;
6. rencontres sauvages, équipes de dresseurs et boss ;
7. événements, objets, services et paramètres régionaux ;
8. assets personnalisés avec provenance, autorisations et crédits.

Les fichiers seront extraits avec les références de page/section/ligne/feuille/cellule conformément à P1_16_SCENARIO_POKEDEX_EXTRACTION_CHECKLIST.md. Le snapshot générique PokéAPI ne remplace aucune de ces sources.

## 9. Ordre de traitement recommandé

1. **Sources P1.16 et arbitrages de roster/droits P1.12** : ils débloquent la définition du contenu régional et des formes réellement disponibles.
2. **Arbitrages P1.10 et P1.11** : ils stabilisent les règles de récompense et d'équité de l'IA ; P1.10 requiert une coordination P2.10.
3. **Arbitrages P1.04, P1.14 et P1.15** : ils ferment les règles générales et les systèmes de campagne/économie non couverts par les sources actuelles.
4. IA2 réconciliera ensuite les décisions dans les spécifications concernées et mettra à jour P1.17. Une décision propriétaire ne sera pas appliquée avant d'être explicite et traçable.

## 10. Références internes

- EXPLORATION_AND_OVERWORLD_SYSTEMS_SPECIFICATION.md §§5.1–5.3
- GEN9_ADVENTURE_REWARDS_AND_PROGRESSION.md §§2.2.1–2.2.2
- GEN9_ADVENTURE_OPPONENT_AI.md §§1.4, 8.2, 10
- GEN9_MEGA_EVOLUTION_FUNCTIONAL_SPECIFICATION.md
- PRIMAL_REVERSION_FUNCTIONAL_SPECIFICATION.md
- MEGA_BATTLE_SPRITES_ASSET_AUDIT.md
- EXPLORATION_AND_OVERWORLD_SYSTEMS_SPECIFICATION.md §§6–7
- P1_16_SCENARIO_POKEDEX_EXTRACTION_CHECKLIST.md
- P1_17_FUNCTIONAL_CONSISTENCY_AUDIT.md §4


### Clarification de source — P1.16

Le scénario principal est confirmé comme déjà préparé par le propriétaire par CHARTER.md et GLOBAL_INVENTORY_AND_ROADMAP.md. Le besoin porte sur sa copie de référence dans le dépôt et ses annexes, pas sur la création d'un scénario. Le Pokédex régional demeure une entrée distincte à fournir ou désigner.


### Clarification P1.10-E — chronologie de participation

La proposition B4 §2.2.1 sur l'absence de participation rétroactive doit distinguer le statut de participant et le statut de réserviste au moment du K.-O. Un Pokémon admissible déjà présent dans l'équipe au moment du K.-O. peut recevoir la part de réserve prévue, même s'il entre sur le terrain plus tard ; son entrée ultérieure ne le transforme pas en participant pour ce K.-O. Un Pokémon ajouté à l'équipe après le K.-O. ne doit pas être ajouté rétroactivement au calcul de réserve dans la proposition actuelle. Cette distinction attend confirmation du propriétaire.

- **2026-12-21 — Version 1.15 :** ajout de P1-04-H, arbitrage sur la hiérarchie entre invariants, exceptions scénaristiques, règles par famille et règles globales ; la hiérarchie candidate est explicitement non approuvée.

- **2026-12-21 — Version 1.17 :** création de `P1_15_QUEST_LIFECYCLE_DECISION_BRIEF.md` et décomposition des arbitrages P1.15 en sept décisions A–G : cycle de vie, objectifs, prérequis/branches, simultanéité, répétition/expiration, progression du protagoniste et services équipe/PC. Aucune option n'est approuvée.

- **2026-12-21 — Version 1.19 :** création de `P1_14_ECONOMY_AND_COMMERCE_DECISION_BRIEF.md` et décomposition de P1.14 en six décisions A–F : source/services Mew Caf, fabrication, marché central, bazar et inventaire hors combat. Aucune règle commerciale ou recette n'est approuvée par ce registre.


- **2026-12-21 — Décision P1.14-C :** le propriétaire approuve la direction d'un système de récolte/fabrication riche en ressources obtenables et utiles. La spécification `CRAFTING_AND_HARVESTABLE_RESOURCES_SPECIFICATION.md` est créée. Les recettes Z non vérifiées ne sont pas affirmées ; les fumigènes dépendant d'une mise en scène 3D sont exclus du catalogue de base 2D. Les détails de contenu restent à compléter.


### Complément P1.11 — profils IA Run & Bun (21 décembre 2026)

Le brief d'arbitrage propriétaire `P1_11_B5_RUN_AND_BUN_AI_PROFILE_DECISION_BRIEF.md` rassemble neuf décisions fonctionnelles sur les deux profils demandés : définition du profil inspiré, périmètre de fidélité, scoring offensif, actions non offensives, remplacement Post-KO, bonus d'espèces, switch volontaire, doubles et départage. Ces questions ne remplacent pas P1-11-A/B, qui restent consacrées à la connaissance préalable de l'équipe et à l'étendue du scouting. Aucune option n'est approuvée par la création du brief ; le comportement conservatoire de la matrice d'accès reste applicable jusqu'à arbitrage explicite.


### Décision propriétaire — P1-11-A (22 décembre 2026)

**Réponse explicite : OUI.** Le deuxième profil (« Run&Bun-1.07-Documented-Fidelity ») connaît l'équipe complète du joueur dès le début du combat, comme Run & Bun.

- **État :** APPROVED_WITH_SCOPE.
- **Portée :** profil fidèle documentaire uniquement ; connaissance de la composition complète de l'équipe du joueur à l'initialisation du combat.
- **Exclusion :** le profil inspiré conserve la frontière d'information courante, révélée ou explicitement accessible. Aucun accès aux commandes futures/non résolues, à la graine RNG, aux tirages cachés ou aux résultats futurs n'est accordé.
- **P1-11-B :** scouting additionnel distinct, toujours ouvert.
- **Limite de preuve :** cette décision approuve une règle de conception Sunset Arise ; elle ne prouve pas l'accès au runtime Run & Bun original ni sa reproduction exacte.

Cette entrée précise et remplace l'état conservatoire antérieur de P1-11-A pour le seul profil fidèle documentaire. Les autres arbitrages B5 restent ouverts.
