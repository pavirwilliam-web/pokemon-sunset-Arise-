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


## 9. Audit de calibration numérique — registre des paramètres à définir

**Périmètre :** comparaison de B5 §§3.2–3.5, 5.1–5.2, 6, 8, 9, 12–13 avec les contrats de décision et d'accès ci-dessus. Cette section distingue les paramètres réellement requis des règles déjà imposées. Elle ne choisit aucun coefficient, seuil ou profil à la place du propriétaire P1.

### 9.1 Paramètres tactiques requis, sans valeurs inventées

| Famille | Paramètres à spécifier avant calibration | Entrées autorisées / contraintes | État |
|---|---|---|---|
| Dégâts et K.-O. | Conversion des dégâts attendus, valeur d'un K.-O., bonus conditionnel si la cible est neutralisée avant d'agir, traitement de l'incertitude | Calculs du moteur Gen 9, PV et vitesse observables/estimables ; pas de bonus caché ni de connaissance des tirages futurs | Non chiffré |
| Précision et risque | Coût d'une attaque imprécise, prise en compte des protections, immunités et probabilités normales | Probabilités du moteur inchangées ; le score estime le résultat, ne modifie pas l'attaque | Non chiffré |
| Statuts et effets | Valeur selon immunité, statut déjà présent, durée/conditions et utilité tactique | Cible et état visibles ; aucun effet impossible ne reçoit de valeur positive | Non chiffré |
| Renforcement / protection | Gain futur estimé, horizon, risque de K.-O. avant bénéfice, coût d'opportunité | État courant et conséquences calculées ; pas de connaissance future | Non chiffré |
| Soin / objets | Seuil de soin, valeur marginale des PV, priorité face à l'attaque, politique de stock et limite par rencontre | Stock et autorisations déclarés ; objet valide consomme l'action selon B3 | Non chiffré |
| Changement volontaire | Seuil de danger, qualité d'entrée, dégâts de hazards, tour cédé, boucle anti-switch | Réserves légalement connues ; pas de lecture du banc caché | Non chiffré |
| Remplacement après K.-O. | Barème vitesse/K.-O./survie/dégâts/entrée et départage stable | Réserves légales et données disponibles dans l'observation ; aucune sélection d'un Pokémon K.-O. ou actif | Non chiffré |
| Combat double | Valeur d'une paire d'actions, synergies, redondance, protection alliée, risques de ciblage allié et ordre de résolution | Évaluer des paires cohérentes ; l'Authority reste seule arbitre de légalité/résolution | Non chiffré |
| Méga-Évolution | Valeur de l'activation maintenant vs conservation, changements de stats/type/talent/vitesse et effets déclenchés | Éligibilité, limite et timing B7 ; la Méga ne remplace pas l'attaque | Non chiffré |
| Horizon et profondeur | Nombre de conséquences futures simulées, coût de calcul, arrêt et gestion des branches incertaines | Seulement état observé et projections calculées ; aucun futur réel ni graine RNG | Non chiffré |
| Variété / égalité | Définition d'une égalité, amplitude de variété, méthode de départage et reproductibilité | RNG autoritatif isolé ; aucune action illégale ni modification des probabilités du jeu | Non chiffré |
| Profils de rencontre | Capacités activées, profondeur, paramètres, objets/stocks et profil sauvage | Chaque capacité doit être déclarée ; équipes et rencontres relèvent du contenu P3 | Non défini |

### 9.2 Ce que les sources permettent — et ne permettent pas — de reprendre de Run & Bun

B5 §3.3 cite Run & Bun 1.07 comme référence pour distinguer le score de dégâts du score de K.-O. et valoriser un K.-O. obtenu avant l'action adverse. B5 §5.1 cite un barème de sélection des remplaçants, et §5.2 une politique restrictive de changement volontaire. Ces références identifient des **comportements à reproduire fonctionnellement**, pas un barème complet transposable sans vérification.

Le dossier actuel ne fixe pas, dans les documents B5 consultés, une table numérique complète et versionnée de poids, seuils, probabilités et profils de Sunset Arise. Les valeurs Run & Bun ne sont donc pas certifiées ici comme directement compatibles avec les formules, vitesses, priorités, effets, doubles et règles Gen 9 du projet. Les copier telles quelles créerait une calibration non démontrée.

**Point de vigilance documentaire :** la source B5 ne contient pas les constantes numériques détaillées de Run & Bun dans son corps ; elle renvoie à un document externe et à un tableur de remplacement. Une extraction vérifiable de ces références et une comparaison de version restent nécessaires avant toute prétention de fidélité chiffrée.

### 9.3 Ordre de calibration recommandé

1. **Verrouiller les entrées et unités :** définir précisément dégâts attendus, probabilités, ordre d'action, PV, rangs, coûts d'action et effets différés, tous issus du moteur ou d'observations autorisées.
2. **Calibrer les choix élémentaires en combat simple :** K.-O. vs dégâts, précision vs puissance, statut utile/inutile, renforcement sous menace et soin vs attaque.
3. **Calibrer les remplacements :** choix après K.-O., changement volontaire, hazards et prévention des cycles sans gain.
4. **Calibrer les décisions multi-actions :** objets, Méga-Évolution et paires d'actions en double, avec le même moteur de règles et l'ordre réel de résolution.
5. **Définir les profils de rencontre :** n'activer que des capacités déclarées et des données propres à chaque rencontre ; conserver séparément les choix de contenu et les coefficients tactiques.
6. **Comparer à Run & Bun 1.07 :** fixer la version de référence, constituer des situations équivalentes, comparer les choix et les alternatives légales, puis documenter les écarts justifiés par Gen 9.
7. **Mesurer et réviser :** exécuter des lots reproductibles avec graines contrôlées par le moteur de test, mesurer qualité des décisions, taux de décisions illégales (attendu : zéro), cycles stériles, coût de calcul et stabilité des résultats.

### 9.4 Conditions minimales d'une calibration recevable

- chaque coefficient et seuil possède un nom, une unité, une plage autorisée, une valeur versionnée et une justification ;
- les valeurs sont séparées par profil uniquement si une différence de comportement est explicitement voulue ;
- les actions sont filtrées pour leur légalité avant scoring, puis revalidées par Battle Authority ;
- aucune donnée cachée, commande non révélée, graine RNG ou tirage futur n'entre dans l'observation ;
- les combats simples et doubles, les remplacements, objets, effets de terrain et transformations sont couverts ;
- la comparaison Run & Bun est documentée avec version, cas comparables, résultats et limites ;
- les résultats sont reproductibles et aucune pondération ne modifie les règles normales du jeu.

**Conclusion d'audit :** B5 décrit correctement les dimensions tactiques, les contraintes d'information et les familles de décisions, mais ne fournit pas de calibration numérique prête à implémenter. Le manque n'est pas un unique « poids global » : il couvre au moins les douze familles du registre §9.1, ainsi que les profils de rencontre et les seuils de changement/soin. Aucun coefficient ne doit être inventé par P2. La calibration et l'arbitrage fonctionnel restent ouverts côté P1 ; le benchmark et les preuves d'exécution restent à réaliser. Aucun test, POC ou benchmark n'a été exécuté par cet audit.


## 10. Référence externe Run & Bun 1.07 — extraction numérique vérifiable

**Sources consultées le 21 décembre 2026 :**
- Croven, *Pokémon Run and Bun (1.07) AI document*, copie consultable sur Scribd : https://www.scribd.com/document/904097426/AI-Document-for-RnB-1-07
- Nuzlocke Atlas, page Run & Bun, version 1.07 et liens vers la documentation : https://nuzlockeatlas.com/run-and-bun/
- Tableur *Post-KO Switch-in AI* : https://docs.google.com/spreadsheets/d/12lf3HKbiAaMdpIK6caS2n3mA0CE4RJtOfMtpy7zpHgc/edit (titre et existence du document confirmés, contenu des cellules non extractible dans la consultation présente).

**Qualification de la preuve :** le guide AI est un document communautaire attribué à Croven, qui remercie plusieurs contributeurs dont Dekzeh. Son auteur précise lui-même qu'il n'est pas exhaustif et que des erreurs ou omissions sont possibles. Il documente des scores et comportements observés/rapportés, mais ce n'est ni le code source vérifié de l'IA ni une preuve d'exécution indépendante. La page Nuzlocke Atlas confirme le rattachement de la documentation à Run & Bun 1.07 et décrit la logique générale. Les chiffres ci-dessous sont donc des **valeurs de référence documentaire**, pas des constantes certifiées par reverse-engineering du code.

### 10.1 Architecture de décision documentée

| Élément | Comportement décrit | Portée / réserve |
|---|---|---|
| Connaissance initiale | L'IA connaît au début du combat les statistiques, attaques et talents de toute l'équipe du joueur. | Cette propriété est spécifique à la référence Run & Bun ; elle ne doit pas être importée dans Sunset Arise si la matrice d'accès B5 ne l'autorise pas. |
| Évaluation des actions | Un score est calculé pour chaque attaque/action pertinente ; le score maximal est choisi. | Le guide ne prétend pas lister chaque coup ni chaque cas. |
| Égalités | Choix aléatoire parmi les actions de score égal. | La source ne décrit pas ici le contrat RNG interne complet. |
| Doubles | Score calculé pour chaque couple action-cible possible. | Il s'agit d'une évaluation action + cible, pas seulement d'un score d'attaque isolé. |
| Score non offensif de base | La plupart des actions non offensives commencent à +6. | Des exceptions et règles spécifiques par capacité sont documentées. |
| Scores probabilistes | Certaines valeurs sont tirées selon des probabilités (par exemple 80/20 ou 50/50). | Le score n'est donc pas toujours une constante déterministe pour une situation donnée. |

### 10.2 Barème offensif général publié

| Situation | Score documenté | Décomposition |
|---|---:|---|
| Attaque ayant le plus haut dégât calculé | +6 ou +8 | Environ 80 % / 20 % |
| K.-O. alors que l'IA agit après la cible (« slow kill ») | +9 ou +11 | Environ 80 % / 20 % |
| K.-O. avant la cible (« fast kill ») | +12 ou +14 | Environ 80 % / 20 % |
| Bonus de K.-O. lié à l'ordre | +6 si l'IA est plus rapide ou utilise une priorité qui agit avant ; +3 si elle est plus lente | S'ajoute au score de base correspondant ; le guide traite les égalités de vitesse comme « plus rapide » pour cette vérification |
| Talent d'accumulation après K.-O. (Moxie, Beast Boost, Chilling Neigh, Grim Neigh) | +1 | Bonus additionnel |
| Attaque à forte chance de critique et super efficace | +1 | Appliqué dans 50 % des cas décrits |
| Attaque prioritaire si l'IA est plus lente et serait mise K.-O. | +11 | Bonus additionnel indiqué par le guide |

**Lecture importante :** les valeurs +9/+11 et +12/+14 ne sont pas des « scores absolus universels » ; elles résultent du barème de l'attaque la mieux notée et du bonus conditionnel de K.-O. Le guide décrit des ajouts qui se cumulent. Il faut préserver cette distinction dans toute comparaison.

### 10.3 Exemples de scores spécifiques publiés

| Famille / action | Valeur documentée | Condition essentielle |
|---|---:|---|
| Stealth Rock / Spikes / Toxic Spikes | Premier tour : +8 (25 %) ou +9 (75 %) ; tours suivants : +6 (25 %) ou +7 (75 %) | Si des couches correspondantes existent déjà, réduction de 1 selon le guide. |
| Sticky Web | Premier tour : +9 (25 %) ou +12 (75 %) ; ensuite : +6 (25 %) ou +9 (75 %) | Score dépendant du moment de pose. |
| Protect / King's Shield | Base +6 | Ajustements liés aux statuts, au premier tour actif, au statut de l'adversaire et à l'utilisation précédente ; répétition peut imposer -20. |
| Tailwind | +9 si l'IA ou son partenaire est plus lent qu'un Pokémon joueur présent ; sinon +5 | Dépend du rapport de vitesse sur le terrain. |
| Trick Room | +10 si l'IA ou son partenaire est plus lent qu'un Pokémon joueur ; sinon +5 | -20 si Trick Room est déjà actif. |
| Fake Out | +9 | Premier tour de présence, sous réserve des talents ciblés mentionnés. |
| Helping Hand / Follow Me | +6 | Certaines combinaisons avec l'action du partenaire sont interdites. |
| Thunder Wave et paralysie équivalente | +8 si la paralysie change le rapport de vitesse ou active une synergie décrite ; sinon +7 | Puis pénalité aléatoire de -1 dans 50 % des cas. |
| Will-O-Wisp | Base +6 | Environ 37 % des évaluations ajoutent des bonus conditionnels (+1 selon attaque physique adverse et/ou Hex) ; le reste conserve +6. |
| Sommeil non offensif | Base +6 | 25 % des évaluations vérifient des synergies et peuvent ajouter jusqu'à +3 ; 75 % restent à +6. |
| Renforcement offensif | Base +6 | +3 si la cible est neutralisée ; -5 dans une condition de menace de 2HKO lorsque l'IA est plus lente. |
| Renforcement défensif | Base +6 | -5 si l'IA est plus lente et mise en 2HKO ; environ 95 % des évaluations appliquent certains bonus conditionnels. |
| Agility / Rock Polish / Autotomize | +7 si l'IA est plus lente ; -20 sinon | Règle explicitement conditionnelle à la vitesse. |
| Belly Drum | +9 si la cible est neutralisée ; +8 si l'IA survit au K.-O. après le boost ; sinon +4 | Le guide indique que la baie Sitrus est prise en compte. |
| Récupération standard | +7 si la fonction « Should AI Recover » retourne vrai ; +5 sinon | -20 à PV max ; -6 à partir de 85 % PV. |
| Rest | +8 si récupération jugée utile et condition de soutien au sommeil satisfaite ; +7 si utile sans cette condition ; +5 sinon | Logique conditionnelle détaillée dans le guide. |
| Taunt | +9 dans certains cas (notamment Trick Room à empêcher ou Aurora Veil/Defog) ; sinon +5 | Dépend de la cible et de la vitesse. |
| Counter / Mirror Coat | Base +6 | -20 si la cible peut mettre K.-O. l'IA sans Sturdy/Sash ; autres ajustements conditionnels de +2 ou -1. |

Cette table est un échantillon de règles effectivement visibles dans le guide, pas une transcription exhaustive de ses 19 pages. Les cas non listés ne doivent pas être extrapolés.

### 10.4 Changement volontaire : règles explicites retrouvées

Le guide décrit une politique volontairement restrictive en combat simple :
1. L'IA doit n'avoir que des actions inefficaces, avec un score inférieur ou égal à -5 ; le document cite notamment Encore, l'épuisement de PP et un objet Choix comme causes possibles.
2. Une réserve doit satisfaire un critère de survie et de vitesse face au Pokémon joueur : soit plus rapide sans être mise K.-O., soit plus lente sans être mise en 2HKO.
3. Le Pokémon actif de l'IA ne doit pas déjà être sous 50 % de PV.
4. Si ces conditions sont réunies, l'IA a 50 % de chance de changer.
5. Le choix de la réserve suit la logique de remplacement après K.-O., avec une restriction additionnelle liée au deuxième critère.

Le guide signale lui-même un bug dans l'implémentation de la deuxième condition : après avoir trouvé une réserve plus rapide, le contrôle peut considérer à tort les suivantes comme plus rapides. Il indique aussi que l'IA ne change normalement jamais en double, sauf cas particuliers tels que Perish Song.

**Conséquence pour Sunset Arise :** la politique de switch Run & Bun peut servir de référence comportementale (switch rare, conditionné à l'absence d'action utile et à la viabilité d'une entrée), mais le bug signalé ne doit évidemment pas être reproduit. La probabilité de 50 % et les seuils de PV/2HKO sont des paramètres externes à soumettre à P1, pas des choix P2.

### 10.5 Remplacement après K.-O. : limite de l'extraction

La documentation Nuzlocke Atlas référence séparément un tableur *Post-KO Switch-in AI*, ce qui confirme que la sélection du remplaçant est une logique documentée distincte. Le contenu des cellules du tableur n'a pas été rendu accessible par l'outil de consultation utilisé ; aucun barème de remplacement (valeurs, coefficients ou seuils) n'est donc reproduit ici.

**À ne pas confondre :** la règle de changement volontaire ci-dessus indique que Run & Bun réutilise la logique de remplacement après K.-O. pour choisir une entrée. Elle ne révèle pas, à elle seule, le détail de cette logique.

### 10.6 Limites et décisions réservées à P1

- Les valeurs et probabilités de ce chapitre sont uniquement des références Run & Bun 1.07 rapportées par le guide communautaire.
- Les scores de base, bonus et pénalités doivent être conservés comme opérations distinctes dans une éventuelle comparaison ; ne pas réduire prématurément les règles à un seul tableau de « poids ».
- Le guide est déclaré non exhaustif et signale des bugs ; les cas omis ou incertains ne sont pas des règles confirmées.
- La connaissance complète de l'équipe du joueur dans Run & Bun est incompatible avec les restrictions d'information B5 si elle révèle des données non autorisées dans Sunset Arise.
- Aucun chiffre Run & Bun n'est adopté comme coefficient Sunset Arise dans cette section.
- La fidélité fonctionnelle et le choix de deux profils de difficulté relèvent de P1 ; P2 fournit ici une extraction, une traçabilité et les contraintes d'architecture.
- Le tableur de remplacement doit être consulté directement ou exporté par une source accessible avant de prétendre avoir reproduit son algorithme.

**Conclusion de la section 10 :** l'extraction confirme un système additif, conditionnel et partiellement probabiliste, avec un barème général explicite pour dégâts et K.-O., des règles distinctes pour plusieurs actions non offensives, et une politique de switch volontaire restrictive. Elle ne permet pas encore de reconstituer intégralement l'IA Run & Bun : le guide est incomplet par déclaration de son auteur et le tableur de remplacement n'a pas pu être lu. Aucun test, benchmark, POC ou code Run & Bun n'a été exécuté.


## 11. Complément vérifié — barème de remplacement après K.-O. et correction de limite

La première consultation du tableur Google Sheets n'avait pas permis d'en lire les cellules. Une copie textuelle du document Post-KO Switch-in AI est désormais consultable dans le dépôt public pranavmenonx/PokemonRunAndBunHelper, fichier Post-KO Switch-in AI.txt. Nuzlocke Atlas référence séparément le tableur Post-KO dans la documentation Run & Bun et indique que son ensemble documentaire est vérifié contre la version 1.07. La copie textuelle est donc une source secondaire concordante avec le document référencé ; elle n'est pas le code source du jeu. Le barème ci-dessous est attribué à cette documentation, sans prétendre à une vérification du code exécuté.

### 11.1 Algorithme de sélection

Pour chaque Pokémon de réserve de l'IA, calculer un score contre le Pokémon joueur actuellement sur le terrain. Envoyer le Pokémon ayant le score le plus élevé. En cas d'égalité, choisir le premier dans l'ordre de l'équipe (ordre de party), et non un tirage aléatoire.

| Score | Condition documentée |
|---:|---|
| +5 | Le Pokémon de l'IA est plus rapide et met K.-O. le Pokémon joueur en un coup. |
| +4 | Il est plus lent, mais met K.-O. le Pokémon joueur en un coup et ne se fait pas lui-même mettre K.-O. en un coup. |
| +3 | Il est plus rapide et inflige davantage de dégâts qu'il n'en reçoit. Les dégâts sont comparés en pourcentage, pas en valeurs brutes. |
| +2 | Il est plus lent et inflige davantage de dégâts qu'il n'en reçoit, en pourcentage. |
| +1 | Il est plus rapide que le Pokémon joueur. |
| 0 | Score par défaut si aucune condition supérieure ne s'applique. |
| -1 | Il est plus lent et se fait mettre K.-O. en un coup. |

**Cas spéciaux :** Ditto reçoit +2. Wynaut et Wobbuffet reçoivent +2 à condition de ne pas être plus lents que le Pokémon joueur et de ne pas se faire mettre K.-O. en un coup.

### 11.2 Interprétation et points non spécifiés

- Le score combine des catégories de vitesse, de K.-O. et de comparaison des dégâts en pourcentage. La source ne fournit pas de formule continue de dégâts : elle donne des conditions discrètes.
- « Inflige davantage qu'il ne reçoit » est une comparaison de pourcentages ; les sources consultées ne précisent pas le protocole de calcul (fenêtre de dégâts, arrondis, hypothèses sur les attaques adverses).
- Le calcul est effectué contre le Pokémon joueur actuellement actif. La source ne décrit pas de score multi-tour ni une évaluation explicite de toute l'équipe adverse.
- Le départage est déterministe par ordre de l'équipe, contrairement au départage aléatoire des actions de combat décrit dans le guide IA principal.
- Aucun coefficient supplémentaire n'est déduit des catégories. Les cas non spécifiés restent non spécifiés.

### 11.3 Relation avec le changement volontaire

Le guide IA principal indique que, lorsqu'un changement volontaire est envisagé, l'IA réutilise le classement Post-KO, mais exclut les réserves qui ne passent pas son contrôle d'éligibilité au switch volontaire. Il faut donc séparer deux étages : (1) le filtre de switch volontaire, qui exige des actions disponibles toutes inefficaces (score ≤ -5), une réserve satisfaisant une condition de vitesse/survie, et un actif au-dessus de 50 % PV ; puis une chance de switch de 50 % ; (2) le classement de la réserve avec le barème Post-KO ci-dessus. Le guide signale un bug dans le contrôle de vitesse de la réserve. Ces conditions ne doivent pas être confondues avec le barème Post-KO, et le bug ne doit pas être reproduit.

### 11.4 Conséquences pour B5 — comparaison, sans arbitrage fonctionnel

| Élément Run & Bun | Constat comparatif B5 | Décision réservée |
|---|---|---|
| Score discret de -1 à +5 | B5 prévoit déjà vitesse, K.-O., dégâts et dangers d'entrée, mais sans formule. | P1 décide si le modèle discret est repris ou adapté. |
| Dégâts comparés en pourcentage | Évite de comparer des valeurs brutes entre Pokémon de PV différents. | P1 valide la définition exacte des dégâts projetés et de la fenêtre d'évaluation. |
| Priorité à la vitesse et au K.-O. | Cohérent avec la famille remplacement après K.-O. de B5. | P1 décide des cas où vitesse réelle, priorités et effets Gen 9 modifient le classement. |
| +2 Ditto ; +2 Wynaut/Wobbuffet sous condition | Bonus spécifiques à des espèces de Run & Bun. | Ne pas transposer sans espèces, règles et intention de design correspondantes. |
| Égalité départagée par ordre d'équipe | Offre un résultat stable, non aléatoire. | P1 choisit la politique de départage Sunset Arise ; P2 garantit la reproductibilité technique. |
| Filtre volontaire distinct du classement Post-KO | Un bon score de remplacement ne suffit pas à autoriser un switch. | Le filtre de légalité et d'éligibilité demeure séparé du scoring dans B5. |

**Conclusion mise à jour :** la logique Post-KO est maintenant documentée au niveau du barème discret, des bonus spéciaux et du départage. La réserve précédente « tableur inaccessible, aucun barème reproduit » ne s'applique plus à cette copie textuelle. La limite restante est la provenance secondaire de la copie et l'absence de vérification du code source/runtime. Aucun coefficient Run & Bun n'est adopté automatiquement pour Sunset Arise ; aucun test, benchmark ou POC n'a été exécuté.


## 12. Référence comparative consolidée

L'analyse comparative en cinq étapes des scores d'attaque, actions non offensives, remplacements Post-KO, changements volontaires, écarts et décisions P1 est publiée dans [B5_RUN_AND_BUN_COMPARATIVE_CALIBRATION.md](B5_RUN_AND_BUN_COMPARATIVE_CALIBRATION.md). Ce document distingue les valeurs Run & Bun rapportées des décisions Sunset Arise non arbitrées. Il ne modifie aucun coefficient fonctionnel et ne constitue pas une validation exécutée.


## 13. Correction de traçabilité — extraction Post-KO

La réserve de §10.6 indiquant que le tableur de remplacement devait encore être rendu accessible est **historique et supersédée** par l'extraction secondaire documentée en §11. La source actuellement disponible est une copie textuelle du tableur Post-KO, et non le tableur original directement vérifié ni le code runtime. Pour l'état actuel, utiliser §11 et le document comparatif B5 ; ne pas reprendre la réserve antérieure comme si aucun barème n'était connu. La limite de provenance secondaire reste applicable.

## 14. Contrat de préparation des deux profils

Le crosswalk de fixtures §6 et l'addendum V1.21 du pack CR-10 §25 définissent les entrées et assertions à préparer pour les deux profils demandés. Cette matrice les traite comme deux configurations distinctes, jamais comme trois niveaux globaux :

- **Profil inspiré de Run & Bun 1.07 :** profil moins difficile ; architecture de raisonnement inspirée, avec un sous-ensemble ou une calibration simplifiée qui devra être explicitement choisi par P1.
- **Profil fidèle à Run & Bun 1.07 :** reproduction des comportements publiquement documentés qui sont applicables aux mécaniques présentes dans Sunset Arise, sous réserve des écarts Gen 9, des limites de source et des bugs connus à ne pas reproduire.

Chaque profil devra disposer d'un identifiant stable, d'une version de paramètres, d'une liste de branches activées/désactivées, de règles de connaissance autorisées et d'un rapport de décision comparable. Le profil fidèle ne peut pas être déclaré exact au niveau runtime : les sources consultées sont un guide communautaire déclaré non exhaustif, une copie secondaire pour le Post-KO et non le code exécuté du jeu.

Les assertions indépendantes de P1 restent : légalité avant scoring, séparation score d'action / classement Post-KO / filtre de switch, observation allow-list, RNG autoritatif, revalidation moteur et absence de bonus caché. Les valeurs et comportements fonctionnels restent soumis à P1.11 ; cette matrice n'approuve aucun score, seuil, taux, bonus d'espèce ou accès au scouting.

## 15. Traçabilité des calculs de référence

La décomposition détaillée des couches de score et du sous-algorithme de soin est consignée dans [B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md](B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md).

Pour toute future fixture, la trace attendue devra distinguer :
1. résultat du filtre d'utilité/légalité ;
2. estimation des dégâts par candidat et jet considéré ;
3. statut de meilleure attaque ;
4. K.-O. projeté et ordre vitesse/priorité ;
5. bonus génériques additifs ;
6. bonus/pénalités spécialisés ;
7. tirages probabilistes et provenance ;
8. score final, sélection et motif.

Pour les soins, la trace doit conserver séparément le rendement projeté, les conditions bloquantes (poison toxique/dégâts au moins égaux au soin), la branche de vitesse, la branche de PV, le résultat du prédicat, puis le score du move. Les bornes exactes et l'ordre RNG non établis dans le guide doivent rester non vérifiés.

Cette liste est une exigence de traçabilité P2, non une décision de score. Les paramètres et le niveau de fidélité des deux profils restent soumis à P1.

## 16. Traitement des branches spéciales

Les règles documentées par move sont regroupées dans [B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md](B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md), §8. Le contrat de calcul doit différencier :
- **bonus additif documenté** : Pursuit, Future Sight, Relic Song et autres branches explicitement cumulables ;
- **score total spécial** : Fell Stinger lorsque ses conditions de K.-O. et de stage d'Attaque sont réunies ;
- **score fixe / exclusion de calcul générique** : Rollout ;
- **pénalité conditionnelle probabiliste** : Sucker Punch après utilisation au tour précédent ;
- **action à évaluation d'état/partenaire** : Counter/Mirror Coat, Shell Smash, Belly Drum et Coaching.

Avant toute fixture numérique, il faut vérifier les préconditions exactes, les interactions d'état, la disponibilité Gen 9 et la provenance. Les branches dont le cumul ou l'ordre RNG ne sont pas spécifiés doivent rester marquées inconnues. Cette matrice ne choisit aucun comportement de profil.


## 17. Trace des actions non offensives et exigences de couverture

## 18. Couverture complémentaire des branches move par move

Le complément détaillé est consigné dans [B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md](B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md), §11. Il couvre les attaques prioritaires sous menace de K.-O., les réductions de Vitesse et d'Attaque/Attaque Spéciale, Acid Spray, les moves sacrificiels, les terrains/écrans, Protect, les interactions de partenaire en double, Fake Out, Imprison, Baton Pass, Substitute, Destiny Bond, Meteor Beam et Focus Energy.

Cette extension améliore la couverture documentaire des branches publiées ; elle n'approuve aucun score Sunset Arise. Les cas dépendants du format, de la composition adverse, du partenaire, des objets et des capacités doivent rester séparés. Les divergences entre copies (notamment Toxic) et les détails non prouvés du runtime restent explicitement signalés. Aucun test ni benchmark n'a été exécuté.


La décomposition move par move est consignée dans [B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md](B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md), §9. Elle complète les tableaux de référence du §10 sans approuver leurs valeurs pour Sunset Arise.

Les familles à distinguer dans toute implémentation ou fixture sont :
1. hazards : Stealth Rock, Spikes, Toxic Spikes, Sticky Web ; premier tour, tours suivants, couches existantes ;
2. protection : Protect/King's Shield, historique et répétition probabiliste ;
3. contrôle de vitesse : Tailwind/Trick Room, vitesse effective, partenaires et terrain ;
4. statuts : Toxic, Thunder Wave, Will-O-Wisp et sommeil, éligibilité, synergies et pénalités ;
5. soutien/boost : Taunt, Agility/Rock Polish/Autotomize, Helping Hand, Follow Me et Coaching ;
6. récupération : prédicat Should AI Recover, projection du soin, survie avant/après et score Recover/Rest.

**Contrat de traçabilité :** stocker score de base, chaque bonus/pénalité, préconditions, branches probabilistes, état observé, score final et provenance séparément. Ne pas convertir les probabilités en espérance sans décision explicite. Les seuils aux frontières non précisés dans le guide restent indéterminés. Les règles de combat et le RNG de résolution restent sous l'autorité du moteur.

Aucune de ces règles externes n'est une constante B5 approuvée ; les deux profils demeurent à arbitrer par P1.


## 14. Matrice comparative des profils B5 — mêmes états, sorties mesurables

Le protocole complet et les 13 paires candidates CMP-OFF-01 à CMP-REPLAY-13 sont consignés dans [B5_RUN_AND_BUN_COMPARATIVE_CALIBRATION.md](B5_RUN_AND_BUN_COMPARATIVE_CALIBRATION.md), §8. Cette matrice établit un principe expérimental : état initial, format, données de rencontre et projection d'informations identiques ; seule la configuration de profil varie.

Les sorties comparées sont l'ensemble des candidats légaux, les branches et composantes typées, le classement, les égalités/départages, l'action retenue et la trace explicable. Les dimensions couvrent attaque simple, K.-O. lent/rapide, égalités, Fell Stinger, Rollout, Pursuit, récupération, Post-KO, switch volontaire, doubles, information révélée/cachée et rejeu.

Les mesures définies sans seuil arbitraire sont : accord top-action, divergence, déplacement de rang, couverture des branches, accès non autorisé, complétude de trace, reproductibilité et attribution des écarts au paramètre de profil. L'accès non autorisé doit rester nul. Les dénominateurs, exclusions, versions et répétitions doivent accompagner tout futur rapport.

**Gates :** P1 doit approuver le sous-ensemble du profil inspiré, le périmètre fidèle, les valeurs, probabilités, tie-break, Post-KO, switch, doubles et scouting ; le contenu Gen 9 doit confirmer les préconditions ; le moteur doit fournir un banc de test. Les lignes CMP sont candidates et non exécutées. Aucun choix d'action, résultat comparatif, benchmark ou fidélité runtime n'est revendiqué.
