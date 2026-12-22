# B5 — Comparaison tactique Run & Bun 1.07 / Sunset Arise

**Responsable :** P2 / ChatGPT  
**Date :** 21 décembre 2026  
**Statut :** analyse comparative documentaire, non arbitrée fonctionnellement.  
**Sources principales :**
- Croven, *Pokémon Run and Bun (1.07) AI document* : https://www.scribd.com/document/704690038/AI-Document-for-RnB-1-07
- Nuzlocke Atlas, *Pokémon Run & Bun 1.07: rules and docs* (version indiquée 1.07, dernière vérification affichée le 4 décembre 2026) : https://nuzlockeatlas.com/run-and-bun/
- Copie textuelle du barème Post-KO : https://github.com/pranavmenonx/PokemonRunAndBunHelper/blob/main/Post-KO%20Switch-in%20AI.txt
- Spécification fonctionnelle Sunset Arise : [GEN9_ADVENTURE_OPPONENT_AI.md](../battle/GEN9_ADVENTURE_OPPONENT_AI.md)
- Matrice tactique P2 : [B5_AI_TACTICAL_DECISION_MATRIX.md](B5_AI_TACTICAL_DECISION_MATRIX.md)
- Matrice d'accès B5 : [B5_AI_INFORMATION_ACCESS_MATRIX.md](B5_AI_INFORMATION_ACCESS_MATRIX.md)

## 0. Résumé exécutif

Cette analyse compare les comportements documentés de Run & Bun 1.07 avec les exigences B5. Elle distingue cinq étapes : (1) qualification des sources et du modèle, (2) barème offensif, (3) actions non offensives, (4) remplacements et changements, (5) écarts, risques et décisions à transmettre à P1.

**Résultat majeur :** Run & Bun ne repose pas sur un unique poids global. Son guide décrit un système additif : score de base, bonus conditionnels, pénalités, parfois contrôles probabilistes, puis sélection du score maximal. Les remplacements après K.-O. utilisent une routine distincte à score discret de -1 à +5 et un départage par ordre d'équipe. Le changement volontaire utilise encore un filtre préalable distinct, puis le classement Post-KO.

**Aucun score de Run & Bun n'est adopté automatiquement pour Sunset Arise.** P1 conserve l'arbitrage des comportements et des deux profils d'IA demandés. P2 fournit la comparaison, les frontières de données et les exigences de traçabilité.

## Étape 1 — Qualifier le modèle Run & Bun et la preuve disponible

### 1.1 Architecture observée

| Dimension | Run & Bun 1.07 documenté | Conséquence pour Sunset Arise |
|---|---|---|
| Sélection d'action | Évalue chaque action/move et choisit le score maximal. | Compatible avec le pipeline B5 « candidats légaux → scoring → sélection ». |
| Égalités d'action | Choix aléatoire parmi les actions à score égal. | Politique possible, mais doit utiliser le RNG autoritatif et être explicitement choisie. |
| Double | Évalue chaque couple attaque-cible possible et choisit le meilleur. | Confirme que le double doit scorer les couples et interactions conjointement. |
| Connaissance du joueur | Le guide indique que l'IA connaît dès le début les stats, attaques et talents de toute l'équipe du joueur. | Non transférable par défaut : B5 Sunset Arise interdit la connaissance cachée et laisse le scouting avancé en attente d'arbitrage. |
| Scores non offensifs | Le guide indique +6 comme score de base général de la plupart des actions non offensives, avec exceptions propres aux actions. | Ne pas traiter +6 comme une constante universelle ; la documentation comporte des exceptions et des scores spécifiques. |
| Actions inutiles | Un filtre retire les actions manifestement inutiles (ex. pièges déjà présents, statut déjà appliqué). | B5 doit conserver un filtre de légalité/inefficacité distinct du scoring. |
| Exhaustivité | L'auteur précise que le guide n'est pas exhaustif et peut contenir des erreurs/omissions. | Toute valeur est une référence documentaire, non une vérité exhaustive ni une preuve du code source. |

### 1.2 Hiérarchie de confiance

1. **Guide Croven 1.07 :** source principale des règles de score des actions et de la politique de switch volontaire ; l'auteur la présente comme non exhaustive.
2. **Nuzlocke Atlas :** index/version de la documentation et confirmation synthétique de l'architecture générale ; utile pour provenance/version.
3. **Copie textuelle Post-KO :** retranscription du barème de remplacement, corroborée par la référence au tableur Post-KO sur Nuzlocke Atlas ; source secondaire, non code source.
4. **Aucune source consultée ici ne constitue une preuve d'exécution, un dump du code runtime ou un benchmark contrôlé.**

## Étape 2 — Comparer le scoring offensif et ses conditions

### 2.1 Barème offensif générique rapporté

| Cas | Score de base rapporté | Bonus/condition |
|---|---:|---|
| Meilleure attaque en dégâts calculés | +6 (≈80 %) ou +8 (≈20 %) | Les dégâts sont calculés avec un jet de dégâts aléatoire pour les attaques considérées. Si plusieurs attaques sont à égalité au plus haut dégât, elles peuvent toutes recevoir ce statut. |
| K.-O. par l'IA plus lente | +9 (≈80 %) ou +11 (≈20 %) | Valeur totale rapportée pour slow kill. |
| K.-O. par l'IA plus rapide | +12 (≈80 %) ou +14 (≈20 %) | Valeur totale rapportée pour fast kill ; les égalités de vitesse sont considérées comme favorables à l'IA par ce guide. |
| Bonus de capacité après K.-O. | +1 | Moxie, Beast Boost, Chilling Neigh ou Grim Neigh, selon les conditions documentées. |
| Priorité défensive | +11 additionnel dans le cas décrit | Lorsque l'IA est plus lente et serait mise K.-O. par le joueur ; les attaques prioritaires peuvent recevoir ce bonus. |
| Attaque à forte chance de critique super efficace | +1 dans 50 % des cas décrits | Bonus conditionnel, pas garanti. |

**Précaution d'interprétation :** +9/+11 et +12/+14 sont les scores de kill présentés par le guide. Il ne faut pas additionner une deuxième fois un bonus de kill déjà incorporé dans ces totaux. Les bonus explicitement additionnels (talent, priorité, effets spéciaux) restent séparés.

### 2.2 Exemples d'actions offensives à traitement spécial

| Famille | Traitement documenté | Limite de reprise |
|---|---|---|
| Attaques de piégeage avec dégâts (Whirlpool, Fire Spin, Sand Tomb, Magma Storm, Infestation…) | Le guide donne un traitement de meilleure attaque +6/+8 selon le cas. | Revalider l'effet et la disponibilité en Gen 9 Sunset Arise. |
| Réduction de vitesse avec dégâts (Icy Wind, Electroweb, Rock Tomb, Mud Shot, Low Sweep) | Règles spéciales selon l'effet de réduction, les talents qui empêchent/renversent la baisse et le format double ; l'attaque meilleure en dégâts conserve le barème générique. | La source contient des branches conditionnelles ; ne pas simplifier en bonus universel. |
| Baisse offensive garantie (Trop Kick, Skitter Smack…) | Score ajusté selon le type de statistique, la cible et le fait qu'elle dispose d'attaques correspondantes ; règles particulières en double. | Le bonus dépend de la cible et de la branche du guide. |
| Acid Spray et baisse de Déf. Spé. de deux rangs | Le guide indique un bonus spécifique additionnel +6, cumulable avec le scoring offensif normal. | Exemple clair du modèle additif ; confirmer que la mécanique et la valeur existent dans le corpus du jeu. |
| Relic Song / actions à IA propre | Exemple du guide : un score spécial +10 peut s'additionner au score générique de K.-O. lent pour produire +13. | Démonstration que le score d'une attaque peut être composé de plusieurs couches ; ne pas copier l'exemple sans l'espèce/capacité correspondante. |

### 2.3 Ce que B5 doit préserver

- Comparer les dégâts calculés et le résultat tactique (K.-O., ordre, survie), pas seulement puissance/type.
- Conserver une distinction explicite entre score générique et modificateurs propres à une attaque, capacité, talent, objet ou format.
- Évaluer les attaques prioritaires selon l'ordre réel Gen 9 et les conditions de priorité.
- Ne pas attribuer un bonus si l'effet est bloqué, immunisé, déjà présent ou impossible.
- Ne pas convertir l'estimation tactique en modification des dégâts, de la précision ou des règles de combat.
- Documenter chaque score avec sa condition, sa probabilité éventuelle et sa portée (simple/double).

## Étape 3 — Comparer les actions non offensives

### 3.1 Exemples chiffrés rapportés

| Famille / capacité | Règle rapportée dans le guide | Observation comparative |
|---|---|---|
| Pièges : Stealth Rock / Spikes / Toxic Spikes | Premier tour : +8 (25 %) ou +9 (75 %) ; tours suivants : +6 (25 %) ou +7 (75 %) ; réduction si couches déjà posées. | Score conditionné au nombre de couches et à l'état du terrain. |
| Sticky Web | Premier tour : +9 (25 %) ou +12 (75 %) ; ensuite +6 (25 %) ou +9 (75 %). | Valeur distincte des autres hazards. |
| Protect / King's Shield | Base +6 ; pénalités/ajustements selon situation, statut, premier tour actif et répétition ; le guide cite une pénalité de -20 dans un cas de répétition. | L'historique d'utilisation peut fortement modifier l'évaluation. |
| Tailwind | +9 si l'IA ou son partenaire est plus lent qu'un Pokémon joueur présent ; sinon +5. | Valeur de soutien fondée sur le rapport de vitesse en double/terrain. |
| Trick Room | +10 si l'IA ou son partenaire est plus lent qu'un Pokémon joueur ; sinon +5 ; -20 si déjà actif. | L'état du terrain et les vitesses sont des entrées nécessaires. |
| Fake Out | +9 dans la situation de premier tour de présence décrite, sous réserve de talents ciblés. | Fortement dépendant du tour d'entrée et de l'éligibilité de la cible. |
| Helping Hand / Follow Me | Base +6, avec restrictions de combinaison/partenaire. | En double, l'action de soutien doit être évaluée avec celle du partenaire. |
| Thunder Wave et paralysie équivalente | +8 si la paralysie change le rapport de vitesse ou active une synergie décrite, sinon +7 ; pénalité aléatoire de -1 dans 50 % des cas. | Score probabiliste avec condition de valeur tactique. |
| Will-O-Wisp | Base +6 ; environ 37 % des évaluations testent des conditions et ajoutent +1 selon attaque physique adverse et/ou Hex ; environ 63 % restent à +6 ; une pénalité indépendante de -1 est aussi décrite dans 50 % des cas. | Plusieurs tirages/conditions peuvent se cumuler ; documenter précisément leur ordre si implémenté. |
| Sommeil non offensif | Base +6 ; dans 25 % des évaluations, des conditions peuvent ajouter jusqu'à +3 ; 75 % restent à +6. | Les synergies Hex, Dream Eater/Nightmare et immunités sont pertinentes. |
| Belly Drum | +9 si la cible est incapacitated ; sinon +8 si l'IA survit au K.-O. après le boost ; sinon +4. La baie Sitrus est prise en compte. | Évaluation conditionnée par l'état adverse et la survie après coût de PV. |
| Agility / Rock Polish / Autotomize | +7 si l'IA est plus lente ; -20 sinon. | Exemple d'action de setup à forte condition de vitesse. |
| Récupération standard | +7 si la fonction de décision de soin renvoie vrai ; +5 sinon ; -20 à PV max et -6 à partir de 85 % PV. | Le score dépend d'un sous-algorithme de récupération distinct. |
| Rest | +8 si le soin est jugé utile et condition de sommeil/soutien satisfaite ; +7 si utile sans cette condition ; +5 sinon. | Ne pas fusionner Rest et soins instantanés. |
| Taunt | +9 dans certains cas (ex. empêcher Trick Room, Aurora Veil/Defog) ; sinon +5. | La cible et sa capacité à agir sont déterminantes. |
| Counter / Mirror Coat | Base +6 ; -20 si la cible peut mettre K.-O. l'IA sans Sturdy/Sash ; bonus +2 dans des conditions liées au type de dégâts disponibles ; pénalités aléatoires possibles. | Les contres ne sont utiles que si la catégorie de dégâts attendue est compatible. |

### 3.2 Sous-algorithme de soin

Le guide décrit une fonction « Should AI Recover » distincte, avec valeurs de récupération supposées pour les calculs :
- soins standard : 50 % ;
- soins météo : 67 % ;
- Rest : 100 %.

Parmi les conditions documentées : poison toxique de l'IA ou dégâts adverses au moins égaux aux PV restaurés font échouer la décision ; les seuils de PV, la vitesse relative et la possibilité de survivre après soin déterminent ensuite des branches conditionnelles et probabilistes. Le détail est plus long que ce résumé ; ces valeurs ne doivent pas être utilisées comme une formule exhaustive.

### 3.3 Implications pour Sunset Arise

- Le « +6 par défaut » est un point de départ propre à Run & Bun, pas une règle universelle de B5.
- Les actions de soutien doivent être comparées aux attaques sur une même échelle, avec des conditions d'effet explicites.
- Les probabilités de bonus doivent être isolées du RNG du combat : le moteur conserve la propriété des tirages et de leur reproductibilité.
- Les règles Gen 9 de Sunset Arise et les données de rencontre priment sur les exemples externes.
- Les doubles nécessitent des évaluations combinées : Helping Hand, Follow Me, Tailwind, Trick Room, dégâts de zone et protection alliée ne peuvent pas être scorés comme décisions indépendantes incohérentes.

## Étape 4 — Comparer le remplacement après K.-O. et le changement volontaire

### 4.1 Remplacement après K.-O. (routine distincte)

La copie textuelle du tableur Post-KO décrit un score discret pour chaque réserve contre le Pokémon joueur actuellement actif :

| Score | Condition rapportée |
|---:|---|
| +5 | Plus rapide et met K.-O. en un coup. |
| +4 | Plus lent, met K.-O. en un coup et ne se fait pas mettre K.-O. en un coup. |
| +3 | Plus rapide et inflige plus de dégâts qu'il n'en reçoit, comparaison en pourcentage. |
| +2 | Plus lent et inflige plus de dégâts qu'il n'en reçoit, comparaison en pourcentage. |
| +1 | Plus rapide. |
| 0 | Valeur par défaut. |
| -1 | Plus lent et se fait mettre K.-O. en un coup. |

Cas spéciaux rapportés : Ditto +2 ; Wynaut/Wobbuffet +2 s'ils ne sont pas plus lents et ne sont pas mis K.-O. en un coup. Le meilleur score est choisi ; l'égalité est départagée par le premier Pokémon dans l'ordre d'équipe.

**Différence structurante :** ce score de remplacement n'est pas sur la même échelle que le score d'action. Il ne faut ni comparer directement +5 Post-KO à +14 attaque, ni fusionner ces deux moteurs.

### 4.2 Changement volontaire (filtre distinct)

Le guide principal décrit une politique volontaire restrictive, en combat simple :
1. Toutes les actions disponibles doivent être inefficaces, avec score ≤ -5.
2. Une réserve doit satisfaire une condition de viabilité : plus rapide sans être mise K.-O. en un coup, ou plus lente sans être mise K.-O. en deux coups.
3. Le Pokémon actif ne doit pas être sous 50 % PV.
4. Si ces conditions sont satisfaites, chance de switch de 50 %.
5. Le choix de la réserve reprend la logique Post-KO, avec exclusion d'une réserve qui échoue au contrôle de viabilité du switch.

La source signale un bug dans le contrôle de vitesse de la réserve : après avoir trouvé un Pokémon plus rapide, les réserves suivantes peuvent être traitées à tort comme plus rapides. Elle indique aussi que le switch volontaire est normalement absent en double, sauf cas particuliers comme Perish Song.

**Séparation obligatoire dans B5 :**
- le filtre d'éligibilité décide si un switch volontaire est candidat ;
- le classement Post-KO classe les remplaçants autorisés ;
- le filtre de légalité moteur décide finalement si le switch est permis.

Le seuil ≤ -5, le seuil de PV 50 %, la chance 50 % et la politique double sont des paramètres/comportements Run & Bun. Ils ne sont pas approuvés pour Sunset Arise.

## Étape 5 — Écarts, décisions P1 et plan de validation

### 5.1 Écarts documentés entre les deux systèmes

| Sujet | Run & Bun 1.07 | Sunset Arise B5 actuel | Écart / action |
|---|---|---|---|
| Modèle de score d'attaque | Barème additif avec valeurs et probabilités documentées. | Score multi-critères prévu, coefficients non fixés. | P1 doit choisir les comportements des deux profils ; P2 garde un registre de paramètres versionné. |
| K.-O. rapide/lent | Valeurs explicites +12/+14 et +9/+11. | K.-O. et ordre d'action cités, sans chiffres. | Définir une comparaison chiffrée Gen 9 seulement après arbitrage P1. |
| Actions non offensives | Nombreuses règles spécifiques, seuils et probabilités. | Familles couvertes, barème non chiffré. | Construire des cas représentatifs par famille, pas un bonus générique. |
| Remplacement Post-KO | Score discret -1 à +5, bonus espèces, égalité par ordre d'équipe. | Critères listés, score absent. | P1 arbitre la politique de sélection et les cas spéciaux. |
| Switch volontaire | Filtre strict, seuils et 50 %, simple seulement en règle générale. | B5 permet un changement si gain tactique, seuils ouverts. | P1 arbitre fréquence, seuils et traitement double. |
| Information équipe joueur | Équipe complète connue au début du combat selon le guide. | Pas de connaissance complète par défaut ; scouting non approuvé. | Maintenir la frontière d'information Sunset Arise, même si cela diverge de Run & Bun. |
| Départage action | Aléatoire parmi les scores égaux. | Profil peut autoriser hasard, détails ouverts. | P1 choisit ; P2 garantit isolation et reproductibilité. |
| Départage Post-KO | Ordre d'équipe stable. | B5 propose un départage stable possible. | Décision P1 ; ne pas confondre avec les égalités d'action. |
| Exhaustivité / bugs | Guide non exhaustif et bug de switch déclaré. | B5 vise une spécification vérifiable. | Reprendre les mécanismes, pas les défauts ; maintenir provenance et limites. |

### 5.2 Décisions à transmettre à P1 (aucune n'est prise par P2)

1. Le profil tactique « référence Run & Bun » doit-il reprendre les scores génériques +6/+8, +9/+11 et +12/+14, après adaptation aux règles Gen 9 Sunset Arise ?
2. Le profil tactique « fidèle Run & Bun » doit-il reproduire également les scores particuliers par move, probabilités et pénalités, dans la limite des capacités et données existantes ?
3. Les actions non offensives doivent-elles reprendre le +6 de base Run & Bun ou avoir un barème Sunset Arise propre ?
4. Le score Post-KO discret -1 à +5 et le départage par ordre d'équipe sont-ils adoptés, adaptés ou rejetés ?
5. Les bonus Ditto/Wynaut/Wobbuffet sont-ils pertinents pour le roster Sunset Arise, et les espèces correspondantes existent-elles dans le contenu retenu ?
6. Le switch volontaire reprend-il le filtre strict (actions ≤ -5, actif ≥ 50 % PV, 50 % de probabilité) ou une autre politique ?
7. Quelle politique de switch volontaire appliquer en double, sachant que Run & Bun l'évite normalement ?
8. Quelle connaissance d'équipe est permise à chacun des deux profils ? La règle conservatrice B5 demeure active jusqu'à décision explicite.
9. Le hasard des scores probabilistes et le départage des actions doivent-ils être séparés du hasard du combat et comment les tests seront-ils reproductibles ?

### 5.3 Plan de validation à préparer après arbitrage

| Lot | Scénarios minimaux | Mesures / preuve attendue |
|---|---|---|
| A — dégâts et K.-O. | Meilleur dégât, slow kill, fast kill, égalité de vitesse, priorité, plusieurs attaques K.-O. | Score calculé, action retenue, justification et reproductibilité. |
| B — précision et risque | Attaque forte imprécise vs attaque fiable ; immunité ; protection ; contrecoup. | Estimation correcte, aucune règle moteur modifiée, zéro action illégale. |
| C — statuts / setup / soin | Statut immunisé/déjà présent, setup sous menace, soin à différents seuils, Rest, Abri répété. | Branches et pénalités conformes au profil arbitré. |
| D — terrain / doubles | Hazards existants, Tailwind/Trick Room, Follow Me, Helping Hand, attaques de zone, cible alliée. | Évaluation des couples action-cible et cohérence des deux actions. |
| E — remplacements | Chaque score -1 à +5, bonus spéciaux, égalité, hazards d'entrée, réserves illégales. | Choix attendu et départage conforme ; aucun Pokémon indisponible envoyé. |
| F — switch volontaire | Actions toutes inutiles ou une utile, actif sous/au-dessus seuil, réserve fragile/viable, double, Perish Song. | Filtre séparé du classement ; pas de boucle stérile ; probabilité contrôlée. |
| G — information | Pokémon de banc caché, attaques/talents non révélés, scouting non autorisé, RNG futur. | Aucun champ non autorisé consommé par la décision. |

Ces lots sont un plan de tests, pas des tests exécutés. Il faudra disposer de l'implémentation, de fixtures déterministes, d'une version de paramètres et d'une autorisation de validation pratique.

## 6. Conclusions P2

- Le scoring des actions et le scoring des remplacements sont deux sous-systèmes distincts.
- Le switch volontaire est une décision en trois niveaux : éligibilité, classement du remplaçant, validation autoritative.
- Les valeurs Run & Bun sont documentées, mais ne doivent pas être présentées comme des paramètres Sunset Arise approuvés.
- Le modèle de connaissance complète du joueur de Run & Bun est incompatible avec la règle par défaut de confidentialité B5 ; il reste bloqué par les décisions P1-11-A/B.
- Les deux profils de difficulté demandés doivent être définis fonctionnellement par P1. P2 peut ensuite transformer ces arbitrages en paramètres versionnés, contrats et fixtures.
- Aucun code n'a été exécuté ; aucun test, benchmark, POC ou intégration n'a été réalisé.

**Statut :** les cinq étapes comparatives documentaires sont rédigées. La clôture de la calibration numérique reste dépendante des décisions P1 et d'une validation pratique ultérieure.

## Étape 6 — Trace des calculs et ordre des couches

La décomposition des calculs publiés est maintenant détaillée dans [B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md](B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md). Cette trace explicite notamment que les scores génériques offensifs sont additifs : meilleur jet de dégâts (+6/+8), puis bonus K.-O. (+3 lent ou +6 rapide/prioritaire), puis éventuels modificateurs spécifiques.

Elle détaille aussi les moves exclus du calcul standard de meilleure attaque, les couches spéciales cumulables, les branches probabilistes et le sous-algorithme « Should AI Recover ». Les ambiguïtés de bornes, d'ordre des tirages et de source d'exécution restent expressément ouvertes. Cette précision documentaire ne transforme aucune valeur Run & Bun en paramètre approuvé de Sunset Arise.

## Étape 7 — Catalogue des moves spéciaux

Le détail des branches particulières est maintenant consigné dans [B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md](B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md), §8 : Pursuit, Sucker Punch, Fell Stinger, Future Sight, Relic Song, Rollout, Counter/Mirror Coat, Shell Smash, Belly Drum et Coaching.

La trace distingue les bonus additifs des scores totaux spéciaux, et signale les conditions de cumul non établies. En particulier, Fell Stinger est décrit comme un score total (+21/+23 ou +15/+17), tandis que Pursuit, Future Sight et Relic Song sont explicitement décrits comme des bonus qui se cumulent avec les branches génériques de K.-O. Cette distinction évite les doubles additions.

Aucune de ces valeurs n'est adoptée par Sunset Arise. L'existence des moves, formes, talents, objets et partenaires concernés dans le contenu Gen 9 doit être vérifiée avant de créer une fixture applicable.


## Étape 6 — Décomposition approfondie des actions non offensives

La trace [B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md](B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md), §9, sépare les branches de hazards, protection, contrôle de vitesse, statuts, boosts, soutien et récupération. Elle précise les valeurs rapportées et les limites de source sans les transformer en paramètres Sunset Arise.

Les points particulièrement importants pour la comparaison :
- hazards : distinguer le premier tour des tours ultérieurs et ne pas confondre Sticky Web avec Stealth Rock/Spikes/Toxic Spikes ;
- Protect/King's Shield : conserver l'historique d'utilisation et la branche de répétition ;
- Tailwind/Trick Room : utiliser les vitesses effectives des actifs et l'état du terrain ;
- statuts : séparer l'éligibilité de la cible, le score de base, les synergies et les pénalités probabilistes ;
- Recover/Rest : séparer le prédicat « Should AI Recover » du score propre à l'action, sans inventer les comportements aux seuils exacts.

Le profil inspiré peut réduire le nombre de familles et de branches, mais son contenu et ses coefficients relèvent de P1. Le profil fidèle documentaire ne peut retenir que les règles sourcées, applicables au contenu Sunset Arise et compatibles avec Gen 9 ; les ambiguïtés restent explicitement non vérifiées.


## Étape 8 — Matrice comparative des deux profils sur états identiques

### 8.1 Protocole de comparaison

Chaque paire de comparaison doit partager un même état canonique de combat, un même format, un même instant de décision et une même projection d'informations autorisées. Seule la configuration de profil change. La commande retenue est ensuite soumise au moteur, qui demeure seul juge de légalité et de résolution.

Pour chaque exécution, conserver au minimum :
- identifiant/version de fixture, état initial et empreinte des données de rencontre ;
- projection exacte des champs visibles par l'IA et provenance de chaque champ ;
- ensemble des candidats légaux après filtrage, avec motif d'exclusion des autres ;
- branche tactique activée, préconditions, composantes typées (BASE, ADDITIVE, TOTAL_OVERRIDE, EXCLUSION, CONDITIONAL_UNKNOWN), probabilités et provenance ;
- classement complet, égalités, méthode de départage, action sélectionnée ;
- explication courte générée depuis les faits observables, sans exposer de raisonnement privé ni la graine RNG ;
- dépendances P1, moteur, contenu ou source non résolues.

Les tirages de comparaison doivent être contrôlés par le banc de test, isolés du RNG de combat et identifiés dans les métadonnées de test. La graine et les résultats futurs ne sont jamais accessibles à l'agent IA. Une comparaison probabiliste doit utiliser plusieurs répétitions préenregistrées ; elle ne doit pas remplacer les branches par une espérance moyenne.

### 8.2 Paires de scénarios candidates

| ID | Situation commune aux deux profils | Dimension observable à comparer | Profil inspiré — statut | Profil fidèle documentaire — statut | Gate / limite |
|---|---|---|---|---|---|
| CMP-OFF-01 | Une attaque légale domine les dégâts sans K.-O. | Couverture du bonus meilleure attaque, rang et choix | Sous-ensemble à définir par P1 | +6/+8 probabiliste si branche source applicable | P1 : subset et paramètres ; source/RNG |
| CMP-KO-02 | K.-O. possible, IA plus lente | Présence et composition du bonus K.-O. lent | Simplification non définie | +3 additif à la couche meilleure attaque selon conditions | Ordre/vitesse Gen 9 et source |
| CMP-KO-03 | K.-O. possible, IA plus rapide ou priorité applicable | Différence entre branche rapide/prioritaire et lente | Simplification non définie | +6 additif selon branche documentée | Priorité et égalités à confirmer |
| CMP-TIE-04 | Deux candidats ont le même maximum de dégâts | Conservation des deux candidats et politique de départage | Variété à arbitrer | Égalité traitée selon la source ; détail RNG incomplet | Décision P1 sur tie-break/reproductibilité |
| CMP-SP-05 | Fell Stinger satisfait les préconditions documentées | Score total spécial versus addition de couches génériques | Move spécial éventuellement hors sous-ensemble | TOTAL_OVERRIDE +21/+23 ou +15/+17 selon branche publiée | Disponibilité Gen 9, état exact, preuve de non-cumul |
| CMP-SP-06 | Rollout est candidat et ses conditions sont satisfaites | EXCLUSION du calcul générique et score fixe | Traitement simplifié à arbitrer | Score fixe +7, sans bonus générique automatique | Move/mécanique compatible |
| CMP-SP-07 | Pursuit selon PV cible, K.-O. et vitesse | Bonus spécial, branche probabiliste et cumul documenté | Famille éventuellement omise | +10 / +8 probabiliste / +3 rapide, cumul selon conditions publiées | Applicabilité Gen 9 et ambiguïté meilleure attaque |
| CMP-REC-08 | Soin candidat à plusieurs niveaux de PV et rapports de vitesse | Filtre Should AI Recover distinct du score du move | Règle simplifiée à définir | Arbre documenté, bornes ambiguës conservées | Seuils exacts, arrondis, RNG et moteur |
| CMP-POSTKO-09 | Même équipe de réserve après K.-O. | Score discret, ordre de remplacement, sélection | Sous-ensemble à arbitrer | Routine Post-KO distincte, source secondaire à confirmer | Source/fixtures Post-KO, décisions P1 |
| CMP-SWITCH-10 | Même actif et même réserve pour un switch volontaire | Éligibilité, filtre puis classement remplaçant | Politique simplifiée à définir | Filtre volontaire distinct + routine de remplacement | P1 : seuils, fréquence, boucles |
| CMP-DBL-11 | Même combat double, mêmes partenaires et cibles possibles | Classement des couples action-cible, effets partenaire | Coordination réduite à définir | Paires et interactions documentées applicables | B2 scheduler, moves/format présents |
| CMP-INFO-12 | Une attaque/talent/objet adverse est révélé dans un cas et caché dans l'autre | Variation du champ autorisé et de la décision | Même frontière de confidentialité | Même frontière de confidentialité ; aucune omniscience importée | P1-11-A/B, politique de rétention/scouting |
| CMP-REPLAY-13 | État et configuration identiques rejoués | Accord top-action, variation due au seul départage, complétude trace | Politique de diversité à définir | Politique RNG et tirages source à confirmer | P1 tie-break ; banc déterministe |
 
Ces lignes sont des spécifications de comparaison candidates, pas des résultats prédits. Aucun choix précis d'action n'est attribué à l'un ou l'autre profil tant que les branches du profil inspiré, les paramètres et les politiques correspondantes n'ont pas été approuvés. Les situations dépendant d'un move, d'un talent, d'une forme ou d'un format absent du contenu Sunset Arise doivent être marquées non applicables, pas simulées artificiellement.

### 8.3 Mesures à calculer — sans seuil cible inventé

| Mesure | Définition de calcul | Interprétation |
|---|---|---|
| Accord top-action | Nombre de paires où les deux profils choisissent le même candidat / nombre de paires applicables | Mesure la convergence des choix, sans dire lequel est meilleur |
| Divergence de choix | 1 − accord top-action | Mesure la fréquence de choix différents |
| Déplacement de rang | Écart absolu de rang d'un même candidat entre profils, calculé seulement sur candidats communs | Quantifie les changements de priorité |
| Couverture des branches | Branches applicables effectivement observées / branches applicables prévues dans le périmètre approuvé | Détecte les trous de couverture |
| Accès non autorisé | Nombre de lectures de champs hors projection autorisée | Doit être nul ; toute occurrence bloque la conformité |
| Complétude de trace | Décisions avec tous les champs de trace obligatoires / décisions enregistrées | Mesure l'auditabilité |
| Reproductibilité | Décisions identiques lors de rejouages à état, version et paramètres identiques, en contrôlant explicitement le flux de départage | Distingue déterminisme et variation probabiliste attendue |
| Attribution du delta profil | Décisions divergentes expliquées par une différence de branche/paramètre approuvée / décisions divergentes | Détecte les écarts inexpliqués |

Les rapports doivent publier les dénominateurs, les exclusions, les répétitions, les versions de source/contenu et les intervalles descriptifs pertinents. Aucun seuil d'acceptation, taille d'échantillon, cible de difficulté ou tolérance statistique n'est fixé par P2 ; ces choix nécessitent P1/propriétaire et un plan de validation approuvé.

### 8.4 Décisions requises avant exécution

1. P1 définit le sous-ensemble et la simplification du profil inspiré.
2. P1 confirme le périmètre « fidèle à la documentation 1.07 » et les règles applicables au contenu Gen 9.
3. P1 arbitre valeurs, probabilités, départage, Post-KO, switch volontaire, doubles et scouting.
4. Le propriétaire confirme les données de rencontre, roster, moves, talents, objets et états nécessaires.
5. L'équipe moteur fournit un banc de fixtures et l'autorité RNG de test sans exposer les secrets à l'IA.
6. Les cas sources ambiguës ou secondaires sont soit résolus, soit explicitement exclus du périmètre de fidélité.

**Statut :** matrice comparative documentaire candidate ajoutée ; aucune valeur du profil inspiré n'est inventée, aucun résultat de décision n'est prédit, aucune fixture n'est exécutée, aucun benchmark ou runtime n'est validé.


### 8.5 Matrice de conformité paramètre → profil → scénario → preuve

Cette matrice transforme le catalogue RB107-* de `B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md` §14 en exigences de preuve. « Inspiré » désigne un sous-ensemble que P1 doit sélectionner ; « fidèle documentaire » désigne les branches publiées applicables, après résolution des sources et validation du contenu Gen 9. Aucun scénario ci-dessous n'est exécuté et aucune sortie attendue n'est déclarée oracle tant que les décisions et données requises ne sont pas approuvées.

| Paramètre / branche | Scénario CMP | Profil inspiré — preuve minimale | Cible fidèle documentaire — preuve minimale | Dépendances / blocage |
|---|---|---|---|---|
| RB107-OFF-BEST-DAMAGE | CMP-OFF-01 | Inclusion/exclusion du critère ; distribution simplifiée approuvée ; classement candidat | Conservation des issues +6/+8 et de leurs probabilités si branche adoptée ; trace de tirage | B5-DEC-01/02/03 ; source et RNG. |
| RB107-OFF-SLOW-KO | CMP-KO-02 | Règle K.-O. simplifiée explicitement définie, ou branche omise | +3 additif seulement si vitesse/conditions confirmées ; totaux et composantes traçables | B5-DEC-03 ; priorité, égalités, ordre de cumul. |
| RB107-OFF-FAST-KO | CMP-KO-03 | Différentiel rapide/lent inclus ou exclu selon décision | +6 additif selon prédicat source confirmé ; priorité traitée sans généralisation | B5-DEC-03 ; règle Gen 9 et source. |
| RB107-TIEBREAK | CMP-TIE-04, CMP-REPLAY-13 | Politique stable ou aléatoire explicitement choisie ; trace de départage | Règle publiée reproduite si adoptée ; distribution/seed de test et répétabilité séparées | B5-DEC-09 ; RNG autoritatif, banc déterministe. |
| RB107-SP-FELL-STINGER | CMP-SP-05 | Inclusion seulement si P1 retient la famille ; preuve de non-cumul | Branche spéciale total-override + préconditions et exclusion des additions indues | B5-DEC-01/02/03 ; présence move/effets Gen 9. |
| RB107-SP-ROLLOUT | CMP-SP-06 | Inclusion/exclusion documentée ; pas de score inventé | Score fixe +7 et exclusion générique seulement après confirmation source/contenu | B5-DEC-01/02 ; compatibilité move/mécanique. |
| RB107-SP-PURSUIT-KO / NONKO | CMP-SP-07 | Famille incluse ou omise selon périmètre ; branche identifiée | Séparation K.-O./non-K.-O., probabilités discrètes et cumul confirmé | B5-DEC-01/02/03 ; seuil 40 %, vitesse et meilleur dégât à résoudre. |
| RB107-RECOVERY-THRESHOLDS | CMP-REC-08 | Prédicat simplifié explicitement approuvé, sans emprunter des seuils non validés | Arbre de récupération publié, opérateurs/arrondis/RNG établis ; filtre séparé du score | B5-DEC-04 ; source, vitesse, arrondis et moteur. |
| RB107-POSTKO-RANK | CMP-POSTKO-09 | Sous-ensemble Post-KO défini séparément ; ordre/bonus explicités | Barème et départage source-confirmés ; score de chaque candidat explicable | B5-DEC-05/06 ; divergence source secondaire, roster et données de contenu. |
| RB107-VOLUNTARY-SWITCH | CMP-SWITCH-10 | Politique distincte approuvée, filtre puis choix | Conditions publiées et probabilités conservées si applicables | B5-DEC-07 ; seuils, exclusions, fréquence et boucle. |
| Politique double / couples action-cible | CMP-DBL-11 | Ensemble de synergies choisi par P1 ; preuve de valeur nette partenaire/cible | Branches applicables et interactions de partenaire couvertes ; même ordre de résolution moteur | B5-DEC-08 ; B2 scheduler, moves, format et données de combat. |
| Politique d'information / scouting | CMP-INFO-12 | Même projection autorisée ; preuve d'absence d'accès caché | Même projection autorisée ; chaque fait révélé porte provenance et portée | P1-11-A/B ; politique de rétention et autorisation. |
| RB107-OFF-KO-ABILITY / branches spéciales conditionnelles | CMP-KO-02/03, CMP-SP-05/07 | Condition incluse/exclue dans le sous-ensemble et trace de la condition | Talent, capacité et branche prouvés ; composante conditionnelle sans double ajout | B5-DEC-03 ; données espèces/talents et preuve de cumul. |

#### 8.5.1 Contenu minimal du paquet de preuve par scénario

Chaque exécution future doit joindre : (1) identifiant et version du profil ; (2) snapshot canonique d'état et format ; (3) projection d'information réellement remise à l'agent ; (4) manifeste de contenu/moves/talents/objets avec provenance ; (5) candidats légaux et motifs d'exclusion ; (6) dégâts et préconditions ; (7) branches évaluées et non évaluées ; (8) composantes typées BASE/ADDITIVE/TOTAL_OVERRIDE/EXCLUSION/CONDITIONAL_UNKNOWN ; (9) distributions et tirages RNG avec seed conservée par le banc et inaccessible à l'agent ; (10) scores, classement, égalités et action sélectionnée ; (11) décision P1 et version de paramètres ; (12) résultat de conformité et écarts ouverts. Toute donnée inconnue doit être marquée, jamais fabriquée.

#### 8.5.2 Critères d'acceptation communs aux deux profils

- **Légalité :** aucun candidat illégal n'est sélectionné ; la validation finale reste celle du moteur.
- **Confidentialité :** zéro lecture d'information non autorisée ; les scénarios révélé/caché ne diffèrent que par les faits effectivement autorisés.
- **Traçabilité :** chaque composante de score et chaque branche possède une provenance ou un statut non résolu explicite.
- **Non-double-comptage :** TOTAL_OVERRIDE et EXCLUSION empêchent l'addition automatique des couches génériques.
- **Reproductibilité :** le banc peut rejouer la même configuration et le même flux de test ; la seed n'est jamais visible par l'agent.
- **Séparation des routines :** Post-KO, switch volontaire et choix d'action produisent des traces distinctes.
- **Comparabilité :** même état, même format et même projection d'information pour les deux profils ; seuls les paramètres approuvés varient.

Aucun seuil quantitatif d'accord ou de performance n'est imposé ici. Les seuils seront définis par le propriétaire et l'équipe moteur après établissement du banc, des répétitions et des dénominateurs. Les critères communs ne remplacent pas les résultats attendus spécifiques que P1 doit approuver.

**Statut :** matrice documentaire de preuve ajoutée. Elle ne constitue pas une exécution, une validation de conformité ou une calibration. Les décisions P1, les données de contenu Gen 9 et le banc moteur restent des prérequis.


### 8.6 Protocole de génération des fixtures numériques — sans état de combat fictif

Cette section définit comment transformer les vecteurs documentaires en fixtures vérifiables. Elle n'autorise pas à inventer des combats, des données de contenu ou des sorties attendues.

#### 8.6.1 Deux classes d'artefacts à ne pas confondre

| Classe | Contenu recevable | Usage | Oracle |
|---|---|---|---|
| Vecteur arithmétique documentaire | Calcul algébrique direct à partir d'une règle explicitement transcrite au §13/§14 de la trace de calcul | Vérifier la cohérence d'une addition ou d'un type de composante | Résultat arithmétique uniquement ; ne prouve ni l'éligibilité en combat ni le choix d'action |
| Fixture de combat exécutable | État canonique complet, contenu versionné, candidats réellement légaux, préconditions, projection d'information, ordre/RNG et résultat attendu approuvés | Vérifier le comportement d'une implémentation dans le banc moteur | Oracle validé par source, P1, contenu et moteur selon le cas |

Un vecteur arithmétique ne doit jamais être présenté comme une fixture de combat. Aucun Pokémon, move, niveau, statistique, PV, dégât, talent, objet, format ou état de terrain ne peut être fabriqué pour compléter un scénario incomplet.

#### 8.6.2 Niveaux de preuve et statuts

Chaque artefact porte un statut explicite et monotone, avec lien vers les pièces justificatives :

- `CANDIDATE` : scénario proposé, données ou décisions encore manquantes.
- `SOURCE_VERIFIED` : passage source exact, version, provenance et interprétation vérifiés ; ne valide pas l'applicabilité au jeu.
- `OWNER_APPROVED` : règle, profil, seuil, cumul ou comportement approuvé par P1/propriétaire.
- `CONTENT_VERIFIED` : toutes les espèces, formes, moves, talents, objets, règles et valeurs du scénario sont présentes dans un manifeste de contenu identifié.
- `ENGINE_READY` : le banc peut charger l'état canonique et isoler le RNG de test du RNG de combat.
- `EXECUTED` : exécution réelle enregistrée avec version du code, du profil, du contenu et du banc.
- `PASSED` / `FAILED` : résultat attribué seulement après comparaison de l'exécution avec un oracle approuvé.

Un statut ne peut être sauté sur la seule base d'une hypothèse. `SOURCE_VERIFIED` ne signifie pas `OWNER_APPROVED`; `ENGINE_READY` ne signifie pas `EXECUTED`. Les cas dont une condition, un opérateur de frontière ou un résultat attendu reste inconnu demeurent candidats/probes sans oracle.

#### 8.6.3 Vecteurs arithmétiques déjà calculables

Les exemples suivants sont des vérifications de calcul, pas des scénarios de combat ni des valeurs adoptées par Sunset Arise :

| ID arithmétique | Entrée documentaire | Calcul autorisé | Sortie arithmétique |
|---|---|---|---|
| `RB-ARITH-BEST-01` | Meilleur dégât : issues discrètes +6 (≈80 %) ou +8 (≈20 %) | Conserver les deux issues et leurs probabilités rapportées | +6 ou +8 ; ne pas substituer la moyenne 6,4 au score tiré |
| `RB-ARITH-SLOW-KO-01` | Meilleur dégât + slow-KO additif +3 | +6/+8 puis +3 | +9 ou +11 |
| `RB-ARITH-FAST-KO-01` | Meilleur dégât + fast-KO additif +6 | +6/+8 puis +6 | +12 ou +14 |
| `RB-ARITH-KO-ABILITY-01` | Bonus talent conditionnel +1, si éligible | Ajouter +1 aux totaux KO concernés seulement lorsque le prédicat est prouvé | +10/+12 (slow) ou +13/+15 (fast) |
| `RB-ARITH-SPECIAL-TAG-01` | Branches spéciales typées TOTAL_OVERRIDE / EXCLUSION / CONDITIONAL_UNKNOWN | Ne pas ajouter automatiquement la base générique ; appliquer uniquement les relations explicitement établies | Pas de total universel : oracle conditionnel à la branche et à la source |

La distribution 80/20 doit rester discrète dans les données et les traces. L'espérance mathématique 6,4 est un résumé statistique éventuel, pas une sortie de décision documentée. Les calculs ci-dessus sont des vecteurs de contrôle manuel/documentaire ; ils n'ont pas été exécutés dans un programme ou un moteur.

#### 8.6.4 Schéma minimal d'une future fixture

Chaque fixture exécutable devra fournir, sans champ implicite :

| Champ | Exigence |
|---|---|
| `fixture_id` | Identifiant stable et unique |
| `profile_id`, `profile_version` | Profil et version exacts ; « inspiré » reste en attente du choix P1 |
| `source_manifest` | Sources, versions, passages exacts, URL/empreinte et niveau de confiance |
| `content_manifest` | Version/empreinte des données de jeu nécessaires |
| `canonical_state_ref` | Référence à un état canonique complet, pas un résumé inventé |
| `info_projection_ref` | Projection effectivement accessible à l'agent et preuve des champs exclus |
| `candidates` | Actions proposées, légalité, disponibilité et raisons d'exclusion |
| `branch_eligibility` | Prédicats, opérateurs, conditions et état connu/inconnu |
| `damage_rolls` | Résultats et provenance du calcul de dégâts, ou mention explicite non applicable |
| `tagged_components` | Valeur, type BASE/ADDITIVE/TOTAL_OVERRIDE/EXCLUSION/CONDITIONAL_UNKNOWN, ordre et provenance |
| `distribution` | Issues probabilistes distinctes, probabilité, dépendances/corrélations connues ou inconnues |
| `expected_ranking`, `expected_action` | Valeurs nulles tant que l'oracle n'est pas approuvé |
| `rng_scenario` | Flux de test contrôlé par le banc ; seed inaccessible à l'agent et RNG de combat non consommé |
| `oracle_class` | ARITHMETIC_ONLY, SOURCE_CONDITIONAL, OWNER_APPROVED ou ENGINE_ORACLE |
| `owner_decision_refs` | Références aux décisions P1/propriétaire applicables |
| `blockers` | Liste explicite des inconnues et dépendances |
| `evidence_artifact` | Trace, capture ou rapport lié à la version exécutée |
| `execution_record` | Absent avant exécution ; après exécution, code/profil/contenu/banc, entrée, sortie et résultat |

Les fixtures comparatives doivent référencer le même état canonique, le même format, le même manifeste de contenu et la même projection d'information pour les deux profils. Les différences ne peuvent venir que des paramètres/procédures approuvés. Le profil inspiré ne reçoit aucun score ou sous-ensemble supposé avant décision P1.

#### 8.6.5 Branches, frontières et RNG

- Chaque composante conserve son type, son ordre, son prédicat d'éligibilité, sa portée et sa source. `TOTAL_OVERRIDE` et `EXCLUSION` interdisent une addition générique implicite.
- Une condition inconnue reste `CONDITIONAL_UNKNOWN`, sans valeur par défaut.
- Les probes de seuils (HP, dégâts, vitesse, égalité, priorité, statut, probabilité) ne reçoivent pas de résultat attendu tant que l'opérateur strict/inclusif, l'arrondi entier, l'ordre d'évaluation, la corrélation des tirages et la règle d'égalité ne sont pas confirmés par une source recevable et arbitrés si nécessaire.
- Le RNG de test est injecté/contrôlé par le banc. Il ne révèle aucune seed à l'agent et ne consomme ni ne décale le RNG autoritatif du combat. Toute corrélation ou indépendance entre tirages non documentée est marquée inconnue, jamais supposée.
- Les routines choix d'action, Post-KO et switch volontaire restent des oracles distincts.

#### 8.6.6 Classement des scénarios CMP existants

| Scénario | Classe actuelle de génération | Conditions avant oracle exécutable |
|---|---|---|
| `CMP-OFF-01` | Arithmétique + combat | État/dégâts/moves réels, statut « meilleur dégât », choix P1 du profil |
| `CMP-KO-02`, `CMP-KO-03` | Arithmétique + combat | Ordre, priorité, prédicat KO, talent/contenu et règles de cumul confirmés |
| `CMP-TIE-04`, `CMP-REPLAY-13` | Probe | Règle de tie-break et flux RNG de banc approuvés |
| `CMP-SP-05` à `CMP-SP-07` | Source-conditionnel + combat | Move/forme/talent disponibles, préconditions exactes, tags de cumul et exclusions confirmés |
| `CMP-REC-08` | Probe | Seuils, opérateurs, arrondis, vitesse et dépendances RNG résolus |
| `CMP-POSTKO-09` | Source-conditionnel + combat | Source secondaire réconciliée, roster/contenu et ordre de départage approuvés |
| `CMP-SWITCH-10` | Source-conditionnel + combat | Filtre, seuils, probabilités, viabilité et politique de format approuvés |
| `CMP-DBL-11` | Combat | État double canonique, interactions partenaires/cibles et scheduler B2 disponibles |
| `CMP-INFO-12` | Contrôle de confidentialité | Projection canonique, faits révélés/provenance/rétention et décision P1-11-A/B |
 
**État actuel :** seuls les vecteurs arithmétiques de ce §8.6.3 sont calculables à partir des valeurs déjà documentées. Tous les CMP restent des scénarios candidats documentaires ; aucun état de combat complet, oracle de combat ou résultat d'exécution n'est créé ici.

#### 8.6.7 Gate de génération et publication

Ordre obligatoire : `CANDIDATE → SOURCE_VERIFIED → OWNER_APPROVED → CONTENT_VERIFIED → ENGINE_READY → EXECUTED → PASSED/FAILED`. Une étape peut être déclarée non applicable uniquement avec justification. Toute révision de source, contenu, profil, moteur ou banc crée une nouvelle version/empreinte de preuve ; elle ne réécrit pas silencieusement un résultat antérieur.

**Statut :** protocole documentaire de génération ajouté. Aucun combat fictif, fixture exécutable, oracle non approuvé, script, test, benchmark ou validation runtime n'a été créé ou exécuté.
