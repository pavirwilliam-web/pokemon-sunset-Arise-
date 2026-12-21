# Matrice de décision tactique — IA adverse B5

**Projet :** Pokémon Sunset Arise  
**Responsable :** P2 / ChatGPT  
**Date :** 21 décembre 2026  
**Statut :** contrat documentaire de décision ; poids, seuils et profils numériques non arbitrés. Aucun test tactique ou benchmark n'est réalisé par ce document.  
**Source fonctionnelle :** `docs/battle/GEN9_ADVENTURE_OPPONENT_AI.md`, blob SHA `9a4405f87b0b355f175fcf847d5c68b57ac16870`.  
**Frontière d'information :** [B5_AI_INFORMATION_ACCESS_MATRIX.md](B5_AI_INFORMATION_ACCESS_MATRIX.md).  
**Décisions propriétaire encore ouvertes :** registre P1, section P1.11.

## 1. Objectif

Transformer les principes B5 en une chaîne de décision vérifiable, sans inventer les coefficients tactiques ni choisir la difficulté des adversaires. La matrice couvre attaques, changements, objets, doubles, Méga-Évolution, Pokémon sauvages, égalités et équité.

La cible Run & Bun 1.07 reste un objectif de qualité à démontrer ultérieurement. Cette matrice ne prétend ni atteindre ni mesurer cette cible.

## 2. Pipeline logique obligatoire

| Étape | Entrée | Opération | Invariant de sortie |
|---|---|---|---|
| 1. Observation | État de combat et projection IA autorisée | Construire l'observation selon la matrice d'accès B5. | Aucun champ caché ou non autorisé ne pénètre dans la décision. |
| 2. Candidats | Observation, profil et données de rencontre | Énumérer les actions possibles : attaque, changement, objet, combinaison double et activation Méga si éligible. | Aucun candidat n'est encore considéré comme légal par simple présence dans la liste. |
| 3. Filtre de légalité | Candidats et règles autoritatives du combat | Écarter PP nuls, attaque bloquée, cible invalide, changement interdit, objet absent/non autorisé, transformation non éligible et action incompatible avec le format. | Seules les actions candidates compatibles avec les règles passent à l'évaluation. |
| 4. Évaluation | Candidats légaux, observation, profil | Comparer valeur tactique, risques, effets et conséquences de tour. | Scores comparables au sein d'une même décision ; coefficients non fixés ici. |
| 5. Contraintes de profil/rencontre | Scores et paramètres déclarés | Appliquer uniquement les comportements et restrictions explicitement configurés. | Aucun bonus caché ni connaissance supplémentaire implicite. |
| 6. Départage | Ensemble des meilleures actions équivalentes | Utiliser le mécanisme de départage autorisé, reproductible et isolé. | Le départage ne rend jamais légale une action interdite. |
| 7. Commande | Action retenue | Soumettre la commande à l'autorité de combat. | Le moteur revalide la légalité et résout selon les règles normales ; l'IA ne force aucun résultat. |
| 8. Journalisation | Décision, observations accessibles, résultat | Conserver suffisamment d'éléments pour expliquer et reproduire une décision de test. | Le journal ne doit pas exposer aux participants des données privées ou la graine RNG. |

**Principe central :** l'évaluateur tactique classe des actions légales ; il ne remplace ni le moteur de règles, ni le validateur de commande, ni l'autorité RNG.

## 3. Matrice des familles de décisions

| Famille | Candidats évalués | Critères fonctionnels à considérer | Garde-fous |
|---|---|---|---|
| Attaque directe | Attaques utilisables et cibles valides | Dégâts attendus, K.-O. garanti/probable, précision, priorité, vitesse/ordre, immunités, effets secondaires, contrecoups. | Ne pas choisir une attaque à PP nul, bloquée ou sans cible légale. Ne pas traiter une estimation de dégâts comme une certitude si les informations sont inconnues. |
| Statut / contrôle | Statut, Provoc, Encore, entrave, phazing, baisse de stats, Vampigraine et effets disponibles | Immunité, statut déjà présent, durée/valeur probable, rôle de la cible, protections, utilité du tour dépensé. | Respecter immunités, protections, restrictions et présence réelle de l'effet dans le jeu. |
| Renforcement | Changements de statistiques et effets de préparation | Gain attendu, rangs actuels/plafonds, probabilité de survivre au tour, menaces et possibilités d'exploitation. | Ne pas renforcer à l'aveugle sur un résultat futur connu ; aucune donnée cachée ne peut être utilisée. |
| Récupération / protection | Soin, Abri et actions défensives disponibles | PV récupérés, risque de K.-O. avant effet, dégâts résiduels, statut, valeur de conservation, usages consécutifs. | Objets et capacités soumis aux règles de disponibilité et aux restrictions de rencontre ; pas de soin interdit contre un Dominant. |
| Terrain / météo / pièges | Pose ou renouvellement d'effet, hazards, Vent Arrière, Distorsion | Nombre de cibles concernées, équipes présentes, immunités, tours restants, bénéfice net pour les deux côtés. | Respecter l'ordre et la priorité des couches d'état B7/B8 ; ne pas supposer des Pokémon de réserve inconnus. |
| Changement après K.-O. | Tous les remplaçants disponibles et légaux | Vitesse relative, dégâts possibles, survie, couverture, statut, dangers d'entrée, rôle d'équipe. | Exclure K.-O., déjà actifs ou remplaçants interdits ; respecter le processus de remplacement B2. |
| Changement volontaire | Maintien du Pokémon actif contre chaque remplacement légal | Risque immédiat, entrée sûre, coût du tour cédé, hazards, avantage du remplaçant, absence d'attaque utile. | Éviter les cycles de changements sans gain ; seuils et fréquence restent à calibrer. |
| Objet de dresseur | Objets déclarés et cibles valides | Effet utile réel, urgence, quantité restante, valeur de l'action consommée, état du bénéficiaire. | Stock fini et déclaré ; pas d'objet inventé/illimité ; un objet consomme l'action conformément à B3. |
| Combat double | Couples action-cible pour les deux actifs | Effets combinés, dégâts de zone, risque allié, redirection, soutien, ordre de résolution, synergies et couverture. | Évaluer les paires conjointement ; cibles et commandes non résolues du joueur restent dans la frontière B5. |
| Méga-Évolution | Option Méga + attaque du tour contre attaque sans Méga / attente | Éligibilité B7, variation de stats/type/talent/vitesse, météo déclenchée, valeur de conserver l'unique activation. | La Méga ne remplace pas l'attaque ; conditions, limite et ordre B7 prévalent. Pas de règles Z-A. |
| Pokémon sauvage | Attaques utilisables ; profil simple ou tactique déclaré | Cohérence avec son état, efficacité immédiate, effets simples ; profil tactique uniquement si la rencontre le déclare. | Pas d'objet de dresseur non déclaré, pas de stratégie d'équipe inventée, fuite soumise à B2/B5. |
| Égalité de scores | Ensemble des actions de score comparable | Variété contrôlée selon le profil et reproductibilité des tests. | Tirage via RNG autoritatif ; aucun accès à la graine ou aux résultats futurs ; jamais d'action illégale. |

## 4. Contrat du score tactique

La spécification B5 prévoit un système de scores comparables et plusieurs dimensions. Elle ne fixe pas les poids, constantes, seuils ou probabilités. En conséquence :

- chaque critère doit être défini de manière à comparer les actions d'une même décision sans mélanger des unités incompatibles ;
- les dégâts, le risque de K.-O., la précision, l'ordre, les effets et les coûts d'opportunité peuvent contribuer au score, mais leur conversion numérique reste à concevoir ;
- une attaque super efficace n'est pas automatiquement prioritaire si son risque, sa précision, son coût ou son résultat attendu la rendent moins intéressante ;
- une possibilité de K.-O. avant que la cible agisse peut être valorisée, sans confondre vitesse estimée et ordre réellement garanti ;
- une action de préparation, soin ou protection doit être évaluée contre le coût de renoncer à une attaque immédiate ;
- les actions de changement doivent inclure le coût de céder le tour et les risques d'entrée ;
- en double, le score doit porter sur une paire d'actions cohérente, pas sur deux choix indépendants qui peuvent se contredire ;
- les paramètres de profil peuvent réduire la profondeur ou le nombre de critères utilisés, sans modifier les règles du combat.

**Interdit :** introduire des bonus secrets de dégâts, précision, PP, statistiques ou informations pour faire paraître l'IA plus forte.

## 5. Profil tactique et profondeur d'analyse

Les profils sont des combinaisons de capacités déclarées dans la rencontre, pas un menu global de difficulté. La matrice fonctionnelle suivante ne fixe pas de profils nommés ni de niveau de difficulté :

| Capacité configurable | Exemple de comportement | Valeur numérique |
|---|---|---|
| Filtre des actions manifestement inutiles | Écarter une attaque sans effet connu ou une action sans bénéfice identifiable. | Non fixée. |
| Évaluation de K.-O. | Comparer K.-O. immédiat, dégâts et ordre d'action. | Non fixée. |
| Évaluation d'effets | Considérer statuts, boosts, protections, terrains et météo. | Non fixée. |
| Gestion des remplacements | Comparer maintien et entrée d'un autre Pokémon. | Non fixée. |
| Gestion d'objets | Évaluer l'utilité et le stock déclaré. | Non fixée. |
| Coordination double | Évaluer les combinaisons et synergies. | Non fixée. |
| Horizon d'anticipation | Comparer conséquences immédiates et conséquences d'un tour ultérieur. | Profondeur et coût non fixés. |
| Méga-Évolution | Comparer l'activation au maintien de la ressource unique. | Seuil non fixé. |

Une capacité non déclarée ne doit pas être supposée active. Les profils et équipes concrets des personnages restent dépendants du contenu P3.

## 6. Décisions non arbitrées et dépendances

| Sujet | Source / dépendance | État |
|---|---|---|
| Pondérations, seuils et probabilités | B5 §§3.3–3.4, 5.1–5.2, 6, 8, 13 | À concevoir et calibrer ; aucune valeur ajoutée ici. |
| Sélection aléatoire ou tactique des Pokémon sauvages | B5 §4 | Paramètre de profil/rencontre à préciser. |
| Objets et stocks par dresseur | B5 §6 et données P3 | Non définis sans équipes/rencontres. |
| Scouting préalable | B5 §§1.4, 8.2, 10 ; registre P1-11-A/B | Décision propriétaire ; aucun scouting implicite. |
| Mémoire des informations révélées | Matrice d'accès B5 | Durée de rétention non arbitrée. |
| RNG et reproductibilité | B5 §9 et contrat Battle Authority | Détails techniques à définir ; la graine ne fait pas partie de l'observation IA. |
| Profils des rivaux, Primas, Dominants et boss | B5 §§8, 11 ; scénario/Pokédex P3 | Attendre les données du propriétaire. |
| Cible Run & Bun | B5 §12 | Objectif de validation futur, non certifié. |

## 7. Fixtures de conformité proposées

| ID | Situation | Résultat attendu |
|---|---|---|
| `BA-FX-B5-LEGAL-ACTION-FILTER-01` | Un candidat a 0 PP, est bloqué ou a une cible incompatible. | Le filtre le retire avant le scoring ; il ne peut pas être sélectionné. |
| `BA-FX-B5-KO-VS-DAMAGE-01` | Une attaque peut mettre K.-O. avant l'action adverse, une autre inflige plus de dégâts mais laisse agir la cible. | Les deux options sont comparées avec dégâts, ordre et risque ; aucune priorité fixe n'est imposée sans score calibré. |
| `BA-FX-B5-ACCURACY-RISK-01` | Attaque puissante imprécise face à une attaque plus fiable. | La précision et le risque d'échec entrent dans l'évaluation ; poids à calibrer. |
| `BA-FX-B5-STATUS-IMMUNITY-01` | Une attaque de statut vise une cible immunisée ou déjà affectée de manière incompatible. | L'action est écartée ou évaluée sans lui attribuer un effet impossible, selon les règles moteur. |
| `BA-FX-B5-SETUP-SURVIVAL-01` | Un boost est possible mais le Pokémon risque d'être mis K.-O. avant d'en profiter. | L'évaluation tient compte du risque et du gain différé ; aucun seuil numérique présumé. |
| `BA-FX-B5-HEAL-VS-ATTACK-01` | Un soin déclaré est disponible mais consomme l'action ; attaque et soin sont tous deux candidats. | Comparer bénéfice du soin, risque de K.-O. et coût de l'action ; restrictions de rencontre appliquées. |
| `BA-FX-B5-VOLUNTARY-SWITCH-COST-01` | Un remplacement offre une meilleure couverture mais cède le tour et subit des dangers d'entrée. | Comparer maintien et switch en intégrant le coût du tour et les risques d'entrée. |
| `BA-FX-B5-SWITCH-LOOP-GUARD-01` | Deux Pokémon se remplacent à répétition sans gain tactique. | La politique ne doit pas entretenir un cycle stérile ; seuil exact à calibrer. |
| `BA-FX-B5-ITEM-STOCK-AND-ACTION-01` | Un objet est absent du stock ou son usage consommerait l'action. | Objet absent exclu ; objet valide décompte le stock et consomme l'action selon B3. |
| `BA-FX-B5-DOUBLE-JOINT-OPTIMIZATION-01` | Deux actifs disposent de plusieurs couples attaque-cible avec synergies et risque allié. | Comparer les couples conjointement et selon l'ordre de résolution ; pas de double choix indépendant incohérent. |
| `BA-FX-B5-MEGA-OPTION-COMPARE-01` | Un Pokémon est éligible à la Méga et peut attaquer ce tour. | Comparer Méga + attaque contre les alternatives ; B7 garde la légalité, l'ordre et la limite d'activation. |
| `BA-FX-B5-WILD-PROFILE-SCOPE-01` | Un Pokémon sauvage utilise un profil simple, puis une rencontre déclare explicitement un profil tactique. | Le niveau d'analyse suit le profil déclaré ; aucun objet ou comportement dresseur non déclaré n'est ajouté. |
| `BA-FX-B5-TIEBREAK-RNG-ISOLATION-01` | Plusieurs actions ont un score équivalent. | Départage reproductible via le RNG autoritatif ; graine et tirages futurs absents de l'observation. |
| `BA-FX-B5-SCORE-NO-CHEAT-01` | Une action IA est comparée à une action joueur selon les mêmes règles de dégâts/précision/PP. | Aucun bonus secret ou altération de règles ne peut être injecté par le score IA. |

Ces fixtures sont des scénarios documentaires, non des résultats de tests. Elles n'exigent pas de choisir des coefficients arbitraires.

## 8. Conditions de clôture documentaire et validation ultérieure

La couverture documentaire de la chaîne tactique sera considérée suffisante lorsque les familles de décisions et leurs invariants seront reliés au contrat Battle Authority et au catalogue CR-10. Cela ne clôt pas la calibration ni la validation.

La validation ultérieure devra comparer les actions choisies à toutes les alternatives légales dans des scénarios contrôlés, tester les formats simple/double, vérifier l'absence de cycles stériles et mesurer les résultats sur plusieurs compositions. Cette étape nécessite une autorisation distincte pour les tests pratiques/POC.

**Conclusion :** la chaîne de décision et les familles tactiques sont structurées ; les poids, seuils, profils réels, scouting, équipes de scénario et performance restent ouverts. Aucun test, benchmark, POC ou intégration n'a été exécuté.
