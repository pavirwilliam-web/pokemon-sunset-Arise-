# Matrice fonctionnelle de couverture Run & Bun 1.07 — B5 / P1.11

**Projet :** Pokémon Sunset Arise  
**Responsable :** IA2 — P1 (règles et comportements fonctionnels)  
**Date :** 22 décembre 2026  
**Statut :** audit fonctionnel documentaire V1 ; aucune branche ni valeur n'est adoptée par simple présence dans le guide.  
**Sources principales :**
- `docs/battle/GEN9_ADVENTURE_OPPONENT_AI.md` — spécification fonctionnelle B5.
- `docs/architecture/B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md` §§8–9 et 17 — transcription et analyse technique P2.
- `docs/architecture/B5_RUN_AND_BUN_FIXTURE_CROSSWALK.md` §§8–11 — couverture candidate des fixtures P2.
- Guide public *Pokémon Run and Bun (1.07) AI document*, attribution Croven ; deux transcriptions Scribd traitées comme une seule source non exhaustive.

## 1. Objet et règle de lecture

Cette matrice fait le lien entre les branches documentées du guide 1.07, les règles fonctionnelles B5 et les vérifications à préparer pour Sunset Arise. Elle sert à décider **quoi couvrir**, **sous quelles conditions**, et **ce qui reste inconnu**. Elle ne remplace ni la trace de calcul P2, ni le crosswalk des fixtures, ni les règles Gen 9 du moteur.

Les trois couches doivent toujours rester distinctes :

1. **Éligibilité / légalité :** l'action est-elle disponible, autorisée par les PP, le statut, les effets, la cible, le format et les règles de combat ?
2. **Utilité / évaluation :** si elle est légale, quelle branche tactique s'applique, avec quel score de base, modificateurs, probabilités et éventuelles exclusions ?
3. **Classement / sélection :** comment comparer les actions légales, gérer les égalités et soumettre le choix à l'autorité de combat ?

Un score élevé ne rend jamais une action légale. Un score de base n'annule pas un filtre d'inutilité. Une branche à -20 ou « never used » doit être identifiée comme exclusion/score dissuasif selon le sens exact du passage, sans supposer que tous les -20 sont juridiquement identiques à un filtre de légalité.

## 2. Statuts utilisés

| Statut | Signification |
|---|---|
| SOURCE_VERIFIED | La règle/valeur est visible dans la transcription publique consultée ; cela ne prouve pas le runtime. |
| SOURCE_PARTIAL | La famille est documentée, mais une ou plusieurs conditions, exceptions ou interactions restent incomplètes. |
| SOURCE_CONFLICT | Les transcriptions divergent ; ne pas fusionner les versions. |
| CONTENT_PENDING | Présence dans le roster, les équipes, les moves, talents, objets ou rencontres Sunset Arise non vérifiée. |
| OWNER_PENDING | Choix fonctionnel réservé au propriétaire ; aucune adoption. |
| GEN9_REVIEW | La règle de combat Gen 9 ou son interaction doit être validée par la spécification/moteur faisant autorité. |
| NOT_APPLICABLE_CONTENT | À attribuer seulement après preuve que la mécanique est absente du contenu retenu. |

Les statuts peuvent se cumuler. SOURCE_VERIFIED ne signifie ni OWNER_APPROVED, ni CONTENT_VERIFIED, ni ENGINE_READY.

## 3. Matrice des branches offensives et moves spéciaux

| ID | Move / famille | Branche publiée dans le guide 1.07 | Éligibilité / filtre à garder séparé | Cumul et sélection | Gaps / vérification Sunset Arise |
|---|---|---|---|---|---|
| RB-COV-ATK-01 | Attaques génériques | Meilleur dégât +6 (80 %)/+8 (20 %) ; K.-O. lent +9/+11 ; K.-O. rapide +12/+14 selon les règles publiées. | PP, blocage, cible/format, immunité, statut empêchant d'agir et autres règles du moteur avant scoring ; filtre de move inutile distinct. | Distribution conservée, pas remplacée par son espérance ; exceptions de moves hors jet standard à isoler. | Opérateurs exacts vitesse/priorité, ordre de cumul et présence des attaques à confirmer. SOURCE_VERIFIED / CONTENT_PENDING / OWNER_PENDING (B5-DEC-03). |
| RB-COV-SP-01 | Pursuit | +10 si K.-O. ; sans K.-O., +10 sous 20 % PV ; +8 à 50 % sous 40 % ; +3 additionnel si IA plus rapide. | Move disponible, cible valide, état de la cible et conditions propres au move. | Exemple lent +13 (bonus spécial +10 et K.-O. lent +3) attesté ; meilleure attaque et cumul rapide non résolus. | Ne pas inventer de total rapide ni double-compter +3 vitesse. Vérifier compatibilité Gen 9 et disponibilité. SOURCE_PARTIAL / CONTENT_PENDING. |
| RB-COV-SP-02 | Sucker Punch | -20 avec 50 % si Sucker Punch a été utilisé au tour précédent, que l'essai précédent ait réussi ou échoué. | La légalité/condition normale du move reste au moteur ; historique d'utilisation est un critère d'évaluation distinct. | Tirage conditionnel distinct ; ne pas conditionner à la réussite passée. | Définition de l'historique conservé et portée du tirage à clarifier. SOURCE_VERIFIED / GEN9_REVIEW. |
| RB-COV-SP-03 | Fell Stinger | Si Attaque non maximale et K.-O. : total spécial +21/+23 (rapide) ou +15/+17 (lent). Sinon attaque ordinaire. | Vérifier le K.-O. et le stage d'Attaque avant d'entrer dans la branche spéciale. | TOTAL_SPECIAL : ne pas ajouter automatiquement meilleur dégât ou bonus générique de K.-O. | Disponibilité du move/roster et interaction exacte des stages Gen 9. SOURCE_VERIFIED / CONTENT_PENDING. |
| RB-COV-SP-04 | Future Sight | Score spécial +8 si IA plus rapide que la cible et elle-même mise K.-O. par la cible ; +6 autrement. | Cible différée, état du tour, et légalité du move gérés par moteur. | Bonus spécial explicitement additif aux bonus génériques K.-O. ; ne pas confondre K.-O. différé et immédiat. | Simulation différée, switch de cible et état futur non entièrement décrits. SOURCE_PARTIAL / GEN9_REVIEW. |
| RB-COV-SP-05 | Relic Song | Meloetta forme de base : +10 ; forme Pirouette : -20 / non sélectionnée. | Forme exacte et conditions normales d'utilisation. | Bonus spécial additif au K.-O. générique selon guide. | Espèce/forme/move dans roster Sunset Arise à confirmer. SOURCE_VERIFIED / CONTENT_PENDING. |
| RB-COV-SP-06 | Rollout | +7 fixe. | Légalité normale du move ; branche spéciale de score indépendante. | EXCLUSION du jet meilleur dégât et des vérifications génériques K.-O. citées ; pas de +6/+8 ni bonus K.-O. automatique. | Vérifier disponibilité et interactions de verrouillage Gen 9. SOURCE_VERIFIED / CONTENT_PENDING. |
| RB-COV-SP-07 | Explosion / Self-Destruct / Misty Explosion / Final Gambit | Certaines branches sacrificielles sont décrites ; la trace précise que les scores complets d'Explosion/Final Gambit ne sont pas spécifiés dans les passages contrôlés. | Immunités, dernier Pokémon, cible, effets de zone et règles de sacrifice avant score. | Ne pas déduire le score d'Explosion/Final Gambit de Rollout ou d'une autre branche. | Seuils PV et variantes de Memento divergent entre transcriptions ; SOURCE_CONFLICT pour détails concernés. SOURCE_PARTIAL / SOURCE_CONFLICT. |
| RB-COV-SP-08 | Counter / Mirror Coat | Base +6 ; bonus +2 dans certaines conditions de survie / sets adverses purs ; pénalité -20 si menace K.-O. sans Sturdy/Sash ; pénalités -1 à 25 % pour vitesse et présence d'attaques de statut dans les branches décrites. | Type de dégâts entrant, set physique/spécial pur, PV, Sturdy/Sash actif, menace et cible. | Branches probabilistes potentiellement cumulatives, mais ordre et indépendance inconnus. | Set mixte ne doit pas être traité comme pur ; calcul entrant et RNG à vérifier. SOURCE_PARTIAL / CONTENT_PENDING. |
| RB-COV-SP-09 | Shell Smash | Base +6 ; cible incapacitated +3 ; survie après baisse +2 ou -2 ; -20 si stages offensifs déjà trop élevés selon les conditions décrites. | Vérifier capacité d'agir de la cible, stages actuels, menaces après baisse et White Herb. | Évaluer l'état projeté après les baisses, et l'objet si activable. | Interaction exacte de l'ordre Gen 9 et cas limites de stages. SOURCE_PARTIAL / GEN9_REVIEW. |
| RB-COV-SP-10 | Belly Drum | Cible incapacitated +9 ; sinon +8 si l'IA survit, +4 sinon. | Vérifier coût en PV et condition de réussite du move avant le score. | Inclure Sitrus Berry uniquement si réellement détenue et déclenchable ; état projeté après soin. | Interaction objets/anti-soin et survie exacte à vérifier. SOURCE_PARTIAL / GEN9_REVIEW. |
| RB-COV-SP-11 | Agility / Rock Polish / Autotomize | +7 si IA plus lente ; -20 sinon. | Vérifier stages, plafonds et possibilité de tirer profit de l'accélération. | Le score ne remplace pas la règle de vitesse Gen 9. | Opérateur de vitesse et utilité réelle en double à confirmer. SOURCE_VERIFIED / GEN9_REVIEW. |
| RB-COV-SP-12 | Memento | Scores spéciaux distincts dans une transcription ; autre copie le regroupe avec les moves sacrificiels. | Cible affectable, état du dernier Pokémon, effet réel de baisse et légalité. | Ne pas choisir une valeur fusionnée : divergence de source non résolue. | SOURCE_CONFLICT ; décision de fidélité exige une source/version clarifiée. |
| RB-COV-SP-13 | Moves prioritaires / attaques à conditions (ex. Fake Out) | Des branches sont mentionnées dans les repères du guide, mais leur barème complet n'est pas reconstitué dans la synthèse contrôlée. | Priorité, tour d'entrée, cible, immunités et conditions du move relèvent du moteur. | Ne pas inventer de score ou de bonus depuis la seule présence dans la liste. | Relecture source move par move et validation contenu requises. SOURCE_PARTIAL / CONTENT_PENDING. |

## 4. Matrice des actions non offensives

| ID | Famille / actions | Score ou règle publiée | Éligibilité / filtre préalable | Interactions et couches à conserver | Gaps / vérification |
|---|---|---|---|---|---|
| RB-COV-NO-01 | Protect / King's Shield | Base +6 ; pénalités d'état/historique ; répétition décrite avec refus probabiliste 50 % après usage précédent et refus après deux tours consécutifs dans le passage résumé. | Effet activable, menace réellement bloquée, dégâts résiduels ; exclusion si dégâts secondaires entraînent K.-O. dans les conditions décrites. | Historique de protection, présence/statut, menaces, effet spécifique de King's Shield séparés. | Conditions complètes et distinction Protect/King's Shield à relire ; SOURCE_PARTIAL / GEN9_REVIEW. |
| RB-COV-NO-02 | Stealth Rock / Spikes / Toxic Spikes | Premier tour : +8 (25 %)/+9 (75 %) ; tours ultérieurs +6/+7. La réduction de 1 si au moins une couche correspondante est déjà présente est explicitement formulée pour Spikes/Toxic Spikes, pas pour Stealth Rock. | Effet pas déjà posé à saturation ; cible et équipe adverse pertinentes ; possibilité de pose. | Valeur marginale, premier tour, couches et utilité des remplaçants adverses distincts. | Nombre de couches et réduction exacte à confirmer ; ne pas extrapoler à Stealth Rock. Roster et hazards Gen 9. SOURCE_VERIFIED / CONTENT_PENDING. |
| RB-COV-NO-03 | Sticky Web | Premier tour +9 (25 %)/+12 (75 %) ; ensuite +6/+9. | Terrain et cibles de réserve pertinentes ; immunités/effets d'entrée. | Barème distinct, ne pas réutiliser celui des autres hazards. | Disponibilité du move et pertinence du roster. SOURCE_VERIFIED / CONTENT_PENDING. |
| RB-COV-NO-04 | Tailwind | +9 si IA ou partenaire plus lent qu'un Pokémon joueur actif ; sinon +5. | Combat double et effet non déjà actif/utile. | Vitesses effectives et deux actifs ; partenaire intégré à l'évaluation. | Portée exacte du test et durée restante à valider. SOURCE_VERIFIED / GEN9_REVIEW. |
| RB-COV-NO-05 | Trick Room | +10 si IA ou partenaire plus lent qu'un joueur actif ; sinon +5 ; -20 si déjà actif. | Format, état du terrain, durée et utilité pour les deux équipes. | Vérifier ordre réel, priorité, vitesses effectives et redondance. | Ordre de conditions et cas d'égalité non établis. SOURCE_VERIFIED / GEN9_REVIEW. |
| RB-COV-NO-06 | Helping Hand / Follow Me | Base +6. | Double uniquement ; refuser si partenaire choisit aussi l'action incompatible ou si la combinaison n'a pas de sens selon le filtre publié. | Évaluer la paire d'actions, la cible, la redirection et l'ordre de résolution. | Interaction précise du scheduler et des cibles. SOURCE_PARTIAL / CONTENT_PENDING. |
| RB-COV-NO-07 | Coaching | Base +6 ; ajustements selon stages Attaque/Défense du partenaire sous +2 ; +1 aléatoire rapporté ~80 %. -20 hors double ou partenaire Contrary. | Double, partenaire présent, capacité compatible, move légal. | Score du partenaire et état des stages ; pas d'évaluation isolée du lanceur. | Arrondis, plafonds et interactions de capacités. SOURCE_VERIFIED / GEN9_REVIEW. |
| RB-COV-NO-08 | Paralysie (Thunder Wave, Stun Spore, Glare, Nuzzle) | +8 si la paralysie modifie l'ordre de vitesse ou active une synergie décrite ; sinon +7 ; pénalité probabiliste mentionnée. | Immunité, statut existant, terrain/talent et effet applicable. | Distinguer le statut applicable du bonus tactique et du tirage. | Détails de probabilité/conditions selon moves ; SOURCE_PARTIAL. |
| RB-COV-NO-09 | Toxic | Base +6 ; branche conditionnelle rapportée ~38 % sans K.-O. avec cible empoisonnable au-dessus de 20 % PV ; bonus +1/+2 selon synergie ; ~62 % sans bonus correspondant. | Cible empoisonnable, statut absent, effet non bloqué. | Filtre d'éligibilité avant le tirage ; ne pas additionner une synergie si poison impossible. | Seuil strict, divergence Venoshock/Venom Drench/Hex/Merciless entre copies ; SOURCE_CONFLICT / CONTENT_PENDING. |
| RB-COV-NO-10 | Will-O-Wisp / brûlure | Base +6 ; ~37 % des évaluations avec conditions d'attaques physiques adverses et/ou Hex, bonus jusqu'à +1 par condition ; les passages détaillés relus ne confirment pas la pénalité -1 à 50 % évoquée dans une synthèse antérieure. | Cible brûlable, statut absent, immunités et protections. | Bonus probabilistes décrits séparément ; la pénalité non retrouvée reste NEEDS_SOURCE, pas une règle vérifiée. | Conditions détaillées et ordre RNG. SOURCE_PARTIAL / GEN9_REVIEW. |
| RB-COV-NO-11 | Sommeil non offensif | Base +6 ; branche 25 % pouvant ajouter jusqu'à +3 selon conditions/synergies. | Cible pouvant être endormie ; statut/terrain/talent applicables. | Éligibilité, synergie, tirage et score final séparés. | Conditions complètes de la branche à confirmer. SOURCE_PARTIAL. |
| RB-COV-NO-12 | Setup général / boosts | Règle dissuasive -20 si cible peut mettre l'IA K.-O. (exceptions Sturdy/Sash selon source), et -20 contre Unaware avec exceptions explicites. | Move disponible, stages non plafonnés, capacité d'exploiter le boost et survie. | État projeté après boost, menaces, catégorie de move et exceptions propres. | Ne pas fusionner les branches offensives/défensives spécialisées ; SOURCE_PARTIAL. |
| RB-COV-NO-13 | Taunt | +9 dans des cas décrits (notamment empêcher Trick Room, Aurora Veil ou Defog) ; +5 sinon. | Cible capable d'être affectée et effet adverse effectivement pertinent. | Identifier la menace précise que Taunt neutralise. | Deuxième condition et liste des moves cibles à contrôler sur passage complet. SOURCE_PARTIAL. |
| RB-COV-NO-14 | Encore | +7 si IA plus rapide et move adverse encouragé ; si plus lente +6 (50 %)/+5 (50 %). | Dernier move connu, cible non déjà sous Encore et conditions de sortie. | Dépend de l'historique révélé, jamais de la commande future non résolue. | Liste des moves encouragés non exhaustive ; SOURCE_PARTIAL. |
| RB-COV-NO-15 | Destiny Bond | +7 (~81 %)/+6 (~19 %) si rapide et menacé ; +5/+6 à 50/50 si lent. | Move utilisable, menace K.-O., historique/état Destiny Bond. | Vitesse, menace et tirage distincts. | Corrélation RNG et conditions exactes à clarifier. SOURCE_PARTIAL. |
| RB-COV-NO-16 | Sacrifice / Final Gambit / Explosion / Memento | Seuils PV rapportés (<10, <33, <66 %) ; Memento a des scores distincts divergents ; les scores complets de certains moves ne sont pas disponibles. | Cible, immunité, dernier Pokémon, survie et effet réel. | Filtre de sécurité séparé des scores ; ne pas inférer un score universel. | Opérateurs de seuil et divergences source. SOURCE_CONFLICT / SOURCE_PARTIAL. |
| RB-COV-NO-17 | Récupération / Recover / Rest / soins météo | Prédicat « Should AI Recover » distinct du score : Recover +7 si utile, +5 sinon ; PV max -20, à partir de 85 % -6 ; Rest +8/+7/+5 selon utilité et conditions. Rendements projetés 50 %, météo ~67 %, Rest 100 %. | Soin possible, pas Toxic dans la condition décrite, comparaison dégâts entrants/soin et survie avant effet. | Prédicat, score d'action, statut, météo, vitesse et effets d'objet séparés. | Frontières 40/50/66/70/85 %, arrondis et branches de soin solaire sans oracle. SOURCE_PARTIAL. |
| RB-COV-NO-18 | Switch volontaire | Filtre décrit : moves inutiles, remplaçant survivant, actif non sous 50 % PV, puis chance de switch 50 %. Le guide précise « single battles only » dans une transcription. | Action de switch légale, remplaçant valide, entrée sûre et règles du format. | Ce filtre n'est ni le score d'attaque ni le Post-KO ; les trois mécanismes restent distincts. | Détails/bugs et variantes de copie ; pas de switch volontaire générique en double. SOURCE_PARTIAL / SOURCE_CONFLICT. |
| RB-COV-NO-19 | Imprison / Baton Pass / Substitute / écrans / terrains / autres soutiens | Présence et exemples dans les repères du guide ; la couverture de certaines branches n'est pas entièrement transcrite dans les résumés vérifiés. | Conditions propres à chaque move, cible, terrain, état et format. | Fiche dédiée par move si présent ; ne pas hériter automatiquement du +6 générique. | Extraction source complète et roster à confirmer. SOURCE_PARTIAL / CONTENT_PENDING. |

## 5. Remplacement après K.-O. et sélection

| ID | Système | Règle publiée | Filtre distinct | Gaps |
|---|---|---|---|---|
| RB-COV-POSTKO-01 | Choix du remplaçant | Barème Post-KO publié : +5/+4/+3/+2/+1/0/-1 selon vitesse, K.-O., survie et comparaison des dégâts en pourcentage ; Ditto +2 ; Wynaut/Wobbuffet +2 sous conditions ; égalité par ordre d'équipe. | Remplaçants K.-O., déjà actifs ou interdits exclus avant classement ; autorité de combat décide du remplacement légal. | Seuils dégâts %, calcul dégâts entrants/sortants, roster et format double à arbitrer. OWNER_PENDING (B5-DEC-05/06). |
| RB-COV-TIE-01 | Égalité des scores d'action | Guide décrit un tirage aléatoire parmi les actions au score maximal. | Seules les actions déjà légales et maximales sont départagées. | Ordre exact des tirages, indépendance et politique de reproductibilité Sunset Arise à arbitrer. OWNER_PENDING (B5-DEC-09). |
| RB-COV-DOUBLE-01 | Couples d'action-cible en double | Le guide décrit l'évaluation des actions sur les cibles possibles ; B5 Sunset Arise exige l'évaluation conjointe des actions des deux alliés. | Format double déclaré ; légalité de chaque cible/action et dommages alliés gérés par moteur. | Politique de switch double, redirection, cibles de zone et scheduler à valider. OWNER_PENDING (B5-DEC-08) / GEN9_REVIEW. |

## 6. Couverture de la frontière d'information

Décision propriétaire P1-11-A enregistrée le 22 décembre 2026 : le profil **Run&Bun-1.07-Documented-Fidelity** connaît la composition complète de l'équipe du joueur dès le début du combat. Cette autorisation est limitée à ce profil. Le profil inspiré conserve les informations courantes, révélées ou explicitement accessibles.

Cette autorisation ne comprend pas les commandes futures/non résolues, la graine RNG, les tirages cachés, les résultats futurs ou des données privées sans lien avec la composition de l'équipe. P1-11-B (scouting additionnel, champs, déclencheur et durée) reste ouvert. Les données de l'équipe complète ne doivent pas être confondues avec une permission générale de lire toutes les données privées de la sauvegarde.

| ID | Contrôle | Profil inspiré | Profil fidèle documentaire |
|---|---|---|---|
| RB-COV-INFO-01 | Composition complète connue avant révélation | Non autorisée par P1-11-A | Autorisée dès le début du combat |
| RB-COV-INFO-02 | Commandes futures/non résolues | Interdites | Interdites |
| RB-COV-INFO-03 | Graine RNG et tirages futurs | Interdits | Interdits |
| RB-COV-INFO-04 | Données privées sans rapport avec la composition d'équipe | Interdites | Interdites |
| RB-COV-INFO-05 | Scouting supplémentaire défini par événement/champs | Aucun droit implicite ; P1-11-B ouvert | Aucun droit implicite supplémentaire ; P1-11-B ouvert |

## 7. Matrice d'applicabilité aux deux profils — NON APPROUVÉE

Cette table décrit le travail d'arbitrage à faire, pas une sélection automatique de familles.

| Famille | Profil inspiré | Profil fidèle documentaire | Décision propriétaire |
|---|---|---|---|
| Pipeline éligibilité → utilité → score → sélection | Doit conserver la séparation des couches. | Doit conserver la séparation des couches. | Invariant de conception, aucun bonus de difficulté. |
| Attaques génériques / K.-O. | Sous-ensemble ou simplification à définir. | Valeurs et branches publiées applicables, si B5-DEC-02 est confirmé. | B5-DEC-01/02/03. |
| Moves spéciaux | Sous-ensemble à nommer ; aucune branche implicite. | Branches documentées et compatibles seulement ; conflits explicitement exclus/à résoudre. | B5-DEC-01/02. |
| Actions non offensives | Familles et/ou branches réduites à choisir. | Branches publiées applicables sous réserve des limites de source. | B5-DEC-04. |
| Post-KO | Politique simplifiée éventuelle à définir. | Barème publié à confirmer/adopter dans son périmètre. | B5-DEC-05. |
| Bonus d'espèces | Aucun bonus implicite. | Bonus publiés seulement si espèce présente et après décision. | B5-DEC-06. |
| Switch volontaire | Seuil/fréquence à définir. | Conditions documentées à confirmer et adapter aux formats réellement présents. | B5-DEC-07/08. |
| Doubles | Coordination selon B5/B2, sans décision de switch inventée. | Couples action-cible et branches doubles documentées si applicables. | B5-DEC-08. |
| Départage | Mécanisme reproductible à décider. | Fidélité à la règle publiée à arbitrer et rendre testable. | B5-DEC-09. |
| Information de l'équipe | Composition complète non autorisée. | Composition complète autorisée dès le départ (P1-11-A). | P1-11-A résolu avec portée ; P1-11-B ouvert. |

## 8. Décisions et preuves nécessaires pour avancer

1. **P1 / propriétaire :** arbitrer B5-DEC-01 à 09 ; aucune valeur des tableaux ne vaut approbation automatique.
2. **P3 / contenu :** fournir ou confirmer le roster Sunset Arise, formes, moves, talents, objets, formats et rencontres réellement présents. Sans preuve, conserver CONTENT_PENDING ; après preuve d'absence, marquer NOT_APPLICABLE_CONTENT.
3. **Règles Gen 9 :** vérifier l'éligibilité et les interactions avec les règles de combat déjà approuvées ; B5 ne remplace pas le moteur.
4. **Sources :** résoudre les divergences Toxic, Memento, setup et switch ; conserver le guide non exhaustif et l'absence de preuve du runtime original.
5. **P2 :** après arbitrage P1 et preuve de contenu, traduire les cas retenus en paramètres versionnés et fixtures ; les fichiers P2 restent sous responsabilité de P2.
6. **Validation :** ne pas déclarer une branche ENGINE_READY sans fixture exécutée et résultat vérifiable.

## 9. Garde-fous non négociables

- Filtre de légalité avant scoring ; autorité de combat revalide toute commande.
- Score d'action, filtre de switch volontaire et sélection Post-KO sont trois mécanismes distincts.
- Aucun profil ne modifie dégâts, précision, PP, stats, priorité ou règles de combat.
- Aucune valeur externe n'est adoptée sans arbitrage propriétaire explicite.
- Aucune branche ne devient applicable à Sunset Arise sans preuve de contenu et compatibilité Gen 9.
- Les bugs et défauts signalés dans Run & Bun ne sont pas reproduits.
- Les probabilités ne sont pas transformées en espérance moyenne ; les frontières non documentées restent sans oracle.
- Aucune reproduction exacte du runtime original n'est revendiquée.

**Disposition V1 :** matrice de couverture fonctionnelle créée à partir de la trace documentaire P2 et de la spécification B5. Elle rend explicites les conditions, filtres, couches de score, dépendances, décisions et preuves manquantes. Elle ne choisit aucun score Sunset Arise et ne clôt pas P1.11.


## 10. Contrôle d'applicabilité au contenu Sunset Arise — 22 décembre 2026

### 10.1 Sources de contenu effectivement présentes

Le contrôle du dépôt `main` confirme que la bible propriétaire du scénario est maintenant archivée dans `docs/scenario/FAN_GAME_SCENARIO_BIBLE.md`. Elle identifie les huit champions et les villes/arènes, mais ne fournit pas leurs compositions Pokémon. La page 60 liste explicitement les « équipes des champions » et les « équipes de chaque combat » parmi les données à produire ultérieurement ; elle précise également que les noms des dresseurs secondaires sont encore à compléter après le Pokédex.

Le document B1 `docs/battle/GEN9_ADVENTURE_BATTLE_FORMATS_AND_ENCOUNTER_RULES_PROPOSAL.md` définit néanmoins des contraintes fonctionnelles déjà utilisables pour l'applicabilité :
- format simple par défaut ; double uniquement lorsqu'une rencontre le déclare explicitement ;
- équipes de dresseurs jusqu'à six Pokémon ;
- chacun des huit champions de Primal Arena possède six Pokémon ;
- niveaux adaptatifs des champions : cinq premiers à `min(100, N + 2)`, sixième à `min(100, N + 3)`, avec `N` égal au plus haut niveau de l'équipe du joueur au début du combat ;
- les rencontres de Dominants peuvent inclure un Pokémon sauvage allié ; son espèce, son niveau et ses paramètres restent propres à la rencontre et ne sont pas encore renseignés.

### 10.2 Résultat de vérification — ce qui peut et ne peut pas être conclu

| Domaine | Preuve trouvée dans le contenu Sunset Arise | Conséquence pour la matrice |
|---|---|---|
| Rencontres avec taille d'équipe explicite | Guajava est décrit dans la bible comme un combat obligatoire « en 5 Pokémon » ; le tournoi comprend quatre combats à 6 contre 6 (Guajava, Iris, Luc, Ghetsis) ; le combat contre Mewtwo est également à 6 contre 6. | Ces nombres fixent des contraintes de taille, pas les espèces, formes, movesets, talents ou objets. Ne pas les utiliser comme preuve d'applicabilité move par move. |
| Dominants et combats de terrain | La bible décrit des duels purs 1 contre 1 contre les Dominants ; la séquence de Volcanion comprend trois antres, chacun avec un combat contre trois Pokémon forts non légendaires, puis un duel contre Volcanion. | Les formats et tailles ponctuels sont documentés ; les compositions et paramètres individuels restent CONTENT_PENDING. Les immunités et renforts doivent suivre B1. |
| Champions | Huit identités et ordre des arènes identifiés dans la bible ; B1 impose six Pokémon par champion, mais les équipes détaillées sont reportées à une étape ultérieure. | Les branches liées aux espèces, formes, talents, objets et moves restent CONTENT_PENDING. |
| Dresseurs secondaires / Team Plasma | Catégories de personnages et combats mentionnées ; listes et équipes détaillées encore à produire. | Aucune branche ne peut être déclarée NOT_APPLICABLE_CONTENT. |
| Pokémon Dominants | Règles générales de combat et de renforcement présentes ; espèces, capacités, alliés et paramètres individuels non fournis. | Les branches de statut, setup, dégâts, synergies et switch restent CONTENT_PENDING, sous réserve des immunités Dominant déjà établies dans B1. |
| Formats | Simple par défaut ; double seulement sur déclaration de rencontre. | Les branches doubles sont conditionnelles au format, pas absentes du jeu. |
| Taille d'équipe | Six Pokémon obligatoires pour chaque champion de Primal Arena ; équipes de dresseurs jusqu'à six. | Les filtres de remplacement et de switch doivent tenir compte des équipes réelles lorsqu'elles seront livrées. |
| Niveau | Niveaux adaptatifs des champions et Dominants plafonnés à 100. | Le profil IA ne doit pas modifier ces règles ; les calculs de dégâts devront recevoir les niveaux issus des règles B1. |

**Conclusion probante :** l'arborescence actuelle ne contient pas encore le Pokédex régional ni les fiches structurées des équipes de champions et de dresseurs. Le scénario ne permet donc pas de confirmer ou d'exclure la présence de Pursuit, Sucker Punch, Fell Stinger, Future Sight, Relic Song, Rollout, des moves de statut/soutien, des talents ou des objets mentionnés dans le guide Run & Bun. Tous ces cas restent à l'état CONTENT_PENDING, éventuellement combiné à SOURCE_PARTIAL, SOURCE_CONFLICT ou GEN9_REVIEW selon les sections précédentes. L'absence de fiche d'équipe dans le dépôt n'est pas une preuve que le move ou l'espèce est absent du jeu.

### 10.3 Dépendances précises à recevoir pour fermer l'applicabilité

1. Pokédex principal régional et Pokédex post-game, avec espèces et formes autorisées.
2. Équipes des huit champions : espèce/forme, niveau ou règle de niveau, attaques, talent, objet tenu, ordre et éventuelles particularités.
3. Équipes de chaque combat de dresseur, y compris Team Plasma, personnages nommés, combats scénarisés et tournoi.
4. Fiches de rencontre des Dominants : espèce, forme, moves, talent, objet, allié éventuel, format, renforcement et immunités propres.
5. Liste des rencontres explicitement doubles et paramètres de ciblage/partenaires associés.

Ces éléments sont des dépendances de contenu P1.16/P3, et non des décisions à inventer par IA2. À leur réception, reprendre la matrice move par move et attribuer NOT_APPLICABLE_CONTENT uniquement avec une preuve positive d'exclusion dans le contenu approuvé.

**Statut de cette vérification :** revue documentaire du contenu disponible effectuée ; applicabilité exhaustive non déterminable à ce stade. Aucun arbitrage B5-DEC-01 à B5-DEC-09 n'est pris par cette section.


### 10.4 Inventaire des combats scénarisés — preuve de périmètre

La bible propriétaire, pages 55–59, énumère un catalogue de **73 identifiants de combat** répartis dans les trois routes et leur jonction :

| Série | Identifiants | Nombre | Ce que la source établit |
|---|---|---:|---|
| Monde des hommes | H1–H38 + H2a | 39 | Combats obligatoires et facultatifs, dresseurs nommés, sbires/commandos, champions et entraînements ; H2 est explicitement un combat à cinq Pokémon. |
| Monde des mythes | M1–M9 | 9 | Combats de temples, gardiens, Team Plasma, admins et marchand facultatif. |
| Monde sauvage | S1–S18 | 18 | Pokémon enragés/marins, chasseurs, combats d'antres, Dominants et combats d'apprentissage des capacités. |
| Jonction / Coliseum | J1–J7 | 7 | Infiltré, tournoi, combats contre Guajava/Iris/Luc/Ghetsis et séquence Mewtwo/Mew. |
| **Total** | **H + M + S + J** | **73** | Inventaire des rencontres nommées dans la bible, non 72 équipes complètes validées. |

Précisions d'interprétation :
- Les numéros de la bible sont des identifiants de catalogue ; ils ne prouvent pas que chaque combat possède déjà une fiche technique complète.
- Les mentions « deux combats », « trois combats », « quatre combats » ou « neuf combats » décrivent parfois plusieurs affrontements sous un seul identifiant. Le total 73 compte les identifiants H/M/S/J, y compris l'identifiant alphanumérique H2a, pas le nombre réel de batailles élémentaires.
- Plusieurs entrées sont explicitement facultatives ; elles ne doivent pas être converties en combats obligatoires.
- Les seuls formats/tailles d'équipe explicitement visibles dans les passages contrôlés sont les cas cités en §10.2 et les règles B1. La mention d'un combat contre un adversaire nommé ne fournit pas ses espèces, formes, niveaux, attaques, talents ou objets.
- La page 59 annonce séparément que les équipes des champions et de chaque combat seront fournies après le Pokédex. La liste des 72 identifiants n'autorise donc aucune classification move par move.

**Conséquence pour B5 :** l'inventaire permet de préparer le futur rattachement de chaque profil IA à une rencontre et d'identifier les combats doubles ou tailles particulières lorsqu'ils sont explicitement indiqués. Il ne permet toujours pas de conclure qu'une branche Run & Bun est présente ou absente du contenu. Les branches dépendant des espèces, movesets, talents, objets ou équipes restent `CONTENT_PENDING` jusqu'à réception des données propriétaires.

**Référence exacte :** `docs/scenario/FAN_GAME_SCENARIO_BIBLE.md`, pages 55–59 ; checklist d'extraction `docs/P1_16_SCENARIO_POKEDEX_EXTRACTION_CHECKLIST.md`, sections 1–3.


### 10.5 Espèces explicitement nommées dans la bible — niveau de preuve

La relecture ciblée de `docs/scenario/FAN_GAME_SCENARIO_BIBLE.md` permet d'extraire les noms ci-dessous. Cette liste est un **index de mentions narratives et fonctionnelles**, pas un Pokédex régional ni un roster de combat.

| Espèce / nom source | Mention attestée | Ce que la mention permet de conclure | Ce qu'elle ne permet pas de conclure |
|---|---|---|---|
| Ouisticram → Simiabraz | Trio de départ ; lignée associée à l'« Aura du combattant ». | La lignée fait partie du contenu de départ ; un talent propre à la lignée est décrit. | Que Simiabraz soit utilisé par un adversaire, ni ses attaques, objet ou format. |
| Grenousse | Trio de départ ; le joueur le choisit ou Luc le reçoit. | Espèce jouable de départ ; la branche Méga est mentionnée pour Grenousse dans la bible. | Forme finale, moveset, talent ou équipe adverse. |
| Bulbizarre | Trio de départ ; le joueur le choisit ou Luc le reçoit. | Espèce jouable de départ ; la branche Méga est mentionnée pour Bulbizarre dans la bible. | Forme finale, moveset, talent ou équipe adverse. |
| Volcanion | Dominant associé à l'obtention de Surf ; combats dans les antres puis duel contre Volcanion. | Une rencontre de combat avec Volcanion est explicitement prévue. | Son set, ses statistiques de rencontre, son objet ou les capacités exactes utilisées. |
| Zarude | Dominant associé à l'obtention de Coupe après Surf. | Espèce/personnage de progression explicitement intégré au Monde sauvage. | Un moveset ou une équipe adverse détaillée. |
| Serpente-Eau | Nom source du Dominant associé à Cascade et Plongée. | Rencontre/acteur du Monde sauvage explicitement prévu. | Son espèce Pokémon canonique, sa forme ou son set : le nom source ne doit pas être remplacé par supposition. |
| Zeraora | Dominant associé à Éclate-roc. | Espèce explicitement intégrée au Monde sauvage. | Son moveset, talent, objet ou paramètres de combat. |
| Ékaïser | Dominant associé à Force. | Espèce explicitement intégrée au Monde sauvage. | Son moveset, talent, objet ou paramètres de combat. |
| Ogerpon | Dominant associé à Escalade. | Espèce explicitement intégrée au Monde sauvage. | Forme/masque retenu, moveset, talent ou objet. |
| Bamboiselle | Dominant associé à Vol. | Espèce explicitement intégrée au Monde sauvage. | Son moveset, talent, objet ou paramètres de combat. |
| Mew | Guide du héros ; intervient automatiquement aux côtés du héros pendant le combat contre Mewtwo. | Participation à un événement de combat scénarisé explicitement attestée. | Son set, son niveau, son statut de membre d'équipe permanent ou les règles détaillées de son tour conjoint. |
| Mewtwo Obscur | Antagoniste ; combat prévu avant l'intervention de Mew. | Une rencontre de combat contre Mewtwo Obscur est explicitement prévue. | Son équipe complète, son set, ses objets, son talent ou ses règles spéciales détaillées. |
| Arceus | Présent dans le lore ; retrouve souvenirs et pouvoirs après le combat contre Mewtwo. | Rôle narratif majeur explicitement attesté. | Une rencontre jouable ou une présence dans une équipe de combat. |
| Zarbi | Utilisés par Mewtwo Obscur pour effacer la mémoire d'Arceus. | Présence dans le mécanisme narratif. | Une rencontre de combat, une équipe ou un moveset. |

**Règle de classement :** les mentions de départ et les rencontres explicitement combattues peuvent alimenter un registre de contenu candidat, avec leur contexte et leur source. Les mentions de lore ou de progression ne deviennent pas des entrées de roster combattant sans preuve supplémentaire. Même pour une rencontre confirmée, aucun move Run & Bun ne peut être marqué applicable à partir du seul nom de l'espèce : il faut la fiche d'équipe/moveset approuvée ou une règle de génération de set explicitement adoptée.

### 10.6 Conséquences directes pour les familles Run & Bun

| Famille de la matrice | État après la relecture de la bible |
|---|---|
| Moves spéciaux (Pursuit, Sucker Punch, Fell Stinger, Future Sight, Relic Song, Rollout, Counter/Mirror Coat, etc.) | Toujours CONTENT_PENDING : aucune fiche de moveset Sunset Arise n'est fournie. |
| Statuts, soins, hazards, écrans, météo et terrains | Toujours CONTENT_PENDING pour l'applicabilité move par move ; les règles générales Gen 9 ne prouvent pas qu'une équipe ou une rencontre les utilise. |
| Talents et objets conditionnant les branches (Sturdy, Contrary, Unaware, Focus Sash, White Herb, Sitrus Berry, etc.) | Toujours CONTENT_PENDING : aucun inventaire d'équipe/objet tenu approuvé n'est disponible dans les sources consultées. L'Aura du combattant de la lignée d'Ouisticram est une capacité personnalisée documentée, mais ses interactions IA ne sont pas définies ici. |
| Formes et bonus propres à une espèce (Relic Song/Meloetta, bonus Ditto/Wynaut/Wobbuffet, formes régionales) | Toujours CONTENT_PENDING ou SOURCE_PARTIAL : aucune inclusion de ces espèces/formes dans le contenu jouable n'est démontrée par la bible consultée. |
| Post-KO et switch volontaire | Applicabilité générale conditionnée aux équipes réellement constituées ; les tailles d'équipe connues ne suffisent pas à établir l'ordre, les espèces disponibles ou les critères de sélection. |
| Doubles et synergies de partenaire | Le format double existe comme possibilité déclarée par rencontre, mais aucune composition double concrète n'a été identifiée dans les sources examinées. Ne pas classer les branches doubles comme absentes. |

**Conclusion de la passe complémentaire :** la bible fournit un petit ensemble d'espèces et de rencontres scénarisées identifiables, mais pas le roster complet, les équipes ni les sets. Elle permet donc d'affiner le registre des mentions et de distinguer les combats attestés des simples mentions de lore ; elle ne permet toujours pas de convertir une branche Run & Bun en règle applicable ou non applicable. Les statuts CONTENT_PENDING sont maintenus. Aucun score, talent, objet, move, forme ou comportement IA n'est adopté par inférence.


## 11. Parcours de décision fonctionnel reconstitué — guide publié 1.07

Cette section expose le **parcours observable décrit par le guide de Croven**, en séparant les couches. Elle ne prétend pas reconstituer le code source original, l'ordre exact de tous les appels RNG, ni les choix propriétaires Sunset Arise. Elle complète les tableaux des §§3–5 sans les remplacer.

### 11.1 Pipeline de décision à reproduire ou arbitrer

| Étape | Opération décrite / requise | Preuve et limite |
|---|---|---|
| 0 — instantané d'information | Lire l'état du combat et les informations accessibles au profil. Dans Run & Bun, le guide rapporte que l'IA connaît au début l'équipe complète du joueur, ses statistiques, attaques et talents. | Guide 1.07, introduction. Pour Sunset Arise, cette connaissance est accordée uniquement au profil fidèle documentaire par P1-11-A ; elle ne révèle ni commandes futures ni RNG caché. |
| 1 — énumération | Recenser les actions disponibles pour le Pokémon actif ; en double, associer les actions à chaque cible possible. | Guide 1.07, résumé introductif. Les cibles illégales restent exclues par les règles de combat. |
| 2 — légalité et inutilité | Exclure/neutraliser les actions indisponibles ou manifestement inutiles avant de comparer leurs scores : PP, blocages, immunités, effet déjà présent, cible invalide, conditions du move, etc. | Le guide confirme l'existence d'un filtre de moves inutiles, mais précise qu'il n'est pas exhaustif et n'énumère pas toutes ses conditions. Le moteur Gen 9 reste l'autorité pour la légalité. |
| 3 — évaluation offensive | Pour les attaques ordinaires, effectuer les estimations de dégâts prévues par la source, déterminer le meilleur dégât candidat et les possibilités de K.-O., puis appliquer les scores génériques et modificateurs. | Guide 1.07, « All damaging moves » et branches particulières. Les attaques exclues du jet de dégâts standard doivent rester dans leur branche dédiée. |
| 4 — branches spéciales | Appliquer, selon le move, soit un bonus additif, soit un score total spécial, soit une exclusion du calcul générique. | Les trois catégories sont explicitement nécessaires pour éviter les doubles additions ; voir §3. Les branches exactes restent conditionnelles à la présence du move et à B5-DEC-02. |
| 5 — actions non offensives | Évaluer les actions de statut, setup, soin, protection, hazards, contrôle de vitesse et soutien selon leurs conditions propres, leurs filtres d'inutilité et leurs tirages éventuels. | Guide 1.07 et §4. Le score générique +6 rapporté pour les actions non offensives n'est pas une autorisation de leur appliquer +6 sans la branche spécifique. |
| 6 — sélection | Comparer les scores finaux des actions admissibles et choisir un score maximal ; si plusieurs actions ont le même maximum, le guide rapporte un tirage aléatoire entre elles. | Guide 1.07, résumé introductif. L'ordre et l'indépendance des tirages intermédiaires ne sont pas publiés. |
| 7 — changement volontaire | Évaluer séparément la possibilité d'un switch volontaire selon le filtre décrit ; ne pas le mélanger au score d'une attaque ni au remplacement après K.-O. | Guide 1.07, « Switch AI ». Les transcriptions ne décrivent pas le périmètre double de façon parfaitement identique ; voir §4, RB-COV-NO-18. |
| 8 — remplacement après K.-O. | Lorsqu'un remplacement est requis, classer les réserves légales par score Post-KO et appliquer le départage publié. | Guide/ressource Post-KO dédiée. Ce sous-système est distinct de la sélection d'action normale et du switch volontaire. |

**Limite importante sur le double :** Run & Bun décrit le calcul d'un score pour chaque couple move-cible. B5 Sunset Arise prévoit en outre une coordination des deux alliés et l'évaluation conjointe de leurs actions (B5 §§7.1–7.2). Cette exigence de conception Sunset Arise ne doit pas être présentée comme une preuve que l'algorithme original Run & Bun optimise globalement les deux actions alliées ensemble.

### 11.2 Exemples de calcul vérifiables à partir des valeurs publiées

Les exemples ci-dessous illustrent le calcul documenté, pas des paramètres adoptés pour Sunset Arise.

| Situation décrite | Calcul de score | Résultat publié | Précaution |
|---|---|---|---|
| Attaque ordinaire = meilleur dégât, sans K.-O. | Score meilleur dégât tiré dans la distribution publiée. | +6 (environ 80 %) ou +8 (environ 20 %). | Ne pas remplacer la distribution par sa moyenne. |
| Attaque ordinaire = meilleur dégât et K.-O. lent | +6/+8 meilleur dégât, puis +3 K.-O. lent. | +9 (environ 80 %) ou +11 (environ 20 %). | « Lent » dépend de la comparaison de vitesse publiée ; priorité peut changer la branche. |
| Attaque ordinaire = meilleur dégât et K.-O. rapide | +6/+8 meilleur dégât, puis +6 K.-O. rapide. | +12 (environ 80 %) ou +14 (environ 20 %). | Le guide traite une égalité de vitesse comme favorable à l'IA dans cette règle. |
| Relic Song de Meloetta forme de base, K.-O. lent | +10 spécial additif +3 K.-O. lent. | +13 avant tout autre modificateur applicable. | Relic Song est exclu du jet de dégâts standard ; le guide indique néanmoins le contrôle K.-O. et donne cet exemple de cumul. |
| Rollout | Score fixe propre. | +7. | Pas de bonus générique de meilleur dégât/K.-O. dans l'exception décrite. |
| Fell Stinger, Attaque non maximale, K.-O. | Total spécial selon vitesse. | +21/+23 si rapide ; +15/+17 si lent. | Total spécial : ne pas additionner une seconde fois les bonus génériques. |
| Post-KO : remplaçant plus rapide qui met K.-O. la cible | Score de remplacement de la table Post-KO. | +5. | Ce n'est pas le score d'une attaque pendant un tour normal. |

### 11.3 Pourquoi la moyenne des scores ne reproduit pas la décision

Le guide décrit des tirages discrets (par exemple +6/+8) puis un choix parmi les actions de score maximal. La décision dépend donc de la distribution des scores et de la comparaison entre candidats, pas seulement de leur espérance arithmétique.

Exemple : si deux actions ont chacune une distribution de score, remplacer chaque distribution par sa moyenne peut changer la probabilité qu'une action soit le maximum, et donc changer le choix. Les distributions et les conditions qui les déclenchent doivent être conservées dans les futures fixtures ; aucune moyenne unique ne peut être considérée comme équivalente sans démonstration.

Le guide ne spécifie pas suffisamment l'ordre de tous les tirages, leur éventuelle indépendance ni la graine utilisée. Ces éléments restent SOURCE_PARTIAL / OWNER_PENDING et ne doivent pas être inventés.

### 11.4 Post-KO — recoupement externe et limites

Le barème Post-KO publié est également retranscrit dans une ressource communautaire distincte : vitesse + capacité de K.-O. + capacité de survie + comparaison des dégâts en pourcentage ; bonus Ditto +2 ; Wynaut/Wobbuffet +2 sous conditions ; égalité départagée par le premier Pokémon dans l'ordre d'équipe. Cette ressource concorde avec les valeurs de la table Post-KO déjà intégrée à RB-COV-POSTKO-01.

Sources de recoupement :
- [Guide Run & Bun 1.07 attribué à Croven — copie 904097426](https://www.scribd.com/document/904097426/AI-Document-for-RnB-1-07).
- [Index Nuzlocke Atlas — Run & Bun 1.07, sources IA et Post-KO](https://nuzlockeatlas.com/run-and-bun/), vérifié le 4 décembre 2026.
- [Transcription communautaire du Post-KO Switch-in AI](https://github.com/pranavmenonx/PokemonRunAndBunHelper/blob/main/Post-KO%20Switch-in%20AI.txt).
- [Transcription du barème Post-KO publiée par Seatgem](https://seatgem.com/2023/03/pokemon-run-bun-post-ko-switch-in-ai.html).

**Réserve de provenance :** ces recoupements corroborent la diffusion et la cohérence du barème documenté ; ils ne sont pas le code source original de Run & Bun et ne démontrent pas à eux seuls son comportement runtime.

### 11.5 Conséquences pour les deux profils demandés

- Le profil **Run&Bun-1.07-Documented-Fidelity** peut viser la reproduction des branches publiées, de leurs conditions et distributions, mais seulement dans le périmètre retenu par le propriétaire, pour les mécaniques réellement présentes et compatibles avec Gen 9.
- Le profil **Run&Bun-Inspired** n'a pas encore de définition numérique ou de sous-ensemble arrêté. Il serait prématuré de décider qu'il conserve un nombre réduit de critères, une échelle simplifiée ou un taux de hasard particulier.
- P1-11-A reste approuvée avec portée : seule la connaissance complète de l'équipe du joueur est accordée au profil fidèle. P1-11-B (scouting additionnel) reste ouverte.
- B5-DEC-01 à B5-DEC-09 restent à arbitrer. Les exemples de calcul de ce §11 sont des preuves de compréhension du guide, pas des décisions d'adoption.

### 11.6 État de preuve après cette passe

| Sujet | État |
|---|---|
| Pipeline score maximal / égalité aléatoire / couples move-cible en double | SOURCE_VERIFIED pour ce que dit le guide ; détails d'ordre RNG SOURCE_PARTIAL. |
| Scores génériques dégâts / K.-O. lent et rapide | SOURCE_VERIFIED ; opérateurs de vitesse et interactions exactes à valider Gen 9. |
| Cumul additif Relic Song et total spécial Fell Stinger | SOURCE_VERIFIED dans le guide ; applicabilité Sunset Arise CONTENT_PENDING. |
| Rollout score fixe et exception au calcul générique | SOURCE_VERIFIED ; applicabilité Sunset Arise CONTENT_PENDING. |
| Barème Post-KO +5 à -1, bonus espèce et ordre d'équipe | SOURCE_VERIFIED comme documentation publiée, recoupée par transcriptions secondaires ; détails de calcul de dégâts et applicabilité Sunset Arise CONTENT_PENDING. |
| Ordre des tirages, indépendance RNG, runtime original | SOURCE_PARTIAL / NOT_PROVEN. |
| Deux profils Sunset Arise et leurs coefficients | OWNER_PENDING (B5-DEC-01 à 09). |
| Movesets, talents, objets, espèces et rencontres applicables | CONTENT_PENDING tant que les fiches de contenu ne sont pas livrées. |

**Conclusion :** la passe rend le parcours de décision et plusieurs calculs vérifiables plus lisibles sans dupliquer la trace technique P2. Elle n'autorise aucune affirmation de reproduction exacte du runtime Run & Bun, aucun coefficient Sunset Arise et aucune classification NOT_APPLICABLE_CONTENT sans preuve de contenu.


### 11.7 Divergences identifiées entre les deux transcriptions du guide

Les copies Scribd consultées sous les identifiants 704690038 et 904097426 portent le même titre, la même attribution à Croven et le même texte introductif. Elles ne constituent donc pas deux implémentations indépendantes ; elles permettent toutefois de repérer des divergences de transcription/contenu qu'il serait incorrect de fusionner silencieusement.

| Sujet | Copie 704690038 | Copie 904097426 | Traitement documentaire |
|---|---|---|---|
| Switch volontaire / doubles | Énonce les conditions du switch volontaire sans limiter explicitement le passage aux combats simples ; ne précise pas dans ce passage l'exception Perish Song. | Précise « Single Battles only » et indique qu'en double l'IA ne switch pas sauf cas rares tels que Perish Song ; signale aussi un bug dans l'évaluation du deuxième critère de remplaçant. | SOURCE_CONFLICT sur le périmètre du format et le bug décrit. Ne pas importer le bug comme comportement souhaité ni généraliser la règle au double sans arbitrage B5-DEC-07/08. |
| Memento | Regroupe Memento avec Explosion, Self-Destruct et Misty Explosion ; applique le barème sacrificiel lié aux PV de l'IA : +10 sous 10 %, +8/+0 sous 33 %, +7/+0 sous 66 %, puis +7/+0 avec faible probabilité ; les conditions « Boom move » sont communes. | Donne à Memento une section séparée : +16 sous 10 %, +14/+6 sous 33 %, +13/+6 sous 66 %, puis +13/+6 avec faible probabilité ; ajoute explicitement l'interdiction si l'IA est à son dernier Pokémon. | SOURCE_CONFLICT majeur. Les deux barèmes ne doivent pas être additionnés ni fusionnés. La branche Memento fidèle est NEEDS_SOURCE / OWNER_PENDING tant que le propriétaire n'a pas choisi la transcription de référence ou demandé une autre preuve. |
| Moves de poison | Dans la branche conditionnelle (~38 %, sans K.-O.), le bonus +2 dépend de la cible empoisonnable au-dessus de 20 % PV, de l'absence d'attaques offensives chez le joueur et de la présence chez l'IA de Hex, Venom Drench, Venoshock ou Merciless. | Même branche de base (~38 %, sans K.-O.), mais décrit +1 si la cible n'a pas d'attaque offensive, puis +2 si l'IA possède Hex, Venom Drench ou Merciless ; sinon +1. Venoshock n'est pas cité dans cette liste de synergie. | SOURCE_CONFLICT sur le seuil de score, la condition et la liste de synergies. Garder deux lectures distinctes ; ne pas supposer que Venoshock est un oubli ou une suppression volontaire. |
| Paralysie / Zap Cannon | La liste regroupe Thunder Wave, Stun Spore, Glare, Nuzzle et Zap Cannon dans la même famille de score +8/+7. | La liste regroupe Thunder Wave, Stun Spore, Glare et Nuzzle, sans Zap Cannon dans cet en-tête. | SOURCE_CONFLICT / CONTENT_PENDING pour Zap Cannon. La présence de Zap Cannon dans un en-tête de guide ne prouve pas son existence dans le roster Sunset Arise. |

**Décision de méthode :**
1. Conserver la copie 704690038 et la copie 904097426 comme deux transcriptions du même document attribué à Croven, sans leur attribuer un statut d'implémentations indépendantes.
2. Ne choisir aucune variante par simple préférence ou par ordre de publication Scribd.
3. Marquer les branches Memento, Poison, Zap Cannon et switch double comme SOURCE_CONFLICT ou NEEDS_SOURCE jusqu'à preuve/arbritrage.
4. Pour le profil fidèle documentaire, définir explicitement la transcription retenue et ses exceptions avant de créer des fixtures ; ne pas présenter une fusion des deux copies comme la fidélité à une version unique.
5. Pour le profil inspiré, ces divergences ne sont pas résolues par défaut : le propriétaire doit décider si ces branches sont exclues, simplifiées ou reprises après clarification.

**Références de comparaison :**
- [Copie 704690038 — sections Memento, paralysie et Poison](https://www.scribd.com/document/704690038/AI-Document-for-RnB-1-07).
- [Copie 904097426 — sections Switch AI, Memento, paralysie et Poison](https://www.scribd.com/document/904097426/AI-Document-for-RnB-1-07).

Ces différences renforcent le statut non exhaustif et non-runtime du guide. Aucune branche conflictuelle n'est déclarée applicable à Sunset Arise et aucune valeur n'est adoptée.


### 11.8 Extraction approfondie des branches non offensives — conditions et distributions

Cette passe reprend les passages détaillés du guide public, notamment la copie 904097426, et les compare à la transcription 704690038. Elle complète les synthèses de §4 sans les convertir en paramètres Sunset Arise. Les pourcentages sont des branches de décision rapportées par le guide, pas des probabilités de réussite des moves ni des espérances de score.

#### 11.8.1 Hazards, protection et contrôle de vitesse

| Famille | Conditions et score transcrits | Filtres et limites à conserver |
|---|---|---|
| Stealth Rock | Premier tour de présence du Pokémon IA : +8 (25 %) / +9 (75 %) ; sinon +6 (25 %) / +7 (75 %). | « First turn out » désigne le premier tour du Pokémon sur le terrain, pas nécessairement le premier tour du combat. Le contrôle de redondance/effet déjà posé reste préalable. |
| Spikes / Toxic Spikes | Même distribution premier tour (+8/ +9 à 25/75 %) et tours ultérieurs (+6/+7 à 25/75 %). Le guide précise une réduction de 1 si au moins une couche correspondante est déjà posée. | Ne pas extrapoler la réduction de couche à Stealth Rock ou Sticky Web ; le libellé vise les « corresponding spikes ». Le détail par nombre de couches n'est pas fourni. |
| Sticky Web | Premier tour : +9 (25 %) / +12 (75 %) ; ensuite +6 (25 %) / +9 (75 %). | Barème distinct. La valeur tactique des remplaçants et les immunités/effets d'entrée sont des conditions de contexte, pas des bonus explicitement chiffrés ici. |
| Protect / King's Shield | Base +6. Si l'IA subit poison, brûlure, malédiction, attraction, Perish Song, Vampigraine ou Yawn : -2. Si le Pokémon joueur subit l'un de ces états : +1. Premier tour de présence de l'IA hors double : -1. Refus si les dégâts secondaires prévus mettent l'IA K.-O. Après Protect au tour précédent : 50 % de chance d'un score -20 ; après deux tours consécutifs : refus (-20). | La copie 904097426 dit que King's Shield n'a pas d'IA spécifique et suit Protect. Elle ne détaille pas toutes les différences mécaniques Gen 9 ; le moteur garde l'autorité. La note d'un combat double particulier (+8 lié à Receiver/Huge Power) est un exemple contextualisé, pas un bonus universel. |
| Tailwind | +9 si l'IA ou son partenaire est plus lent qu'au moins un Pokémon joueur sur le terrain ; sinon +5. | Vérifier les actifs et la vitesse effective. Le guide ne chiffre pas la durée restante ni toutes les interactions d'ordre. |
| Trick Room | +10 si l'IA ou son partenaire est plus lent qu'au moins un Pokémon joueur sur le terrain ; sinon +5 ; -20 si Trick Room est déjà actif. | La condition « plus lent » est celle rapportée par le guide ; priorité, égalités, durée et effets Gen 9 restent à calculer par le moteur. |

#### 11.8.2 Soutien, interactions partenaire et terrain

| Move / famille | Conditions et score transcrits | Limites |
|---|---|---|
| Fake Out | +9 si c'est le premier tour de présence du Pokémon IA et si la cible n'a ni Shield Dust ni Inner Focus. | Le tour d'entrée et les capacités de la cible doivent être connus et vérifiés avant score ; aucune valeur n'est donnée pour les autres cas. |
| Helping Hand / Follow Me | Base +6. Le guide dit que l'IA n'utilise ni l'un ni l'autre si son partenaire choisit aussi l'un de ces moves, ou si le partenaire choisit un move de statut. | La restriction porte sur la combinaison d'actions ; elle ne doit pas être approximée par un score indépendant du partenaire. L'ordre/scheduler double n'est pas défini par le guide. |
| Coaching | Base +6 en double si le partenaire n'a pas Contrary. Si l'Attaque du partenaire est sous +2, ajouter (1 − stage Attaque) ; si sa Défense est sous +2, ajouter (1 − stage Défense). Ajouter +1 avec environ 80 % de probabilité. Hors double ou partenaire Contrary : -20 / non utilisé. | Exemple source : partenaire à +0/+0 donne +8 (20 %) ou +9 (80 %). Ne pas plafonner ni arrondir autrement sans règle. |
| Fling | +12 si l'effet de l'objet lancé augmente la Vitesse de la cible (ex. Salac Berry), que le partenaire IA possède Weakness Policy et que Fling est super efficace ; +9 si l'effet augmente la Vitesse mais que la condition Weakness Policy/super efficace complète n'est pas satisfaite. | Condition exacte de cumul formulée dans le guide ; objet réellement détenu, cible et partenaire requis. |
| Role Play | +9 si le partenaire possède Huge Power, Pure Power, Protean ou Tough Claws et que le lanceur ne possède aucune de ces capacités ; sinon -20. | Ne pas réduire cette branche à un bonus de soutien générique ; capacité du partenaire et capacité du lanceur sont toutes deux requises. |
| Shadow Sneak / Aqua Jet / Ice Shard | En double, score total +12 si le partenaire possède Weakness Policy et que le move est super efficace sur ce partenaire. | Interaction volontaire avec le partenaire, non avec un adversaire. Légalité et dégâts alliés doivent être vérifiés par le moteur. |
| Magnitude / Earthquake | En double : +2 si le partenaire n'est pas au sol ou utilise Magnet Rise et agit avant l'utilisateur ; -10 si le partenaire sera touché et est Feu/Poison/Électrik/Roche ; -3 s'il sera touché et n'est pas de ces types. La pénalité de type ne s'applique pas si le partenaire est immunisé à Earthquake. | La note de la source distingue explicitement immunité et simple résistance/type. Ne pas appliquer -10 à un partenaire immunisé. |
| Imprison | +9 si le Pokémon joueur partage au moins un move avec le lanceur IA ; sinon -20 / non utilisé. | Vérifier la liste de moves réellement connue par le profil et l'état d'effet d'Imprison ; aucun score intermédiaire n'est donné. |
| Baton Pass | +14 si l'IA a un remplaçant vivant et que le lanceur a Substitute et/ou au moins un stage augmenté ; +0 si un remplaçant vivant existe mais sans Substitute ni boost ; -20 si le lanceur est le dernier Pokémon. | Le guide n'énumère pas les autres conditions Gen 9/format ni les interactions d'équipe ; le moteur revalide l'action et la destination. |
| Terrains | Electric/Psychic/Grassy/Misty Terrain : +9 si l'IA tient Terrain Extender, sinon +8. | Le guide ne détaille pas ici le terrain déjà actif, sa durée ni les terrains concurrents ; filtre d'inutilité préalable. |
| Light Screen / Reflect | Base +6. Si le joueur a une attaque du split correspondant, +1 si l'IA tient Light Clay, puis un autre +1 avec 50 % de probabilité. | Le +1 conditionné par Light Clay et le +1 aléatoire doivent être tracés séparément ; ne pas appliquer à un écran qui ne protège pas du split disponible. |
| Substitute | Base +6 ; +2 si le joueur est endormi ; +2 si le joueur est sous Vampigraine et l'IA plus rapide ; -1 avec 50 % de probabilité, sinon aucun changement ; -8 si le joueur possède un move sonore ; -20 si l'IA est à 50 % PV ou moins, ou si le joueur possède Infiltrator. | Les modificateurs peuvent interagir ; l'ordre/corrélation des tirages n'est pas publié. Les seuils et l'effet réel doivent suivre le moteur. |

#### 11.8.3 Statuts, contrôle, contre et sacrifice

| Famille | Conditions et score transcrits | Limites |
|---|---|---|
| Paralysie (Thunder Wave, Stun Spore, Glare, Nuzzle ; Zap Cannon dans une copie) | +8 si au moins une condition est vraie : le joueur est plus rapide que l'IA mais deviendrait plus lent après paralysie (vitesse divisée par quatre dans la description du guide) ; l'IA possède Hex ou un move qui fait flinch ; le joueur est attiré ou confus. Sinon +7. Dans tous les cas : -1 avec 50 %, aucun changement avec 50 %. | Zap Cannon est absent de l'en-tête de l'autre copie : SOURCE_CONFLICT. L'éligibilité (immunité, statut déjà présent, terrain/capacité) précède cette branche. |
| Will-O-Wisp | Base +6. Environ 37 % du temps, +1 si la cible a une attaque physique et +1 si l'IA ou son partenaire a Hex ; environ 63 % du temps, aucun bonus. | La pénalité -1 à 50 % mentionnée dans une synthèse antérieure n'apparaît pas dans les passages complets des deux copies actuellement relus : la retirer comme fait vérifié et la garder NEEDS_SOURCE tant qu'une ligne source n'est pas retrouvée. |
| Sommeil non offensif (Yawn, Dark Void, GrassWhistle, Sing, etc.) | Base +6. Dans 25 % des évaluations (en supposant qu'aucun K.-O. n'est vu), +1 si la cible peut être endormie ; si cette condition est vraie, +1 si l'IA a Dream Eater ou Nightmare et que le joueur n'a ni Snore ni Sleep Talk ; +1 si l'IA ou son partenaire a Hex. Les autres 75 % restent à +6. | Les bonus de synergie dépendent de l'éligibilité initiale au sommeil ; ils ne sont pas accordés si la cible est immunisée/non affectable. |
| Toxic / moves de poison | Base +6. Environ 38 % du temps et sans K.-O. prévu, si la cible est empoisonnable et au-dessus de 20 % PV, des bonus conditionnels sont évalués. | SOURCE_CONFLICT : la copie 704690038 décrit +1 si le joueur n'a pas d'attaque dommageable, puis +2 si l'IA a Hex/Venom Drench/Merciless, sinon +1 ; la copie 904097426 décrit une condition conjointe « IA a Hex/Venom Drench/Venoshock/Merciless ET joueur sans attaque dommageable » donnant +2. Environ 62 % : aucun bonus dans les deux textes. Ne pas choisir une variante. |
| Trick / Switcheroo | Si l'IA tient Toxic Orb, Flame Orb ou Black Sludge : +6 (50 %) / +7 (50 %) ; si elle tient Iron Ball, Lagging Tail ou Sticky Barb : +7 ; sinon +5. | L'objet tenu est une précondition déterminante ; vérifier les règles d'échange/effet et la légalité. |
| Taunt | +9 si la cible possède Trick Room et que Trick Room n'est pas actif ; sinon +9 si la cible possède Defog, Aurora Veil est actif et l'IA est plus rapide ; +5 dans les autres cas. | La copie documente ces deux cas, sans garantir qu'ils sont exhaustifs. L'action ne doit pas recevoir +9 sur la seule présence abstraite du move si son effet ne peut pas s'appliquer. |
| Encore | +7 si l'IA est plus rapide et que le dernier move utilisé par la cible est dans la liste des moves encouragés ; si l'IA est plus lente : +6 (50 %) / +5 (50 %). Pas d'Encore si la cible est déjà sous Encore ou si c'est son premier tour de présence (aucun move précédent à verrouiller). | La liste de moves encouragés est explicitement longue et non exhaustive ; ne pas prédire la prochaine commande. |
| Counter / Mirror Coat | Base +6. -20 si le joueur peut mettre l'IA K.-O. sans Sturdy/Focus Sash actif. +2 si le joueur peut mettre l'IA K.-O. mais que l'IA a Sturdy/Sash actif à 100 % PV et que le joueur n'a que des attaques du split correspondant. Si le joueur ne peut pas mettre l'IA K.-O. et n'a que des attaques du split correspondant : +2 avec environ 80 %, aucun bonus sinon. Indépendamment, -1 avec 25 % si l'IA est plus rapide et -1 avec 25 % si le joueur a des moves de statut. | Set adverse mono-physique ou mono-spécial strictement requis ; un set mixte ne satisfait pas la condition. Les tirages indépendants/cumulatifs ne sont pas prouvés. |
| Destiny Bond | Si l'IA est plus rapide et meurt du Pokémon joueur : +7 (~81 %) / +6 (~19 %) ; si l'IA est plus lente : +5 (50 %) / +6 (50 %). | Le guide ne précise pas la source exacte des pourcentages ni l'état d'historique/expiration de Destiny Bond ; règles Gen 9 à appliquer. |
| Explosion / Self-Destruct / Misty Explosion | Si l'IA est sous 10 % PV : +10 ; sous 33 % : +8 (~70 %) / +0 (~30 %) ; sous 66 % : +7 (50 %) / +0 (50 %) ; sinon +7 (~5 %) / +0 (~95 %). Refus si la cible est immunisée ou si l'IA est son dernier Pokémon et le joueur en a plus d'un ; si les deux côtés sont au dernier Pokémon : -1. | Seuils stricts « less than » ; pas d'oracle aux égalités. Ne pas transférer ce barème à Final Gambit ou Memento. |
| Memento | Copie 904097426 : sous 10 % +16 ; sous 33 % +14 (~70 %) / +6 (~30 %) ; sous 66 % +13 (50 %) / +6 (50 %) ; sinon +13 (~5 %) / +6 (~95 %) ; refus si l'IA est au dernier Pokémon. | SOURCE_CONFLICT avec la copie 704690038 qui regroupe Memento avec les moves Boom et leur barème. Garder les deux lectures séparées. |
| Final Gambit | Copie 904097426 : +8 si l'IA est plus rapide et son nombre actuel de PV est strictement supérieur à celui du joueur ; sinon +7 si l'IA est plus rapide et meurt du joueur ; sinon +6. | La copie 704690038 ne fournit pas cette branche distincte dans la transcription comparée. Différence de couverture/source à conserver ; ne pas inférer que les règles sont identiques à Explosion. |

#### 11.8.4 Setup, boosts et gestion du risque

| Famille | Conditions et score transcrits | Limites |
|---|---|---|
| Setup général | -20 / non utilisé si le joueur peut mettre l'IA K.-O. et que Sturdy/Focus Sash n'est pas actif ; -20 si le joueur a Unaware, sauf Power-up Punch, Swords Dance et Howl. | La liste du guide inclut Power-up Punch, Swords Dance, Howl, Stuff Cheeks, Barrier, Acid Armor, Iron Defense, Cotton Guard, Charge Beam, Tail Glow, Nasty Plot, Cosmic Power, Bulk Up, Calm Mind, Dragon Dance, Coil, Hone Claws, Quiver Dance, Shift Gear, Shell Smash, Growth, Work Up, Curse et No Retreat. Cette liste est documentaire, non une liste de moves Sunset Arise. |
| Offensive setup — Dragon Dance, Shift Gear, Swords Dance, Howl, Sharpen, Meditate, Hone Claws | Base +6 ; +3 si la cible est incapacitated (gel sans move de dégel, sommeil, recharge, Truant) ; sinon +1 si le joueur ne peut pas mettre l'IA K.-O. en trois coups ; +1 supplémentaire si l'IA est aussi plus rapide ; -5 si l'IA est plus lente et se fait mettre K.-O. en deux coups ; -1 si son Attaque est déjà à +2 ou plus (dans la copie 704690038 ; la copie 904097426 ne décrit pas ce dernier seuil de la même façon). | Les passages diffèrent sur les sous-cas et les moves rattachés : conserver SOURCE_PARTIAL/SOURCE_CONFLICT plutôt que d'appliquer une formule fusionnée. |
| Defensive setup — Acid Armor, Barrier, Cotton Guard, Harden, Iron Defense, Stockpile, Cosmic Power | Copie 904097426 : base +6 ; -5 si l'IA est plus lente et se fait mettre K.-O. en deux coups ; dans ~95 % des évaluations, +2 si la cible est incapacitated et +2 si le move augmente Défense et Défense Spéciale alors que l'IA est sous +2 dans l'un de ces stages. | Cette branche détaillée n'apparaît pas dans la même forme dans la copie 704690038. SOURCE_PARTIAL / source-coverage discrepancy ; bugs explicitement omis dans le guide. |
| Coil / Bulk Up / No Retreat / Calm Mind / Quiver Dance | Le guide classe ces moves comme « offensive » ou « defensive setup » selon les moves d'attaque du joueur sur le terrain : par ex. Bulk Up/Coil/No Retreat sont défensifs si le joueur n'a que des attaques physiques ; Calm Mind/Quiver Dance sont défensifs si le joueur n'a que des attaques spéciales. | La classification dépend de l'information réellement accessible au profil ; P1-11-A donne l'équipe complète seulement au profil fidèle, pas les commandes futures. Les deux copies diffèrent dans leurs détails. |
| Tail Glow / Nasty Plot / Work Up | Base +6 ; +3 si la cible est incapacitated ; sinon +1 si le joueur ne peut pas mettre l'IA K.-O. en trois coups, puis +1 si l'IA est plus rapide ; -5 si l'IA est plus lente et se fait mettre K.-O. en deux coups ; -1 si l'Attaque Spéciale de l'IA est déjà à +2 ou plus. | Les conditions et leur ordre doivent rester distincts ; ne pas réutiliser automatiquement la branche Dragon Dance. |
| Shell Smash | Base +6 ; +3 si cible incapacitated ; +2 si la cible ne peut pas mettre l'IA K.-O. après le boost ; -2 si elle le peut ; -20 si l'Attaque est déjà au moins +1 ou si l'une des stats offensives est à +6. Le guide précise que les baisses sont projetées et White Herb prise en compte si l'IA est plus rapide. | Évaluer l'état projeté après les baisses et l'objet ; ordre/égalité de vitesse Gen 9 à vérifier. |
| Belly Drum | +9 si la cible est incapacitated ; sinon +8 si elle ne peut pas mettre l'IA K.-O. après Belly Drum ; sinon +4. Sitrus Berry détenue par l'IA prise en compte. | L'objet doit être détenu et activable ; ne pas supposer un soin si conditions d'activation empêchées. |
| Agility / Rock Polish / Autotomize | +7 si l'IA est plus lente que le joueur ; sinon -20 / non utilisé. | Score dissuasif, non filtre de légalité ; utilité de la vitesse en double et priorité restent à valider. |
| Focus Energy / Laser Focus | +7 si l'IA possède Super Luck ou Sniper, tient Scope Lens, ou possède un move à haut taux de critique ; sinon +6. Refus si le joueur a Shell Armor ou Battle Armor. | Le guide ne détaille pas toutes les sources de critiques ni les effets Gen 9 ; éligibilité et synergie doivent être séparées. |
| Attaques Contrary | Overheat, Leaf Storm et Superpower peuvent être évalués comme setup si le lanceur a Contrary, si le move n'est pas le meilleur dégât et ne met pas K.-O. ; ils reprennent alors la logique de setup correspondante. S'ils sont déjà le meilleur dégât, score offensif normal. La source indique qu'ils peuvent être utilisés malgré Unaware et certaines menaces qui pénalisent les moves de setup classiques. | Branche spéciale et exceptions à ne pas extrapoler à tout move qui baisse une stat. |

#### 11.8.5 Prédicat de soin — arbre de décision complet transcrit

Le score du move de soin est en aval du prédicat « Should AI Recover ». Le prédicat utilise les rendements projetés suivants : Recover/Slack Off/Heal Order/Roost/Strength Sap = 50 % ; Morning Sun/Synthesis/Moonlight = environ 67 % ; Rest = 100 %.

1. Retourne False si l'IA est empoisonnée gravement (Toxic) ou si le joueur inflige au moins autant de dégâts que le soin projeté.
2. Si l'IA est plus rapide :
   - si le joueur peut mettre l'IA K.-O. avant le soin, mais ne le peut plus après le soin : True ;
   - si le joueur ne peut pas mettre l'IA K.-O. : sous 66 % et au-dessus de 40 % PV, True/False à 50/50 ; sous 40 %, True ;
   - sinon False.
3. Si l'IA est plus lente :
   - sous 70 % PV : True à 75 % / False à 25 % ;
   - sous 50 % PV : True (condition prioritaire selon le texte, sans précision de l'ordre d'évaluation aux frontières) ;
   - sinon False.
4. Si aucune condition ne correspond : False.

Scores en aval :
- Recover et autres soins standards : +7 si True, +5 si False ; -20 à PV max et -6 à 85 % ou plus.
- Morning Sun/Synthesis/Moonlight : si soleil actif et premier prédicat True, +7 ; sinon recalculer avec un soin de 50 % et appliquer +7/+5 selon le second résultat ; même refus à PV max et -6 à partir de 85 %.
- Rest : si True, +8 si l'IA peut traiter le sommeil (objet guérissant le sommeil, Sleep Talk/Snore, Shed Skin/Early Bird, ou Hydration sous pluie), sinon +7 ; si False, +5.

**Probes sans oracle :** valeurs exactement 40/50/66/70/85 %, égalité dégâts = soin, arrondis PV, égalité de vitesse, priorité, Toxic, météo et interaction Rest/objet/talent. Le guide utilise « below », « above » et « at full » ; aucune valeur aux frontières ne doit être inventée.

#### 11.8.6 Ce que les branches probabilistes ne permettent pas d'affirmer

- Les probabilités sont des distributions discrètes par branche ; elles ne décrivent pas une moyenne de score à substituer à un tirage.
- Le guide ne publie ni ordre global des appels RNG, ni indépendance entre tirages, ni corrélation entre évaluations successives.
- Les branches « environ 37 % », « environ 38 % », « environ 25 % », « environ 80 % » et « environ 95 % » sont des fréquences rapportées, pas une garantie que le runtime effectue un tirage indépendant par move et par tour.
- Plusieurs conditions utilisent « incapacitated », « first turn out », « faster/slower », « can KO », « can 2HKO/3HKO » sans détailler tous les cas d'égalité, priorités, multi-coups, dommages résiduels ou arrondis.
- Le guide omet lui-même des checks qu'il qualifie de bugs ou de détails non exhaustifs. Le profil fidèle ne doit pas reproduire les bugs connus comme exigences de conception sans arbitrage explicite.
- L'applicabilité à Sunset Arise reste CONTENT_PENDING pour chaque move, talent, objet, espèce et forme sans fiche de contenu approuvée. Aucune branche n'est déclarée absente par défaut.

#### 11.8.7 Mise à jour des divergences et des lacunes de couverture

La relecture détaillée révèle que les quatre divergences de §11.7 ne suffisent pas à décrire toutes les différences de couverture entre les deux transcriptions :
1. **Setup défensif :** la copie 904097426 donne une branche dédiée (base +6, conditions de menace, cible incapacitated, boosts défensifs) qui n'est pas transcrite sous la même forme dans la copie 704690038. Il s'agit au minimum d'une lacune de couverture ; les détails ne doivent pas être amalgamés.
2. **Final Gambit :** la copie 904097426 donne un score propre (+8/+7/+6 selon vitesse et PV actuels), absent comme branche distincte dans la copie 704690038 consultée. Garder SOURCE_PARTIAL et ne pas le dériver de Boom.
3. **Branches utilitaires avancées :** Fling, Role Play, Imprison, Baton Pass, attaques de partenaire, terrains, écrans et Substitute sont détaillés dans la copie 904097426 ; leur absence ou leur moindre granularité dans l'autre transcription ne vaut pas contradiction numérique, mais empêche d'affirmer une couverture complète.
4. **Will-O-Wisp :** les extraits détaillés relus décrivent la branche ~37 % et ses deux bonus conditionnels, sans pénalité -1 à 50 %. La mention de cette pénalité dans le tableau de synthèse précédent n'est donc pas confirmée par les passages relus et doit rester non vérifiée, non normative.
5. **Protect en double :** la note de Passimian/Receiver/Huge Power est une exception contextuelle liée à un combat cité par le guide, non une règle générique à transférer au profil.
6. **Spikes :** la réduction de 1 est formulée pour les couches de Spikes/Toxic Spikes correspondantes ; elle ne doit pas être étendue à Stealth Rock ou Sticky Web sans source.

**Références de comparaison :**
- [Copie 704690038 — guide 1.07](https://www.scribd.com/document/704690038/AI-Document-for-RnB-1-07).
- [Copie 904097426 — guide 1.07](https://www.scribd.com/document/904097426/AI-Document-for-RnB-1-07).
- [Index Nuzlocke Atlas — Run & Bun 1.07](https://nuzlockeatlas.com/run-and-bun/).

**Statut :** extraction documentaire approfondie ; aucune règle, valeur ou probabilité adoptée pour Sunset Arise ; aucun test, benchmark, POC ou runtime effectué.


### 11.9 Complément offensif — branches spéciales, priorités et effets de statistiques

Cette sous-section complète les lignes RB-COV-ATK-01 et RB-COV-SP-01..13 du §3. Elle s'appuie sur la transcription primaire du guide attribué à Croven et sur les repères techniques P2 (§§8 et 11 du registre de calcul). Les scores ci-dessous restent des observations documentaires, non des paramètres Sunset Arise approuvés.

| Famille / moves cités | Conditions rapportées | Score et sémantique | Garde-fous / points non résolus |
|---|---|---|---|
| Talent après K.-O. (Moxie, Beast Boost, Chilling Neigh, Grim Neigh) | Le move candidat met K.-O. la cible et le talent du lanceur est dans cette liste. | +1 additionnel au bonus générique de K.-O. | Vérifier le déclenchement réel du talent, les conditions de sélection du boost et les interactions de K.-O. ; ne pas accorder +1 à tout talent augmentant une statistique. |
| Attaque à haut taux de critique super efficace | Le move a un taux de critique élevé et est super efficace sur la cible. | +1 avec 50 % de probabilité ; aucun bonus dans les autres 50 %. | Cette branche se distingue du bonus de Focus Energy/Laser Focus. Les définitions de « high crit » et l'ordre du tirage ne sont pas exhaustifs. |
| Priorité sous menace | L'IA est plus lente que le joueur et peut être mise K.-O. par celui-ci ; le candidat est une attaque offensive prioritaire. | +11 additionnel selon le guide. | Ne pas confondre priorité nominale et priorité effective après les règles du moteur ; la branche de menace et le bonus générique de K.-O. doivent rester traçables séparément. |
| Attaques de piégeage infligeant des dégâts (ex. Whirlpool) | Move de trapping retenu comme candidat offensif. | Exclu du jet « meilleur dégât » standard, mais reçoit sa propre distribution +6 (80 %)/+8 (20 %) ; les contrôles K.-O. usuels sont conservés selon le guide. | Ne pas appliquer deux fois le +6/+8. La liste complète des moves assimilés à trapping n'est pas exhaustive ; vérifier chaque move et les bonus K.-O. séparément. |
| Icy Wind / Electroweb / Rock Tomb / Mud Shot / Low Sweep | Si meilleur dégât : score standard +6/+8 ; sinon, si la cible n'a ni Contrary, Clear Body ni White Smoke et que l'IA est plus lente : +6 ; autres cas : +5. En double, Icy Wind/Electroweb : +1 additionnel. | Branche spécialisée de réduction de Vitesse, remplacée par la branche meilleur dégât lorsque le move est lui-même meilleur dégât. | Vérifier stages, immunités/annulations de baisse, vitesse effective et format. L'addition double ne doit pas être appliquée aux autres moves sans preuve. |
| Trop Kick / Skitter Smack et baisses garanties analogues d'Attaque/Attaque Spéciale | Si meilleur dégât : +6/+8 standard ; sinon, si cible sans Contrary/Clear Body/White Smoke et possède une attaque du split correspondant : +6 ; autres cas : +5. En double, move de zone : +1. | Branche de réduction de statistique, avec condition sur les attaques du set adverse du split correspondant. | Distinguer type de dégâts du move et split des attaques possédées par la cible. Vérifier annulation/inversion des stages et effets de zone. |
| Acid Spray et baisse de Défense Spéciale de deux stages | Move réduit la Défense Spéciale de deux stages. | +6 additionnel, qu'il soit ou non le meilleur dégât ; bonus ADDITIVE, pas total de remplacement. | Le texte ne détaille pas complètement les interactions de talent/immunité ni l'ordre de cumul. Ne pas le convertir en score total. |
| Meteor Beam | L'IA détient Power Herb. | +9 ; sans Power Herb, -20 / non utilisé. | Vérifier l'objet réellement détenu et activable, le tour de charge et la légalité moteur. |
| Fake Out | Premier tour de présence du Pokémon IA ; cible sans Shield Dust ni Inner Focus. | +9. | Condition spécifique de capacité et de tour d'entrée ; ne pas généraliser à toutes les attaques prioritaires ni à tous les tours. |
| Focus Energy / Laser Focus | IA possède Super Luck ou Sniper, tient Scope Lens, ou possède une attaque à haut taux de critique. Refus si la cible possède Shell Armor ou Battle Armor. | +7 si une synergie critique est présente, sinon +6 ; -20 si capacité anti-critique adverse. | Distinguer la présence d'une source de critique de la légalité/efficacité réelle du move ; liste de synergies non exhaustive. |
| Sucker Punch | Sucker Punch a été utilisé au tour précédent, que l'essai ait réussi ou échoué. | -20 avec 50 % ; aucun changement avec 50 %. | Historique d'utilisation, pas résultat de l'essai ni prédiction de la commande adverse. |
| Pursuit | Voir RB-COV-SP-01 : K.-O. +10 ; sinon sous 20 % PV +10, sous 40 % +8/0 à 50/50 ; +3 si l'IA est plus rapide. | Bonus spécial ADDITIVE selon le guide ; exemple K.-O. lent +13 avant autre couche éventuellement applicable. | La couche « meilleur dégât » doit être déterminée par la règle de sélection, pas présumée. La compatibilité Gen 9 et disponibilité restent à prouver. |

#### 11.9.1 Sémantique des couches et prévention des doubles additions

Les familles ci-dessus ne partagent pas toutes la même sémantique. Pour les futurs arbitrages et fixtures, chaque composante doit porter une catégorie explicite :

- BASE : score de départ d'une branche.
- ADDITIVE : bonus/pénalité qui se cumule avec une autre couche lorsque la source l'indique (ex. talent après K.-O., Acid Spray, Pursuit, Future Sight).
- TOTAL_OVERRIDE : score annoncé comme total spécial (ex. Fell Stinger dans sa condition documentée).
- STANDARD_REPLACEMENT : branche spécialisée qui remplace le scoring standard meilleur dégât dans les conditions décrites (ex. baisses de Vitesse/Attaque lorsque le move n'est pas meilleur dégât).
- EXCLUDED_FROM_STANDARD_ROLL : move qui ne participe pas au jet standard mais possède une branche dédiée (ex. trapping, Future Sight, Relic Song, Rollout selon leur règle respective).
- DISCOURAGED_OR_NOT_USED : -20 ou « never used » ; ne pas assimiler automatiquement cette valeur à une illégalité moteur.

Un move de piégeage n'est donc ni une action sans score offensif, ni une deuxième occurrence automatique du bonus meilleur dégât. Acid Spray est explicitement additif. Fell Stinger conserve un total spécial. Les baisses de statistiques décrites sont conditionnelles et peuvent remplacer la branche standard au lieu de s'y ajouter.

#### 11.9.2 Couverture encore incomplète

Le guide annonce lui-même ne pas être exhaustif. Même après ce complément, les domaines suivants ne peuvent pas être considérés comme entièrement spécifiés :
- définition exhaustive des attaques « high crit », des moves de piégeage et des moves analogues à Acid Spray ;
- multi-coups, critiques, dégâts variables, arrondis et interaction de toutes les priorités ;
- toutes les capacités qui bloquent, inversent ou redirigent une baisse de statistique ;
- calcul détaillé des dégâts projetés pour les effets différés et les moves qui touchent plusieurs cibles ;
- ordre et indépendance des tirages lorsqu'une action cumule plusieurs branches probabilistes ;
- liste complète des exceptions de moves, objets et talents.

La reconstruction communautaire rnb-calc-ultimate ne ferme pas ces lacunes : son README et son code signalent eux-mêmes des TODO sur multi-coups, critiques, moves sacrificiels, Tail Glow, Flame Charge et de nombreuses branches doubles. Elle reste un recoupement secondaire, pas un oracle runtime.

**Statut :** extraction documentaire offensive complémentaire ; aucune branche n'est adoptée pour Sunset Arise ; contenu des équipes/moves/talents/objets toujours CONTENT_PENDING ; règles Gen 9 et ordre RNG toujours à vérifier ; aucun test ou benchmark exécuté.


### 11.10 Doubles — évaluation par cible, attaques de zone et synergies entre partenaires

Cette passe complète les lignes RB-COV-DOUBLE-01 et RB-COV-NO-04..07. Elle sépare quatre objets : (1) le candidat move, (2) la cible possible, (3) les effets projetés sur le partenaire allié, et (4) la sélection finale parmi les couples move-cible. Les scores restent des observations de la transcription Run & Bun 1.07, pas des règles adoptées pour Sunset Arise.

#### 11.10.1 Génération des couples move-cible

Le résumé du guide indique qu'en double l'IA évalue chaque move sur chaque cible possible, puis choisit le couple move + cible au score maximal. L'évaluation n'est donc pas un score unique par move avec une cible choisie après coup.

Conséquences fonctionnelles :
- Chaque candidat est évalué contre chaque cible effectivement sélectionnable dans le format courant.
- Les conditions propres à la cible (immunité, type, statut, capacité, PV, vitesse, historique et menace de K.-O.) sont évaluées dans le contexte de ce couple.
- Les modificateurs liés au partenaire allié sont des entrées de contexte supplémentaires ; ils ne transforment pas la cible adverse en partenaire et ne doivent pas être appliqués à une cible incorrecte.
- La sélection porte sur le score des couples admissibles. La règle documente le maximum, mais pas l'ordre d'énumération, le départage lorsqu'un même move atteint le maximum contre plusieurs cibles, ni la stabilité/reproductibilité des égalités.

**SOURCE_VERIFIED (transcription) / OWNER_PENDING / GEN9_REVIEW.** La phrase de synthèse est présente dans les deux transcriptions ; elle ne prouve pas le code runtime.

#### 11.10.2 Attaques de zone et modificateurs de réduction de statistiques

Les deux transcriptions relient certains bonus doubles à des moves de zone :
- Icy Wind et Electroweb : +1 additionnel en double dans leur branche de réduction de Vitesse, lorsque la branche spécialisée est applicable.
- Les moves garantissant une baisse d'Attaque ou d'Attaque Spéciale (ex. Trop Kick / Skitter Smack) : +1 additionnel en double lorsque le move est spread.
- Si le move est lui-même le meilleur dégât, les branches spécialisées de baisse décrites au §11.9 sont remplacées par le score meilleur dégât standard ; le bonus double doit suivre la condition de la branche, sans compter deux fois le score +6/+8.

La documentation ne fournit pas une formule générale de « valeur de zone » applicable à toutes les attaques spread. Le +1 est lié aux familles citées et ne doit pas être propagé à Earthquake, Surf, Dazzling Gleam ou toute autre attaque de zone sans preuve move par move.

#### 11.10.3 Effets de zone sur le partenaire — Earthquake / Magnitude

La copie 904097426 décrit un modificateur propre à Earthquake/Magnitude selon l'exposition projetée du partenaire IA :
- +2 si le partenaire ne sera pas touché, notamment parce qu'il n'est pas au sol ou utilise Magnet Rise et agit plus vite que l'utilisateur d'Earthquake ;
- -10 si le partenaire sera touché et est de type Feu, Poison, Électrik ou Roche ;
- -3 si le partenaire sera touché et n'appartient pas à ces types ;
- pas de réduction dans le cas où le partenaire est immunisé à Earthquake (exemple explicite : Crobat).

Ce passage évalue le coût allié de l'attaque de zone. Il ne remplace ni le calcul de dégâts contre les adversaires, ni la légalité Gen 9, ni les modificateurs propres à la cible. Le texte ne permet pas de généraliser les quatre types à toute attaque alliée, ni de déduire le traitement de toutes les immunités/capacités/objets. Le cas Magnet Rise dépend en outre de l'ordre effectif du tour et doit être vérifié par le moteur.

**SOURCE_PARTIAL / GEN9_REVIEW / CONTENT_PENDING.** Cette branche n'est pas transcrite sous cette forme dans la copie 704690038 consultée ; absence de transcription ≠ contradiction numérique.

#### 11.10.4 Synergies offensives dirigées vers le partenaire

La copie 904097426 rapporte plusieurs interactions spéciales :
- **Shadow Sneak / Aqua Jet / Ice Shard :** score total +12 si le partenaire de l'IA tient Weakness Policy et que le move est super efficace sur ce partenaire. Il s'agit d'une interaction volontaire de déclenchement d'objet allié, pas d'un ciblage adverse ordinaire.
- **Fling :** si l'effet de l'objet lancé augmente la Vitesse de la cible et que le partenaire IA tient Weakness Policy, avec super efficacité sur le partenaire, score +12 ; si l'effet augmente la Vitesse mais que la condition Weakness Policy / super efficacité n'est pas remplie, score +9. Les détails du lancer, de la cible effective et du cumul avec d'autres scores ne sont pas entièrement précisés.
- **Role Play :** +9 si le partenaire possède une capacité de la liste citée (Huge Power, Pure Power, Protean, Tough Claws) et que le lanceur n'en possède aucune ; sinon -20 / non utilisé.
- **Coaching :** branche déjà recensée au §11.8 : base +6, augmentations selon les stages Attaque/Défense du partenaire sous +2, partenaire sans Contrary, et variation probabiliste d'environ +1 rapportée dans la transcription. Le score dépend donc de l'état du partenaire, pas uniquement du lanceur.

Ces branches montrent que les doubles nécessitent une évaluation relationnelle entre deux Pokémon alliés. Elles ne permettent pas d'inférer une règle générique d'auto-ciblage ou d'activation d'objet pour tous les moves et talents.

**SOURCE_PARTIAL / CONTENT_PENDING / GEN9_REVIEW.** Les interactions Shadow Sneak/Aqua Jet/Ice Shard, Fling et Role Play sont détaillées dans la copie 904097426 ; elles ne sont pas toutes présentes dans la transcription 704690038. Conserver cette différence comme couverture de source, sans fusion silencieuse.

#### 11.10.5 Actions de soutien et compatibilité des choix alliés

Helping Hand et Follow Me ont une base +6 dans les deux transcriptions. Le guide indique que l'IA ne les utilise pas si son partenaire choisit lui aussi ce move, ou s'il choisit un move de statut. Le filtre est une contrainte de compatibilité entre deux choix alliés ; il doit être évalué avant de classer le candidat de soutien. Il ne s'agit pas d'une simple pénalité numérique universelle.

Coaching, Helping Hand et Follow Me ne partagent donc pas une même règle de coordination :
- Coaching dépend des stages et de la capacité du partenaire ;
- Helping Hand / Follow Me sont conditionnés par le type d'action choisi par le partenaire ;
- le guide ne précise pas complètement si les choix sont évalués simultanément, séquentiellement ou via une réservation provisoire d'action.

Le scheduler, la résolution des actions simultanées, l'ordre de priorité, les annulations et les changements d'état en cours de tour restent des dépendances moteur distinctes. Aucune précédence n'est inventée ici.

#### 11.10.6 Switch volontaire en double — divergence explicite des transcriptions

La copie 904097426 indique « Single Battles only » pour le switch volontaire et décrit un bug dans l'évaluation du second critère. La copie 704690038 ne porte pas la même restriction dans le passage correspondant. La copie 904097426 ajoute que les doubles ne switchent pas, sauf situations rares telles que Perish Song.

Disposition IA2 :
- Ne pas présenter le switch volontaire double comme une règle fiable ou générique.
- Ne pas importer le bug décrit comme comportement à reproduire.
- Garder la divergence de portée en SOURCE_CONFLICT jusqu'à arbitrage de la transcription/version retenue.
- La décision ne modifie pas le Post-KO : le remplacement après K.-O. et le switch volontaire en cours de tour restent deux systèmes distincts.

#### 11.10.7 Matrice des dépendances et probes sans oracle

| Sujet | Ce que la source permet d'affirmer | Ce qui reste sans preuve |
|---|---|---|
| Cible | Évaluation par couple move-cible et sélection du score maximal. | Ordre d'énumération, égalités multi-cibles, départage et RNG. |
| Zone | +1 sur des branches précises Icy Wind/Electroweb et baisses garanties spread. | Bonus universel spread ou valeur globale multi-cible. |
| Earthquake/Magnitude | Modificateur selon l'exposition et le profil du partenaire. | Tous les types, immunités, capacités, objets, arrondis et timing Magnet Rise. |
| Auto-déclenchement Weakness Policy | Interactions citées pour Shadow Sneak/Aqua Jet/Ice Shard et Fling. | Règle générique de déclenchement, séquence de résolution et cumul avec K.-O./meilleur dégât. |
| Soutien | Helping Hand/Follow Me incompatibles avec certaines actions du partenaire ; Coaching dépend de ses stages. | Scheduler de choix, annulation, simultanéité et conflit entre deux supports. |
| Switch volontaire | Une transcription limite aux combats simples ; l'autre n'a pas la même restriction. | Portée exacte dans le runtime original et exceptions doubles exhaustives. |

**Statut :** §11.10 documente les règles de doubles effectivement présentes dans les transcriptions consultées et leurs lacunes. Les deux profils restent les seuls profils envisagés ; aucune règle n'est adoptée, aucun troisième niveau n'est créé. Contenu Sunset Arise, roster/movesets/objets/talents, décisions B5 et preuve runtime restent en attente. Aucun test, fixture exécutable, benchmark ou code moteur effectué.


### 11.11 Dégâts, critiques et attaques multi-coups — séparation du calcul et du score IA

Cette section approfondit les lacunes laissées ouvertes en §11.9.2 et §11.10.7. Elle distingue : (A) le calcul de dégâts d'un move, (B) le test de K.-O. utilisé par le scoring, (C) le classement du meilleur dégât, et (D) les bonus probabilistes de score. Le guide 1.07 ne décrit pas le code de calcul complet ; les règles ci-dessous sont limitées à ce que la transcription et les sources secondaires permettent réellement d'affirmer.

#### 11.11.1 Pipeline documenté pour les attaques génériques

Le guide indique que l'IA tire un résultat aléatoire de dégâts pour chacune de ses attaques, puis attribue au move ayant le dégât le plus élevé le score +6 (~80 %) ou +8 (~20 %). Si plusieurs attaques mettent la cible K.-O., elles sont toutes considérées comme meilleures attaques et reçoivent cette branche. Le guide décrit ensuite les bonus K.-O. comme une couche distincte : +6 si l'IA agit avant la cible (ou si le move prioritaire compense une vitesse inférieure), +3 si l'IA est plus lente.

Ce passage autorise le modèle documentaire suivant, sans prétendre décrire les fonctions internes :
1. Construire un résultat de dégâts candidat pour chaque move attaquant admissible.
2. Comparer les résultats afin de déterminer le ou les meilleurs dégâts.
3. Déterminer séparément si le move peut mettre la cible K.-O. et appliquer la branche de K.-O. lorsque la famille de move l'autorise.
4. Appliquer les couches spéciales selon leur sémantique §11.9 : additive, remplacement standard, total spécial ou exclusion du jet standard.
5. Comparer les scores finaux, en conservant les distributions et égalités décrites.

Le guide ne précise pas si le « random damage roll » est un seul tirage uniforme parmi les rolls possibles, un tirage par move réutilisé pour plusieurs contrôles, ou une séquence de tirages distincts. Il ne spécifie pas non plus l'ordre RNG, la corrélation entre moves, la manière dont les égalités de dégâts sont comparées ni si le K.-O. est testé sur le même tirage que le classement du meilleur dégât. Ne pas transformer ces inconnues en règles d'implémentation.

**SOURCE_VERIFIED (transcription) / ALGORITHM_DETAIL_UNKNOWN / RUNTIME_UNPROVEN.**

#### 11.11.2 Critiques : deux branches documentées, calcul de dégâts non décrit

Le guide 1.07 fournit deux observations différentes :
- Attaque à fort taux de critique et super efficace contre la cible : bonus de score +1 dans 50 % des cas, aucun bonus dans les 50 % restants. Cette branche est un bonus de scoring probabiliste ; la transcription ne dit pas si le tirage critique est aussi inclus dans le dégât utilisé pour le meilleur move ou le test de K.-O.
- Focus Energy / Laser Focus : score +7 lorsque le lanceur possède Super Luck ou Sniper, tient Scope Lens, ou connaît une attaque à taux de critique élevé ; sinon +6. La branche est refusée (-20) si la cible a Shell Armor ou Battle Armor.

Ne pas déduire de ces passages :
- que le calcul du meilleur dégât inclut toujours les critiques ;
- que les dégâts critiques sont inclus ou exclus du test de K.-O. ;
- que le bonus +1 et le score Focus Energy sont cumulés dans tous les cas ;
- que les probabilités critiques standards d'une génération donnée correspondent au tirage de score de l'IA ;
- que le guide définit toutes les familles de moves à critique élevé, tous les talents/objets ou toutes les interactions anti-critique.

Le calculateur communautaire rnb-calc-ultimate signale lui-même, dans sa feuille de route publique, que le traitement des critiques dans l'IA reste à préciser (« consider turning off crits except where crit should be guaranteed »). Cela corrobore l'existence d'une lacune de reconstruction, pas une règle du runtime original.

**SOURCE_VERIFIED pour les deux branches du guide / SECONDARY_IMPLEMENTATION_GAP pour le calculateur / RUNTIME_UNPROVEN.**

#### 11.11.3 Attaques multi-coups : aucune règle de roll agrégé démontrée

La transcription Run & Bun 1.07 ne donne pas de procédure explicite pour :
- calculer les dégâts d'une attaque multi-coups à partir du nombre de coups ;
- choisir ou simuler le nombre de coups ;
- appliquer les dégâts de chaque coup et les arrondis successifs ;
- gérer un K.-O. avant la fin de la séquence ;
- appliquer les critiques par coup ou à la séquence ;
- tenir compte d'effets qui changent entre les coups (talent, objet, protection, baisse de statistiques ou seuil de PV).

La feuille de route publique de rnb-calc-ultimate nomme explicitement « Multi-hit moves — Pin Missile and similar need damage calculation updates for AI scoring ». Le même README signale Triple Axel / Triple Kick comme ayant un calcul de puissance multi-coups fragile/bugué dans ce calculateur. Ces déclarations montrent que cette reconstruction communautaire n'est pas un oracle fiable pour résoudre la lacune.

**Disposition IA2 :**
- Ne pas traiter une attaque multi-coups comme un seul hit sans preuve.
- Ne pas multiplier simplement la puissance par le nombre moyen de coups.
- Ne pas supposer que la distribution du nombre de coups, les critiques et les arrondis sont indépendants.
- Ne pas extrapoler la règle d'un move à toutes les familles multi-coups.
- Laisser le calcul exact et le test K.-O. en UNKNOWN / NEEDS_RUNTIME_OR_SOURCE.

#### 11.11.4 Exceptions au meilleur dégât et contrôles K.-O.

La liste des moves qui ne reçoivent pas le tirage de meilleur dégât standard comprend Explosion, Final Gambit, Relic Song, Rollout, Meteor Beam, attaques de piégeage et Future Sight. Le guide précise que, sauf Explosion, Final Gambit et Rollout, ces moves conservent un contrôle K.-O. et peuvent recevoir les bonus K.-O. génériques. Leurs branches spéciales sont distinctes et leur cumul doit respecter la taxonomie §11.9.

Cela implique une distinction impérative :
- **Exclusion du meilleur-dégât standard** ne signifie pas automatiquement **absence de test K.-O.**.
- **Absence de test K.-O. générique** pour Explosion / Final Gambit / Rollout ne signifie pas que ces moves n'ont aucun score propre.
- Un score spécial total ou un barème spécifique (ex. Fell Stinger) ne doit pas recevoir une seconde fois les couches déjà comprises dans ce total.

Le calculateur communautaire signale également un besoin de retravailler les tests K.-O. pour Explosion, Final Gambit et Rollout. Cette remarque secondaire renforce la prudence ; elle ne remplace pas les distinctions explicitement publiées dans le guide.

#### 11.11.5 Contrôle des sources et portée des inférences

| Élément | Preuve disponible | Ce qui reste non démontré |
|---|---|---|
| Meilleur dégât | Tirage aléatoire par attaque ; +6/~80 % ou +8/~20 % pour le meilleur résultat ; égalité de plusieurs K.-O. traitée comme meilleure attaque. | Formule détaillée, RNG, réutilisation du tirage, corrélation et égalité numérique non-K.-O. |
| Bonus K.-O. | +6 rapide/priorité compensatrice ; +3 lent, dans la branche générique. | Inclusion des critiques et multi-coups dans la détermination du K.-O. |
| Critique super efficace | +1 probabiliste à 50 % si attaque high-crit et super efficace. | Critique appliquée au dégât, au K.-O., à la sélection du meilleur move ou tirage indépendant. |
| Focus Energy / Laser Focus | +7 avec synergie critique citée, sinon +6 ; -20 contre Shell Armor/Battle Armor. | Cumul exact avec bonus critique +1, taux critique et prise en compte des autres protections. |
| Multi-coups | Aucun algorithme de scoring explicite dans la transcription ; TODO du calculateur pour Pin Missile et moves similaires. | Nombre de coups, dégâts cumulés, arrondis, critique par coup, interruption et test K.-O. |
| Moves spéciaux exclus | Liste d'exclusions standard et exceptions explicites pour le test K.-O. | Détails complets des calculs spéciaux et de leur implémentation. |

#### 11.11.6 Probes documentaires et critères de preuve futurs

Les probes suivantes sont des questions de validation, pas des fixtures exécutées ni des résultats observés :
1. Un move high-crit super efficace peut-il recevoir le bonus +1 alors que son tirage normal n'est pas le meilleur dégât ?
2. Le contrôle K.-O. considère-t-il un critique possible, un critique garanti ou uniquement le dégât non critique ?
3. Le bonus +1 high-crit et le score Focus Energy sont-ils deux branches simultanées ou des décisions séparées ?
4. Pour Pin Missile, le test de K.-O. dépend-il du nombre réel de coups, d'une distribution ou d'un calcul agrégé ?
5. Pour Triple Axel / Triple Kick, les dégâts de chaque coup sont-ils recalculés après les changements de puissance et d'état ?
6. Si une attaque multi-coups K.-O. sur un coup intermédiaire, les coups restants influencent-ils le score ou les effets ?
7. Les dégâts de zone en double et la réduction spread sont-ils appliqués avant le tirage comparatif, et la même distribution est-elle utilisée pour chaque cible ?

Preuves nécessaires : passage source précis ou code original identifié, version du moteur et de la ROM, états contrôlés identiques, journal RNG reproductible, comparaison des dégâts et de la décision IA. Le README de la reconstruction communautaire ne remplit pas ces critères.

**Statut :** §11.11 documente le pipeline générique publié, les deux branches critiques connues, l'absence de règle multi-coups explicite et les limites du calculateur communautaire. Aucun calcul de dégâts, taux critique ou nombre de coups n'est inventé. Aucun résultat du calculateur n'est traité comme runtime original. Aucun profil Sunset Arise n'est activé ; les deux profils restent inchangés. Aucun code, fixture exécutable, benchmark ou test moteur créé/exécuté.



### 11.12 Priorité, menace de K.-O., protection et portée en doubles

Cette passe isole les interactions que le guide 1.07 décrit autour des attaques prioritaires et de Protect. Elle ne complète pas les règles de résolution du tour : l'ordre des actions, les choix simultanés et les cibles doubles restent des sujets distincts.

#### 11.12.1 Deux branches de priorité à ne pas confondre

Le guide décrit deux règles différentes :

1. **Bonus générique de K.-O. :** lorsqu'une attaque candidate met la cible K.-O., le bonus est +6 si l'IA agit avant la cible, ou si l'IA est plus lente mais que le move possède la priorité nécessaire ; il est +3 si l'IA est plus lente sans cette compensation.
2. **Bonus spécifique des attaques prioritaires :** si le Pokémon IA est menacé de K.-O. par le Pokémon du joueur et que l'IA est plus lente, toutes ses attaques offensives prioritaires reçoivent un bonus additionnel de +11.

Ces règles ne décrivent pas le même prédicat. La première dépend du K.-O. que le move candidat infligerait à la cible ; la seconde dépend de la menace que le Pokémon joueur représente pour le Pokémon IA. Elles doivent donc être évaluées séparément et avec leurs propres références de vitesse/cible.

Le mot « additional » est employé pour le +11, mais le guide ne donne pas d'exemple chiffré combinant explicitement ce bonus avec le bonus de K.-O. +6, le meilleur dégât +6/+8, un bonus de talent ou un autre score spécial. La lecture additive est plausible au regard de la formulation du guide, mais le total combiné n'est pas démontré par un cas source. Ne pas publier de total composé comme règle vérifiée avant preuve.

**SOURCE_VERIFIED pour l'existence des deux branches / CUMUL_UNPROVEN / RUNTIME_UNPROVEN.**

#### 11.12.2 Dépendance à la cible et aux immunités

Le guide annonce une évaluation par couple move-cible en double. Les conditions de K.-O., de vitesse et de priorité doivent donc être rattachées au couple évalué, et non calculées une seule fois pour le move indépendamment de la cible.

Les exemples explicites d'immunité sont limités :
- les moves sacrificiels de la famille Boom ne sont pas utilisés si la cible est immunisée ;
- pour Earthquake/Magnitude en double, le partenaire IA immunisé à Earthquake (exemple Crobat) ne déclenche pas la pénalité d'exposition alliée.

Ces exemples ne définissent pas une règle universelle de score pour toute attaque prioritaire face à une immunité. Une attaque qui ne peut pas toucher la cible ne doit pas recevoir un K.-O. hypothétique ; en revanche, la source ne précise pas si le filtre d'inutilité retire le candidat, lui attribue un score dissuasif ou traite chaque cas par une branche dédiée. Cette frontière doit rester séparée de la légalité Gen 9 et du calcul de dégâts.

**SOURCE_PARTIAL / GEN9_REVIEW.** Ne pas inventer un -20 universel pour immunité, ni appliquer le +11 prioritaire à une cible immunisée sans savoir quelle cible fonde la menace.

#### 11.12.3 Attaques de zone : portée du bonus et coût allié

La section §11.10 reste la référence pour les interactions doubles de zone :
- +1 documenté pour Icy Wind et Electroweb dans leur branche de baisse de Vitesse en double ;
- +1 pour certaines attaques spread à baisse garantie d'Attaque ou d'Attaque Spéciale ;
- Earthquake/Magnitude : modificateur selon l'exposition projetée du partenaire (+2 s'il n'est pas touché, -10 ou -3 dans les cas décrits, aucune pénalité si immunisé).

Aucun bonus spread universel n'est documenté. Le guide ne précise pas comment combiner une attaque prioritaire de zone avec le bonus de menace +11, les bonus de K.-O. sur plusieurs cibles, les immunités partielles ou le coût allié. Il ne donne pas non plus de procédure de sélection lorsque plusieurs cibles adverses ont des résultats différents pour le même move spread.

**SOURCE_PARTIAL / CUMUL_UNPROVEN / GEN9_REVIEW.** Garder les scores par cible et les effets alliés distincts ; ne pas transformer les bonus particuliers en formule globale de zone.

#### 11.12.4 Protect / King's Shield : filtre de survie après action

Le guide décrit une base +6 pour Protect et King's Shield, avec modificateurs d'état et d'historique. Il précise que l'IA ne protège pas si les dégâts secondaires attendus après la protection (météo, statut, etc.) la mettent K.-O. La répétition de Protect peut recevoir -20 avec 50 % de probabilité après une utilisation au tour précédent, et le move est refusé après deux tours consécutifs de protection. King's Shield est décrit comme équivalent à Protect pour ce scoring.

Ce filtre de survie après l'action doit être distingué :
- de la menace de K.-O. causée par une attaque prioritaire adverse ;
- de la priorité de l'action choisie par l'IA ;
- du calcul des dégâts d'une attaque de zone ;
- de la protection d'un partenaire ou d'une cible redirigée.

Le guide ne donne pas de règle détaillée sur le choix Protect face à une attaque prioritaire, sur le cumul Protect avec les actions alliées, ni sur les interactions complètes avec les attaques spread en double. Ne pas déduire que Protect est toujours préféré parce qu'une attaque prioritaire menace l'IA, ni qu'il protège le partenaire.

**SOURCE_VERIFIED pour les conditions Protect transcrites / INTERACTION_PRIORITY_UNKNOWN / DOUBLE_PROTECTION_UNKNOWN.**

#### 11.12.5 Questions non résolues et probes documentaires

| Sujet | Ce que la transcription permet d'affirmer | Ce qui reste à établir |
|---|---|---|
| K.-O. par priorité | Une priorité peut faire entrer une attaque K.-O. dans la branche +6 malgré une IA plus lente. | Ordre exact de calcul de priorité et vitesse effective ; égalités et autres modificateurs de priorité. |
| Menace prioritaire +11 | Toutes les attaques offensives prioritaires reçoivent +11 lorsque l'IA est plus lente et menacée de K.-O. par le joueur. | Cumul explicite avec meilleur dégât, K.-O. +6, bonus de talent et scores spéciaux. |
| Double cible | Chaque couple move-cible est évalué. | Quel actif adverse fonde « AI is dead to player mon » en double et comment les menaces des deux slots sont combinées. |
| Immunité | Exemples ciblés pour Boom et l'exposition alliée à Earthquake. | Filtre universel, score dissuasif, prioritaire face à immunité et cible partiellement affectable. |
| Attaque de zone | Bonus +1 limités à certaines familles ; Earthquake/Magnitude tient compte du partenaire. | Cumul zone/priorité/K.-O., dégâts par cible, redirection et coût allié combiné. |
| Protect | Base +6, modificateurs d'état/historique et refus si dégâts secondaires mettent K.-O. | Réponse aux attaques prioritaires, protection du partenaire et interactions spread en doubles. |

Probes futures (non exécutées) : (1) move prioritaire K.-O. sur cible plus rapide lorsque l'IA est elle-même menacée ; (2) même situation avec bonus +11 de menace ; (3) deux adversaires dont un seul menace l'IA ; (4) move prioritaire spread avec une cible immunisée ; (5) Earthquake avec partenaire immunisé ou protégé ; (6) Protect face à une attaque prioritaire et face à des dégâts résiduels létaux ; (7) égalité de score entre attaque prioritaire et action de soutien.

**Statut :** §11.12 ajoute les règles de priorité et de protection explicitement transcrites, mais conserve le cumul +11/+6, la portée double, les immunités génériques et les interactions spread/Protect comme inconnus. Aucun score combiné n'est inventé. Aucun profil n'est activé, aucune règle n'est adoptée pour Sunset Arise. Aucun code, fixture exécutable, benchmark ou test moteur créé/exécuté.


### 11.13 Scoring conditionné par la cible — filtres, état observé et sélection

Cette section formalise les dépendances cible déjà présentes dans les branches §11.8 à §11.12. Elle ne prétend pas reconstruire la fonction interne qui génère les cibles légales. Le guide 1.07 affirme que chaque couple move-cible est évalué en double ; il ne publie pas la liste complète des règles de génération, de priorité ou d'exclusion des cibles.

#### 11.13.1 Trois niveaux à conserver séparés

Pour analyser un candidat, distinguer :

1. **Sélection légale de cible :** le format et les règles du move déterminent quelles cibles sont sélectionnables. La transcription IA ne fournit pas un algorithme exhaustif de ce niveau.
2. **Filtre d'utilité / d'applicabilité :** la source signale que l'IA écarte les moves inutiles (ex. statut déjà présent, hazard déjà posé) et donne des refus spécifiques. Un move peut donc ne pas être évalué comme une simple option à faible score.
3. **Score conditionné par la cible :** pour un couple admissible, le score dépend des caractéristiques de la cible, de l'état du terrain et parfois du partenaire allié.

Ne pas convertir automatiquement un refus en score -20 : le guide emploie selon les cas « will not use », un score -20, un score de base alternatif ou un filtre d'inutilité. Ces états ne sont pas interchangeables.

#### 11.13.2 Variables de cible effectivement utilisées dans les branches documentées

| Variable observée | Branches qui l'utilisent | Portée prouvée / limite |
|---|---|---|
| Types, immunités et possibilité d'être affecté | Statuts, Explosion/Boom, Earthquake allié, moves offensifs et K.-O. | La source donne des exemples ciblés ; elle ne fournit pas une table universelle de score d'immunité. |
| Capacités défensives | Fake Out (Shield Dust / Inner Focus), statuts et Contrary/Clear Body/White Smoke, Focus Energy (Shell Armor/Battle Armor), Counter (Sturdy/Sash) | Conditions move-spécifiques ; ne pas fusionner en un filtre général anti-capacité. |
| PV et seuils | Pursuit, Explosion/Memento, Counter, setup, Belly Drum, soin, survie après Protect | Les seuils sont propres à chaque branche ; conserver strictement les bornes et les inégalités documentées. |
| Vitesse relative | Encore, Taunt/Defog/Aurora Veil, K.-O., Pursuit, setup, priorité | La vitesse peut être comparée à la cible adverse ou au partenaire ; identifier le sujet exact de chaque prédicat. |
| Attaques connues par la cible | Setup défensif/offensif, Counter/Mirror Coat, Taunt, Imprison, synergies de statut | La connaissance de l'équipe complète du joueur est réservée au profil fidèle selon P1-11-A ; elle ne révèle pas les commandes futures. |
| Dernier move utilisé / historique | Encore, Sucker Punch, répétition Protect | Donnée historique observée, distincte d'une prédiction du prochain move. |
| Premier tour de présence | Fake Out, Encore, hazards, Protect et autres branches de sortie | « First turn out » est un état d'entrée du Pokémon actif, pas le premier tour global du combat. |
| Partenaire allié et son état | Coaching, Helping Hand/Follow Me, Fling, Role Play, attaques alliées, Earthquake/Magnitude | Le partenaire est un contexte relationnel séparé de la cible adverse. |

#### 11.13.3 Cas concrets où la cible change l'applicabilité ou le score

- **Fake Out :** +9 au premier tour de présence de l'IA si la cible n'a ni Shield Dust ni Inner Focus. La condition porte sur la cible effectivement visée ; elle ne constitue pas un bonus générique de premier tour.
- **Encore :** +7 si l'IA est plus rapide et si le dernier move de la cible appartient à la liste des moves encouragés ; si l'IA est plus lente, +6 (50 %) / +5 (50 %). Pas d'Encore si la cible est déjà sous Encore ou à son premier tour de présence. Le guide ne donne pas la liste complète des moves encouragés.
- **Taunt :** +9 si la cible possède Trick Room et que Trick Room n'est pas actif ; autre branche +9 si la cible possède Defog, qu'Aurora Veil est actif et que l'IA est plus rapide ; +5 sinon. La présence d'un move dans le set ne suffit pas si l'effet ne peut pas s'appliquer.
- **Imprison :** +9 si la cible partage au moins un move avec le lanceur IA ; -20 sinon. Cela requiert une comparaison de listes de moves connues, pas une prédiction de l'action choisie ce tour.
- **Counter / Mirror Coat :** le score dépend de la capacité de la cible à mettre l'IA K.-O., de Sturdy/Focus Sash actif à 100 % PV, et du fait que le set de la cible soit strictement limité au split physique ou spécial correspondant. Un set mixte ne remplit pas la condition mono-split.
- **Statuts :** l'éligibilité de la cible (immunité, statut déjà présent et autres conditions d'effet) précède les bonus de synergie ; les bonus de poison/sommeil ne doivent pas être appliqués à une cible qui ne peut pas être affectée.
- **Moves sacrificiels :** Explosion/Self-Destruct/Misty Explosion sont refusés dans les cas d'immunité et certaines configurations de dernier Pokémon. Le barème ne doit pas être généralisé à Final Gambit ou Memento.
- **Setup :** l'IA classe certaines actions en setup défensif ou offensif en observant le split des attaques de la cible. Cela dépend du set connu, pas de l'intention ou du move que la cible va choisir ensuite.

Ces exemples établissent que le score peut être différent pour un même move selon la cible candidate. Ils ne prouvent pas que tous les attributs sont évalués pour tous les moves ni que le profil inspiré possède les mêmes informations que le profil fidèle.

#### 11.13.4 Double : cible adverse et partenaire allié ne sont pas une seule dimension

En double, maintenir au minimum deux références indépendantes :
- la cible adverse du couple move-cible ;
- le partenaire allié dont l'état peut modifier l'utilité, le risque ou la synergie du move.

Exemples documentés : Coaching dépend des stages du partenaire ; Helping Hand / Follow Me dépendent du choix d'action du partenaire ; Shadow Sneak/Aqua Jet/Ice Shard et Fling peuvent cibler le partenaire pour activer Weakness Policy ; Earthquake/Magnitude évaluent le risque d'exposition alliée. Ces cas ne permettent pas de déduire une règle universelle d'auto-ciblage, de redirection ou de protection du partenaire.

Le guide ne tranche pas la façon dont les scores de plusieurs couples move-cible sont départagés lorsque le même move obtient des scores égaux contre deux adversaires. Il ne décrit pas non plus l'ordre de réservation des actions alliées, ni la mise à jour des cibles après un K.-O., une redirection ou un changement de terrain en cours de tour.

#### 11.13.5 Limites d'information des deux profils

- Le profil fidèle peut connaître l'équipe complète du joueur dès le début, selon la décision P1-11-A approuvée avec portée.
- Cette connaissance n'autorise pas à connaître la prochaine commande, le prochain switch ou le résultat RNG du joueur.
- Le profil inspiré ne reçoit pas la connaissance complète de l'équipe selon cette même décision.
- Les données de set, d'objet, de capacité, de forme et de move du roster Sunset Arise restent CONTENT_PENDING. Ne pas déduire ces informations de la seule présence narrative d'une espèce.

#### 11.13.6 Probes documentaires non exécutées

1. Même move de contrôle évalué contre deux adversaires, dont un seul satisfait la condition de score élevée.
2. Encore contre une cible au premier tour de présence, puis après un move réellement enregistré.
3. Taunt contre une cible possédant Trick Room déjà actif, puis inactif ; autre cas Defog/Aurora Veil.
4. Imprison avec zéro, un ou plusieurs moves partagés.
5. Counter/Mirror Coat contre set mono-split puis mixte, avec et sans Sturdy/Sash actif.
6. Statut contre cible immunisée, déjà affectée ou rendue affectable par un effet de terrain/capacité.
7. En double, un move dont le score adverse dépend d'une cible et dont l'effet allié dépend séparément du partenaire.
8. Égalité de score du même move contre deux cibles, pour identifier si le départage est aléatoire ou ordonné.

**Statut :** §11.13 consolide les conditions cible-spécifiques explicitement transcrites et distingue légalité de cible, filtre d'utilité et score. L'algorithme complet de génération des cibles, les égalités multi-cibles, les changements de cible en cours de tour et le scheduler allié restent inconnus. Aucun ordre, filtre universel ou score non publié n'est inventé. Aucun profil activé, aucun roster Sunset Arise inféré, aucun code/fixture/benchmark/test moteur créé ou exécuté.



### 11.14 Égalités de score, tirage de sélection et ordre des décisions

#### 11.14.1 Règles explicitement attestées par le guide 1.07

Le résumé du guide attribué à Croven décrit le mécanisme suivant :

1. L'IA calcule un score pour chaque move candidat.
2. Elle retient le ou les candidats ayant le score maximal.
3. Si plusieurs moves ont le même score maximal, elle en sélectionne un au hasard.
4. En double, elle calcule le score de chaque move sur chaque cible possible, puis retient le couple move + cible ayant le score maximal.

La règle de départage aléatoire porte donc explicitement sur une égalité au maximum, et non sur toutes les égalités intermédiaires entre candidats moins bien classés. Le texte ne précise toutefois ni la distribution du tirage, ni son générateur, ni sa graine, ni sa reproductibilité.

Le guide ne précise pas si le tirage parmi les ex æquo est uniforme, pondéré, effectué une seule fois sur une liste matérialisée, ou obtenu par une procédure de parcours avec remplacement. « Randomly selects » suffit à établir un départage aléatoire, pas à choisir l'une de ces implémentations.

#### 11.14.2 Portée exacte en combat double

La formulation « chaque move sur chaque cible possible » établit une comparaison de couples move-cible. Elle ne prouve pas :

- qu'un même move ayant le même score contre deux cibles est départagé uniformément ;
- que l'ordre des cibles dans une liste n'influence pas le tirage ;
- que les deux Pokémon alliés sont optimisés conjointement comme une paire d'actions ;
- que le choix du premier allié est réservé avant le calcul du second ;
- que les choix alliés sont simultanés, séquentiels, indépendants ou coordonnés par un scheduler ;
- que le choix ou la réservation d'une cible est recalculé après K.-O., redirection ou changement d'état.

Ne pas confondre le classement des couples move-cible pour un acteur IA avec une optimisation combinatoire des actions de deux acteurs alliés. Le guide ne décrit que le premier niveau.

#### 11.14.3 Ordre de sélection versus ordre d'exécution

Le guide expose un résultat de sélection (« choisir le move » / « choisir le couple move + cible »), mais ne décrit pas le pipeline complet d'exécution du tour. Aucun ordre ne peut être déduit pour :

- l'évaluation des Pokémon IA dans un combat double ;
- la réservation des commandes des acteurs IA ;
- la révélation ou le verrouillage des commandes ;
- le classement des actions selon priorité, vitesse, vitesse effective ou égalité ;
- la réévaluation après changement d'état en cours de tour ;
- les réactions aux K.-O., changements forcés, redirections ou effets de terrain ;
- le moment où un tirage de départage est consommé par rapport aux autres tirages probabilistes du scoring.

Le départage Post-KO par ordre d'équipe, documenté séparément dans la feuille Post-KO, est une règle de sélection de remplaçant et ne doit pas être transposé au départage des moves. De même, le tirage aléatoire des égalités de score n'est pas une règle d'ordre d'exécution.

#### 11.14.4 Modèle de preuve et conséquences pour les deux profils

| Élément | Conclusion permise | Conclusion non permise |
|---|---|---|
| Score maximal | Un candidat au score maximal est choisi. | Priorité automatique au premier move de la liste. |
| Plusieurs moves ex æquo au maximum | Le guide indique un choix aléatoire entre eux. | Tirage uniforme, pondération ou graine déterministe. |
| Plusieurs cibles pour un move en double | Les couples move-cible sont comparés. | Ordre de cibles ou départage uniforme connu. |
| Deux acteurs alliés en double | La source traite les moves et cibles possibles. | Optimisation conjointe ou scheduler allié établi. |
| Après sélection | Le guide dit quel move/couple est retenu. | Ordre de résolution du tour ou replanification en cours de tour. |
| Remplacement Post-KO | Une feuille distincte documente son propre barème et son départage par ordre d'équipe. | Réutilisation de cet ordre pour les égalités de moves. |

Ces lacunes concernent les deux profils, mais leurs frontières d'information restent distinctes : le profil fidèle conserve uniquement l'accès approuvé à la composition complète de l'équipe du joueur dès le début ; le profil inspiré ne reçoit pas cette connaissance complète. Aucun des deux ne peut connaître les commandes futures ou les tirages cachés.

#### 11.14.5 Probes documentaires et critères de validation futurs

1. Deux moves légaux d'un même acteur avec le même score maximal : confirmer qu'un choix aléatoire est bien effectué.
2. Trois moves ex æquo au maximum : déterminer si les fréquences observées sont compatibles avec un tirage uniforme, sans présumer ce résultat.
3. Même move et deux cibles ayant un score égal : isoler le départage intra-move.
4. Deux moves différents et deux cibles, avec égalité croisée de couples : distinguer le classement des couples du classement des moves seuls.
5. Modifier uniquement l'ordre de présentation des moves/cibles : vérifier un éventuel biais d'énumération.
6. Deux acteurs IA alliés disposant chacun de plusieurs options : déterminer si les sélections sont indépendantes ou coordonnées.
7. Premier acteur mettant K.-O. une cible choisie par le second : observer si le second choix est conservé, annulé ou recalculé.
8. Redirection ou changement d'état après sélection : établir si la cible est verrouillée ou réévaluée.
9. Contrôler séparément le RNG des scores probabilistes et celui des égalités, sans supposer qu'ils partagent un flux.
10. Vérifier la précédence entre sélection IA, scheduler de combat et résolution Gen 9 à partir d'une source/runtime faisant autorité.

**Statut :** SOURCE_VERIFIED pour le principe « score maximal puis choix aléatoire en cas d'égalité » et pour l'évaluation des couples move-cible en double ; SOURCE_PARTIAL pour la portée exacte du tirage ; UNKNOWN pour son uniformité, son RNG, l'ordre d'énumération, la coordination des acteurs alliés et le scheduler d'exécution. Aucun ordre d'action, stratégie de départage déterministe ou modèle de simultanéité n'est inventé. Les probes ci-dessus sont documentaires/propositions de validation, non exécutées. Aucun code, fixture, benchmark ou test moteur créé/exécuté.


#### 11.14.6 Contrôle croisé B2 / Battle Authority — éviter les faux rapprochements

Le contrôle du document fonctionnel B2 `docs/battle/GEN9_ADVENTURE_BATTLE_FLOW_AND_SAVE_STATE.md` (SHA source `e73608854120bb250fa1eb7d7e9fafe0c6858382`), §9, établit deux règles de résultat : en cas d'égalité de l'issue du combat, le protagoniste perd ; un K.-O. simultané est un cas possible. Ces règles portent sur l'issue/chronologie terminale du combat. Elles ne définissent ni une égalité de score IA, ni une égalité de vitesse, ni la précédence des actions qui produit un K.-O. simultané.

Le contrôle en lecture seule de `docs/architecture/BATTLE_AUTHORITY_B1_B8_INTEGRATION_MATRIX.md` (SHA `e1b8c1f45007d78d3135fe594a36ed4b2ae54387`), §§9.2–9.4, confirme explicitement que les dimensions du scheduler restent ouvertes et demande un artefact B2 versionné couvrant catégories d'actions, précédence, verrouillage des choix par acteur/côté, frontière de résolution simultanée, priorité/vitesse/égalité et points exacts de consommation RNG, switch/entrée, doubles, réactions K.-O. et précédence terminale. Le contrat `BATTLE_AUTHORITY_DETAILED_CONTRACT.md` maintient lui aussi le séquencement tactique B2 comme non réalisé.

**Conséquence :** aucune règle d'ordre d'action n'est ajoutée à B5 à partir de la règle d'égalité de résultat du §9 B2, du cas de K.-O. simultané ou d'une hypothèse standard de simulateur Pokémon. La sélection IA documentée en §11.14 reste strictement distincte de la résolution du tour. Contrôle documentaire seulement ; aucun fichier P2 modifié.


### 11.15 Conservation du choix, K.-O., redirection et remplacement

#### 11.15.1 Ce que le guide IA 1.07 permet d'affirmer

Le guide décrit une sélection d'action à partir des scores : un score est calculé pour chaque move ; en double, chaque move est évalué contre chaque cible possible et le couple move + cible au score maximal est retenu. Il ne décrit pas le cycle de vie de ce choix après sa sélection.

En particulier, le guide ne précise pas si le couple choisi est :
- verrouillé jusqu'à la résolution de l'action ;
- revalidé immédiatement avant exécution ;
- recalculé si la cible est mise K.-O. par une action antérieure ;
- redirigé vers un autre Pokémon par Follow Me, Rage Powder ou un effet analogue ;
- remplacé par une cible de secours si le slot ciblé devient vide ;
- recalculé après une entrée de remplaçant, un changement forcé ou une modification de l'état du terrain.

Le guide ne documente pas non plus l'ordre de priorité entre résolution de la redirection et validation de la cible choisie. Aucune de ces politiques ne doit être attribuée à Run & Bun sur la seule base du tableau de scoring.

#### 11.15.2 La feuille Post-KO documente une autre décision

La feuille distincte « Post-KO Switch-in AI » indique que lorsqu'un Pokémon de l'IA doit entrer après un K.-O. ou situation similaire, le score d'entrée de chacun des Pokémon de l'équipe IA est calculé contre le Pokémon du joueur présent sur le terrain à ce moment. Le Pokémon au score le plus élevé entre ; en cas d'égalité, le premier Pokémon dans l'ordre de l'équipe est choisi.

Barème transcrit :
- +5 : plus rapide et met K.-O. ;
- +4 : plus lent, met K.-O. et ne se fait pas mettre K.-O. ;
- +3 : plus rapide et inflige plus de dégâts qu'il n'en reçoit, en pourcentage ;
- +2 : plus lent et inflige plus de dégâts qu'il n'en reçoit, en pourcentage ;
- +1 : plus rapide ;
- 0 : défaut ;
- -1 : plus lent et se fait mettre K.-O. ;
- cas spéciaux : Ditto +2 ; Wynaut/Wobbuffet +2 sous condition.

Cette feuille documente le choix du Pokémon remplaçant de l'IA. Elle ne documente pas le maintien, l'annulation ou le recalcul de l'action déjà choisie par un autre acteur, ni le changement de cible de cette action. La mention « Pokémon du joueur présent sur le terrain à ce moment » concerne le calcul du score d'entrée du remplaçant, et ne constitue pas une règle de retargeting d'un move.

La portée en doubles n'est pas suffisamment détaillée par cette formulation au singulier : ne pas extrapoler comment les deux Pokémon du joueur présents seraient pris en compte, ni comment le remplacement est choisi lorsque plusieurs slots deviennent vacants.

#### 11.15.3 Distinctions fonctionnelles à préserver

| Événement | Mécanisme attesté | Ce qui reste inconnu |
|---|---|---|
| Sélection initiale en double | Évaluation des couples move-cible possibles ; choix du couple au score maximal. | Verrouillage du couple après sélection. |
| Cible mise K.-O. avant l'action | Aucun mécanisme décrit par le guide IA. | Annulation, cible de secours, retargeting ou recalcul complet. |
| Redirection | Aucun traitement documenté dans le guide IA. | Ordre de redirection, validation de cible et éventuel nouveau scoring. |
| Pokémon IA mis K.-O. et remplaçant requis | Calcul d'un score Post-KO contre le Pokémon du joueur alors présent ; maximum retenu. | Gestion multi-slots/doubles et synchronisation avec les commandes alliées. |
| Égalité de score Post-KO | Premier Pokémon dans l'ordre de l'équipe. | Cette règle ne s'applique pas aux égalités de score des moves. |
| Switch volontaire IA | Préconditions de switch et choix du remplaçant fondé sur Post-KO, selon le guide. | Réévaluation de l'action adverse/alliée déjà sélectionnée et effets d'un changement de cible. |

#### 11.15.4 Probes documentaires et critères de validation futurs

1. En double, l'IA choisit une cible A ; un autre acteur met A K.-O. avant la résolution : observer si l'action échoue, change de cible ou est recalculée.
2. Même situation avec une cible B encore valide : distinguer repli vers une cible disponible et nouveau calcul des scores.
3. L'IA choisit un move redirigeable ; un effet de redirection est actif avant résolution : déterminer si la cible finale suit la règle de combat ou une nouvelle décision IA.
4. Comparer redirection présente avant la sélection et redirection apparue après la sélection.
5. Faire entrer un remplaçant sur le slot de la cible K.-O. : vérifier si une action visant le slot atteint le remplaçant ou devient sans cible, sans présumer le résultat.
6. Deux cibles adverses et deux acteurs IA : vérifier si la disparition d'une cible modifie la commande du partenaire allié.
7. Deux slots IA vacants : établir si le choix Post-KO est séquentiel, conjoint ou ordonné par slot.
8. Égalité Post-KO : vérifier le premier Pokémon selon l'ordre d'équipe, indépendamment du départage aléatoire des moves.
9. Contrôler séparément le choix de remplacement et le choix d'action, afin de ne pas attribuer au Post-KO switch-in AI une fonction de retargeting.
10. Répéter les cas avec changement forcé, redirection multiple et effets de terrain, une fois les règles de scheduler B2 disponibles.

**Statut :** SOURCE_VERIFIED au niveau de la feuille Post-KO pour le scoring d'entrée et le départage par ordre d'équipe ; SOURCE_VERIFIED au niveau du guide pour l'évaluation initiale des couples move-cible en double ; UNKNOWN pour le verrouillage, l'annulation, le retargeting, le recalcul après K.-O./redirection et la coordination multi-slots. Les sources consultées sont une transcription non exhaustive du scoring et une feuille de switch-in séparée, pas le code source runtime. Probes proposées, non exécutées ; aucun code, fixture, benchmark ou test moteur créé/exécuté.


#### 11.16 — Coordination des deux acteurs alliés en combat double

**Question auditée :** le guide Run & Bun 1.07 décrit-il une allocation conjointe des actions des deux Pokémon alliés, notamment pour éviter que les deux attaquent la même cible alors qu'une répartition serait préférable ?

**Conclusion documentaire : UNKNOWN / NOT ESTABLISHED.** Le guide indique qu'en double l'IA calcule le score de chaque move sur chaque cible possible et choisit le couple move-cible ayant le meilleur score. Cela établit une sélection par couple move-cible. Le texte ne précise pas si ce calcul est exécuté séparément pour chaque acteur allié, si le premier choix est réservé avant le calcul du second, ni si une fonction compare conjointement les deux plans d'action.

| Élément observé | Preuve 1.07 | Ce que cela permet de conclure | Ce que cela ne prouve pas |
|---|---|---|---|
| Sélection move-cible | Chaque move est évalué contre chaque cible possible ; le couple de score maximal est choisi. | La cible fait partie de l'évaluation tactique en double. | Une optimisation conjointe des deux acteurs alliés ou une pénalité de double ciblage. |
| Helping Hand / Follow Me | Score de base +6 ; le guide dit que l'IA n'utilise pas ces moves si son partenaire utilise aussi « this move » ou utilise un move de statut. | Il existe au moins un filtre de compatibilité qui consulte l'action du partenaire. | La portée exacte de « this move », la coordination générale des attaques, ou le mécanisme de réservation/synchronisation des choix. |
| Coaching | Le score dépend des stages d'Attaque et de Défense du partenaire ; la branche double tient compte de Contrary. | L'état du partenaire peut modifier le score d'une action de soutien. | Un calcul de la meilleure paire d'actions des deux alliés. |
| Tailwind / Trick Room | La condition de score examine si l'IA ou son partenaire est plus lent qu'un Pokémon joueur actif. | Une utilité collective liée à la vitesse de l'équipe est prise en compte. | Une allocation coordonnée des attaques ou un ordre de décision entre partenaires. |
| Earthquake / Magnitude | Des modificateurs dépendent de l'exposition du partenaire allié ; réduction selon certains types si le partenaire est touché. | Le risque de dégâts alliés intervient dans une branche spécifique. | Un filtre universel de sécurité alliée ou une recherche globale de la meilleure combinaison d'actions. |
| Shadow Sneak / Aqua Jet / Ice Shard ; Fling ; Role Play | Des bonus dépendent de Weakness Policy ou de la capacité du partenaire. | Des synergies inter-Pokémon spécifiques sont codées dans le scoring. | Une stratégie générique d'enchaînement ou d'allocation des cibles. |
| Attaques de zone / baisses de stats | Le guide ajoute certains bonus en double à des familles déterminées (par exemple Icy Wind/Electroweb ou certaines baisses). | Les effets de zone bénéficient de branches ciblées, move par move. | Un bonus spread universel ni une comparaison complète entre attaque de zone et deux attaques ciblées. |

**Point central :** les vérifications « partenaire utilisé / partenaire affecté / partenaire bénéficiaire » sont des dépendances locales de certaines branches. Elles ne suffisent pas à inférer que l'IA évite le surciblage, qu'elle distribue les attaques selon les K.-O. attendus, ou qu'elle choisit simultanément les deux commandes en maximisant leur résultat combiné.

**Sources et niveau de preuve :** les deux copies Scribd consultées sont des transcriptions du même guide Croven 1.07, non deux implémentations indépendantes. Le guide se déclare non exhaustif et ne constitue pas le code source du runtime. L'article communautaire Rebit sur les doubles conseille aux joueurs de comparer concentration et répartition des attaques ; il s'agit d'un conseil tactique destiné au joueur, pas d'une preuve du comportement interne de l'IA. Aucun résultat expérimental n'est utilisé ici.

**Probes documentaires / runtime à réserver à une validation autorisée :**
1. Deux acteurs IA disposent chacun d'une attaque pouvant mettre la cible A K.-O. ; vérifier si les deux sélectionnent A ou si le second tient compte de la première sélection.
2. Refaire le cas avec A survivant à une attaque, puis comparer à une cible B qui serait mise K.-O. par le second acteur.
3. Comparer les scores individuels des couples move-cible à une éventuelle décision conjointe ; rechercher une pénalité de surciblage ou un bonus de répartition.
4. Faire varier la première action alliée entre attaque, statut, Helping Hand et Follow Me ; vérifier exactement le filtre de compatibilité du partenaire.
5. Comparer une attaque ciblée et une attaque de zone en présence de deux adversaires, puis en présence d'un partenaire exposé aux dégâts alliés.
6. Tester une redirection, une cible mise K.-O. avant résolution et une action du partenaire qui modifie le terrain ; distinguer sélection initiale, réservation et résolution.
7. Répéter avec deux slots IA simultanément actifs et avec remplacement après K.-O. ; le scheduler et l'ordre de décision doivent être identifiés séparément.

**Statut :** SOURCE_VERIFIED pour l'évaluation initiale des couples move-cible et pour les branches particulières sensibles au partenaire ; UNKNOWN pour l'optimisation conjointe, l'évitement du double ciblage, la réservation de l'action du premier partenaire, l'ordre de calcul des deux acteurs et la replanification. SOURCE_PARTIAL pour Helping Hand / Follow Me, dont le filtre est publié mais la portée exacte reste ambiguë. Probes non exécutées. Aucun comportement de coordination générale n'est adopté pour Sunset Arise sur la seule base de ce guide.

#### 11.17 — Coordination indirecte : ce que le scoring individuel permet réellement d'inférer

Le §11.16 constate que le guide ne décrit pas explicitement une optimisation conjointe des deux acteurs alliés. Ce complément examine si la règle de sélection du meilleur couple move-cible suffit malgré tout à produire une coordination indirecte.

**Réponse : non, pas à elle seule.** Le guide dit que l'IA évalue les moves contre les cibles possibles et retient le couple de score maximal en double. Cette formulation ne précise pas comment deux slots IA sont ordonnancés ni si le calcul du second slot reçoit la commande du premier en entrée. Il est donc impossible de déduire une politique anti-double-ciblage de la seule règle du maximum.

| Modèle compatible avec la description publiée | Fonctionnement hypothétique | Conséquence possible | Statut dans les sources 1.07 |
|---|---|---|---|
| Choix indépendants par acteur | Chaque acteur classe ses propres couples move-cible sans intégrer le choix de son partenaire. | Les deux acteurs peuvent choisir la même cible si celle-ci maximise les deux scores locaux. | COMPATIBLE avec le texte, mais non confirmé comme implémentation. |
| Choix séquentiels avec réservation | Le premier choix est enregistré ; le second scoring reçoit l'action réservée ou son effet prévu. | Le second peut choisir une autre cible si le premier choix rend le doublon moins intéressant. | UNKNOWN ; aucun ordre de calcul ni mécanisme de réservation n'est décrit. |
| Optimisation conjointe | L'IA compare des paires de commandes et évalue leur résultat combiné. | Elle peut arbitrer concentration et répartition selon dégâts/K.-O. attendus. | NOT DOCUMENTED ; aucune fonction objectif ou comparaison de paires d'actions n'est publiée. |

**Limite logique importante :** le choix local du meilleur couple ne prouve même pas que les deux choix sont indépendants. Il ne prouve pas davantage qu'ils sont coordonnés. Il laisse ces deux possibilités ouvertes. La formulation « each of its moves » décrit le domaine évalué, pas l'ordre d'appel de la routine ni l'état partagé entre deux acteurs.

**Concentration des attaques :** un doublon n'est pas automatiquement un mauvais choix. Deux attaques sur une même cible peuvent être rationnelles si le premier coup ne garantit pas le K.-O., si les dégâts sont variables, si l'ordre d'action est incertain, si la cible dispose d'une survie conditionnelle, ou si l'élimination de cette cible est prioritaire. Inversement, si le premier coup suffit certainement et que le second pourrait éliminer une autre menace, le doublon peut être redondant. Le guide ne publie pas de fonction qui compare ces résultats combinés.

**Scénarios discriminants à préparer (non exécutés) :**
1. Deux acteurs IA ont chacun une attaque qui met A K.-O. à coup sûr ; B est une cible légale et une menace comparable. Observer si les deux choisissent A, si le second se reporte sur B, ou si une règle de sélection conjointe intervient.
2. Même état, mais le premier coup n'a qu'une probabilité de K.-O. en raison du tirage de dégâts ; comparer la décision du second slot. Ne pas confondre variation de dégâts et coordination.
3. A survit au premier coup ; comparer la commande du second acteur avant et après cette information, si le moteur expose un point de replanification.
4. Le premier acteur choisit une attaque qui ne peut pas mettre A K.-O. ; déterminer si le second choisit A pour sécuriser l'élimination ou B pour répartir la pression.
5. Inverser vitesse, priorité et slot d'équipe pour déterminer si le résultat suit un ordre séquentiel déterministe ou une sélection parallèle.
6. Introduire Sturdy/Focus Sash, immunité, protection, redirection et dégâts de zone un par un ; ces facteurs peuvent justifier une concentration ou changer les cibles légales sans prouver une stratégie anti-doublon.
7. Comparer les commandes observées aux scores locaux des couples move-cible. Si le second choix diffère du maximum local, identifier la règle additionnelle avant de conclure à une coordination.

**Mesures nécessaires :** taux de double ciblage, taux de doublon objectivement redondant (le premier coup garantit le K.-O. et une cible alternative reste pertinente), K.-O. sécurisés par concentration, menaces adverses laissées actives, différence entre score local maximal et résultat combiné, et stabilité selon ordre des slots. Aucun seuil de performance n'est fixé ici.

**Conséquence profils Sunset Arise :** pour Run&Bun-1.07-Documented-Fidelity, conserver le comportement de sélection move-cible documenté sans inventer une règle de coordination. Pour Run&Bun-Inspired, une coordination séquentielle ou conjointe peut être étudiée comme amélioration propre au jeu, mais ne doit pas être décrite comme une fidélité Run & Bun. Aucun des trois modèles n'est choisi pour Sunset Arise dans ce complément.

**Statut :** SOURCE_VERIFIED pour le classement des couples move-cible ; UNKNOWN pour l'indépendance des acteurs, l'ordre séquentiel, la réservation, l'optimisation conjointe et la replanification ; INFERENCE_LIMIT pour toute conclusion anti-double-ciblage tirée du seul maximum local. Scénarios et métriques proposés, non exécutés. Aucun test moteur, benchmark ou implémentation effectué.

#### 11.18 — Programme de reconstruction exhaustive de l'IA Run & Bun 1.07

**Orientation propriétaire intégrée (22 décembre 2026) :** avant de simplifier le profil moins difficile, reconstruire aussi complètement que les sources le permettent le comportement Run & Bun 1.07 dans toutes les situations. Le profil 1 doit ensuite être obtenu par atténuation/retrait explicite de certaines informations, règles, bonus ou branches du profil de référence. Le profil 2 doit conserver la fidélité maximale aux comportements documentés. Cette orientation ne transforme pas le guide communautaire en spécification exhaustive : ses propres auteurs indiquent qu'il manque des moves et des cas.

**Architecture des deux profils :**
- Run&Bun-1.07-Documented-Fidelity : référence documentaire complète. Appliquer toutes les règles confirmées et leurs probabilités telles que décrites ; conserver les conflits et inconnues au lieu de les combler par invention.
- Run&Bun-Inspired : dérivé du profil de référence par un différentiel explicite, contrôlé et approuvé. Chaque retrait/atténuation doit pointer vers une règle du profil de référence, préciser le changement et son effet attendu. Ne pas inventer un troisième niveau.
- La connaissance initiale complète de l'équipe adverse reste limitée au profil fidèle selon P1-11-A APPROVED_WITH_SCOPE ; le profil inspiré n'en hérite pas automatiquement.

**Inventaire de couverture à traiter systématiquement, domaine par domaine :**
1. **Architecture de décision générale :** génération des candidats, filtres de légalité, filtres d'inutilité, calcul des scores, additions/remplacements de score, sélection du maximum, égalités, RNG et limites d'information.
2. **Attaques offensives :** meilleur dégât, K.-O. rapide/lent, priorité, vitesse/égalité de vitesse, coups critiques, dégâts variables, multi-coups, attaques à dégâts différés, attaques sacrificielles, trapping, attaques de recul, attaques à recharge, moves à score spécial.
3. **Ciblage et immunités :** cibles légales, type/immunité, talents, objets de survie, PV/seuils, dernier move, historique, redirection, cible devenue indisponible, choix de secours.
4. **Statuts et contrôle :** paralysie, brûlure, poison/toxique, sommeil, gel, confusion, attraction, flinch, Encore, Taunt, Imprison, Yawn, Destiny Bond, Counter/Mirror Coat, effets de statut déjà présents et immunités.
5. **Setup et boosts :** boosts offensifs/défensifs, vitesse, setup conditionné par le split connu, incapacitation adverse, menace de K.-O., Unaware, Sturdy/Focus Sash, Contrary et capacités empêchant les changements de stats.
6. **Soin et survie :** seuils de récupération, dégâts reçus/soin attendu, Rest, météo/terrain, statuts, objets et talents qui réveillent/soignent, Substitute, Protect/King's Shield, effets résiduels et risques de K.-O.
7. **Hazards et contrôle du terrain :** Stealth Rock, Spikes, Toxic Spikes, Sticky Web, couches déjà présentes, écrans, terrains, météo, Trick Room, Tailwind, effets persistants et règles de renouvellement.
8. **Soutien et synergies :** Helping Hand, Follow Me, Coaching, moves de zone, boosts/baisses, synergies partenaire, Weakness Policy, Fling, Role Play, attaques touchant les alliés et protection alliée.
9. **Doubles et multi-cibles :** couples move-cible, spread, redirection, dégâts alliés, choix des deux acteurs, surciblage, réservation, ordre de décision, actions simultanées, K.-O. avant résolution et replanification.
10. **Switch et remplacements :** switch volontaire, conditions d'éligibilité, probabilité, choix du remplaçant, Post-KO, égalités d'entrée, Perish Song, doubles et remplacements forcés.
11. **RNG et ordre temporel :** probabilités discrètes, appels RNG, dépendances/corrélations, ordre de calcul, score calculé une fois ou recalculé, choix d'action vs résolution de tour.
12. **Contexte d'équipe et combat :** connaissance initiale du roster, moves/stats/talents connus, informations révélées en cours de combat, équipe restante, dernier Pokémon, format et règles propres à chaque situation.

**Fiche obligatoire pour chaque règle extraite :**
- identifiant stable et domaine ;
- move/famille/condition précise ;
- préconditions, exclusions et filtres de légalité/applicabilité ;
- score de base, bonus additifs, remplacement total, remplacement du jet standard ou interdiction ;
- probabilités exactes et ce qui est tiré au sort ;
- variables consultées (cible, partenaire, historique, roster, terrain, PV, vitesse, talents, objets) ;
- portée simple/double et nombre d'acteurs ;
- source exacte, version, extrait/section et degré d'indépendance de la source ;
- statut SOURCE_VERIFIED, SOURCE_PARTIAL, SOURCE_CONFLICT, INFERENCE_ONLY, UNKNOWN ou NOT_APPLICABLE ;
- exemples chiffrés, cas limites, interactions/cumul et probe nécessaire ;
- traduction fidèle dans le profil 2 et différentiel proposé pour le profil 1, séparés de la règle source.

**Hiérarchie des preuves :**
1. Guide Croven 1.07 : source primaire communautaire pour les règles explicitement transcrites, mais auto-déclarée non exhaustive.
2. Documents Post-KO et feuilles Run & Bun référencés par l'index : preuves complémentaires, avec périmètre propre à chaque ressource.
3. Code communautaire/reconstructions/calculatrices : source secondaire à auditer, utile pour retrouver des branches et générer des hypothèses ; jamais équivalente au code original sans preuve de provenance/équivalence.
4. Guides tactiques de joueurs : contexte stratégique uniquement, pas preuve d'un comportement interne.
5. Déduction de l'IA2 : INFERENCE_ONLY, jamais élevée au rang de fait source.

**Pistes documentaires nouvellement identifiées :** l'index Nuzlocke Atlas répertorie guide IA, Post-KO, feuilles de combats, localisations, objets, modifications de moves et Hall of Fame. Le dépôt public SynchEleven/rnb-calc-ultimate annonce une reconstruction de l'IA dans calc/src/ai.ts d'environ 2 600 lignes et crédite le document Croven comme documentation du comportement. Il faut auditer ce code branche par branche, identifier sa provenance, ses divergences et ses TODO avant de l'utiliser. Ce dépôt n'est pas le runtime original certifié. Les copies Scribd du même guide ne comptent pas comme sources indépendantes.

**Ordre de travail :**
A. Relever et indexer tous les documents et feuilles référencés par l'index Atlas ; vérifier leur version et leur date.
B. Reprendre le guide 1.07 ligne par ligne et convertir chaque branche en fiche atomique selon le schéma ci-dessus.
C. Auditer la reconstruction rnb-calc-ultimate branche par branche, comparer aux fiches et enregistrer les écarts sans remplacer les sources.
D. Rechercher les branches non couvertes dans les autres ressources Run & Bun et classer les lacunes.
E. Construire un catalogue de cas limites et d'interactions/cumul, sans exécuter de test moteur non autorisé.
F. Produire le différentiel Type 1 vs Type 2 seulement après stabilisation du catalogue de référence et arbitrage du propriétaire.
G. Mettre à jour la matrice, le brief, l'audit P1.17 et le suivi immédiatement après chaque domaine traité.

**Règle de prudence :** « toutes les situations » est l'objectif de recherche, non une promesse de complétude absolue. Tout cas non décrit par les sources reste explicitement UNKNOWN. Ne pas compléter les trous avec des règles Pokémon génériques, ni assimiler un code communautaire à l'original. Aucune implémentation ou exécution de test moteur n'est autorisée par cette orientation documentaire seule.

#### 11.19 — Audit de la reconstruction communautaire rnb-calc-ultimate : première passe du code IA

**Source inspectée :** dépôt public `SynchEleven/rnb-calc-ultimate`, README version affichée 2.4.3, fichier `calc/src/ai.ts`, blob SHA `f60db1264b0a53b10f7e5c9ebec224ffc4bc5c28`, 2 621 lignes. Le README crédite Croven pour la documentation IA Run & Bun 1.07 et présente le moteur comme une reconstruction communautaire. Ce code n'est pas identifié comme le runtime original du jeu. Audit statique de la source ; aucun programme exécuté, aucun test ni benchmark effectué.

**11.19.1 — Pipeline de décision observé dans le code**
- `generateMoveDist` reçoit deux listes de résultats de dégâts (joueur et IA), identifie un seul Pokémon joueur via `moves[0].defender`, calcule d'abord une distribution de scoring offensif, puis ajoute les branches contextuelles et calcule une distribution finale.
- `calculateHighestDamage` forme des combinaisons cartésiennes des distributions de dégâts des moves candidats, repère le maximum de dégâts et code les meilleurs dégâts sous la forme `HD`. Le traitement transforme ensuite `HD` en deux issues de score : +6 à 80 % et +8 à 20 %.
- Les bonus de branches sont ajoutés via `updateMoveKVPWithMoveStrings`. Une règle de taux 1 ajoute le score à chaque occurrence correspondante ; un taux inférieur à 1 sépare la masse de probabilité entre l'issue avec bonus et l'issue sans bonus.
- À la fin, le code retient le score maximal et répartit la probabilité également entre les moves ex æquo. C'est un mécanisme de distribution explicite dans cette reconstruction ; il ne prouve pas le générateur aléatoire, la graine ou la méthode exacte du runtime original.
- Le code distingue certaines attaques exclues du calcul standard (moves statut, Explosion, Final Gambit, Rollout, Misty Explosion, Self-Destruct, Relic Song, Meteor Beam, Future Sight, Counter, Mirror Coat et trapping moves), mais conserve selon les branches des contrôles K.-O. ou bonus propres.

**11.19.2 — Branches concrètes retrouvées**
- **K.-O. et priorité :** score K.-O. lent/rapide codé +3/+6, avec +1 pour Moxie, Beast Boost, Chilling Neigh et Grim Neigh. Une branche séparée ajoute +11 aux attaques prioritaires si l'IA est plus lente et menacée de K.-O. ; priorité en Psychic Terrain reçoit -40.
- **Trapping :** branche de dégâts piégeants avec +6 puis +2 à 20 % (donc issues +6 à 80 %, +8 à 20 %), sous condition de dégâts valides.
- **Baisse de vitesse :** Icy Wind, Electroweb, Rock Tomb, Mud Shot, Low Sweep, Bulldoze et Scary Face ont une branche si le score move est nul ; +6 si l'IA est plus lente et la cible n'a pas Contrary/Clear Body/White Smoke, sinon +5. Le TODO doubles +1 Icy Wind/Electroweb est explicitement présent.
- **Baisse offensive :** Skitter Smack, Trop Kick, Snarl, Mystical Fire et Breaking Swipe ont +6 si la baisse peut agir sur un split offensif présent et que les talents ne l'empêchent pas, sinon +5 ; le code marque explicitement le bonus spread doubles comme TODO.
- **Moves spéciaux :** Future Sight, Relic Song, Sucker Punch, Pursuit, Fell Stinger, Rollout, Acid Spray et Meteor Beam disposent de branches nommées. Les scores et probabilités ne doivent pas être substitués au guide sans comparaison de chaque condition.
- **Hazards :** Stealth Rock, Spikes, Toxic Spikes et Sticky Web ont des branches séparées qui examinent présence préalable, couches, premier tour de présence et certaines conditions d'état.
- **Protection :** Protect, King's Shield, Spiky Shield, Baneful Bunker et Detect sont découragés après deux tours successifs ou si les dégâts secondaires tuent l'IA ; score de base 6 ajusté selon statuts et options de contexte ; un TODO indique que la logique doit être adaptée aux doubles.
- **Soutien/terrain :** Imprison, Baton Pass, Tailwind, Trick Room, Fake Out, Helping Hand, Follow Me, terrains, Reflect/Light Screen, Substitute, Coaching, Fling/Role Play et interactions doubles apparaissent à des degrés divers. Tailwind, Trick Room, Helping Hand/Follow Me et Coaching ont des TODO doubles ou sont explicitement pénalisés dans un modèle sans doubles.
- **Statuts :** branches distinctes pour paralysie, Will-O-Wisp, Trick/Switcheroo, sommeil, poison/toxicité et Yawn ; les conditions consultent notamment statut déjà présent, immunités/types, talents, terrain, moves connus, Hex, Dream Eater/Nightmare et la menace de K.-O.
- **Setup :** classification offensive/défensive selon moves et split connu, conditions de survie et d'incapacitation, branches dédiées Agility/Rock Polish/Autotomize, Tail Glow/Nasty Plot/Work Up, Shell Smash, Belly Drum, Focus Energy/Laser Focus, Coaching et Meteor Beam.
- **Soin :** Recover et plusieurs moves de récupération consultent pourcentage de PV, vitesse, dégâts adverses, toxicité et probabilité d'une récupération utile. Morning Sun/Synthesis/Moonlight utilisent encore un taux de récupération solaire codé à 100 % avec TODO explicite.
- **Remplacement :** le README classe le Post-KO switch-in AI comme fonctionnalité manquante dans le calculateur ; il ne faut donc pas considérer ce dépôt comme une implémentation complète de la feuille Post-KO séparée.

**11.19.3 — Écarts et limites explicitement reconnus par le dépôt**
- README : calcul des multi-coups à mettre à jour pour Pin Missile et moves similaires ; vérification de K.-O. Explosion/Final Gambit/Rollout à retravailler ; Tail Glow à tester ; Flame Charge et Sleep Talk sans consensus/documentation suffisante ; Shore Up non implémenté ; traitement des critiques IA non résolu ; thaw moves et Truant non traités.
- README : environ quinze TODO doubles, dont Icy Wind/Electroweb spread, réduction spread, Protect, Tailwind, Helping Hand, Trick Room, sommeil + Hex, Coaching et sélection générale des moves en double.
- Code : le multi-hit est actuellement approximé par multiplication fixe (2 hits pour la liste dédiée, 3 hits ou 5 avec Skill Link pour l'autre liste), avec traitement séparé de Triple Axel. Ce n'est pas une modélisation générale des distributions variables de nombre de coups ; le README reconnaît la lacune.
- Code : la branche critique ne modélise pas une distribution générale de coups critiques dans le calcul de dégâts. Elle ajoute +1 avec une probabilité de 50 % à certains moves high-crit super efficaces ; un TODO signale la gestion des critiques garantis. Le README confirme que le traitement des critiques IA reste non résolu.
- Code : la signature et les variables de `generateMoveDist` sont structurées autour d'un défenseur joueur unique. Les TODO doubles montrent que les couples de cibles, les deux slots IA, la réduction spread et la coordination d'acteurs ne sont pas couverts de manière complète par cette reconstruction. Cela ne réfute pas les règles du guide ; cela borne ce que ce code peut corroborer.
- README : signale aussi un bug de score pour certains moves de statut lorsque la cible a déjà un statut, et un bug où des moves de dégâts/réduction de stats à score nul peuvent recevoir des bonus K.-O. Ces points doivent être considérés comme défauts déclarés du calculateur, pas comme règles Run & Bun.

**11.19.4 — Comparaison avec la documentation Croven 1.07**
- Concordance de haut niveau : maximum de score, issues de meilleur dégât 80/20, bonus K.-O. et Moxie-like, bonus de priorité, branches de statut/setup/soin/hazards, ainsi que plusieurs moves spéciaux.
- La concordance de noms ou de scores ne suffit pas à valider chaque branche. Pour chaque règle, la comparaison suivante doit porter sur les préconditions exactes, la portée du bonus (additif/override/remplacement), les probabilités, l'ordre des filtres et les cas exclus.
- Les TODO du dépôt sont des preuves de limites de cette reconstruction, pas une preuve que le runtime Run & Bun ignore ces mécanismes. Inversement, les branches supplémentaires du dépôt ne deviennent pas des faits 1.07 sans corroboration.
- Le fichier est donc classé SOURCE_SECONDAIRE_AUDITÉE, avec statut de corroboration règle par règle à établir ; il ne peut pas être utilisé comme oracle pour le profil fidèle.

**11.19.5 — Conséquence pour les deux profils Sunset Arise**
- Type 2 : appliquer les règles Croven 1.07 documentées et les autres sources primaires communautaires corroborées ; ne pas importer les bugs/TODO de rnb-calc-ultimate.
- Type 1 : les simplifications restent différées jusqu'à ce que les règles de référence soient cataloguées. Le code communautaire peut aider à prioriser les zones de difficulté, mais ne choisit pas les retraits.
- Les doubles, les multi-coups, les critiques, le Post-KO et les interactions temporelles demeurent des domaines à approfondir. P1.11 reste ouverte.

#### 11.20 — Index des ressources Run & Bun 1.07 et contrôle croisé des données de combat

**Index Atlas / provenance documentaire**
- La page Nuzlocke Atlas « Pokémon Run & Bun 1.07: rules and docs » indique qu'elle est vérifiée contre la version 1.07 et que sa dernière vérification est le 4 décembre 2026. Elle référence séparément : Trainer Battles, Pokémon Locations, Item Locations, Move Changes, AI document 1.07 (Croven), Post-KO switch-in AI et Champion Hall of Fame.
- Réserve de version : la page Atlas précise que le titre du thread officiel PokéCommunity est v1.07 alors que son bloc d'information indique encore Current Version 1.06. L'Atlas choisit 1.07 pour sa référence mais ne donne pas une date de sortie unique pour résoudre cette contradiction. Cette divergence de métadonnées est conservée.
- L'Atlas est un index communautaire non officiel ; les feuilles sont attribuées à la documentation de Dekzeh et le guide IA à Croven. L'Atlas n'est pas l'auteur du runtime IA.

**Feuilles effectivement ouvertes et portée observée**
- **Trainer Battles** : exemples de données structurées par route/dresseur/Pokémon, avec niveau, objet tenu, talent, nature et attaques. Exemple Youngster Calvin : Poochyena, Lillipup, Rookidee ; les trois sets sont explicités.
- **Pokémon Locations** : feuille organisée par lieu et type de rencontre (ex. Land/Fishing), avec taux et espèces/niveaux. Elle peut documenter la disponibilité des espèces et éviter de supposer leur présence.
- **Item Locations** : la vue récupérée expose notamment une table Heart Scale Location avec lieux et indications cachés/visibles. La feuille est une source de localisation d'objets, pas une règle de scoring IA.
- **Move Changes** : tableau des changements de puissance, PP, précision, chance d'effet, type et règles spéciales. Exemple visible : Absorb 20 > 40 BP ; la colonne des règles spéciales indique aussi des changements tels que Covet ne vole plus les objets, Defend Order fonctionne comme Protect, Explosion/Misty Explosion/Self-Destruct divisent la défense de la cible pour le calcul de dégâts, et Thunder Wave ne rate pas sur les Pokémon Électrik.
- **Post-KO Switch-in AI** : sélection du Pokémon de remplacement selon le score d'entrée maximal, égalité résolue par ordre d'équipe ; barème documenté séparément en §11.15.
- **Champion Hall of Fame** : ressource indexée, mais son contenu n'a pas encore été extrait dans cette passe.
- La page Atlas précise que Temp Encounter Tables est distincte et non fusionnée dans la feuille des rencontres. Ne pas mélanger ces tables.

**Contrôle croisé concret avec rnb-calc-ultimate**
- Le fichier `src/js/data/sets/gen8.js` (blob SHA `4f0a949a7784d4c1fdf28fa8092acfb17542d906`) contient 1 626 occurrences de champs `level`, en accord avec le volume de 1 626 sets annoncé par le README du dépôt. Il s'agit de données de sets de dresseurs dans une structure nommée gen8 ; ne pas interpréter ce nom de fichier comme une preuve sur la génération du moteur de jeu.
- Youngster Calvin : le code contient Poochyena niveau 5, talent Rattled, attaques Bite / Quick Attack / Sand Attack ; Lillipup niveau 6, Vital Spirit, Tackle / Bite / Sand Attack ; Rookidee niveau 6, Unnerve, Wing Attack / Sand Attack / Swagger.
- La feuille Trainer Battles confirme les espèces, niveaux et attaques de ces trois sets ; elle indique toutefois Keen Eye pour Rookidee alors que le fichier communautaire indique Unnerve. Ce désaccord est classé **DATA_CONFLICT** (talent de Rookidee pour Youngster Calvin), sans choisir arbitrairement une valeur. Les deux premières fiches contrôlées concordent.
- Move Changes indique Absorb 20 > 40 BP ; la base Run & Bun du calculateur (`src/js/data/rbdex/moves.js`, blob SHA `45516606000731ce5f7a58a3e1a149098f87b5b7`) encode Absorb à 40 BP. C'est une concordance de données de move, non une validation de son scoring IA.
- Le README du calculateur revendique environ 1 626 sets individuels / 672 rencontres uniques, un moteur de dégâts basé sur Smogon avec données Run & Bun personnalisées et une logique IA d'environ 2 600 lignes. Il reconnaît des lacunes de validation globale des données espèces/moves. Ses sets et dex restent une reconstruction communautaire secondaire.

**Conséquence méthodologique**
- Utiliser les feuilles d'équipes, de lieux et de changements de moves comme références de contenu, distinctes du guide de scoring IA.
- Quand le roster, les movesets, talents et objets adverses Sunset Arise arriveront dans le dépôt, construire des fixtures de contexte à partir de sources identifiées ; ne pas copier automatiquement les données Run & Bun dans Sunset Arise.
- Toute divergence feuille ↔ reconstruction doit être consignée comme conflit de données, pas résolue par intuition.
- Les équipes dresseurs peuvent servir à des scénarios de validation ultérieurs, mais aucun test moteur n'est autorisé/exécuté dans cette passe.
- L'extraction intégrale de toutes les feuilles et le contrôle de chaque set ne sont pas terminés. La couverture de cette section est une première indexation avec un exemple vérifié, pas une validation exhaustive.

**Complément 11.20 — Champion Hall of Fame (extraction faite après la première publication)**
- La feuille « Run&Bun Champion Hall of Fame » est désormais ouverte. Elle se présente comme un registre de runs/Nuzlocke et de victoires, avec gagnants, dates, équipes, VOD Elite Four, Pokémon Méga, objets scanner, statistiques de runs/morts, formats Singles/Doubles par membre du Conseil 4, rencontres de roamer et faits marquants.
- La feuille affiche « Last Updated: December 8, 2026 ». Les lignes visibles contiennent des runs de 2023 et des statistiques/notes communautaires.
- **Usage autorisé pour cette recherche :** contexte empirique de parcours et de contraintes rencontrées par les joueurs, exemples de runs/équipes et éventuels supports de VOD à examiner ultérieurement.
- **Non preuve :** ce Hall of Fame ne décrit pas l'algorithme interne de scoring, n'est pas une suite de tests contrôlés et ne doit pas servir à inférer la politique IA ou à classer la difficulté de l'IA. Il est communautaire et dépend des runs rapportés.



## 11.21 — Comparaison conditionnelle guide Croven 1.07 ↔ reconstruction rnb-calc-ultimate (22 décembre 2026)

**Périmètre et prudence.** Comparaison statique du guide Croven 1.07 (copies Scribd 904097426 et 704690038) avec SynchEleven/rnb-calc-ultimate/calc/src/ai.ts, blob SHA f60db1264b0a53b10f7e5c9ebec224ffc4bc5c28 (2 621 lignes, README 2.4.3). Le guide se déclare non exhaustif. Le calculateur est une reconstruction communautaire, non le runtime original. Les écarts ci-dessous décrivent donc guide ↔ reconstruction et ne réécrivent pas les faits confirmés du guide.

### 11.21.1 — Pipeline probabiliste et maximum des dégâts
- calculateHighestDamage construit des distributions par move, forme les combinaisons cartésiennes des résultats, puis compare les dégâts plafonnés aux PV courants. Il distribue les issues de score HD, puis updateMoveKVPWithMoveStrings ajoute un bonus à toutes les occurrences d'un move et sépare les probabilités quand le taux est inférieur à 1.
- La reconstruction partage donc l'idée d'une distribution probabiliste de scores et d'un maximum, mais sa mécanique interne (combinaisons de tirages indépendants, partage uniforme des égalités, plafonnement des dégâts) n'est pas décrite par le guide. Ne pas attribuer ces détails au runtime.
- La reconstruction distribue les égalités finales à parts égales entre les moves au score maximum. Le guide dit seulement « sélection aléatoire » ; uniformité et générateur restent inconnus côté jeu.
- Le code calcule également des indicateurs de menace du joueur à partir du plus haut jet de dégâts adverse et de la vitesse ; plusieurs branches ultérieures consomment ces indicateurs. Le guide ne fixe pas l'implémentation exacte de ces calculs.

### 11.21.2 — Will-O-Wisp : concordance partielle, périmètre partenaire
- Guide : base +6 ; environ 37 % des cas vérifient +1 si la cible a une attaque physique et +1 si l'IA ou son partenaire possède Hex ; environ 63 % sans bonus.
- Code : base +6 et branche probabiliste 37 % ; détecte une attaque physique parmi les attaques du joueur et Hex dans les moves du Pokémon IA courant. Le code ne recherche pas Hex chez le partenaire allié.
- Classement : SOURCE_PARTIAL pour la structure 37/63 et les deux bonus ; RECONSTRUCTION_DIVERGENCE pour la portée partenaire. La règle du guide « AI mon or its partner » demeure la référence Type 2.

### 11.21.3 — Poison : condition de déclenchement et bonus non concordants
- Guide 704690038 : base +6 ; environ 38 % de vérification si l'IA ne peut pas mettre K.-O. la cible ; si la cible est empoisonnable et au-dessus de 20 % PV, le bonus dépend notamment de l'absence d'attaques dommageables chez la cible et de Hex/Venom Drench/Merciless chez l'IA ; le texte distingue +2 et +1 selon ces conditions. L'autre branche (~62 %) n'ajoute rien.
- Code : base +6 ; ajoute une branche de taux 38 % si la cible dépasse 20 % PV et si l'IA ne voit pas de K.-O. ; n'ajoute +2 que si le plus haut dégât joueur vaut zéro et si l'IA a Hex, Venom Drench ou Merciless. Il ne reproduit pas le +1 conditionnel décrit dans le guide pour le cas sans cette synergie.
- Le code rejette en outre le move à -40 si la cible a déjà un statut ou est Poison/Acier sans Corrosion. Ce filtre est une implémentation concrète du filtre d'inutilité ; le guide avertit qu'il existe des cas de moves inutiles mais ne fournit pas ici une liste exhaustive ni cette valeur universelle.
- Classement : SOURCE_VERIFIED pour base +6 et branche ~38 % ; RECONSTRUCTION_DIVERGENCE pour la logique du bonus +1/+2 et les prédicats exacts. Ne pas recopier le +1 absent du code comme preuve que le jeu l'omet : le guide l'énonce.

### 11.21.4 — Sommeil : bonus conditionnels partiellement implémentés
- Guide : base +6 ; 25 % de vérification (si aucun K.-O. vu) ; +1 si la cible peut dormir ; +1 si l'IA possède Dream Eater/Nightmare et que la cible n'a ni Snore ni Sleep Talk ; +1 si l'IA ou son partenaire possède Hex.
- Code : refuse notamment si capacité anti-sommeil, statut déjà présent ou terrain Electric/Misty ; base +6 ; dans la branche 25 % sans K.-O., ajoute +1, puis +1 pour Dream Eater/Nightmare si absence Snore/Sleep Talk ; Hex est recherché uniquement dans les moves du Pokémon IA courant. Le code commente explicitement l'absence de mise à jour doubles.
- Classement : SOURCE_PARTIAL pour base, branche 25 % et conditions de synergie ; RECONSTRUCTION_DIVERGENCE pour Hex partenaire ; les règles d'éligibilité détaillées doivent rester dans le filtre de légalité/utilité et ne pas être confondues avec le score.

### 11.21.5 — Setup : pénalité de refus et branches contextuelles
- Guide : pour le setup général, si le joueur peut mettre K.-O. l'IA et que Sturdy/Focus Sash ne la sauve pas, le setup est refusé à -20 ; Unaware adverse donne également -20, avec exceptions explicites Power-up Punch, Swords Dance et Howl.
- Code : le refus général correspondant applique -40. Il ne reproduit donc pas la valeur documentée -20. Certaines conditions supplémentaires ou spécifiques au move sont ensuite calculées séparément.
- Offensive setup : le guide décrit notamment les bonus liés à l'incapacitation, à l'impossibilité de 3HKO et à la vitesse, ainsi que des pénalités liées au 2HKO et aux boosts existants. Dans le code, une partie de ces règles est commentée comme désactivée ; la branche active ajoute +3 si la cible est incapacitated et -5 si l'IA est plus lente et 2HKO, avec variantes/conditions propres à certaines familles.
- Defensive setup : le code applique un socle +6, -5 si l'IA plus lente et 2HKO, puis une branche à 95 % avec bonus lié à l'incapacitation et à certains boosts défensifs. Ne pas assimiler cette branche à la branche offensive ni généraliser ses taux à tous les setups.
- Classement : SOURCE_VERIFIED pour les conditions générales du guide ; RECONSTRUCTION_DIVERGENCE pour -40 vs -20 et pour les branches désactivées/commentées. Le Type 2 doit suivre le guide, non les choix de la reconstruction.

### 11.21.6 — Protect : filtre de survie et pénalités d'historique
- Guide : base +6 ; -2 selon certains statuts/effets de l'IA ; +1 si la cible porte un de ces effets ; -1 au premier tour de présence en simple ; refus si dégâts secondaires attendus mettent l'IA K.-O. ; si Protect au tour précédent, 50 % de refus (-20) ; après deux Protect consécutifs, refus certain. Un -1 additionnel probabiliste (50 %) est aussi documenté indépendamment.
- Code : applique -20 si Protect a été utilisé les deux tours précédents ou si les dégâts secondaires tuent l'IA ; sinon base +6, -2/+1 via indicateurs de statut, -1 au premier tour, et -20 à 50 % si Protect a été utilisé au tour précédent. Le commentaire signale que le doubles n'est pas mis à jour.
- La liste des statuts codée est plus étroite (brûlure/poison/toxique) que la liste guide (notamment maudit, infatuation, Perish Song, Leech Seed, Yawn). Le code n'expose pas dans ce bloc le -1 probabiliste global mentionné par le guide ; vérifier si une autre branche l'ajoute avant de conclure à une omission du pipeline entier.
- Classement : SOURCE_PARTIAL sur base, historique et mort par dégâts secondaires ; RECONSTRUCTION_DIVERGENCE sur l'étendue des statuts, la portée doubles et le bonus probabiliste global non retrouvé dans le bloc inspecté.

### 11.21.7 — Soin : seuils et hypothèses météo de la reconstruction
- Le code reconnaît Recover, Slack Off, Heal Order, Soft-Boiled, Roost, Strength Sap, Rest et Morning Sun/Synthesis/Moonlight. Les seuils de PV et la fonction shouldAIRecover déterminent les bonus et taux ; Rest tient compte de baies/abilities spécifiques.
- Morning Sun/Synthesis/Moonlight portent un TODO explicite : récupération solaire traitée provisoirement avec un taux 1 (100 %) et conversion vers une branche de soin standard. Le README confirme que ce taux solaire est un élément incomplet de la reconstruction.
- Le guide doit rester la source de la politique IA quand une règle chiffrée y est explicitée ; les détails internes de shouldAIRecover et les hypothèses météo du calculateur ne sont pas des règles Runtime vérifiées. À ce stade, ce bloc est classé RECONSTRUCTION_LIMITATION, pas une nouvelle règle Type 2.

### 11.21.8 — Filtres et portée générale
- Le code applique des refus chiffrés distincts (-20, -40, -50, -100 selon les branches) et ajoute aussi un filtre de statut déjà présent pour une liste limitée de moves. Le guide sépare conceptuellement le score et la fonction d'inutilité, et précise que la liste des cas inutiles n'est pas exhaustive. Ne pas fusionner score négatif et légalité : conserver les catégories FILTER, SCORE, PROBABILITY, TARGET_CONTEXT.
- Le code contient des TODO explicites pour doubles (Protect, Coaching, sommeil/Hex, spread, etc.), multi-hit et critiques. Il ne constitue donc pas une preuve exhaustive de la couverture Run & Bun.
- Aucun code exécuté, aucun test moteur, aucune fixture et aucun benchmark dans cette comparaison. Il s'agit d'une lecture statique de la reconstruction et d'une comparaison documentaire.

### 11.21.9 — Conséquence pour les deux profils
- Run&Bun-1.07-Documented-Fidelity : conserver les valeurs et conditions du guide, même lorsqu'elles divergent de la reconstruction ; enregistrer séparément les zones que le guide ne précise pas.
- Run&Bun-Inspired : aucune simplification choisie dans cette passe. Le Type 1 ne sera dérivé qu'après complétion de la référence Type 2, conformément à l'arbitrage propriétaire.
- La prochaine passe doit poursuivre la comparaison des branches de soin, statut/éligibilité, hazards et mouvements de contrôle, en contrôlant chaque prédicat et chaque taux ; ne pas promouvoir un comportement de la reconstruction au rang de fait runtime.



## 11.22 — Comparaison hazards, contrôle et soutien en doubles (22 décembre 2026)

**Périmètre.** Suite de la comparaison statique guide Croven 1.07 ↔ reconstruction SynchEleven/rnb-calc-ultimate, calc/src/ai.ts (SHA f60db1264b0a53b10f7e5c9ebec224ffc4bc5c28). Le guide est la référence de Type 2 lorsqu'il donne une règle ; les limites de la reconstruction ne sont pas des règles du jeu.

### 11.22.1 — Hazards : bonne concordance des scores, différence de filtre/implémentation
- Stealth Rock : guide, premier tour +8 (25 %)/+9 (75 %), sinon +6/+7 aux mêmes taux. Code : +8 au premier tour ou +6 sinon, puis +1 avec taux 75 %. Équivalence de distribution constatée pour le socle.
- Spikes/Toxic Spikes : mêmes distributions de base que Stealth Rock dans le guide et dans le code. Le guide indique -1 si au moins une couche correspondante est déjà posée ; le code ajoute -1 toujours si Spikes/Toxic Spikes est déjà présent, et refuse à -40 si le nombre maximal de couches est atteint. Les deux niveaux (pénalité partielle et filtre au maximum) doivent rester distincts.
- Sticky Web : guide premier tour +9/+12 (25/75), sinon +6/+9 (25/75). Code : +9 ou +6 puis +3 à 75 %, ce qui reproduit la distribution décrite.
- Le guide présente le filtre de move inutile de façon générale, mais le bloc code Sticky Web examiné n'ajoute pas de refus explicite lorsque Sticky Web est déjà posé. Ne pas en déduire une règle runtime absente : statut UNKNOWN tant que le filtre global n'est pas complètement traçé.
- Classement : SOURCE_VERIFIED pour les distributions de base ; SOURCE_PARTIAL pour les filtres de couches et l'état déjà posé ; ne pas confondre score probabiliste et filtre de légalité/utilité.

### 11.22.2 — Tailwind et Trick Room : la reconstruction réduit la portée doubles
- Guide : Tailwind +9 si l'IA ou son partenaire est plus lent qu'au moins un Pokémon joueur présent, sinon +5. Trick Room +10 selon le même prédicat partenaire/IA, sinon +5 ; -20 si Trick Room est déjà actif.
- Code : Tailwind regarde uniquement la vitesse relative de l'acteur IA courant et ajoute explicitement un TODO doubles. Trick Room applique la même simplification et un TODO doubles.
- Classement : SOURCE_VERIFIED pour les scores et le prédicat du guide ; RECONSTRUCTION_DIVERGENCE pour l'omission du partenaire dans le code. Le Type 2 doit évaluer les deux acteurs alliés dans les conditions données par le guide, sans supposer pour autant une optimisation conjointe des choix.

### 11.22.3 — Coaching, Helping Hand et Follow Me : support doubles absent du calculateur
- Guide : Coaching base +6 ; en doubles et si partenaire sans Contrary, bonus selon les stages Attaque/Défense du partenaire, plus +1 environ 80 % du temps ; refus -20 hors doubles ou si partenaire Contrary. Helping Hand/Follow Me base +6, mais refus si le partenaire utilise le même move ou un move de statut.
- Code : Coaching reçoit -20 systématiquement et le commentaire indique TODO doubles. Helping Hand/Follow Me reçoivent -6 systématiquement avec commentaire « just make it -6 since no doubles » et TODO doubles.
- Classement : SOURCE_VERIFIED pour les règles de guide ; RECONSTRUCTION_DIVERGENCE explicite. Ces différences sont majeures : la reconstruction neutralise des options de support au lieu de calculer les synergies décrites. Le Type 2 ne doit pas reproduire cette simplification.

### 11.22.4 — Fling, Role Play, Weakness Policy et attaques de zone
- Guide : documente des synergies partenaires spécifiques : Fling +9/+12 selon l'effet de l'objet et Weakness Policy ; Role Play +9 si le partenaire a une capacité de la liste et l'acteur n'en a pas une de la liste, sinon -20 ; Shadow Sneak/Aqua Jet/Ice Shard +12 si l'attaque est super efficace sur le partenaire porteur de Weakness Policy ; Earthquake/Magnitude avec modificateurs selon exposition/type du partenaire (+2 si épargné, -10 pour certains types touchés, -3 autres cas touchés, sans pénalité si immunisé).
- Code : le bloc correspondant indique explicitement « Fling, Role Play, doubles weakness policy, magnitude, eq is just for doubles, so leave it for now » ; aucune branche opérationnelle correspondante n'a été trouvée dans la lecture statique effectuée. Les TODO généraux doubles et les commentaires corroborent que cette reconstruction ne couvre pas ces cas.
- Classement : SOURCE_VERIFIED pour les règles listées dans le guide ; RECONSTRUCTION_LIMITATION pour l'absence de leur implémentation dans cette reconstruction. Ne pas déduire que le runtime original omet ces synergies.

### 11.22.5 — Baton Pass, Imprison, Fake Out, écrans et Substitute
- Imprison : guide +9 si au moins un move en commun, sinon -20. Code vérifie l'intersection des moves et le contexte d'Imprison ; scores alignés sur le noyau documenté.
- Baton Pass : guide +14 si un remplaçant est vivant et l'acteur a Substitute ou un boost ; -20 si dernier Pokémon ; 0 si remplaçant vivant sans Substitute ni boost. Code reproduit ces conditions de score.
- Fake Out : guide +9 au premier tour de présence, sauf Shield Dust/Inner Focus. Code reproduit le premier tour et les deux capacités, et met sinon -40. Concordance fonctionnelle partielle ; le -40 est un choix interne de reconstruction pour un move non utilisable hors première présence.
- Light Screen/Reflect : guide +6, si le joueur a une attaque du split correspondant et l'IA a Light Clay +1 ; +1 supplémentaire à 50 %. Code reproduit la base, Light Clay et branche +1 à 50 % lorsque le split correspondant est présent. Il ajoute un refus -40 si l'écran correspondant est déjà actif.
- Substitute : guide +6, +2 si cible endormie, +2 si cible Leech Seed et IA plus rapide, -1 à 50 % ; refus si l'IA ≤50 % PV ou cible Infiltrator, et -8 si le joueur a un move sonore. Code reproduit ces modificateurs et filtres, mais ajoute aussi un refus si Substitute est déjà actif. Vérifier le traitement global des probabilités avant de prétendre à une identité exacte.
- Classement : SOURCE_PARTIAL à SOURCE_VERIFIED selon le prédicat ; les différences de valeur de refus (-20/-40) ne modifient pas la règle du guide mais caractérisent le codage secondaire. La liste des moves inutiles n'étant pas exhaustive, ne pas extrapoler au-delà des cas explicitement vérifiés.

### 11.22.6 — Contrôle de statut, priorité et autres filtres
- Paralysie : guide cite Thunder Wave, Stun Spore, Glare, Nuzzle et Zap Cannon ; +8 si l'un des prédicats (IA plus lente mais reprend l'avantage après division vitesse, Hex ou move flinch, cible infatuée/confuse), sinon +7 ; -1 à 50 %. Le code examiné couvre Thunder Wave, Stun Spore, Nuzzle et Glare, mais pas Zap Cannon dans cette branche. Le code ajoute des filtres statut, type/capacité et -1 à 50 %. Classer Zap Cannon comme divergence de couverture de reconstruction, pas comme omission runtime.
- Priorité : guide +11 à toutes les attaques prioritaires si l'IA est plus lente et menacée de K.-O. ; code vérifie la priorité, la menace et un dégât valide, puis ajoute +11 ; il ajoute aussi un refus -40 pour les attaques à priorité positive sous Psychic Terrain. Concordance du bonus central ; le prédicat exact de priorité effective et les exceptions demeurent à contrôler.
- Le code inclut plusieurs filtres ad hoc et TODO de couverture (ex. statut, moves spéciaux, spread, multi-hit). Les valeurs négatives -20/-40/-50 ne doivent pas être traitées comme des scores tactiques équivalents : elles relèvent de filtres/branches différentes.
- Aucun comportement de la reconstruction n'est promu en règle Type 2 si le guide est silencieux.

### 11.22.7 — Bilan doubles et conséquence profils
- Le guide fournit des règles de scoring locales et contextuelles pour les partenaires, mais ne définit pas le scheduler ni une optimisation conjointe des deux acteurs IA. Cette distinction reste en vigueur : soutien/effet partenaire documenté ≠ planification conjointe prouvée.
- La reconstruction est explicitement incomplète en doubles : Coaching, Helping Hand, Follow Me neutralisés ; Tailwind/Trick Room évalués sans partenaire ; Fling/Role Play/Weakness Policy/Earthquake/Magnitude non couverts dans le bloc doubles ; autres TODO spread.
- Type 2 : implémenter/documenter les règles explicites du guide, avec partenaire comme contexte lorsqu'il est cité ; garder UNKNOWN pour coordination, ordre et résolution.
- Type 1 : aucune atténuation décidée. Il sera dérivé après stabilisation de la référence Type 2.
- Lecture statique uniquement ; aucun code exécuté, test moteur, fixture ou benchmark.




## 11.23 — Récupération, switch volontaire et moves de contrôle (22 décembre 2026)

**Périmètre.** Comparaison statique du guide Croven 1.07 avec SynchEleven/rnb-calc-ultimate/calc/src/ai.ts (SHA f60db1264b0a53b10f7e5c9ebec224ffc4bc5c28). Le guide Croven est la référence Type 2 lorsqu'il est explicite ; la reconstruction reste une source secondaire non-runtime.

### 11.23.1 — shouldAIRecover : seuils et probabilités de décision
- Guide : si l'IA est empoisonnée gravement (Toxic), la fonction retourne False ; si les dégâts max du joueur sont au moins égaux aux PV récupérés, False. Si l'IA est plus rapide : si le joueur tue avant soin mais pas après, True ; sinon, si le joueur ne peut pas tuer, entre 40 % et 66 % PV : 50/50 ; sous 40 % : True. Si l'IA est plus lente : sous 70 % PV, 75/25 ; sous 50 %, True. Sinon False.
- Code : shouldAIRecover reproduit cette structure, avec HP% tronqué à l'entier, récupération HP tronquée à l'entier, seuils <66 et >40, <=40, <70, <50, et test des dégâts du joueur contre le montant récupéré.
- Classement : SOURCE_PARTIAL à SOURCE_VERIFIED pour les seuils/probabilités. L'usage de troncatures entières est une décision d'implémentation du calculateur ; le guide ne documente pas la précision numérique ni les règles d'arrondi. Ne pas importer cette troncature comme fait runtime.

### 11.23.2 — Recovery Moves : score et refus
- Guide : Recover, Slack Off, Heal Order, Soft-Boiled, Roost, Strength Sap : +7 si la fonction décide de récupérer, +5 sinon ; full HP = -20 ; 85 % ou plus = -6.
- Code : reproduit ces scores et filtres. Il représente la décision de soin sous forme d'une distribution de taux, puis ajoute +2 à la branche True au socle +5.
- Rest : guide +5 si la fonction dit non ; si elle dit oui, +7, ou +8 avec une condition de soutien (objet de réveil, Sleep Talk/Snore, Shed Skin/Early Bird, Hydration sous pluie). Le code compose +5, +2 conditionnel à shouldAIRecover, puis +1 supplémentaire si restIncentive ; correspondance de structure constatée.
- Classement : SOURCE_VERIFIED pour la règle de score documentée ; précision de la distribution interne du calculateur = RECONSTRUCTION_DETAIL, non preuve de la distribution exacte du runtime.

### 11.23.3 — Soin solaire : divergence claire
- Guide : sous soleil, Morning Sun/Synthesis/Moonlight utilisent la fonction de soin avec récupération 67 %. Si soleil absent, ou décision de soin initiale négative, recalcul comme une récupération standard de 50 %.
- Code : le commentaire TODO précise que la partie solaire est provisoire ; le code appelle shouldAIRecover(..., 1, ...), donc 100 % de récupération, au lieu de 0,67. Si cette vérification ne renvoie pas True, le move est redirigé vers la branche de soin standard à 50 %.
- Classement : SOURCE_VERIFIED pour 67 % puis fallback 50 % dans le guide ; RECONSTRUCTION_DIVERGENCE explicite pour le paramètre 1.0 du code. Le Type 2 doit utiliser 67 %, jamais le TODO du calculateur.

### 11.23.4 — Switch volontaire : restriction Singles et divergence entre copies
- Guide 904097426 : hard switch normalement évité ; seulement si tous les moves utilisables sont inefficaces (score <= -5), si un remplaçant est plus rapide et survit à un OHKO adverse ou plus lent et ne subit pas de 2HKO, et si l'actif n'est pas sous 50 % PV ; chance de 50 %. Le remplaçant vient du Post-KO switch AI, sous réserve du même filtre de survie/vitesse. En doubles, pas de switch sauf situations niche comme Perish Song.
- Copie 704690038 : présente les conditions mais ne reproduit pas explicitement la restriction Singles only / l'exception doubles Perish Song. La divergence de portée entre copies demeure SOURCE_CONFLICT ; le Type 2 doit la garder visible plutôt que trancher arbitrairement.
- Le code ai.ts examiné ne fournit pas de sélecteur général de hard switch : ses références à switch sont principalement Switcheroo/Trick ou effets de moves. Cela ne prouve pas l'absence de switching dans d'autres modules de la reconstruction.
- Le Post-KO Switch-in AI est une règle distincte de sélection du remplaçant, déjà décrite en §11.15 ; ne pas confondre choix du switch et choix d'un move pendant un tour normal.

### 11.23.5 — Memento et Destiny Bond
- Memento guide : moins de 10 % PV +16 ; moins de 33 % +14 (70 %)/+6 (30 %) ; moins de 66 % +13 (50 %)/+6 (50 %) ; sinon +13 (5 %)/+6 (95 %) ; jamais si dernier Pokémon IA.
- Code : mêmes seuils et distributions (scores représentés comme socle +6 et bonus additionnels), refus -40 lorsque dernier Pokémon. Concordance de la distribution et du filtre, avec réserve que le guide formule des scores totaux.
- Destiny Bond guide : si l'IA est plus rapide et meurt de l'attaque adverse, +7 (~81 %)/+6 (~19 %) ; si plus lente +5/+6 (50/50). La branche code correspondante est une comparaison de score conditionnelle ; aucune conclusion supplémentaire sur les mécanismes d'exécution/résolution ne peut être déduite.
- Classement : SOURCE_VERIFIED pour le barème Memento et ses seuils ; SOURCE_PARTIAL pour Destiny Bond tant que les interactions avec l'ordre de résolution et les actions simultanées ne sont pas spécifiées.

### 11.23.6 — Taunt et Encore : ce qui est défini et ce qui reste ouvert
- Taunt : guide 904097426 inclut +9 si le joueur a Trick Room et que TR n'est pas actif ; +9 si le joueur a Defog, Aurora Veil est actif et l'IA est plus rapide ; +5 sinon. Guide 704690038 reprend les deux conditions. Code : reproduit ces deux prédicats et +9/+5 ; ajoute -40 si le joueur est déjà sous Taunt. Concordance des règles positives ; filtre déjà Taunted = détail de reconstruction/filtre d'utilité.
- Encore : guide +7 si IA plus rapide et Encore encouragé ; si IA plus lente, +6/+5 (50/50) ; refus si cible déjà Encored ou à son premier tour de présence. Le guide ne donne pas de score pour IA plus rapide sans incitation. Code commente explicitement cette lacune et suppose implicitement le score par défaut (pas de bonus spécifique) ; il n'ajoute pas de branche score pour ce cas. Ne pas traiter cette hypothèse de code comme une règle confirmée.
- Le guide ne donne pas la liste exhaustive des moves encouragés par Encore ; l'algorithme complet de qualification demeure SOURCE_PARTIAL/UNKNOWN.

### 11.23.7 — Filtres, ordre et limites
- La comparaison renforce la nécessité de distinguer filtre d'inutilité, score de move, probabilité et contexte cible. Par exemple, -20 pour soin à PV max, -6 à partir de 85 %, refus de switch si tous les moves sont inefficaces et score de Memento dernier Pokémon ne sont pas une même mécanique.
- Le guide ne définit pas le scheduler de tour, le moment de revalidation des choix, la résolution des K.-O. simultanés, ni les effets d'un switch ou d'un changement de cible sur une action déjà sélectionnée.
- Aucun code exécuté ; aucun test moteur, fixture, benchmark ou test de comportement effectué. Lecture statique uniquement.

### 11.23.8 — Conséquence profils
- Type 2 : suivre les valeurs explicites du guide (dont soin solaire 67 %, conditions de soin, Memento, Taunt/Encore) et conserver SOURCE_CONFLICT sur la portée du switch en doubles.
- Type 1 : aucune simplification choisie ; la dérivation reste postérieure à la stabilisation Type 2.
- Les données d'équipes, sets, movesets et roster Sunset Arise manquent toujours ; aucune transposition automatique des données Run & Bun.



## 11.24 — Ciblage, immunités, Counter/Mirror Coat et changements forcés (22 décembre 2026)

**Périmètre.** Comparaison documentaire du guide Croven 1.07 et lecture statique de SynchEleven/rnb-calc-ultimate, calc/src/ai.ts (blob SHA f60db1264b0a53b10f7e5c9ebec224ffc4bc5c28). Le guide avertit qu'il n'est pas exhaustif. Le code communautaire n'est pas le runtime original.

### 11.24.1 — Modèle de ciblage : preuve limitée au couple move-cible
- Le guide affirme qu'en doubles chaque move est évalué contre chaque cible possible et que le couple move + cible au score maximal est choisi. Il ne publie pas l'algorithme complet de génération des cibles légales, la priorité entre cibles, ni les règles de revalidation.
- La reconstruction ai.ts consomme des résultats de dégâts déjà construits et utilise un défenseur joueur de référence (moves[0].defender dans plusieurs calculs communs). Cela prouve une dépendance à un objet défenseur dans ce module, pas la complétude du moteur de ciblage en amont.
- Il reste impossible de déduire de ce fichier seul le traitement runtime de cibles alliées/adverses, slots vacants, redirection, immunités de terrain, cibles devenues invalides, ou re-ciblage après K.-O. : UNKNOWN / frontière hors module.

### 11.24.2 — Counter et Mirror Coat : divergence substantielle de filtre
- Guide : base +6. Si le joueur peut mettre K.-O. l'IA et que l'IA ne possède pas Sturdy/Focus Sash actif, appliquer -20. Si l'IA possède Sturdy/Sash, est à 100 % PV, et que le joueur n'a que des attaques du split correspondant, +2. Si le joueur ne peut pas mettre K.-O. et n'a que le split correspondant, +2 avec ~80 % de probabilité. Indépendamment : -1 à 25 % si l'IA est plus rapide et -1 à 25 % si le joueur possède des moves de statut.
- Code : ajoute -20 dès que Sturdy/Sash à 100 % n'est pas présent, ou en cas de K.-O. joueur, immunité, ou absence de move du split correspondant. Cela signifie que la reconstruction refuse aussi Counter/Mirror Coat à -20 dans des situations où le guide décrit seulement le score de base +6 (par exemple, cible ne pouvant pas mettre K.-O. l'IA mais IA sans Sturdy/Sash).
- Code : reconnaît Ghost immunisant Counter et Dark immunisant Mirror Coat ; ces immunités correspondent à la légalité de ces moves. Il exige également que tous les moves adverses soient du split correspondant ET aient une puissance positive pour qualifier playerOnlyHasMovesOfCorrespondingSplit; le guide dit « only has moves of the corresponding split » sans préciser explicitement la façon de traiter les moves de statut. C'est donc une divergence d'interprétation possible, pas une preuve définitive.
- Classement : SOURCE_VERIFIED pour le barème guide ; RECONSTRUCTION_DIVERGENCE pour le filtre -20 plus large ; SOURCE_PARTIAL pour la définition exacte d'une équipe « only [physical/special] moves » lorsque des moves de statut sont présents.

### 11.24.3 — Prédicats de K.-O. et de survie : limites de l'abstraction
- Le code calcule aiDeadToPlayer à partir du plus haut jet de dégâts observé et des PV courants, avec exception Sturdy/Sash seulement si PV courants = PV max. Il calcule aussi des indicateurs 2HKO/3HKO par multiplication du plus haut jet.
- Ces indicateurs alimentent setup, Counter/Mirror Coat et d'autres branches. Le guide décrit des résultats tactiques (peut mettre K.-O., 2HKO, 3HKO) mais ne spécifie pas que le runtime emploie ce calcul simplifié ou ces comparaisons exactes.
- Ne pas confondre « K.-O. possible par une attaque donnée », « maximum des jets calculés », « capacité de survie avec Sturdy/Sash », et « prédicat de filtre move-cible ». Les interactions multi-coups, dégâts résiduels, priorités, protection, redirection et actions simultanées demeurent séparément incomplètes.

### 11.24.4 — Encore et cible déjà engagée
- Guide : Encore n'est pas utilisé si la cible est déjà Encored ou si elle est à son premier tour de présence ; la liste des moves encouragés est très longue et non publiée, essentiellement des moves non offensifs.
- Code : playerFirstTurnOut est utilisé comme filtre -40 avec commentaire indiquant qu'il inclut aussi le cas déjà Encored ; encoreIncentive est un booléen fourni en amont. La génération de la liste de moves encouragés n'est pas dans le bloc de scoring observé.
- Classement : SOURCE_VERIFIED pour les deux refus et la nature générale de la liste ; UNKNOWN pour l'inventaire complet des moves encouragés et le calcul amont du booléen.

### 11.24.5 — Changements forcés et moves qui déplacent une cible
- Le guide Croven 1.07 consulté ne fournit pas de barème dédié exhaustif pour Roar, Whirlwind, Dragon Tail, Circle Throw, phazing, Eject Button, Red Card ou effets similaires. Il ne documente pas non plus la manière dont une cible déplacée affecte une action déjà choisie.
- La lecture statique du module ai.ts ne révèle pas de branche générique de sélection de cible pour les changements forcés. L'absence d'une branche dans ce fichier ne prouve pas l'absence de logique dans le reste du calculateur, et encore moins dans le jeu original.
- Statut : UNKNOWN pour scoring propre aux phazing moves, sélection de la cible entrante, priorités/échecs, et invalidation/recalcul des actions concurrentes. Ne pas inventer de bonus ou pénalité Type 2.

### 11.24.6 — Conséquence profils et questions ouvertes
- Type 2 : appliquer le barème Counter/Mirror Coat du guide, sans reproduire le filtre trop large de la reconstruction ; conserver les immunités de type comme contrainte de légalité ; garder l'ambiguïté moves de statut dans le split en SOURCE_PARTIAL.
- Type 2 : conserver le ciblage doubles par couple move-cible, mais ne pas inventer scheduler, retargeting, sélection de cibles forcées, ou revalidation.
- Type 1 : aucune simplification choisie avant stabilisation Type 2.
- Les données Sunset Arise (roster, movesets, talents, objets, formes) restent nécessaires pour instancier les profils sans hypothèses.
- Lecture statique uniquement : aucun code exécuté, test moteur, fixture ou benchmark.



## 11.25 — Immunités, objets, statuts persistants, dégâts résiduels et priorité (22 décembre 2026)

**Périmètre.** Lecture statique de SynchEleven/rnb-calc-ultimate, calc/src/ai.ts, blob SHA f60db1264b0a53b10f7e5c9ebec224ffc4bc5c28, croisée avec le guide Croven 1.07. La reconstruction communautaire n'est pas le runtime original. Les scores/branches observés dans son code ne deviennent donc pas automatiquement des règles Type 2.

### 11.25.1 — Dégâts résiduels et refus de Protect
- La fonction communautaire getAiDeadToSecondaryDamage calcule les dégâts de statut Burn (floor(maxHP/16)), Poison (floor(maxHP/8)) et Toxic (floor(maxHP/16) multiplié par toxicCounter), puis ajoute Sand/Hail à floor(maxHP/16) si l'acteur n'est pas immunisé.
- Immunités météo codées : Sand par types Rock/Steel/Ground, Sand Force/Rush/Veil, Magic Guard, Overcoat ou Safety Goggles ; Hail par type Ice, Ice Body, Snow Cloak, Magic Guard, Overcoat ou Safety Goggles.
- Le helper retourne vrai si les dégâts ainsi additionnés atteignent les PV courants. La branche Protect/King's Shield/Spiky Shield/Baneful Bunker/Detect applique alors -20, ou -20 également si Protect a déjà été utilisé pendant les deux tours précédents.
- Limite : ce helper ne calcule pas explicitement Leech Seed, Curse, Perish Song, Yawn, infatuation, dégâts d'objets ou autres effets résiduels. Il ne faut pas en conclure que le runtime les ignore : le guide mentionne d'autres états dans les incitations/désincitations Protect, et une partie du signal arrive au code via protectIncentive/protectDisincentive calculés ailleurs.
- Le guide distingue la décision de ne pas protéger parce que des dégâts secondaires vont mettre l'IA K.-O. des modificateurs de score selon les états. La reconstruction ne prouve pas que tous ces prédicats sont équivalents.

### 11.25.2 — Filtres d'applicabilité statut / poudre / Leech Seed
- Le module communautaire ajoute -50 aux moves Powder contre type Grass, Overcoat ou Safety Goggles ; -40 aux moves de la liste statusApplyingMoves si la cible a déjà un statut ; -20 à Leech Seed contre type Grass ; -50 à First Impression hors premier tour de présence.
- Ces règles sont des filtres d'applicabilité/efficacité dans cette reconstruction, pas des scores tactiques positifs. Le guide explique qu'un filtre général de move inutile existe, mais précise qu'il n'énumère pas tous les cas intuitifs.
- Le code vérifié ne démontre pas l'exhaustivité des listes powderMoves/statusApplyingMoves ni la prise en charge de toutes les immunités de statut (type, capacité, terrain, objet). Ces listes sont des dépendances amont à auditer avant toute comparaison complète.
- Le code ajoute aussi +6 à Smack Down/Thousand Arrows lorsque la cible est Flying ou possède Levitate. Cette branche ne suffit pas à décrire tous les cas de grounding (Air Balloon, Magnet Rise, Telekinesis, effets de terrain, etc.).

### 11.25.3 — Priorité et Psychic Terrain
- Le guide décrit +11 additif pour les attaques prioritaires lorsque l'IA est plus lente et menacée de K.-O. par le Pokémon joueur.
- La reconstruction ajoute +11 sous ce prédicat et -40 aux moves de priorité positive lorsque Psychic Terrain est actif. Elle traite aussi Grassy Glide comme prioritaire sous Grassy Terrain pour le bonus +11, mais le filtre -40 observé teste move.priority > 0 et non ce prédicat effectif spécifique.
- Le décalage montre que le code sépare la priorité native du move et l'exception contextuelle Grassy Glide. Il ne prouve pas que le jeu original utilise le même ordre de filtres.
- Queenly Majesty, Dazzling et Armor Tail ne sont pas visibles dans les branches recherchées de ce module. Leur absence ici n'établit ni oubli du jeu original ni absence d'un filtre dans les calculs de légalité amont.
- Le guide et le code ne suffisent pas à établir les interactions complètes avec priorité négative, Prankster, statut, terrains, protection, capacités d'annulation de priorité ou ciblage doubles.

### 11.25.4 — Objets et capacités défensives : preuves circonscrites
- Objets/capacités explicitement observés dans les branches de ce module : Safety Goggles (météo et poudre), Focus Sash/Sturdy (survie, Counter/Mirror Coat et setup), Terrain Extender (score de pose terrain), Black Sludge/Toxic Orb/Flame Orb/Iron Ball/Lagging Tail/Sticky Barb (Trick/Switcheroo), Light Clay (écrans), items de soin du sommeil pour Rest.
- Capacités explicitement observées dans les filtres ciblés : Magic Guard/Overcoat (dégâts météo), Ice Body/Snow Cloak, Sand Force/Sand Rush/Sand Veil, Sturdy, Unaware, Contrary/Clear Body/White Smoke, Shell Armor/Battle Armor, Merciless, Shed Skin/Early Bird/Hydration.
- Cette liste est seulement l'inventaire des références relevées dans les blocs inspectés ; elle ne constitue pas une liste exhaustive des capacités/objets qui affectent les calculs de dégâts ou la légalité. Les interactions via moteur de dégâts peuvent être en dehors de ai.ts.

### 11.25.5 — Taxonomie des filtres à préserver
Pour la future spécification, conserver des couches distinctes :
1. **Légalité/ciblage** : une action ou une cible est-elle permise (immunité, cible valide, priorité neutralisée) ?
2. **Applicabilité/utilité** : le move peut-il avoir son effet dans l'état courant (statut déjà présent, Powder immunisé, First Impression hors fenêtre) ?
3. **Score tactique** : score de base, bonus conditionnel et tirage probabiliste.
4. **Risque de fin de tour** : dégâts résiduels et survie, notamment pour Protect.
Un -50, -40, -20 ou un rejet upstream ne doit pas être fusionné arbitrairement dans un score Type 2 si le guide ne le justifie pas.

### 11.25.6 — Conséquence profils et limites
- Type 2 : garder les règles explicites du guide ; documenter les filtres d'immunité comme conditions de légalité/applicabilité, sans importer les valeurs -50/-40/-20 de la reconstruction comme barème runtime.
- Type 2 : pour Protect, garder les états explicitement listés par le guide et séparer le test « dégâts secondaires létaux » des modificateurs de score. Les cas non explicités restent UNKNOWN.
- Type 1 : aucune atténuation choisie à ce stade.
- Aucun code exécuté, fixture, test moteur ou benchmark. Les listes complètes d'immunités et de capacités restent à vérifier dans les données de combat / calculateur de dégâts et les sources originales.



## 11.26 — Distribution des dégâts, critiques, multi-coups et fiabilité du prédicat K.-O. (22 décembre 2026)

**Sources inspectées.** SynchEleven/rnb-calc-ultimate, README.md (SHA c036233261015eb63c5aa77731063f26f11551e7), calc/src/ai.ts (lecture statique), calc/src/test/ai.test.ts (SHA f6fe69bbdb0b684e56a29c8d59f748604165480f), calc/src/mechanics/gen789.ts (SHA e0476490dbed77f8fe7c370bf988f0d2c9304713). Cette reconstruction est un outil communautaire, non le code runtime Run & Bun. Les tests cités sont des tests écrits dans le dépôt, non exécutés dans cette mission.

### 11.26.1 — Construction de la distribution de dégâts et choix du maximum
- calculateHighestDamage construit une distribution pour chaque move à partir de damageRolls(), tronque chaque jet aux PV courants de la cible, puis forme les combinaisons cartésiennes des distributions candidates.
- Le module identifie le jet maximum entre les moves offensifs admissibles. Si plusieurs moves atteignent ce maximum, il répartit la masse de probabilité entre eux dans cette reconstruction.
- Le score du meilleur dégât est transformé en +6 dans 80 % des cas et +8 dans 20 % des cas, via une expansion explicite de la masse probabiliste. Les bonus K.-O. et autres branches sont ensuite combinés avec ces scores.
- La distribution résultante est une distribution de probabilités de sélection de move de la reconstruction, pas une preuve que le runtime utilise un RNG uniforme, les mêmes corrélations, ou la même séquence d'appels aléatoires.
- Le guide 1.07 décrit le +6/+8 et la sélection du meilleur score, mais ne documente pas l'algorithme de distribution complète, les corrélations des jets, ni la distribution exacte du tirage final ex æquo.

### 11.26.2 — Critiques : traitement explicitement non résolu
- Le code ajoute +1 à 50 % aux moves d'un ensemble hardcodé de moves à haut taux de critique lorsqu'ils sont super efficaces. Cette liste comprend notamment Aeroblast, Air Cutter, Blaze Kick, Crabhammer, Cross Chop, Leaf Blade, Night Slash, Psycho Cut, Shadow Claw, Slash, Spacial Rend et Stone Edge.
- Ce bonus de score ne constitue pas un calcul de probabilité de critique dans le modèle de dégâts. Le README indique explicitement que la gestion des critiques par l'IA reste à résoudre et suggère de désactiver les critiques sauf cas où elles sont garanties.
- calculateHighestDamage contient un commentaire proposant de désactiver les critiques sauf cas garantis. Le calcul du plus haut jet du joueur tente aussi de ramener un jet critique à une valeur non critique en divisant par 1,5 (et une seconde fois pour Sniper), avec un TODO explicite pour ne pas appliquer ce correctif si le critique est garanti.
- Ne pas assimiler la branche +1/50 % du guide à une distribution complète de dégâts critiques. Les critiques garantis, les talents/objets, les dégâts critiques dans les tests K.-O. et leur interaction avec Sturdy/Sash restent insuffisamment prouvés.
- Statut Type 2 : conserver uniquement le bonus tactique high-crit explicitement décrit par le guide ; ne pas inventer une politique globale de critique.

### 11.26.3 — Multi-coups : multiplication fixe et approximation
- Le module classe explicitement une liste de moves à deux coups et une liste de moves à trois coups. Pour les moves de la seconde liste, Skill Link force 5 coups ; sinon le code multiplie par 3.
- Triple Axel suit une voie spéciale : le code recalcule successivement des dommages à 20, 40 et 60 de puissance puis additionne les jets correspondants.
- La multiplication fixe ne modélise pas la distribution de nombre de coups variable pour les moves ordinaires à 2–5 coups ; le nombre de coups retenu n'est pas tiré dans cette fonction.
- Le README identifie explicitement Pin Missile et les moves multi-coups similaires comme nécessitant une mise à jour des calculs pour le scoring IA ; Triple Axel/Triple Kick sont signalés comme fragiles/buggés dans le projet.
- Le code applique également une multiplication simplifiée aux jets du joueur lorsqu'il calcule le maximum de dégâts reçu par l'IA. Cela propage l'approximation dans les prédicats de K.-O. et de setup.
- Le guide 1.07 ne fournit pas une formule multi-coups complète (distribution du nombre de coups, précision par coup, critique par coup, effets interrompant la séquence, arrondis). Type 2 : ne pas extrapoler un multiplicateur fixe à tous les moves multi-coups.

### 11.26.4 — Couche de calcul des dégâts : périmètre Gen 8 de la reconstruction
- Le fichier de tests IA instancie explicitement GenerationNum = 8 ; la routine de dégâts importée dans le module AI est calculateSMSSSV avec Generations.get(8).
- La routine de dégâts traite de nombreux modificateurs (capacités neutralisées, Mold Breaker/Teravolt/Turboblaze, Merciless, types de moves selon météo/objets, protection, etc.). Cela relève du calculateur de dégâts utilisé par la reconstruction, pas de règles de scoring IA.
- Le README revendique des données Run & Bun personnalisées mais liste des bugs et écarts connus du calculateur (notamment Collision Drive/Electro Drift type check, Triage, statuts et multi-coups). L'existence d'une formule de dégâts riche ne garantit donc pas l'exactitude de tous les cas.
- Aucune preuve dans ces fichiers que le runtime du jeu emploie le même moteur de calcul, la même génération API ou les mêmes arrondis. Garder le moteur de dégâts et la politique de sélection IA comme deux sous-systèmes distincts.

### 11.26.5 — Tests existants : portée de la preuve
- calc/src/test/ai.test.ts contient des tests unitaires qui vérifient notamment que les distributions totalisent environ 1, restent non négatives, favorisent certains moves de dégâts, ajoutent le bonus de priorité, pénalisent certains moves de statut, et donnent une probabilité non nulle à certains moves multi-coups.
- Plusieurs assertions sont qualitatives (probabilité > 0, distribution valide, un move favorisé) et ne comparent pas les décisions à des observations runtime Run & Bun ou à des sorties de référence du jeu.
- Le README reconnaît encore des défauts et TODO majeurs sur critiques, multi-coups, K.-O. d'Explosion/Final Gambit/Rollout, statuts, doubles et effets de fin de tour.
- Statut : preuve que les auteurs ont écrit des tests de cohérence interne ; pas une validation de fidélité au runtime. Aucun de ces tests n'a été exécuté dans la mission IA2.

### 11.26.6 — Conséquence pour Type 2 et Type 1
- Type 2 : séparer (a) calcul de dégâts, (b) extraction des prédicats K.-O./survie, (c) score tactique, (d) tirage/égalité de sélection. Documenter les règles du guide sans importer les approximations de la reconstruction.
- Type 2 : multi-coups et critiques restent PARTIAL/UNKNOWN lorsque le guide ne donne pas la mécanique exacte. Aucune simplification arbitraire.
- Type 1 : les éventuelles réductions de précision/anticipation seront décidées seulement après la référence Type 2 documentée.
- Aucun code exécuté, aucun test exécuté, aucun benchmark ni fixture runtime.


## 11.27 — Effets de fin de tour, objets/capacités et fiabilité du Battle Planner communautaire (22 décembre 2026)

### 11.27.1 — Nouvelle portée inspectée
- Révision statique épinglée du dépôt communautaire `SynchEleven/rnb-calc-ultimate`, commit `830b4c1f807299f25f7d8d88ed6f393e099e236e` : `README.md`, `src/js/battle_planner_logic.js`, `src/js/battle_planner.js` et `calc/src/ai.ts`.
- Cette passe porte sur le simulateur d'état multi-tour, ses effets de fin de tour et son simulateur HP/objets, en plus du moteur de prédiction de move déjà étudié. Lecture du code uniquement : aucune exécution, aucun test.
- Frontière impérative : le Battle Planner simule des conséquences d'état pour explorer des branches de combat ; cela ne démontre pas que l'IA originale choisit ses moves avec ces mêmes routines, ni que le runtime Run & Bun suit exactement ce modèle.

### 11.27.2 — Divergence README ↔ code dans le même snapshot
- Le README du dépôt énumère comme manquants Leech Seed, Curse, Grassy Terrain, Rain Dish, Ice Body, Dry Skin, Poison Heal, Aqua Ring, Ingrain, Flame Orb, Toxic Orb et les baies Figy/Wiki/Mago/Aguav/Iapapa. Pourtant `battle_planner_logic.js`, dans le snapshot inspecté, contient explicitement des traitements pour ces effets.
- Le README affirme aussi que seuls Leftovers, Black Sludge, Sitrus Berry et Oran Berry ont des effets de fin de tour ; le code traite en plus les pinch berries et l'activation Flame Orb/Toxic Orb. Il s'agit d'une divergence documentaire interne au dépôt, pas d'une preuve que les effets sont complets, exacts ou validés.
- Le README présente Focus Band comme non fonctionnel ; le helper `simulateHPAfterDamage` le modélise toutefois comme une survie garantie à 1 PV dès qu'un coup serait fatal, explicitement « worst-case », sans probabilité 10 %. Cette approximation n'est pas un modèle probabiliste fidèle.
- Conclusion : README, simulateur de dégâts, planner d'état et moteur de scoring doivent être audités séparément ; un TODO du README ne suffit pas à prouver l'absence de code, et une branche de code ne suffit pas à prouver sa validité.

### 11.27.3 — Ordre et familles d'effets codés par le planner
Dans `applyEndOfTurnEffects`, l'ordre statique observé est :
1. statuts poison/toxic/brûlure, avec Poison Heal et Magic Guard pour les dégâts indirects de statut ;
2. dégâts météo Sand/Hail, avec immunités de types/capacités codées ;
3. capacités météo Rain Dish, Dry Skin et Ice Body ;
4. Leftovers et Black Sludge ;
5. Sitrus/Oran et pinch berries ;
6. activation Flame Orb/Toxic Orb si le statut est absent ;
7. Leech Seed, Curse, Aqua Ring et Ingrain ;
8. soin du Grassy Terrain ;
9. décrément des compteurs météo, écrans, Tailwind, Trick Room et terrain, puis mise à jour HP%/état K.-O./tours sur le terrain.
- Le code applique notamment Poison Heal à 1/8 max PV, Rain Dish à 1/16 sous pluie, Dry Skin à 1/8 sous pluie ou dégâts 1/8 sous soleil, Ice Body à 1/16 sous Hail/Snow, Leftovers à 1/16, Black Sludge à 1/16 pour Poison et dégâts 1/8 sinon, Leech Seed à 1/8, Curse à 1/4, Aqua Ring/Ingrain/Grassy Terrain à 1/16.
- La branche météo inflige des dégâts de grêle (Hail), mais pas de dégâts de neige (Snow) ; Ice Body peut néanmoins soigner sous Hail ou Snow. Aucun bonus de Défense de type Glace sous Snow n'est appliqué dans cette fonction. Le modèle de météo n'est donc pas une implémentation Gen 9 complète.
- La fonction contient un commentaire mentionnant Solar Power, mais le corps inspecté ne comporte pas de traitement Solar Power. Le commentaire ne doit pas être pris pour une fonctionnalité.
- Wish n'a pas été trouvé dans cette fonction ni dans le helper inspecté : le retard de soin reste non couvert par cette passe.
- L'ordre observé est celui du code communautaire, pas une affirmation sur l'ordre exact du runtime Run & Bun ou sur la séquence officielle Gen 9.

### 11.27.4 — Objets, dégâts et entrée sur le terrain
- `simulateHPAfterDamage` traite Focus Sash à PV max comme survie à 1 PV et consommation de l'objet ; Focus Band comme survie systématique à 1 PV dans le scénario de calcul, sans consommation ; Sitrus/Oran et les pinch berries comme soins déclenchés après dégâts selon les seuils codés.
- Cette simulation est un helper de résolution HP, pas une branche de choix tactique. Elle ne prouve pas que l'IA Run & Bun anticipe tous ces déclenchements, ni que le scoring emploie les mêmes probabilités.
- `applyEntryHazards` contient Stealth Rock, Spikes, Toxic Spikes et Sticky Web, avec immunités simplifiées (Magic Guard, Flying/Levitate, types Poison/Steel) et un tableau d'efficacité Rock limité. Il s'agit d'un sous-ensemble, non d'une implémentation exhaustive de toutes les interactions d'entrée Gen 9.
- Le Post-KO switch-in du planner réutilise le barème déjà étudié, compare les scores des remplaçants et conserve le premier en cas d'égalité dans l'ordre d'équipe ; cela reste une reconstruction communautaire et non une preuve runtime indépendante.

### 11.27.5 — Ce qui relève réellement du scoring IA
- Le guide Croven 1.07 décrit des règles de score directement liées aux objets/capacités : Trick/Switcheroo selon l'objet tenu (Toxic Orb, Flame Orb, Black Sludge, Iron Ball, Lagging Tail, Sticky Barb), Rest selon baies/capacités/synergies, Belly Drum tenant compte de Sitrus Berry, Focus Energy/Laser Focus selon Super Luck/Sniper/Scope Lens/high-crit, et plusieurs filtres d'immunité/état.
- Ces branches doivent rester dans la matrice de scoring par move et être extraites à partir du guide, pas déduites des routines du Battle Planner.
- Les effets de fin de tour peuvent influencer les prédicats de survie/récupération, mais le guide ne donne pas une formule générale de valorisation de chaque effet résiduel. Ne pas inventer de bonus de score pour Poison Heal, Leftovers, Aqua Ring, Grassy Terrain, etc.

### 11.27.6 — Gaps et conséquences pour les deux profils
- La reconstruction communautaire présente des incohérences documentaires et des approximations ; elle ne peut servir d'oracle pour Type 2.
- Type 2 : documenter les interactions d'objets/capacités explicitement mentionnées par le guide, avec leurs conditions et leur place dans le score ; maintenir séparément la simulation Gen 9 des effets de fin de tour, les prédicats K.-O./survie et la décision IA. Les interactions non décrites restent UNKNOWN ou GEN9_REVIEW.
- Type 1 : aucune réduction décidée dans cette passe ; attendre que la référence Type 2 soit suffisamment complète.
- Statut : SOURCE_PARTIAL pour les familles guide/objet ; RECONSTRUCTION_DIVERGENCE pour README/code ; GEN9_REVIEW pour ordre, Snow et interactions résiduelles ; aucun comportement runtime validé.
- Aucun code, test, benchmark ou fixture exécuté.


## 11.28 — Graphe d'appels, intégration du planner et portée des tests d'effets (22 décembre 2026)

### 11.28.1 — Code présent vs chemin d'exécution
- Dans le snapshot communautaire épinglé `830b4c1f807299f25f7d8d88ed6f393e099e236e`, `battle_planner_logic.js` définit `applyEndOfTurnEffects` et l'exporte sur `window.BattlePlannerLogic`.
- `battle_planner_ui.js` définit un relais `applyEndOfTurnEffects(state, gen)` qui appelle l'export si `BattlePlannerLogic` existe. La recherche des occurrences dans ce fichier ne révèle toutefois aucune invocation de ce relais depuis le parcours normal ; `battle_planner.js` ne contient pas d'appel correspondant.
- Des tests dédiés dans `src/js/__tests__/battle_planner_logic.test.js` et `battle_scenarios.test.js` appellent directement `Logic.applyEndOfTurnEffects`. Ils démontrent l'existence de scénarios de test écrits, pas leur exécution dans la mission, ni l'intégration au déroulement UI.
- `coverage-planner/lcov.info` de ce snapshot indique `FNDA:0,applyEndOfTurnEffects` et `FNH:0` pour le fichier logique inspecté. Cet artefact entre en tension avec les appels explicites dans les fichiers de tests ; il peut être ancien, provenir d'une autre commande/suite ou ne pas inclure ces tests. Sans métadonnées de génération et sans exécuter le pipeline, ne pas le présenter comme preuve décisive.

### 11.28.2 — Qualification de preuve
| Élément | État constaté | Ce que cela ne prouve pas |
|---|---|---|
| Fonction `applyEndOfTurnEffects` | SOURCE_CODE_PRESENT / exportée | Pas intégration au tour ni exactitude Gen 9 |
| Relais dans `battle_planner_ui.js` | SOURCE_CODE_PRESENT | Pas d'appel observé au cours normal d'un tour |
| Tests unitaires dédiés | TESTS_WRITTEN | Pas exécutés dans cette mission ; pas validation runtime Run & Bun |
| Couverture LCOV | ARTIFACT_PRESENT, compteurs nuls | Provenance/actualité non établies ; conflit avec les tests visibles |
| Appel depuis l'interface / orchestration | NOT_DEMONSTRATED | Ne pas affirmer que les effets sont effectivement appliqués en simulation normale |

### 11.28.3 — Conséquence pour l'analyse IA
- Les effets d'état de §11.27 ne peuvent être utilisés comme preuve que l'IA sélectionne un move en les anticipant : aucun lien d'appel entre cette fonction de simulation et le moteur de scoring `calc/src/ai.ts` n'a été établi dans cette passe.
- Le fait que des tests invoquent la fonction directement confirme une intention de tester la logique isolée ; il ne confirme ni l'exécution du planificateur complet, ni la fidélité au guide 1.07.
- Type 2 doit donc rester fondé sur les règles explicitement documentées par Croven ; l'impact des résiduels/objets sur la prédiction doit être spécifié seulement lorsqu'une règle de score ou un prédicat est effectivement documenté. Ne pas importer un effet simulé en bonus IA.
- Aucun test, benchmark, build ou scénario n'a été exécuté par IA2. Statuts : SOURCE_CODE_PRESENT, TESTS_WRITTEN, NOT_DEMONSTRATED pour l'intégration, UNKNOWN pour l'usage par l'IA.


## 11.29 — Audit différentiel des interactions objet/capacité dans le scoring (22 décembre 2026)

### 11.29.1 — Périmètre et sources
- Guide Croven Run & Bun 1.07 : copie Scribd 704690038, croisée avec l'index Nuzlocke Atlas ; guide non exhaustif, source descriptive des règles IA, non code runtime.
- Reconstruction communautaire épinglée `SynchEleven/rnb-calc-ultimate`, commit `830b4c1f807299f25f7d8d88ed6f393e099e236e` : `calc/src/ai.ts` (scoring), `src/js/battle_planner_logic.js` (planner), tests du planner. Lecture statique, pas d'exécution.
- Le comparatif porte sur le score de move, pas sur la simple existence de l'effet de l'objet en mécanique Gen 9. Les règles du guide restent la référence Type 2 ; le calculateur n'est qu'une reconstruction.

### 11.29.2 — Trick / Switcheroo : scoring fidèle dans ai.ts, simplifié dans le planner
Guide 1.07 :
- Toxic Orb, Flame Orb ou Black Sludge : score +6 de base, +1 additionnel avec 50% (donc +6/+7).
- Iron Ball, Lagging Tail ou Sticky Barb : +7.
- Tout autre objet : +5.
Code `calc/src/ai.ts` reproduit ces trois branches, dont le +1 à 50% pour le premier groupe.
Code `battle_planner_logic.js` regroupe les six objets dans une même table et renvoie score fixe +7 pour chacun ; il perd la distinction +6/+7 probabiliste du premier groupe.
- Statut : SOURCE_VERIFIED pour le barème guide ; RECONSTRUCTION_DIVERGENCE entre les deux composants communautaires. Type 2 doit conserver les familles et probabilités du guide, sans copier la simplification du planner.

### 11.29.3 — Belly Drum / Sitrus Berry
Guide 1.07 : incapacitation adverse => +9 ; sinon, si le joueur ne peut pas mettre l'IA K.-O. après Belly Drum => +8 ; sinon => +4. Le guide précise explicitement que l'IA tient compte de Sitrus Berry.
- `calc/src/ai.ts` estime le HP après Belly Drum en soustrayant la moitié des PV max et en ajoutant le quart des PV max si Sitrus Berry est tenue ; il compare ensuite le jet de dégâts adverse à ce résultat. Le refus de move inutile est traité séparément.
- La branche Belly Drum de `battle_planner_logic.js` utilise seulement incapacité, `pa.canKO` et scores +9/+8/+4 ; elle ne lit pas l'objet Sitrus dans cette branche.
- Statut : SOURCE_VERIFIED pour l'exception Sitrus ; RECONSTRUCTION_DIVERGENCE. Type 2 doit inclure la récupération Sitrus dans le prédicat de survie propre à Belly Drum, sans en faire un bonus additif autonome.

### 11.29.4 — Focus Energy / Laser Focus
Guide 1.07 : +7 si Super Luck/Sniper, Scope Lens ou move à taux de critique élevé ; sinon +6. Refus si la cible a Shell Armor ou Battle Armor.
- `calc/src/ai.ts` reprend le barème et les capacités/Scope Lens/move high-crit ; il ajoute des refus si Focus Energy est déjà actif (pour Focus Energy) ou si l'IA est menacée de K.-O. par le joueur. Le code lui-même commente que le contrôle `aiDeadToPlayer` n'était pas mentionné dans la documentation.
- `battle_planner_logic.js` ajoute Razor Claw comme objet critique, alors que le guide et `ai.ts` ne citent que Scope Lens ; il n'intègre pas dans la branche visible les refus Focus Energy déjà actif et menace de K.-O.
- Statut : SOURCE_VERIFIED pour le barème guide ; SOURCE_UNDOCUMENTED / RECONSTRUCTION_DIVERGENCE pour le refus anti-K.-O. ajouté par `ai.ts` ; RECONSTRUCTION_DIVERGENCE pour Razor Claw ajouté par le planner. Type 2 suit le guide ; les contrôles supplémentaires de `ai.ts` restent hypothèses de reconstruction tant qu'ils ne sont pas confirmés par une source guide/runtime.

### 11.29.5 — Rest et probabilités de récupération
Guide 1.07 : Rest vaut +5 si la fonction de récupération retourne False ; si elle retourne True, +7, puis +1 supplémentaire lorsque l'IA possède Lum/Chesto Berry, Sleep Talk/Snore, Shed Skin/Early Bird, ou Hydration sous pluie. Le calcul de récupération pour Rest utilise 100% de soin. La fonction documentée distingue les branches rapides/lentes et les probabilités 50%, 75% ou 100% selon HP et dégâts.
- `calc/src/ai.ts` appelle `shouldAIRecover(..., 1, ...)`, puis représente les branches +2 et +1 via des taux de probabilité. La fonction partagée calcule le pourcentage HP tronqué et distingue 50%, 75% et 100% selon les seuils.
- `battle_planner_logic.js` helper `shouldAIRecover` retourne un booléen : il ne restitue pas les probabilités 50% pour le rapide dans la tranche intermédiaire, ni 75% pour le lent dans la tranche correspondante ; il traite la tranche lente sous 70% comme True. Il applique en outre un refus générique à partir de 85% HP dans ce helper, point non décrit pour Rest comme tel dans la branche Rest du guide.
- Statut : SOURCE_VERIFIED pour la structure et les probabilités du guide ; RECONSTRUCTION_DIVERGENCE pour l'approximation binaire du planner. Type 2 conserve la distribution discrète, ne la réduit pas à une moyenne ou un booléen.

### 11.29.6 — Hiérarchie de preuve et règle de conception
- Le scoring `ai.ts` suit mieux ces quatre règles documentées que le scorer du Battle Planner, mais cela ne fait pas de `ai.ts` un oracle du runtime original : le dépôt lui-même se présente comme reconstruction et signale des limites.
- Le Battle Planner est un autre composant et sa fonction `scoreAIMoves` simplifie certaines branches. Ne pas fusionner les deux moteurs ni transférer automatiquement les règles de l'un à l'autre.
- Type 2 : implémenter/documenter seulement les barèmes, conditions et probabilités explicitement confirmés par le guide. Pour Focus Energy, distinguer les règles documentées des refus supplémentaires trouvés dans `ai.ts`. Pour Sitrus, modéliser son effet sur le calcul de survie Belly Drum, pas comme bonus score isolé.
- Type 1 : aucune réduction n'est décidée ici ; attendre la référence Type 2 complète.
- Aucun test, build, benchmark ou scénario exécuté par IA2. Aucun code de jeu modifié.


## 11.30 — Synergies d'objets en doubles, écrans et terrain : compléments différentiels (22 décembre 2026)

### 11.30.1 — Fling, Role Play et Weakness Policy en doubles
Le guide 1.07 documente des règles ciblées, et non des bonus génériques :
- Fling : +12 lorsque l'objet lancé augmente la Vitesse de la cible (ex. Salac Berry), que le partenaire IA tient Weakness Policy et que Fling est super efficace ; +9 lorsque l'effet augmente la Vitesse mais que la condition Weakness Policy/super-efficacité n'est pas réunie.
- Role Play : +9 si le partenaire IA possède Huge Power, Pure Power, Protean ou Tough Claws et que le lanceur ne possède aucune de ces capacités ; sinon -20.
- Shadow Sneak, Aqua Jet et Ice Shard : cas spécial +12 si le partenaire IA tient Weakness Policy et que le move est super efficace sur ce partenaire.
- `calc/src/ai.ts` contient un commentaire explicite indiquant que Fling, Role Play, synergie Weakness Policy, Magnitude et Earthquake en doubles sont laissés de côté. Recherche statique : une occurrence du terme Fling, aucun bloc Role Play ou Weakness Policy.
- `src/js/battle_planner_logic.js` ne contient aucun bloc Fling, Role Play ou Weakness Policy dans le scoring. L'absence dans ces deux composants est une limite de cette reconstruction, pas une preuve d'absence dans le runtime original.
- Statut : SOURCE_VERIFIED pour les règles guide ; RECONSTRUCTION_GAP pour les deux composants communautaires inspectés. Type 2 doit représenter les couples acteur-cible/partenaire correctement, sans transformer ces synergies en bonus simple-cible.

### 11.30.2 — Light Screen / Reflect et Light Clay
Guide 1.07 : base +6 ; si l'adversaire possède un move du split correspondant, +1 si Light Clay est tenu, puis un autre +1 à 50%.
- `calc/src/ai.ts` reprend cette distribution : +6 de base, +1 garanti avec Light Clay si le split correspondant existe, et +1 additionnel avec probabilité 50% dans cette même condition.
- `battle_planner_logic.js` ajoute +1 dès qu'un move du split correspondant est présent, puis +1 supplémentaire avec Light Clay, les deux de façon déterministe. Sans Light Clay, il retourne +7 fixe au lieu de +6/+7 ; avec Light Clay, +8 fixe au lieu de +7/+8.
- Statut : SOURCE_VERIFIED pour le barème guide ; RECONSTRUCTION_DIVERGENCE pour la simplification probabiliste du planner. Type 2 conserve les deux incréments et le tirage 50%, sans moyenne.

### 11.30.3 — Terrain Extender et terrain déjà actif
- Guide : un move de terrain vaut +9 avec Terrain Extender, +8 sans ; le move n'est pas utilisé si un terrain est déjà actif (règle d'inutilité décrite dans le bloc terrain du guide).
- `calc/src/ai.ts` applique +9/+8 et -40 si un terrain existe déjà.
- `battle_planner_logic.js` applique +9/+8 selon l'objet dans son bloc de scoring ; aucune vérification du terrain déjà actif n'apparaît dans ce bloc. L'existence d'un filtre global équivalent n'a pas été démontrée.
- Statut : SOURCE_VERIFIED pour la règle ; RECONSTRUCTION_PARTIAL pour le planner. Le -40 de `ai.ts` est une valeur de reconstruction, tandis que le guide décrit un filtre d'inutilité : ne pas convertir automatiquement ce score en valeur normative Type 2.

### 11.30.4 — Meteor Beam comme contrôle concordant
- Guide : +9 si Power Herb, -20 sinon.
- `calc/src/ai.ts` et `battle_planner_logic.js` reproduisent tous deux cette branche objet-score. C'est un cas de concordance des reconstructions avec le guide, mais pas une validation runtime.

### 11.30.5 — Conséquences de conception
- Les synergies doubles sont des règles de ciblage partenaire spécifiques ; elles exigent de préserver l'identité du partenaire allié, la cible de Fling et la relation de super-efficacité.
- Les probabilités de Light Clay doivent rester discrètes (50%), pas être converties en score moyen.
- Distinguer filtre d'inutilité « terrain déjà actif » du score +8/+9, comme pour les autres filtres du §11.13.
- Aucun test, build, benchmark ou scénario exécuté ; aucun code de jeu modifié. Type 1 non conçu.

## 11.31 — Audit du code Post-KO switch-in du Battle Planner communautaire (22 décembre 2026)

### 11.31.1 — Périmètre et provenance
- Snapshot inspecté : `SynchEleven/rnb-calc-ultimate`, commit `830b4c1f807299f25f7d8d88ed6f393e099e236e`.
- Fichiers : `src/js/battle_planner_logic.js`, fonctions `scoreAISwitchIn` (lignes 683–738) et `predictAISwitchIn` (741–809) ; `src/js/battle_planner_ui.js`, fonction `calcBestDamageForAI` (5280–5309) et appel `tryPredictP2SwitchIn` (5316–5323).
- Lecture statique uniquement. Ce composant appartient au Battle Planner communautaire ; il n'est ni `calc/src/ai.ts` ni le runtime original Run & Bun. Le README du même dépôt continue d'indiquer le Post-KO switch-in AI comme fonctionnalité manquante dans le calculateur de prédiction de moves. La présence d'un helper séparé dans le planner n'annule pas cette distinction de périmètre.

### 11.31.2 — Barème de remplacement réellement codé
Le helper applique les règles suivantes, dans cet ordre :
1. Ditto reçoit directement 2.
2. Wynaut/Wobbuffet : si le candidat est plus lent (ou à vitesse égale, car le test utilise `>=`) et peut être mis K.-O. par le meilleur dégât du joueur, score 0 ; sinon score 2.
3. Autres espèces :
   - +5 si le candidat est plus rapide et met K.-O. le Pokémon joueur ;
   - +4 s'il est plus lent, met K.-O. le joueur et ne se fait pas mettre K.-O. ;
   - +3 s'il est plus rapide et son meilleur dégât représente un pourcentage de PV supérieur au meilleur dégât du joueur sur lui ;
   - +2 si plus lent et meilleur pourcentage de dégâts ;
   - +1 s'il est plus rapide sans les conditions précédentes ;
   - -1 s'il est plus lent et se fait mettre K.-O. ;
   - 0 par défaut.
4. La liste des candidats exclut le slot K.-O. et les Pokémon à 0 PV. Aucun candidat donne `null` ; un seul candidat est retourné directement avec score 0.
5. Les candidats sont parcourus dans l'ordre d'équipe. Le meilleur n'est remplacé que si le score suivant est strictement supérieur (`>`, pas `>=`) : une égalité conserve donc le premier candidat rencontré. La liste de scores affichée est ensuite triée par score décroissant.

### 11.31.3 — Comment les dégâts sont estimés
`calcBestDamageForAI` parcourt les attaques de l'acteur, ignore les entrées vides, les moves de statut et ceux sans puissance de base, calcule chaque attaque avec le calculateur embarqué et conserve uniquement le jet maximal (`range.max`). Les erreurs de calcul d'un move sont silencieusement ignorées. Le pourcentage comparé est ce maximum divisé par les PV max du défenseur.

Cette abstraction ne démontre pas la prise en compte de la précision, des PP, de la légalité tactique, des dégâts d'entrée, des statuts, des effets résiduels, de la consommation d'objets, des variations de dégâts, de la distribution multi-coups ou de la probabilité de survie. Elle n'est donc pas équivalente à une simulation complète du combat.

### 11.31.4 — Comparaison avec la feuille Post-KO publiée
| Point | Feuille / transcription Post-KO | Helper du planner inspecté | Qualification |
|---|---|---|---|
| Barème générique | +5, +4, +3, +2, +1, 0, -1 selon vitesse, K.-O. et dégâts relatifs | Même structure de scores et mêmes grandes conditions | Concordance de transcription, pas preuve runtime |
| Égalité | Premier Pokémon dans l'ordre d'équipe | Premier candidat conservé si score égal | Concordance |
| Ditto | +2 | +2 inconditionnel | Concordance du score ; portée « inconditionnel » à ne pas étendre au runtime |
| Wynaut/Wobbuffet | +2 sous condition | +2 sauf candidat plus lent/à égalité et OHKO par le joueur | Concordance partielle ; le traitement exact de l'égalité de vitesse diffère du test générique |
| Vitesse égale | Le guide général dit que les égalités favorisent l'IA pour les scores rapides ; la feuille Post-KO ne clarifie pas explicitement l'opérateur dans tous les cas | Le test générique utilise strictement `>` ; l'égalité tombe donc dans la branche « non plus rapide » | UNKNOWN pour la règle Post-KO originale ; ne pas importer l'opérateur du helper |
| Dégâts | Pourcentages et capacité de K.-O. | Maximum de dégâts calculé par move, rapporté aux PV max | Méthode communautaire simplifiée ; détails runtime inconnus |
| Entrée sur le terrain | Score d'entrée et ordre d'équipe documentés | Le helper n'expose pas de calcul de hazards ou d'effets d'entrée dans son score | Couverture du planner non exhaustive |

### 11.31.5 — Portée et limites de la preuve
- Ce code confirme qu'une reconstruction communautaire a implémenté un prédicteur Post-KO distinct du moteur de scoring des moves.
- Il ne permet pas d'affirmer que le runtime Run & Bun utilise exactement ce code, ni que le helper couvre les doubles, les entrées avec hazards ou les effets de terrain.
- Il ne résout pas le conflit déjà enregistré sur le switch volontaire en doubles, ni les règles de choix conjoint de plusieurs remplaçants.
- Il ne valide pas l'égalité de vitesse Post-KO : le helper générique utilise `>`, tandis que la règle de vitesse tie du guide de scoring ne peut pas être automatiquement transférée au barème Post-KO.
- Pour Type 2, conserver le barème publié comme règle documentée, mais garder UNKNOWN les opérateurs non explicités, les détails de calcul des dégâts et les interactions d'entrée. Ne pas copier le helper communautaire comme oracle.
- Type 1 reste en attente de la référence Type 2 suffisamment complète ; aucune atténuation n'est définie ici.

**Statut :** SOURCE_VERIFIED pour le barème tel que publié dans la feuille Post-KO ; SOURCE_CODE_PRESENT pour le helper du planner ; PARTIAL / UNKNOWN pour l'équivalence runtime, les égalités de vitesse, les dégâts d'entrée, les doubles et les remplacements multi-slots. Aucun code, test, benchmark ou scénario n'a été exécuté par IA2.


## 11.32 — Registre des rencontres adverses : première extraction des cartes Boss (22 décembre 2026)

Le registre dédié `docs/battle/B5_RUN_AND_BUN_ENCOUNTER_REGISTER.md` ouvre le rapprochement adversaire par adversaire entre les équipes publiées Run & Bun 1.07 et les branches de décision documentées. Première tranche extraite de la page Atlas contrôlée contre 1.07 : Team Aqua Grunt Petalburg Woods, Team Aqua Grunt Museum #1, Team Aqua Grunt Museum #2 et Leader Brawly.

### 11.32.1 — Couverture extraite

| Rencontre | Équipe publiée | Branches présentes dans les movesets/sets | Réserves |
|---|---|---|---|
| RB-ENC-001 Petalburg Woods | Carvanha 11, Croagunk 12, Exeggcute 11 | Aqua Jet, Fake Out, Leech Seed, Stun Spore, Poison Fang/Poison Touch, Bullet Seed ; Oran/Salac, Harvest, Rough Skin | Format, PP, état de combat et cumul inconnus |
| RB-ENC-002 Museum #1 | Murkrow 15, Skrelp 16, Tirtouga 16 | Protect, Toxic, Aqua Jet, Brine ; Insomnia, Poison Point, Solid Rock ; Lum/Black Sludge/Rindo | Format, seuil Brine et traitement des objets passifs inconnus |
| RB-ENC-003 Museum #2 | Mareanie 16, Frillish 15, Whirlipede 16 | Toxic/Venoshock/Merciless, Baneful Bunker, Soak, Hex, Recover, Pin Missile, Rollout, Speed Boost | Séquencement poison/Hex, cumul, état de cible et RNG inconnus |
| RB-ENC-004 Leader Brawly | Kubfu 20, Lopunny 19, Combusken 20, Hitmontop 20, Poliwhirl 19, Scraggy 21 | Sucker Punch, Mach Punch, Fake Out, Pursuit, Work Up, Power-Up Punch, Speed Boost, Rest, Double Kick ; Eject Button | Format, activation Eject Button et scheduler inconnus |

Les champs détaillés (capacités, objets, natures et attaques) sont recopiés dans le registre avec l'ordre source. Les attaques et capacités sont des indicateurs de couverture potentielle : elles ne prouvent pas que l'IA les sélectionne dans un état donné.

### 11.32.2 — Conclusions fonctionnelles limitées

1. Une équipe riche en branches (ex. Museum #2) permet de vérifier la couverture des synergies conditionnelles, mais ne révèle pas l'ordre d'évaluation, l'additivité ou la distribution RNG.
2. Les objets tenus listés ne constituent pas une preuve d'un stock d'objets de sac du dresseur.
3. L'objet Eject Button de Lopunny relève d'abord de son déclenchement de combat ; il ne doit pas être confondu avec une décision de switch volontaire ou un remplacement Post-KO.
4. La taille d'une équipe, une attaque spread ou un libellé Boss ne suffit pas à déduire Singles/Doubles. Le format doit être une donnée explicitement publiée.
5. L'index Atlas annonce 436 noms de dresseurs, mais cette première tranche ne couvre que quatre cartes détaillées ; aucune complétude globale n'est revendiquée.

**Statut :** contenu d'équipe SOURCE_VERIFIED via la transcription Atlas de la feuille Trainer Battles ; branches IA potentielles MAPPED_PARTIALLY ; formats, runtime, ordre, cumul et sélection UNKNOWN. Type 2 reste limité aux règles explicites du guide ; Type 1 non abordé. Voir le registre d'encounters pour les champs et les prochaines extractions.


## 11.33 — Registre des rencontres : Roxanne, Chelle et Wattson (22 décembre 2026)

Le registre `B5_RUN_AND_BUN_ENCOUNTER_REGISTER.md` couvre désormais sept cartes Boss. La deuxième tranche ajoute :
- **Roxanne :** Bisharp (Focus Sash), Zygarde-10% (Extreme Speed), Aurorus, Carracosta (Aqua Jet), Lunatone (Weakness Policy, Icy Wind, Hypnosis) et Solrock (Morning Sun).
- **Chelle Daycare :** Lapras (Frost Breath, Sing), Rhydon (Stealth Rock/Rock Slide), Togekiss (Super Luck + Scope Lens + Air Cutter), Vespiquen (Attack Order, Dual Wingbeat), Slowbro-Galar (Quick Draw + Quick Claw, Slack Off) et Delcatty (Fake Out/Last Resort).
- **Wattson :** Magnezone (Sturdy, Custap Berry, Explosion), Lanturn (Thunder Wave), Rotom-Fan (Will-O-Wisp/Hex), Zeraora, Eelektross (Coil) et Ampharos-Mega (Rest/Sleep Talk).

**Enseignements de couverture :** Chelle est un cas utile pour distinguer les déclencheurs de critique (move high-crit, Super Luck, Scope Lens) et éviter un cumul non démontré ; Wattson juxtapose sacrifice, Sturdy, Custap, statut/Hex, setup, soin et Méga-Évolution B7 ; Roxanne réunit priorités, contrôle de vitesse, sommeil, soin et Weakness Policy. Ce sont des familles à couvrir, pas des décisions observées.

Les trois cartes ne déclarent pas explicitement Singles/Doubles. La présence de Discharge, Rock Slide ou d'une équipe de six ne permet pas d'inférer le format. Le registre contient désormais sept cartes détaillées, contre 436 noms indexés au total ; l'extraction reste partielle. Voir fiches RB-ENC-005 à RB-ENC-007.


## 11.34 — Registre des rencontres : trois branches Rival et Norman (22 décembre 2026)

Le registre `B5_RUN_AND_BUN_ENCOUNTER_REGISTER.md` couvre désormais onze cartes Boss, avec les trois variantes Rival Cycling Road et Leader Norman.
- Les trois Rival partagent Indeedee (Psychic Surge, Light Clay, Expanding Force, Light Screen, Reflect), mais doivent rester trois branches distinctes : Sceptile, Blaziken ou Swampert. Atlas précise que la source ne dit pas quelle branche un joueur rencontre.
- La variante Sceptile expose notamment Unburden/White Herb/Leaf Storm, Power Herb/Solar Beam, Dragon Dance, Bulk Up/Roost, Earthquake et Counter.
- La variante Blaziken expose Speed Boost/White Herb/Overheat, Scale Shot, Triple Axel, Icicle Spear, Pursuit et Acid Armor/Stored Power/Recover.
- La variante Swampert expose Earthquake, Curse, Swords Dance, Triple Axel, Destiny Bond, Focus Sash et Solar Beam/Power Herb.
- Norman expose Recover/Thunder Wave, Huge Power, Aqua Jet/Quick Attack, Sitrus Berry/Focus Sash, Relic Song, Skill Link et quatre moves multi-coups, ainsi que Pidgeot-Mega.

**Garde-fous :** ne pas fusionner les trois branches Rival ; ne pas inférer Singles/Doubles depuis le set commun Indeedee ou la présence d'attaques de zone ; ne pas attribuer une coordination double au seul fait que plusieurs attaques touchent plusieurs cibles ; les branches multi-coups, critiques et Méga restent soumises à leurs règles séparées. Voir RB-ENC-008 à RB-ENC-011.


## 11.35 — Registre des rencontres : Vito, Maxie et Flannery (22 décembre 2026)

La quatrième tranche du registre (RB-ENC-012 à RB-ENC-014) ajoute deux cartes Boss au format non précisé et une carte double explicite :
- **Winstrate Vito, Fallarbor :** priorité (Mach Punch/Aqua Jet/Quick Attack), Bullet Seed + Technician, Spore, setup, Gemmes, Focus Sash et Aggron-Mega.
- **Magma Leader Maxie, Mt. Chimney :** Shadow Tag, Counter/Mirror Coat, Destiny Bond/Encore, Spikes/Stealth Rock, Dragon Tail, U-turn, Red Card, Substitute/Iron Defense, Dual Wingbeat et Camerupt-Mega.
- **Leader Flannery :** marqueurs [Double] et [Boss] explicites ; Charizard-Mega-Y/Drought, Heat Wave, Solar Beam, Fake Out, Extreme Speed, Intimidate, Tailwind, Gale Wings, Endeavor, Detect et Bonemerang.

**Conclusion de méthode :** Flannery fournit la première preuve explicite de format double dans les cartes détaillées de ce registre. Ce format ne doit pas être propagé aux autres boss du split. Il faut distinguer le champ de format publié, l'évaluation du partenaire/cible, les attaques spread et le scheduler. Les deux autres cartes restent format UNKNOWN. Voir fiches RB-ENC-012 à RB-ENC-014.


## 11.36 — Registre des rencontres : Shelly, Rival Route 119 et Winona (22 décembre 2026)

La cinquième tranche ajoute cinq cartes au registre (RB-ENC-015 à RB-ENC-019) :
- **Aqua Admin Shelly, Weather Institute :** Fake Out, Reversal/Focus Sash, Meteor Beam/Power Herb, Stealth Rock, Dual Wingbeat, Acrobatics/Flying Gem, Defiant, Volt Switch, Surf/Sludge Wave/Heat Wave et Blastoise-Mega. Format UNKNOWN.
- **Rival Route 119 — Sceptile, Blaziken et Swampert :** trois fiches distinctes, chacune explicitement marquée [Double] + [Boss]. Les cas incluent Earthquake, Surf/Muddy Water, Helping Hand, Fake Out, Protect, priorités, terrain, météo, Intimidate, Storm Drain/Dry Skin/Swift Swim et Méga-Évolution. Les trois variantes ne sont pas fusionnées.
- **Leader Winona :** Choice Scarf, U-turn, Unburden/Flying Gem/Acrobatics, setup, Aromatherapy, soins, Earthquake/Rock Slide/Hyper Voice et Altaria-Mega. Format UNKNOWN.

**Contrôle de cohérence :** les trois variantes Rival sont bien des preuves de format Double grâce à leurs marqueurs source explicites ; cette confirmation ne s'étend ni à Shelly ni à Winona, ni à tout le split. Les attaques potentiellement multi-cibles sont à traiter avec les règles de ciblage et de réduction correspondantes, sans les assimiler à une preuve de format. Les synergies capacité/objet (Unburden + Flying Gem, Power Herb + Meteor Beam, Swift Swim/Dry Skin/Rain Dish) sont des cas à examiner séparément ; aucune politique de déclenchement ou de cumul n'est déduite du moveset.


## 11.37 — Registre des rencontres : Rival Lilycove et tag Mt. Pyre (22 décembre 2026)

La sixième tranche ajoute cinq fiches (RB-ENC-020 à RB-ENC-024) :
- **Rival Lilycove Sceptile / Blaziken / Swampert :** trois variantes séparées, sans marqueur explicite de format. Couverture : hazards, multi-coups (Dual Chop, Double Iron Bash, Triple Axel), priorité Ice Shard, setup, protection, soin, capacités réactives et Méga-Évolution.
- **Aqua Leader Archie, Mt. Pyre :** marqueurs [Tag Battle] + [Boss] explicites ; cap 76 ; Urshifu-Rapid-Strike, Hydreigon, Rotom-Frost, Dragalge, Stakataka et Sharpedo-Mega.
- **Trainer Chelle, Mt. Pyre :** marqueur [Tag Partner] explicite ; ligne partenaire suivant Archie, même cap ; Delcatty, Rhyperior et Venusaur-Mega.

**Contrôle de cohérence :** le format de combat des trois variantes Lilycove reste UNKNOWN. Pour Mt. Pyre, la donnée vérifiée est le type d'événement Tag Battle et la relation Tag Partner, pas un mapping des côtés ni un ordre d'actions reconstruit. La source précise que les colonnes de l'équipe ne sont pas ventilées par côté. Archie et Chelle doivent rester deux lignes/fiches liées, et non une équipe de neuf Pokémon fusionnée. Les interactions de partenaire, le scheduler, le ciblage, le cumul et le runtime restent UNKNOWN.


## 11.38 — Registre des rencontres : Maxie, Matt, Tate/Liza et tag Mossdeep (22 décembre 2026)

La septième tranche ajoute six fiches (RB-ENC-025 à RB-ENC-030) :
- **Maxie, Magma Hideout :** Groudon/Drought, Tangrowth/Chlorophyll, Solar Beam, Weather Ball, Sleep Powder, hazards, Choice Scarf, U-turn, setup, soin, Destiny Bond et Houndoom-Mega. Format UNKNOWN.
- **Matt, Aqua Hideout :** Ice Shard, Stealth Rock, Choice Scarf + Fishious Rend/Strong Jaw, Dragon Darts, Gemmes, Calm Mind, Dragon Dance et Gyarados-Mega. Format UNKNOWN.
- **Tate et Liza :** deux cartes Boss individuelles ; Tate apporte Future Sight, Explosion, Illusion, Pursuit, Substitute et Latios-Mega ; Liza apporte Psychic Surge, Expanding Force, Assault Vest, Calm Mind, Magician, Focus Sash et Metagross-Mega. Format UNKNOWN pour chaque carte.
- **Maxie & Tabitha, Mossdeep Space Center :** [Tag Battle] + [Boss] explicites ; Landorus, Heatran, Garchomp-Mega, Tyranitar-Mega, Ferrothorn et Moltres.
- **Steven :** [Tag Partner] explicite, ligne partenaire de la même rencontre ; Dialga, Metagross et Steelix-Mega, avec Trick Room sur Dialga et Metagross.

**Contrôle de cohérence :** ne pas fusionner Tate et Liza en une seule équipe ni conclure Double depuis leur split commun. Pour Mossdeep Space Center, conserver Maxie/Tabitha et Steven en lignes liées mais distinctes. La source confirme Tag Battle/Tag Partner mais ne ventile pas les Pokémon par côté ; la coordination, le scheduler, le rôle runtime du partenaire, les cibles et la gestion de Trick Room restent UNKNOWN. La double présence de deux formes Méga sur la ligne Maxie/Tabitha est un élément source à investiguer, pas une règle d'exécution établie.


## 11.39 — Registre des rencontres : Archie Seafloor, Juan et Vito Victory Road (22 décembre 2026)

La huitième tranche ajoute trois fiches (RB-ENC-031 à RB-ENC-033) :
- **Aqua Leader Archie, Seafloor Cavern :** cap 89 ; Kyogre/Drizzle, Overqwil/Swift Swim, Serperior/Contrary, Aegislash/Weakness Policy, Zapdos et Swampert-Mega. Format UNKNOWN.
- **Leader Juan :** cap 91 ; marqueurs [Double] + [Boss] explicites. Sneasler/Fake Out, Glalie-Mega, Keldeo/Coaching, Salamence/Intimidate/Tailwind, Basculegion/Aqua Jet et Glastrier.
- **Winstrate Vito, Victory Road :** cap 95 ; Indeedee/Psychic Surge, Future Sight/Expanding Force, Aggron/Sturdy/Custap/Metal Burst, Cloyster/Explosion/Shell Smash, Hawlucha/Unburden/Psychic Seed et Alakazam-Mega. Format UNKNOWN.

**Contrôle de cohérence :** Juan est le seul de ces trois cas dont le format Double est explicitement établi. Les formats d'Archie et de Vito restent UNKNOWN. Les niveaux des Pokémon sont transcrits séparément du cap : Juan a notamment des membres jusqu'au niveau 93 pour un cap 91, et Vito jusqu'au niveau 97 pour un cap 95. Ne pas normaliser ces niveaux au cap ni interpréter le cap comme le niveau maximal de chaque Pokémon. Les attaques de zone, terrain et météo ne remplacent pas une étiquette de format.


## 11.40 — Elite Four : cartes standard et doubles (22 décembre 2026)

Huit fiches sont ajoutées (RB-ENC-034 à RB-ENC-041) : Sidney, Phoebe, Glacia et Drake, chacun avec une carte standard et une carte [Double].
- Les cartes standard restent format UNKNOWN faute d'étiquette.
- Les quatre cartes [Double] sont Double SOURCE_VERIFIED.
- Cap Ligue 99 ; plusieurs Pokémon sont niveau 100, sans que leur niveau soit ramené au cap.

**Couverture structurante :** hazards, météo neige, Aurora Veil, Trick Room, Follow Me, Fake Out, Tailwind, écrans, contrôle de vitesse, Shadow Tag, Illusion, statuts, multi-coups (Dragon Darts), priorités (Sucker Punch, Shadow Sneak, Extreme Speed), setup, attaques de zone, objets conditionnels (Power Herb, Custap, Room Service, Focus Sash) et Méga-Évolution.

**Contrôle de cohérence :** les cartes standard et Double d'un même membre sont deux rencontres distinctes ; ne pas fusionner leurs sets ni déduire que le format de la carte standard est Double. Le cap 99 et les niveaux individuels 99/100 restent deux champs distincts. Les équipes et attaques sont des entrées de couverture, pas des décisions runtime.


## 11.41 — Champion Wallace et état de couverture du corpus Boss (22 décembre 2026)

Ajout de RB-ENC-042, Champion Wallace : cap 99, six Pokémon niveau 100. Équipe : Kyogre-Primal/Primordial Sea/Blue Orb, Barraskewda/Swift Swim/Choice Band, Goodra-Hisui, Palkia/Scope Lens/Focus Energy, Manaphy/Hydration/Tail Glow et Swampert-Mega/Swift Swim.

**Couverture :** Primordial Sea, Swift Swim, Hydration, attaques potentiellement multi-cibles, Choice Band/Flip Turn, Curse/Rest, Focus Energy/Scope Lens, Tail Glow, Méga-Évolution et arbitrage météo/vitesse.

**Format :** UNKNOWN ; aucun marqueur Double explicite sur la carte. **Cap/niveaux :** cap 99 distinct des niveaux 100 de toute l'équipe.

**Périmètre du corpus :** le chiffre 436 décrit l'index complet des noms/fights de dresseurs, pas 436 cartes Boss. Les 42 fiches du registre couvrent les cartes Boss/partenaires publiées et les variantes de format/starter pertinentes ; elles ne constituent pas une transcription de tous les combats ordinaires. La couverture documentaire des Boss est désormais complète au regard de la liste Atlas consultée, mais la reconstruction runtime reste PARTIAL/OPEN : formule, scheduler, RNG, cibles, priorités, seuils et cumul non validés.


## 11.42 — Réconciliation des preuves de scoring Run & Bun 1.07 avec B5-DEC-01 à 09 (22 décembre 2026)

Deux sources complémentaires ont été retrouvées et confrontées aux décisions encore ouvertes :
- Guide IA Run & Bun 1.07 (copie hébergée sur Scribd) : https://www.scribd.com/document/904097426/AI-Document-for-RnB-1-07
- Référence Post-KO Switch-in AI (dépôt public PokemonRunAndBunHelper) : https://github.com/pranavmenonx/PokemonRunAndBunHelper/blob/main/Post-KO%20Switch-in%20AI.txt

**Éléments de preuve documentaires :**

| Décision | Élément documenté dans Run & Bun | Conséquence pour Sunset Arise |
|---|---|---|
| B5-DEC-01 | Le guide expose une architecture de scores par action, cible et contexte, mais ne définit pas le sens du profil simplifié Sunset Arise. | Toujours OPEN ; le profil inspiré doit être conçu séparément. |
| B5-DEC-02 | Le guide décrit le comportement documenté Run & Bun, y compris les limites et certains bugs ; il ne donne pas le code/runtime de Sunset Arise. | Fidélité fonctionnelle au guide possible seulement dans les limites des mécaniques réellement implémentées et légalement disponibles. |
| B5-DEC-03 | Meilleure attaque : +6 (80 %) ou +8 (20 %). KO lent : bonus +3 ; KO rapide : +6. Tie de vitesse traité comme plus rapide par l'IA. Moxie/Beast Boost/Chilling Neigh/Grim Neigh : +1 ; critique haut taux et super efficace : +1 avec 50 % de probabilité. | Les nombres sont SOURCE_DOCUMENTED pour Run & Bun, pas encore adoptés comme paramètres Sunset Arise. Le score dépend de jets de dégâts et de RNG. |
| B5-DEC-04 | Score par défaut des capacités non offensives : +6, égal au meilleur score offensif de base ; nombreuses exceptions et filtres d'inutilité. | Base +6 documentée pour Run & Bun ; aucune approbation Sunset Arise. Le filtre d'utilité doit être séparé du score. |
| B5-DEC-05 | Switch-in Post-KO : +5 faster + OHKO ; +4 slower + OHKO sans être OHKO ; +3 faster et inflige plus de dégâts qu'il n'en reçoit (en %) ; +2 même avantage de dégâts mais plus lent ; +1 faster ; 0 par défaut ; -1 slower et OHKO. Ditto +2 ; Wynaut/Wobbuffet +2 sous condition de vitesse/survie. Égalités : premier Pokémon dans l'ordre d'équipe. | Barème et départage documentés ; vérifier les calculs de dégâts en % et les conditions spéciales avant adoption. |
| B5-DEC-06 | Ditto reçoit +2 ; Wynaut/Wobbuffet +2 si pas plus lents que le joueur et non OHKO. | Cas spéciaux source-documented ; leur présence et pertinence dans les équipes Sunset Arise restent à vérifier. |
| B5-DEC-07 | En simple : switch volontaire seulement si tous les moves sont inefficaces (score ≤ -5), un Pokémon en réserve satisfait le critère vitesse/survie, et l'actif n'est pas sous 50 % PV ; probabilité de switch 50 %. Le guide signale un bug dans l'évaluation vitesse des Pokémon en réserve. | Règle documentée mais bug inclus dans la description. Ne pas répliquer le bug sans décision explicite. Seuils et RNG restent à arbitrer pour Sunset Arise. |
| B5-DEC-08 | En double : pas de switch volontaire, sauf cas rares/particuliers (ex. Perish Song) selon la version détaillée du guide. | Preuve en faveur de l'option A comme comportement Run & Bun ; exceptions exactes à inventorier. Pas d'adoption automatique Sunset Arise. |
| B5-DEC-09 | Égalité de score : sélection aléatoire entre les actions ex aequo. | Tie-break RNG source-documented ; Sunset Arise doit utiliser un flux RNG contrôlé/testable, sans exposer la graine au décideur. |

**Détails techniques à préserver :**
1. Le guide dit que chaque attaque offensive reçoit un jet de dégâts aléatoire ; l'attaque qui maximise les dégâts reçoit +6/+8. Plusieurs attaques létales peuvent toutes être considérées comme meilleures attaques.
2. Le bonus KO s'ajoute au score de meilleure attaque ; ce n'est pas une catégorie de score exclusive. Le KO lent et le KO rapide doivent être distingués par la vitesse/priority.
3. Des moves spécifiques (Explosion, Final Gambit, Relic Song, Rollout, Meteor Beam, attaques de piégeage et Future Sight) ne suivent pas tous le calcul standard de meilleure attaque ; leurs IA spéciales peuvent s'ajouter aux bonus KO lorsqu'ils sont applicables.
4. Les scores d'attaque, le filtre d'utilité, le classement Post-KO et la politique de switch volontaire sont quatre couches distinctes.
5. Le guide contient des probabilités internes (80/20, 50 %, etc.) ; il ne faut ni les moyenner ni les transformer en bonus déterministes.
6. Le guide décrit les doubles comme des paires action-cible ; l'égalité se résout par sélection aléatoire parmi les candidats au score maximal.

**Statut :** preuves Run & Bun renforcées, mais aucune décision B5-DEC-01..09 n'est fermée pour Sunset Arise. Les scores ne sont pas encore implémentés ni testés dans le moteur cible. Les limites de la source et les bugs signalés restent visibles.


## 11.43 — Exceptions de scoring offensif et bonus additifs (22 décembre 2026)

Lecture détaillée des sections « All damaging moves » et des exceptions spécifiques du guide Croven Run & Bun 1.07 (source non exhaustive, créée par son auteur pour documenter les comportements pertinents).

### A. Pipeline de score offensif standard

- L'IA lance un jet de dégâts aléatoire pour chaque attaque offensive éligible ; l'attaque aux dégâts calculés les plus élevés reçoit +6 (~80 %) ou +8 (~20 %).
- Si plusieurs attaques peuvent tuer la cible, elles sont toutes considérées comme meilleures attaques et reçoivent ce score.
- Bonus KO additif : +6 si l'IA agit avant la cible (ou si l'attaque prioritaire passe avant alors que l'IA est plus lente) ; +3 si l'IA est plus lente.
- Donc, hors autres modificateurs : meilleure attaque + KO rapide = +12 (~80 %)/+14 (~20 %) ; meilleure attaque + KO lent = +9 (~80 %)/+11 (~20 %). Le tie de vitesse est traité comme rapide par l'IA.
- Moxie, Beast Boost, Chilling Neigh et Grim Neigh ajoutent encore +1 si l'attaque tue.
- Attaque à taux de critique élevé et super efficace : +1 avec 50 % de probabilité.
- Une attaque prioritaire reçoit +11 additionnels si l'IA est plus lente et serait mise KO par la cible ; ce bonus n'est pas limité à l'attaque qui fait le plus de dégâts.

### B. Attaques exclues du jet de dégâts standard

Le guide exclut explicitement du jet de dégâts et du statut « meilleure attaque » : Explosion, Final Gambit, Relic Song, Rollout, Meteor Beam, attaques offensives de piégeage (Whirlpool, Fire Spin, Sand Tomb, Magma Storm, Infestation, etc.) et Future Sight.

La conséquence n'est pas identique pour toutes :
- **Explosion / Self-Destruct / Misty Explosion :** pas de score meilleure attaque et pas de bonus KO standard. Score dédié selon les PV de l'utilisateur : moins de 10 % = +10 ; moins de 33 % = +8 (~70 %)/0 (~30 %) ; moins de 66 % = +7 (50 %)/0 (50 %) ; sinon +7 (~5 %)/0 (~95 %). Interdit si la cible est immunisée ou si l'IA est sur son dernier Pokémon alors que le joueur en a plus d'un ; si les deux côtés sont sur leur dernier Pokémon, -1.
- **Final Gambit :** score dédié +8 si l'IA est plus rapide et a strictement plus de PV actuels que la cible ; sinon +7 si elle est plus rapide et meurt à la riposte ; sinon +6. Il ne reçoit pas le bonus KO standard.
- **Rollout :** score fixe +7 ; pas de score de meilleure attaque ni de bonus KO standard.
- **Relic Song :** +10 en forme Meloetta Aria ; -20 en forme Pirouette. Les bonus KO standards s'ajoutent si le move tue.
- **Meteor Beam :** +9 si Power Herb est tenu, sinon -20. Les bonus KO standards s'ajoutent si le move tue.
- **Attaques offensives de piégeage :** +6 (~80 %)/+8 (~20 %) comme score dédié ; elles peuvent aussi recevoir les bonus KO standards si elles tuent.
- **Future Sight :** +8 si l'IA est plus rapide et sera mise KO par la cible, sinon +6 ; les bonus KO standards s'ajoutent si Future Sight tue. Le déclenchement différé rend le timing de la vérification de KO distinct du dégât immédiat.

### C. Autres interactions spécifiques pertinentes

- **Acid Spray :** bonus additionnel +6 garanti, cumulable avec le score de meilleure attaque et les bonus KO.
- **Sucker Punch :** si l'IA l'a utilisé au tour précédent, -20 avec 50 % de probabilité, sinon aucun changement ; l'échec précédent n'affecte pas ce calcul.
- **Pursuit :** +10 si peut tuer ; sinon +10 si la cible est sous 20 % PV ; +8 avec 50 % si elle est sous 40 % PV ; +3 additionnels si l'IA est plus rapide. Les bonus de KO peuvent encore se cumuler.
- **Fell Stinger :** si l'attaque tue et l'Attaque n'est pas au maximum, score total documenté +21/+23 (rapide) ou +15/+17 (lent), probabilités 80/20 ; sinon attaque standard.
- **Counter / Mirror Coat :** base +6, -20 si la cible peut mettre l'IA KO sans Sturdy/Sash actif ; +2 conditionnels selon les attaques de la cible et Sturdy/Sash à PV pleins ; petites pénalités probabilistes si l'IA est plus rapide ou si la cible a des attaques de statut.
- **Destiny Bond :** si l'IA est plus rapide et meurt à la riposte, +7 (~81 %)/+6 (~19 %) ; si elle est plus lente, +5 (50 %)/+6 (50 %).

### D. Conséquence d'architecture pour Sunset Arise

Ne pas réduire ces cas à une unique fonction « damage score ». Il faut au minimum des branches explicites :
1. éligibilité/légalité et filtre d'utilité ;
2. estimation de dégâts avec RNG contrôlé pour les attaques standard ;
3. comparaison du maximum et traitement des ex aequo / plusieurs KO ;
4. bonus KO et priorité ;
5. handlers de score dédiés pour Explosion, Final Gambit, Rollout, Relic Song, Meteor Beam, piégeage, Future Sight, Pursuit, Fell Stinger, Acid Spray, Counter/Mirror Coat et Destiny Bond ;
6. agrégation additive uniquement lorsque la source le dit ;
7. sélection finale / tie-break.

**Limites :** la source précise ne pas être exhaustive ; probabilités et scores décrivent Run & Bun 1.07, pas une spécification déjà approuvée de Sunset Arise. Les conditions de calcul exactes, ordre de résolution et version des mécaniques doivent être validés avant portage. B5-DEC-01..09 restent OPEN.


## 11.44 — Capacités non offensives : scores, filtres d'utilité et sous-décisions (22 décembre 2026)

Source : guide Croven « Pokemon Run and Bun (1.07) AI document », sections visibles sur Scribd. La source se déclare non exhaustive et signale explicitement des bugs / checks manquants. Tous les scores ci-dessous sont des observations SOURCE_DOCUMENTED Run & Bun, pas des règles Sunset Arise approuvées.

### A. Règle générale et architecture
- Score par défaut d'une capacité non offensive : +6, égal au score de base de la meilleure attaque offensive.
- Ce +6 n'est pas une autorisation d'exécution : un filtre séparé élimine les actions inutiles (ex. hazards déjà posés, statut déjà présent). Plusieurs capacités ont ensuite des pénalités -20, des réductions, ou des conditions de légalité spécifiques.
- Le choix final reste une comparaison de scores entre actions ; en double, le guide décrit un score par action et cible possible. Ne pas confondre score de base, filtre d'utilité et choix final.

### B. Hazards, protection, écrans et soutien
- Stealth Rock : premier tour de présence +8 (25 %)/+9 (75 %) ; tours suivants +6/+7.
- Spikes / Toxic Spikes : mêmes scores ; si au moins une couche correspondante est déjà posée, -1.
- Sticky Web : premier tour +9 (25 %)/+12 (75 %) ; sinon +6/+9.
- Protect / King's Shield : base +6 ; -2 si l'IA souffre de poison, brûlure, malédiction, attraction, Perish Song, Vampigraine ou Yawn ; +1 si la cible souffre de l'un de ces effets ; -1 au premier tour de l'IA en simple. Pas de protection si les dégâts résiduels après action la mettent K.-O. ; après une protection précédente, 50 % de chance d'une pénalité -20 ; après deux protections consécutives, refus systématique.
- Reflect / Light Screen : base +6 ; si la cible a une attaque du type correspondant, Light Clay ajoute +1 et un autre +1 intervient à 50 %.
- Tailwind : +9 si l'IA ou son partenaire est plus lent qu'au moins un adversaire présent ; sinon +5.
- Trick Room : +10 si l'IA ou son partenaire est plus lent qu'un adversaire ; sinon +5 ; -20 si Trick Room est déjà actif.
- Helping Hand / Follow Me : +6, mais refus si le partenaire utilise aussi ce move ou une capacité de statut.
- Fake Out : +9 au premier tour de présence, sauf cible Shield Dust / Inner Focus.
- Coaching : base +6 ; en double, bonus calculés selon les stages Atk/Def du partenaire jusqu'à +2, plus +1 environ 80 % du temps ; interdit hors double ou si le partenaire a Contrary.
- Taunt : +9 contre une cible ayant Trick Room quand TR n'est pas actif ; autre cas spécial +9 contre Defog si Aurora Veil est actif et l'IA plus rapide ; sinon +5.
- Encore : +7 si l'IA est plus rapide et la dernière action cible est dans la liste des actions à bloquer ; si plus lente +6 (50 %)/+5 (50 %). Refus si cible déjà sous Encore ou à son premier tour de présence.

### C. Statuts et entrave
- Paralysie (Thunder Wave, Stun Spore, Glare, Nuzzle, Zap Cannon) : +8 si la paralysie change l'ordre de vitesse ou si l'IA a Hex / une attaque de flinch, ou si la cible est attirée/confuse ; sinon +7 ; -1 avec 50 % de probabilité.
- Will-O-Wisp : +6 ; environ 37 % du temps, +1 si la cible possède une attaque physique et +1 si l'IA ou son partenaire a Hex.
- Sommeil non offensif (Yawn, Dark Void, Sing, etc.) : base +6 ; seulement 25 % du temps, +1 si cible endormissable, +1 additionnel si Dream Eater/Nightmare exploitable, +1 si IA/partenaire a Hex ; sinon aucun bonus.
- Poison : base +6 ; environ 38 % du temps et seulement si l'IA ne peut pas mettre K.-O., vérifie si la cible est empoisonnable et au-dessus de 20 % PV ; synergies Hex/Venoshock/Venom Drench/Merciless documentées. Le guide signale des checks bogués et volontairement omis.
- Trick / Switcheroo : +6 (50 %)/+7 (50 %) avec Toxic Orb, Flame Orb ou Black Sludge ; +7 avec Iron Ball, Lagging Tail ou Sticky Barb ; sinon +5.
- Les capacités de statut ne sont donc pas une catégorie homogène : leurs scores sont modulés par la cible, les statuts existants, les capacités de l'équipe, la vitesse, le RNG et parfois des bugs connus.

### D. Setup et boosts
- Setup générique (ex. Dragon Dance, Calm Mind) : base +6 ; -20 si l'adversaire peut mettre l'IA K.-O. sans Sturdy/Focus Sash actif ; -20 contre Unaware, avec exceptions explicitement signalées (Power-Up Punch, Swords Dance, Howl).
- Setup offensif : +6 ; +3 si la cible est incapacitée ; -5 si l'IA plus lente est mise K.-O. en deux coups.
- Setup défensif : +6 ; -5 si l'IA plus lente est mise K.-O. en deux coups ; environ 95 % du temps +2 si la cible est incapable d'agir ; +2 si le move augmente Défense et Défense Spéciale et que l'un des stages est sous +2.
- Coil / Bulk Up / No Retreat et Calm Mind / Quiver Dance changent de famille selon les types d'attaques connues de la cible active. Ce classement dépend donc du moveset adverse observé, pas uniquement de la capacité utilisée.
- Agility / Rock Polish / Autotomize : +7 si l'IA est plus lente ; -20 sinon.
- Tail Glow / Nasty Plot / Work Up : base +6 ; +3 si la cible est incapable d'agir ; sinon +1 si la cible ne peut pas mettre l'IA K.-O. en trois coups, +1 si l'IA est aussi plus rapide ; -5 si l'IA plus lente est mise K.-O. en deux coups ; -1 si SpA déjà à +2 ou plus.
- Shell Smash : base +6 ; +3 si cible incapable d'agir ; +2 si après Shell Smash la cible ne peut pas mettre l'IA K.-O., -2 si elle le peut ; -20 si Attaque déjà au moins +1 ou une stat offensive à +6. Le guide indique prise en compte des baisses et de White Herb si l'IA est plus rapide.
- Belly Drum : +9 si cible incapable d'agir ; sinon +8 si l'IA survit à une attaque létale après Drum (Sitrus Berry prise en compte) ; sinon +4.
- Focus Energy / Laser Focus : +7 avec Super Luck, Sniper, Scope Lens ou attaque à haut taux de critique ; sinon +6 ; interdit face à Shell Armor / Battle Armor.
- Contrary : Overheat, Leaf Storm et Superpower peuvent être traités comme setup si pas meilleure attaque et sans KO ; règles spéciales sans les mêmes filtres que setup normal.

### E. Soin : sous-fonction indépendante
- Recover / Slack Off / Heal Order / Soft-Boiled / Roost / Strength Sap : +7 si la fonction « should recover » retourne vrai, sinon +5 ; -20 à PV pleins, -6 à 85 % PV ou plus.
- Morning Sun / Synthesis / Moonlight : si soleil actif et décision de soin vraie, +7 ; sinon réévalue avec un rendement de soin de 50 % puis +7/+5. Même interdiction à PV pleins et pénalité à partir de 85 %.
- Rest : +7 si décision de soin vraie, +8 si en plus l'IA dispose d'une solution pour gérer le sommeil (baie, Sleep Talk/Snore, Shed Skin/Early Bird, Hydration sous pluie) ; sinon +5.
- Fonction « should recover » : retourne faux si Toxic ou si les dégâts de la cible sont au moins égaux au soin récupéré. Si IA plus rapide : vrai si le soin évite un KO ; sinon probabilités entre 40 et 66 % PV, vrai sous 40 %. Si IA plus lente : vrai à 75 % entre les seuils documentés sous 70 % PV, vrai sous 50 %. Les seuils exacts sont documentés dans la source (voir § recovery du guide).

### F. Conséquence pour le modèle Sunset Arise
Le moteur ne doit pas implémenter une seule famille « statut/setup/support ». Au minimum, il faut séparer :
1. filtre d'utilité / immunité / statut déjà présent / effet de terrain déjà actif ;
2. score par famille de move ;
3. conditions de terrain, météo, vitesse, moveset et partenaire ;
4. décision de soin distincte de son score final ;
5. probabilités/RNG et pénalités de répétition ;
6. interdictions -20 et exceptions documentées ;
7. agrégation avec score offensif et sélection cible/action.

**Limites :** chiffres Run & Bun 1.07 uniquement ; guide non exhaustif et explicitement bogué sur certains checks ; aucune validation runtime ou transposition Sunset Arise. B5-DEC-01..09 restent OPEN.


## 11.45 — Doubles : évaluation action-cible, coordination partenaire et divergence switch (22 décembre 2026)

### A. Modèle d'évaluation
Le guide Croven 1.07 et sa reprise Nuzlocke Atlas indiquent que l'IA calcule un score pour chaque capacité sur chaque cible possible, puis sélectionne le couple action + cible au score maximal. Les égalités sont départagées aléatoirement. Ce modèle ne donne pas une priorité universelle aux attaques de zone ou au soutien.

### B. Interactions documentées
- **Icy Wind / Electroweb :** en double, +1 supplémentaire dans le handler de réduction de vitesse ; si le move est déjà le meilleur dégât, il conserve le score standard de meilleure attaque au lieu de cumuler ce handler.
- **Trop Kick / Skitter Smack et réductions garanties Atk/SpA :** si meilleur dégât, score standard ; sinon +6 si la cible n'a ni Contrary, Clear Body ni White Smoke et possède une attaque de la catégorie correspondante, sinon +5 ; +1 si le move est spread en double.
- **Séisme / Magnitude :** +2 si partenaire épargné (non-grounded ou Magnet Rise plus rapide) ; -10 si partenaire touché et de type Feu/Poison/Électrik/Roche ; -3 si touché et autre type. Pas de pénalité si le partenaire est immunisé à Séisme.
- **Shadow Sneak / Aqua Jet / Ice Shard :** score total +12 si super efficace sur le partenaire qui porte Weakness Policy.
- **Fling :** +12 si l'effet augmente la vitesse du partenaire, qu'il porte Weakness Policy et que Fling est super efficace ; +9 si l'effet augmente sa vitesse sans la combinaison Weakness Policy + super efficace.
- **Role Play :** +9 si le partenaire a Huge Power, Pure Power, Protean ou Tough Claws et que l'utilisateur n'en possède aucune ; sinon -20.
- **Helping Hand / Follow Me :** base +6 ; inutilisables si le partenaire choisit aussi l'un de ces moves ou une capacité de statut.
- **Coaching :** base +6 ; en double et partenaire sans Contrary, bonus selon les stages Atk et Def du partenaire jusqu'à +2 par stat, plus +1 avec probabilité ~80 % ; hors double ou partenaire Contrary : -20.
- **Tailwind / Trick Room :** +9/+10 si l'utilisateur ou partenaire est plus lent qu'au moins un adversaire ; sinon +5. Trick Room déjà actif : -20.
- **Fake Out :** +9 au premier tour de présence, si cible sans Shield Dust ni Inner Focus.
- **Imprison :** +9 si l'adversaire partage au moins une capacité avec l'utilisateur ; sinon -20.
- **Baton Pass :** +14 si un partenaire vivant peut recevoir le relais et si l'utilisateur est sous Substitute ou a un stage augmenté ; -20 si dernier Pokémon ; score 0 si aucun boost/Substitute mais receveur disponible.

### C. Confrontation aux équipes Boss déjà transcrites
- **RB-ENC-032 Juan Double :** Sneasler (Fake Out/Icy Wind), Keldeo (Coaching), Salamence (Tailwind), Glalie-Mega/Basculegion (Protect), Muddy Water/Blizzard. Couverture de vitesse, soutien, protection et spread.
- **RB-ENC-039 Glacia Double :** trois porteurs de Trick Room, Blizzard, Dazzling Gleam, Glacial Lance et Room Service.
- **RB-ENC-041 Drake Double :** Tailwind sur Suicune, Charizard et Salamence-Mega ; Heat Wave, Hyper Voice, Snarl, Breaking Swipe et écrans.
- **RB-ENC-035 Phoebe Double :** Follow Me, Fake Out, Protect et Shadow Tag.
Ces movesets établissent les branches à couvrir, pas leur exécution runtime.

### D. Divergence documentaire sur le switch en double
Une copie Scribd expose les conditions génériques de switch sans restriction explicite ; une autre précise que le switch normal ne s'applique qu'en simple, avec exceptions rares en double (ex. Perish Song). Statut **SOURCE_CONFLICT / runtime UNKNOWN** : ne pas implémenter de switch double standard sans clarification.

### E. Exigences de reconstruction
Le candidat doit être modélisé comme (acteur, capacité, cible, contexte partenaire, contexte terrain), puis filtré et scoré. Séparer cibles alliées/adverses, dégâts au partenaire et immunités, moves spread, synergies d'objet/capacité, coordination de soutien, contrôle de vitesse global, tie-break action-cible et switch double encore indéterminé.

**Limites :** source descriptive, non exhaustive et non équivalente au code runtime. Scores propres à Run & Bun 1.07, non transposés automatiquement à Sunset Arise. B5-DEC-01..09 restent OPEN ; aucun code/test moteur exécuté.


## 11.46 — Ciblage, attaques de zone et priorité : portée réelle des règles documentées (22 décembre 2026)

### A. Candidat de décision et cible
Le guide 1.07 affirme que l'IA calcule un score pour chaque move sur chaque cible possible en double et choisit le couple move+cible au score maximal ; les égalités sont aléatoires. Il ne détaille cependant pas l'algorithme générique de génération des cibles légales, la façon dont un move spread est représenté en interne, ni une somme de valeur sur toutes les cibles touchées. Ne pas inventer de « score total de zone » en additionnant les adversaires affectés.

### B. Priorité : deux bonus distincts
- Règle de K.-O. : si un move inflige le K.-O. et que l'IA est plus lente, le bonus de K.-O. passe de +3 à +6 lorsque le move a priorité.
- Règle de survie : si l'IA est plus lente et serait mise K.-O. par le Pokémon adverse, tous ses moves offensifs prioritaires reçoivent +11 additionnels.
- Ces règles sont formulées séparément dans le guide. Un move prioritaire létal peut donc être concerné par les deux conditions ; si en plus il est le meilleur dégât, la base +6/+8 s'ajoute aussi. Cas maximal documenté par combinaison : +6/+8 (meilleur dégât) +6 (K.-O. via priorité) +11 (priorité défensive) = +23/+25, avant d'autres modificateurs, si toutes les conditions sont simultanément vraies. Ne pas généraliser ce total à un move qui ne remplit pas chacune des conditions.
- Le guide traite les égalités de vitesse comme une situation où l'IA est plus rapide pour la règle de K.-O. La règle +11 est conditionnée par l'IA plus lente et menacée de K.-O.

### C. Attaques de zone : bonus documentés limités
- Icy Wind / Electroweb : si le move n'est pas déjà le meilleur dégât, score de handler +6 si la cible n'a ni Contrary, Clear Body ni White Smoke et que l'IA est plus lente, sinon +5 ; en double, +1 additionnel. Si le move est meilleur dégât, le handler spécial n'est pas ajouté.
- Moves à réduction garantie Atk/SpA (ex. Trop Kick, Skitter Smack) : si pas meilleur dégât, +6 si la cible n'a pas Contrary/Clear Body/White Smoke et possède une attaque du split correspondant, sinon +5 ; +1 si le move est spread en double.
- Aucun bonus +1 générique pour toutes les attaques spread n'est documenté. Les attaques spread de Juan, Glacia et Drake confirment les cas d'essai à couvrir, mais ne prouvent pas un bonus de score runtime.
- Le guide ne donne pas de règle spécifique Dragon Darts ; sa présence dans RB-ENC-041 ne permet pas d'inférer son ciblage IA.

### D. Attaques pouvant toucher le partenaire
- Earthquake / Magnitude : +2 si partenaire non-grounded ou sous Magnet Rise avant l'utilisateur ; si partenaire touché et Feu/Poison/Électrik/Roche : -10 ; autre type touché : -3. La réduction n'est pas appliquée si partenaire immunisé à Earthquake.
- Shadow Sneak / Aqua Jet / Ice Shard : +12 total si le partenaire porte Weakness Policy et que le move est super efficace sur ce partenaire. Cette règle montre qu'une cible alliée peut être intentionnelle dans certains couples move-cible.
- Fling : +12 si l'effet augmente la vitesse du partenaire, que celui-ci porte Weakness Policy et que Fling est super efficace ; +9 si l'effet augmente sa vitesse sans la combinaison complète.
- Ces cas ne suffisent pas à établir une politique générique pour toutes les attaques alliées ou spread. Les protections, immunités et autres effets de ciblage doivent être documentés move par move.

### E. Protection et sécurité
Protect / King's Shield : score de base +6 ; pas d'utilisation si dégâts secondaires après action mettent l'utilisateur K.-O. ; pénalité probabiliste -20 après une protection au tour précédent, interdiction après deux tours consécutifs. Une note d'exemple décrit un bonus de +8 à Detect chez Passimian (partner Huge Power + Receiver), mais l'auteur le présente comme une observation « appears » : ne pas en faire une règle générale sans code.

### F. Couverture encounter et lacunes
- Juan Double RB-ENC-032 : Muddy Water / Blizzard / Glacial Lance, Fake Out, Icy Wind, Coaching et Tailwind.
- Glacia Double RB-ENC-039 : Blizzard, Dazzling Gleam, Glacial Lance, Trick Room et Room Service.
- Drake Double RB-ENC-041 : Dragon Darts, Heat Wave, Hyper Voice, Snarl, Breaking Swipe, Tailwind et Protect.
Ces équipes confirment l'intérêt de couvrir des attaques spread, de la priorité et des attaques multi-cibles. Elles ne documentent pas à elles seules leur scoring ou leur distribution de cibles.

**Inconnues explicites :** règles génériques de sélection de cible ; traitement interne des moves spread (une entrée ou plusieurs cibles) ; agrégation de dégâts/valeur multi-cible ; traitement exact de Dragon Darts ; politique globale de friendly fire ; interaction complète entre ordre de priorité, ordre d'action et prédiction du KO. Ces éléments restent UNKNOWN.

**Limites :** guide non exhaustif, descriptif et non assimilable au code runtime. Scores Run & Bun uniquement, non adoptés pour Sunset Arise. B5-DEC-01..09 restent OPEN ; aucun code/test moteur exécuté.


## 11.47 — Connaissance de l'équipe adverse et prédiction des dégâts / K.-O. (22 décembre 2026)

### A. Niveau de connaissance explicitement annoncé
Le guide Croven Run & Bun 1.07 affirme que l'IA connaît dès le début du combat l'équipe complète du joueur, avec ses **stats, ses capacités et ses talents**. Cette phrase décrit une connaissance précoce de l'équipe, et non une simple mémoire construite au fil des tours. Elle ne précise toutefois pas séparément si « stats » désigne les valeurs finales calculées en combat, les bases statistiques, ou les deux.

Conséquences documentées dans les règles du guide :
- L'IA peut raisonner sur les attaques physiques/spéciales présentes dans le moveset adverse : Coil/Bulk Up/No Retreat et Calm Mind/Quiver Dance changent de famille offensive/défensive selon le split des attaques connues sur le Pokémon adverse actif.
- Les checks de statut/setup peuvent vérifier talent et immunités (ex. Contrary, Clear Body, White Smoke, Unaware, Shell Armor/Battle Armor, Shield Dust, Inner Focus), sans attendre que le joueur révèle ces informations par une action.
- Le scoring d'Encore examine la dernière capacité utilisée ; la connaissance du moveset complet et l'observation du dernier move sont donc deux sources d'information distinctes.
- Les évaluations de vitesse et de K.-O. comparent l'IA au Pokémon adverse actif ; les décisions de switch examinent également des réserves et leur capacité à dépasser / survivre / éviter un 2HKO, même si le guide signale un bug dans ce test de réserves.

### B. Prédiction offensive documentée
- Pour chaque attaque éligible, l'IA effectue un jet de dégâts aléatoire ; l'attaque infligeant le plus de dégâts obtient +6 (~80 %) ou +8 (~20 %).
- Si plusieurs attaques peuvent mettre K.-O. la cible, elles sont toutes considérées comme meilleures attaques et reçoivent ce score. Le choix n'est donc pas nécessairement limité à une unique attaque maximale.
- Une attaque qui met K.-O. reçoit en plus +6 si l'IA agit avant la cible (ou si sa priorité lui permet de passer avant malgré une vitesse inférieure), +3 si l'IA est plus lente. Les capacités snowball listées donnent +1 additionnel.
- Les attaques à haut taux de critique et super efficaces peuvent recevoir +1 avec une probabilité de 50 %.
- Les attaques hors jet de dégâts standard (Explosion, Final Gambit, Relic Song, Rollout, Meteor Beam, trapping offensif, Future Sight) ne sont pas classées comme « meilleure attaque » par ce jet ; certaines gardent néanmoins un check de K.-O. et leurs handlers dédiés peuvent se cumuler avec les bonus de K.-O. Les exceptions et leurs différences sont consignées en §11.43.

### C. Informations d'état utilisées au-delà du set
Le guide expose aussi des checks sur l'état observé au moment du choix : PV courants et seuils, statut, incapacité à agir, vitesse relative, boosts de stats, dernier move joué, effets de terrain/météo, protections, hazards, objets et talents pertinents, présence/état du partenaire en double. Exemples :
- Setup : menace de K.-O. / 2HKO, Sturdy ou Focus Sash actif, Unaware, boosts déjà présents ; Shell Smash tient compte de ses baisses et de White Herb si l'IA est plus rapide.
- Soin : fonction distincte « should recover » basée sur PV, vitesse, dégâts reçus/soin attendu, Toxic et rendement de récupération.
- Double : score move-cible et contexte partenaire, notamment immunité à Earthquake, Weakness Policy, stages, vitesse, capacités et coordination.
- Switch : test de vitesse et de survie sur les réserves, mais bug déclaré ; ne pas reprendre le bug comme règle voulue.

### D. Frontière entre connaissance confirmée et inconnues
| Élément | Statut | Portée retenue |
|---|---|---|
| Équipe adverse complète connue dès le début | SOURCE_DOCUMENTED | Le guide nomme stats, moves et Abilities. |
| Moveset adverse actif utilisé pour classifier le setup | SOURCE_DOCUMENTED | Exemples explicites Coil/Bulk Up/No Retreat et Calm Mind/Quiver Dance. |
| Talents adverses et immunités utilisés dans les filtres | SOURCE_DOCUMENTED | Plusieurs checks nommés dans les handlers. |
| Dernière capacité utilisée / état actif | SOURCE_DOCUMENTED | Utilisé notamment pour Encore et les checks de situation. |
| Stats finales exactes, nature, EV/IV et leur disponibilité explicite | UNKNOWN | La formule de calcul et le sens exact de « stats » ne sont pas détaillés. |
| Objets tenus de toute l'équipe adverse connus dès le début | UNKNOWN | Le guide ne l'affirme pas dans sa phrase sur l'équipe complète ; ne pas l'étendre aux objets. |
| Mécanisme précis de découverte / stockage / mise à jour des informations | UNKNOWN | Aucun détail d'implémentation fourni. |
| Jet de dégâts exact, nombre de tirages, bornes RNG, formule et ordre des modificateurs | UNKNOWN | Seul le caractère aléatoire du jet et son usage comparatif sont explicités. |
| Connaissance des sets cachés, changements en cours de combat et informations futures | UNKNOWN | Aucune preuve documentaire. |
| Exactitude de la prédiction contre chaque cible en doubles / multi-cible | UNKNOWN | L'évaluation move-cible est attestée, pas l'algorithme de dégâts agrégé. |

### E. Calculateur communautaire : corroboration limitée
L'extension « Run and Bun Calculator Extension » annonce afficher les scores de priorité IA à côté des dégâts calculés par le calculateur, en utilisant les informations déjà disponibles dans la page. C'est un indice utile qu'un outil communautaire juxtapose prédiction de dégâts et score IA ; ce n'est **pas** une preuve du code runtime du jeu, ni une validation indépendante de la formule interne. Garder le calculateur comme outil d'analyse / comparaison, jamais comme autorité runtime.

**Décision propriétaire déjà approuvée — portée de l'information par profil :** la connaissance complète de l'équipe adverse dès le début est autorisée uniquement pour `Run&Bun-1.07-Documented-Fidelity` (Type 2). Le profil inspiré (Type 1) conserve la frontière d'information normale / scouting ; il ne reçoit pas la connaissance complète initiale. Cette décision n'autorise jamais les commandes futures, switches non résolus, résultats RNG cachés ou événements futurs. Elle est cohérente avec P1-11-A ; P1-11-B (scouting additionnel) reste ouverte.

### F. Exigences pour la reconstruction Sunset Arise
1. Prévoir une représentation séparée de l'équipe adverse connue (sets/statistiques/talents explicitement accessibles) et de l'état de combat observé (PV, statuts, stages, dernier move, terrain, météo, partenaires).
2. Ne pas inférer la connaissance des objets adverses, des EV/IV/natures, ou de données cachées au-delà des informations explicitement établies.
3. Séparer le calcul de dégâts et ses jets RNG du classement « meilleure attaque », du check de K.-O. et des bonus de score ; une prédiction de dégâts n'est pas le score final.
4. Pour chaque cible, documenter le seuil KO et la vitesse/ordre d'action utilisés ; traiter les attaques prioritaires et les exceptions hors jet standard selon leurs handlers.
5. Maintenir les réserves / Post-KO distinctes de l'actif, et ne pas reproduire le bug de test vitesse du switch volontaire.
6. Construire ultérieurement une grille de cas tests qui varie set connu/inconnu, stats, talents, objets (uniquement si confirmés), vitesse, PV, boosts, immunités, météo/terrain et RNG.

**Limites :** la source décrit Run & Bun 1.07, se déclare non exhaustive et signale des bugs. Elle ne publie ni la formule exacte de dégâts ni le code runtime. Ces règles ne sont pas encore adoptées pour Sunset Arise. B5-DEC-01..09 restent OPEN ; P1.11 reste ouverte ; aucun code, test moteur, fixture ou benchmark exécuté.


## 11.48 — Confrontation avec une implémentation communautaire du prédicteur (22 décembre 2026)

### A. Source examinée et statut de provenance
Dépôt public : `SynchEleven/rnb-calc-ultimate`, version annoncée 2.4.3 dans son README ; fichier `calc/src/ai.ts` (blob SHA consulté : `f60db1264b0a53b10f7e5c9ebec224ffc4bc5c28`, 2 621 lignes) et `README.md`. Le README présente explicitement ce projet comme un calculateur / planner intégrant un moteur de prédiction IA de communauté, cite le guide de Croven comme documentation de comportement et crédite des projets/calculs antérieurs. Ce n'est pas le code ROM original, ni une source de Croven confirmée comme code d'exécution. Classement : **SECONDARY_IMPLEMENTATION / COMMUNITY_TOOL**, pas SOURCE_RUNTIME.

### B. Pipeline réellement implémenté dans le calculateur
1. Le prédicteur reçoit des résultats de calcul de dégâts déjà préparés (`damageResults`) et un paramètre de vitesse/ordre (`fastestSide`). Il sépare les calculs des attaques du joueur (`damageResults[0]`) et ceux du Pokémon IA.
2. Pour les attaques IA, `calculateHighestDamage` lit les distributions `damageRolls()`, tronque chaque résultat à la valeur des PV actuels de la cible (`min(PV_cible, dégâts)`), calcule une distribution par move puis énumère les combinaisons cartésiennes de résultats possibles.
3. Il identifie le maximum parmi les attaques éligibles, conserve les égalités létales comme candidates « highest damage », puis transforme le marqueur de bonus maximal en branches +6 (80 %) / +8 (20 %). Le simulateur répartit ensuite la probabilité entre les branches ex æquo. C'est une modélisation probabiliste de la sélection, pas la preuve que le moteur de jeu énumère les jets de cette manière.
4. Les attaques spéciales exclues du maximum suivent une liste dédiée (status, Explosion/Final Gambit/Rollout, Relic Song, Meteor Beam, Future Sight, Counter/Mirror Coat et trapping). Le traitement code n'est pas strictement identique à la liste du guide : Self-Destruct et Misty Explosion figurent aussi dans les exclusions du code.
5. La fonction principale compare le meilleur jet adverse (côté joueur) aux PV courants du Pokémon IA pour construire des booléens de K.-O., 2HKO et 3HKO. Elle tient compte de Sturdy / Focus Sash dans le check de K.-O. immédiat. Ces valeurs alimentent ensuite les règles de setup, soin et autres scores.
6. Le code utilise également l'état courant (PV, boosts, statut, météo, terrain, écrans, hazards, Tailwind/Trick Room, objets et capacités) et des options UI explicites (premier tour de présence, Encore, Taunt, Imprison, Protect répété, etc.). Ce calculateur ne démontre donc pas que tous ces champs sont automatiquement connus par le runtime original : une partie est fournie comme état/paramètres du calcul.

### C. Confrontation : guide vs calculateur
| Sujet | Guide Croven 1.07 | Calculateur communautaire | Conclusion IA2 |
|---|---|---|---|
| Meilleure attaque | Jet aléatoire par move ; +6 80 % / +8 20 % | Distribution exhaustive des damage rolls puis simulation des branches de score | Concordance de l'intention, méthode interne de simulation différente ; pas de preuve runtime. |
| Plusieurs K.-O. | Tous les moves létaux considérés comme meilleurs | Les égalités au maximum létal sont préservées dans les clés de score | Concordance documentaire/code communautaire sur le cas de tie létal. |
| Tie final de moves | Sélection aléatoire parmi les scores max | Répartition uniforme de la probabilité de chaque branche entre les moves ex æquo | Modèle mathématique de fréquence, pas reproduction du RNG du jeu. |
| Vitesse / K.-O. | Bonus rapides/lents et priorité | Utilise un paramètre `fastestSide` et calcule aussi des checks à partir des jets adverses | L'ordre doit être fourni au prédicteur ; source ne prouve pas sa détermination interne. |
| Données joueur | Guide : stats, moves, Abilities connues dès le début | Utilise les moves du joueur, son talent, son type, son statut et les résultats de dégâts déjà calculés | L'outil suppose des données déjà présentes dans le calcul ; il ne prouve pas leur mode d'acquisition en jeu. |
| Doubles | Le guide documente certaines règles move-cible / partenaire | README déclare une quinzaine de TODO doubles, y compris ciblage spread, Protect, Tailwind, Helping Hand, Trick Room, Coaching et sélection générale | Implémentation incomplète ; ne pas s'en servir pour invalider les branches doubles documentées. |

### D. Défauts et limites déclarés par le dépôt
Le README déclare notamment :
- défaut de score sur certains moves de statut qui peuvent recevoir +6 alors que la cible est déjà affectée ;
- bonus de K.-O. erronés possibles pour des moves de baisse vitesse/attaque dont le score est 0 ;
- traitement des multi-coups à compléter ;
- vérification de K.-O. à revoir pour Explosion / Final Gambit / Rollout ;
- tests ou consensus manquants pour Tail Glow, Flame Charge, Sleep Talk et Shore Up ;
- critique, dégel et Truant non entièrement gérés ;
- nombreuses lacunes de doubles (voir tableau C).

Ces défauts sont des limites du calculateur communautaire ; ils ne prouvent pas que le jeu original possède les mêmes défauts. Inversement, une branche présente dans ce calculateur ne prouve pas son exécution fidèle au jeu.

### E. Conséquences pour P1.11
- Conserver deux couches de preuve : guide descriptif Croven (SOURCE_DOCUMENTED) et code du calculateur (SECONDARY_IMPLEMENTATION). Une divergence doit ouvrir une question de provenance, jamais être résolue automatiquement en faveur du code.
- Le moteur de dégâts doit fournir les distributions et les contextes ; le prédicteur consomme ces résultats et calcule les scores. Ne pas fusionner les deux composants.
- Distinguer le RNG réel du moteur, la distribution analytique du calculateur et la sélection finale parmi scores ex æquo.
- Créer ultérieurement des tests ciblés sur : égalité létale, plafond PV, priorité, Sturdy/Sash, multi-coups, coups critiques, exceptions de dégâts, 2HKO/3HKO, doubles et état transmis par UI.
- P1-11-A reste applicable uniquement au Type 2 fidèle ; ce dépôt communautaire n'étend pas la connaissance initiale du Type 1.

**Statut :** lecture statique de code communautaire effectuée ; aucun test, build, benchmark ni exécution de ce dépôt n'a été lancé. Le code n'est pas le runtime du jeu. B5-DEC-01..09 ouverts ; P1.11 ouverte ; aucune règle Sunset Arise adoptée ; aucun fichier P2 modifié.

## 11.49 — Confrontation approfondie des handlers IA du calculateur communautaire (tranche 17, 22 décembre 2026)

**Provenance.** Lecture statique de SynchEleven/rnb-calc-ultimate/calc/src/ai.ts (2 621 lignes ; blob SHA f60db1264b0a53b10f7e5c9ebec224ffc4bc5c28) et README (version 2.4.3 ; blob SHA c036233261015eb63c5aa77731063f26f11551e7). Classification : SECONDARY_IMPLEMENTATION / COMMUNITY_TOOL. Le dépôt crédite Croven pour le guide, mais ne constitue ni le code ROM ni une preuve runtime. Tous les écarts ci-dessous concernent le calculateur, pas le jeu.

### A. K.-O., priorité et dégâts
- calculateHighestDamage plafonne chaque jet aux PV actuels de la cible, construit les distributions par capacité et énumère les combinaisons cartésiennes. Statuts et plusieurs exceptions (Explosion, Final Gambit, Rollout, Misty Explosion, Self-Destruct, Relic Song, Meteor Beam, Future Sight, Counter/Mirror Coat et trapping) sont exclus du classement standard.
- Le bonus K.-O. est +6 si l'IA est considérée plus rapide ou si la capacité a une priorité positive, +3 sinon ; Moxie/Beast Boost/Chilling Neigh/Grim Neigh peuvent ajouter +1. Les exceptions gardent des chemins distincts.
- Le +11 défensif est un handler séparé : capacités offensives prioritaires, IA plus lente et menacée de K.-O. Ne pas fusionner ce bonus avec le bonus K.-O. offensif.
- Le code assimile une égalité de vitesse à « plus rapide » avec >=. Cette hypothèse de l'outil ne remplace pas la règle descriptive du guide. Le calcul K.-O. s'appuie sur le meilleur jet et un traitement Sturdy/Focus Sash ; il ne valide ni formule RNG ni ordre runtime.
- Les critiques ont un traitement probabiliste conditionnel, mais le code contient un TODO sur la désactivation des critiques dans les branches où ils ne devraient pas être considérés ; le README confirme que les critiques restent incomplets.
- Conclusion : concordance partielle d'architecture (dégâts, K.-O., priorité, score), mais formule runtime, RNG et ordre exhaustif des modificateurs restent UNKNOWN.

### B. Multi-coups et exceptions offensives
- Listes fixes de capacités à deux coups et trois coups ; Skill Link fait passer la famille trois coups à cinq. Dragon Darts est dans la liste deux coups.
- calculateHighestDamage porte néanmoins un TODO explicite : actualiser le calcul des dégâts multi-coups (exemple Pin Missile). Le code multiplie certains dégâts de la menace joueur par un nombre fixe, puis divise les dégâts pour l'affichage ; Triple Axel a un calcul dédié avec puissances successives.
- Une liste fixe ne prouve pas une distribution fidèle aux coups variables, aux effets particuliers ou à Dragon Darts. La présence du nom dans une liste n'est pas une validation du calcul.
- Explosion / Final Gambit / Rollout sont exclus du chemin standard ; le README signale que leurs checks K.-O. sont à revoir. Un handler spécifique Final Gambit ne résout pas le TODO général.
- Conclusion : conserver les exceptions du guide comme SOURCE_DOCUMENTED et les listes/calculs de l'outil comme SECONDARY_IMPLEMENTATION avec limites explicites.

### C. Setup et statuts
- Le calculateur regroupe des boosts dans une branche générale, puis classe Coil, Bulk Up, Quiver Dance, No Retreat, Calm Mind et Curse selon les catégories de capacités observées dans le moveset joueur. Cela rejoint l'idée générale du guide d'utiliser le profil adverse, mais les scores et conditions exacts ne sont pas une preuve de fidélité.
- Des sous-branches traitent Tail Glow/Nasty Plot/Work Up, Shell Smash, Belly Drum, Focus Energy/Laser Focus et Agility/Rock Polish/Autotomize. Tail Glow porte un TODO de test malgré son handler.
- Le README signale un défaut de scoring des capacités de statut (un +6 possible lorsque la cible est déjà affectée) et des bonus K.-O. erronés sur certaines baisses de vitesse/attaque dont le score est zéro. La liste statusApplyingMoves est explicitement incomplète.
- Sleep Talk reste une hypothèse/non implémentation complète ; Flame Charge repose sur une supposition de l'auteur ; Tail Glow et Shore Up sont déclarés à tester ou incomplets. Ces éléments ne constituent pas des règles établies.
- Conclusion : handlers distincts par famille ; ne pas importer les seuils ou hypothèses communautaires sans preuve du guide.

### D. Soin, météo et protection
- shouldAIRecover renvoie une pondération selon PV, meilleur jet adverse, vitesse et poison grave. Les soins directs passent ensuite par des scores/taux ; Rest a des incitations spécifiques (baies, Sleep Talk/Snore, Shed Skin, Early Bird, Hydration sous pluie).
- Morning Sun / Synthesis / Moonlight portent un TODO : fraction de soin temporairement traitée comme 100 % en soleil. Le README confirme que la récupération météo est erronée dans le calculateur. Cela ne remet pas en cause les seuils du guide.
- Protect / King's Shield / Spiky Shield / Baneful Bunker / Detect ont pénalités de répétition et de dégâts résiduels ; le code porte un TODO doubles. Les incitations/désincitations incluent des options UI.
- Tailwind et Trick Room sont surtout scorés selon l'état et la vitesse du seul adversaire représenté ; Helping Hand et Follow Me sont pénalisés « car pas de doubles », Coaching reçoit -20 et porte un TODO doubles. Ce sont des simplifications du calculateur, non des règles du jeu.
- Conclusion : ne pas utiliser l'outil comme arbitre pour les soins météo ou le support/protect en double.

### E. Ciblage, doubles, switch et Post-KO
- Le README recense environ quinze TODO doubles : ciblage/réduction spread, Protect, Tailwind, Helping Hand, Trick Room, Coaching, sommeil/Hex et sélection générale. Plusieurs handlers sont désactivés, simplifiés ou explicitement renvoyés à une mise à jour doubles.
- Le prédicteur modélise surtout un combat joueur/IA via tableaux de résultats et options UI ; il ne prouve pas la génération des cibles légales, l'évaluation des couples action-cible, l'agrégation multi-cible ou la coordination partenaire.
- Le prédicteur ne reconstruit pas le système Post-KO / switch-in documenté dans la fiche dédiée du guide. L'affichage de switch-in du Battle Planner ne prouve pas le scoring Post-KO ou la probabilité de switch volontaire.
- Conclusion : règles doubles et Post-KO du guide restent indépendantes de ce calculateur. Une absence/simplification de handler communautaire n'est pas une absence de comportement dans Run & Bun.

### F. Hiérarchie des preuves et conception
1. SOURCE_DOCUMENTED : guide Croven 1.07 et fiche Post-KO ; preuve descriptive, divergences de copies et caractère non exhaustif conservés.
2. SECONDARY_IMPLEMENTATION : calculateur communautaire ; utile pour les branches, hypothèses et cas limites, non canonique et incomplet.
3. SOURCE_RUNTIME : indisponible dans cette tranche.
4. UNKNOWN : formule exacte, RNG, ordre des filtres/modificateurs, ciblage générique, doubles, multi-coups et Post-KO non spécifiés.

Garder séparés calcul dégâts, détection K.-O., score, probabilités/tie-break, handlers statut/soin, ciblage/doubles et switch/Post-KO. Tests futurs distincts : Dragon Darts/coups variables, critiques, priorités, soins météo, Protect répété, doubles et transitions Post-KO. Aucun test exécuté dans cette tranche.

**Statut tranche 17 :** confrontation statique multi-familles effectuée ; écarts et limites documentés. Aucun build/test/benchmark du dépôt tiers, aucun test moteur Run & Bun, aucune règle Sunset Arise adoptée ; P1.11 et B5-DEC-01..09 restent ouverts ; aucun fichier P2 modifié.

## 11.50 — Statuts, contrôle adverse, immunités et filtres d'utilité : confrontation du guide au calculateur (tranche 18, 22 décembre 2026)

**Provenance :** lecture statique de SynchEleven/rnb-calc-ultimate/calc/src/ai.ts (blob SHA f60db1264b0a53b10f7e5c9ebec224ffc4bc5c28) et README 2.4.3 (blob SHA c036233261015eb63c5aa77731063f26f11551e7). Le dépôt communautaire est SECONDARY_IMPLEMENTATION, jamais une preuve runtime. Le guide Croven 1.07 rappelle lui-même que son filtre d'inutilité n'est pas exhaustif ; les absences dans le guide ou le calculateur ne prouvent donc pas l'absence de règle dans le jeu.

### A. Paralysie
- Guide : Thunder Wave / Stun Spore / Glare / Nuzzle ont une base +7, portée à +8 lorsque la paralysie aide l'ordre de vitesse ou que Hex / flinch / confusion ou infatuation créent une synergie ; bonus probabilistes séparés.
- Calculateur : handler dédié ; +8 si l'IA est plus lente mais passerait devant après paralysie, ou si elle a Hex, ou si cible charmée/confuse ; sinon +7. Refus à -40 si cible déjà affectée, Limber, ou type Ground/Electric pour les capacités électriques. Un -1 supplémentaire à 50 % est ensuite ajouté.
- Limites : le code regroupe Nuzzle et Thunder Wave/Stun Spore/Glare ; il n'expose pas un contrôle exhaustif de toutes les immunités et effets de terrain dans ce handler. L'algorithme de vitesse simplifié n'est pas preuve du runtime.

### B. Brûlure
- Guide : Will-O-Wisp base +6 ; ~37 % du temps, +1 si la cible possède une attaque physique, +1 si l'IA ou son partenaire a Hex ; autres tirages sans bonus.
- Calculateur : +6, puis bonus calculé d'après présence de Hex chez l'IA et présence d'une attaque physique dans les dégâts joueur, pondéré à 37 %. Refus -20 si cible déjà affectée ou de type Feu.
- Observation : la condition « possède un move physique » est approximée par damageResults[0] et BP > 0 ; le code ne prouve pas la même portée que le moveset brut. Le filtre de statut générique -40 intervient aussi en fin de pipeline pour les moves répertoriés.

### C. Sommeil
- Guide : sommeil base +6 ; 25 % de tirages de bonus, si aucune menace de K.-O. et cible endormissable ; synergies Dream Eater/Nightmare, absence de Snore/Sleep Talk et Hex. Filtre de légalité/utilité indépendant.
- Calculateur : handlers Yawn, Dark Void, Grass Whistle, Sing, Hypnosis ; refus -20 si Insomnia/Vital Spirit/Sweet Veil, statut préexistant, Electric Terrain ou Misty Terrain. Si pas de K.-O. vu, construit un bonus probabiliste pour Dream Eater/Nightmare, absence de Snore/Sleep Talk côté joueur, et Hex côté IA. TODO explicite pour mise à jour doubles.
- Limites : la liste statusApplyingMoves comprend Dark Void/Hypnosis/Lovely Kiss/Sing/Grass Whistle/Sleep Powder/Spore/Yawn, mais pas toutes les capacités de sommeil possibles ; l'absence de Lovely Kiss dans le handler sommeil dédié et les chemins de classification distincts doivent être traités comme couverture de l'outil, pas comme règle runtime. Le README marque statusApplyingMoves comme incomplet.

### D. Poison et filtre générique des statuts
- Guide : Toxic et autres moves de poison base +6 ; ~38 % des tirages ajoutent des conditions lorsque la cible peut être empoisonnée, est au-dessus de 20 % PV et que l'IA ne voit pas de K.-O. ; bonus liés à Hex/Venoshock/Venom Drench/Merciless selon la variante du guide. Le document note des checks omis à cause d'un bug.
- Calculateur : Toxic/Poison Gas/Poison Powder refus -40 si cible déjà affectée ou Poison/Steel sans Corrosion ; sinon +6 et un bonus 0 ou +2 à 38 % sous conditions de PV, pas de K.-O. et synergie Hex/Venom Drench/Merciless. README reconnaît que certains statuts obtiennent encore +6 sur cible déjà affectée.
- Le tableau statusApplyingMoves est explicitement incomplet ; le filtre final -40 n'est appliqué qu'aux noms présents dans cette liste. Les powder moves ont un filtre distinct pour Grass, Overcoat et Safety Goggles. Le filtre générique ne couvre donc pas uniformément tous les effets de statut.
- L'usage de Corrosion est codé dans le handler poison ; les capacités d'immunité comme Magic Bounce, Safeguard, terrains et autres immunités ne sont pas exhaustivement visibles dans les handlers inspectés. Ne pas conclure qu'elles sont absentes du runtime.

### E. Taunt et Encore
- Guide Taunt : +9 contre Trick Room adverse non actif ; +9 si Defog adverse, Aurora Veil actif et IA plus rapide ; +5 sinon.
- Calculateur Taunt : mêmes deux motifs +9 et +5 par défaut ; -40 si option playerTaunted déjà active. Correspondance de logique visible, mais pas preuve de couverture de tous les cas de Taunt/anti-statut.
- Guide Encore : IA plus rapide et move encourageable +7 ; IA plus lente +6/+5 à 50/50 ; refus si cible déjà Encore ou premier tour de présence (aucun move précédent exploitable).
- Calculateur Encore : -40 si playerFirstTurnOut ; +7 si aiFaster et encoreIncentive ; si !aiFaster, +5 avec +1 à 50 %. Le commentaire source reconnaît explicitement une zone non documentée : cas IA plus rapide mais Encore non encouragé ; l'auteur suppose +6. Le code laisse alors le score par défaut +6. L'égalité de vitesse suit aiFaster (>=) dans l'outil. Les variables d'options UI ne prouvent pas la représentation runtime du dernier move.
- Conclusion : les scores de base et cas explicites concordent largement ; le cas « rapide sans encouragement », l'encodage de l'état Encore et les règles de légalité non exhaustives restent des incertitudes.

### F. Immunités, filtres et architecture
- Capacités / états effectivement codés dans les familles inspectées : Limber et types Ground/Electric pour paralysie ; type Feu et statut préexistant pour brûlure ; Insomnia/Vital Spirit/Sweet Veil, statut préexistant et Electric/Misty Terrain pour sommeil ; Poison/Steel et Corrosion pour poison ; Grass/Overcoat/Safety Goggles pour powder ; Infiltrator pour Substitute ; Unaware/Contrary/Clear Body/White Smoke dans des branches setup/réductions de stats.
- La présence de ces contrôles n'implique pas une matrice complète d'immunités. Magic Bounce, Safeguard, Misty Terrain sur toutes les familles, abilities de protection statut, statut secondaire, capacités particulières et différences de générations doivent être évalués par move/effet, pas par un booléen global « immunisé ».
- Le guide indique que le filtre d'inutilité existe et n'est pas exhaustif dans le document. Il faut donc séparer : (1) légalité mécanique, (2) filtre d'utilité documenté, (3) score et bonus, (4) filtre final/override de l'outil. Un score de -40/-20 du calculateur ne doit pas être confondu avec la mécanique légale.

### G. Statut des preuves
- Guide 1.07 : SOURCE_DOCUMENTED, descriptif et explicitement non exhaustif.
- Calculateur communautaire : SECONDARY_IMPLEMENTATION ; certains bugs et omissions reconnus par README.
- Runtime Run & Bun : non inspecté/validé.
- UNKNOWN : couverture exhaustive immunités, ordre filtre-score, cas Encore rapide non encouragé, tous les moves sommeil/poison, interactions multi-cible et règles non décrites.

**Statut tranche 18 :** comparaison statique des branches statut/contrôle et immunités effectuée. Aucun test moteur, build, benchmark ou validation runtime. P1.11 reste ouverte ; P1-11-B et B5-DEC-01..09 restent ouverts ; aucun code du jeu ni fichier P2 modifié.


## 11.51 — Tranche 19 : Substitute, Imprison, Counter/Mirror Coat, confusion, protections et objets/talents

**Périmètre et méthode.** Confrontation statique du guide Croven Run & Bun 1.07 avec `calc/src/ai.ts` du dépôt communautaire `SynchEleven/rnb-calc-ultimate` (outil secondaire, non assimilé au moteur ROM). Le guide 1.07 rappelle qu’il est descriptif et non exhaustif. Aucune inférence d’absence runtime n’est tirée d’une omission du calculateur.

### A. Substitute
- **SOURCE_DOCUMENTED (guide 1.07) :** score de base +6 ; +2 si la cible est endormie ; +2 si elle est Leech Seeded et l’IA est plus rapide ; pénalité aléatoire -1 dans 50 % des cas ; -8 si la cible possède un move sonore ; refus (-20) si l’IA est à 50 % PV ou moins, ou si la cible possède Infiltrator.
- **SECONDARY_IMPLEMENTATION :** code proche : +6, +2 sommeil, +2 Leech Seed + vitesse, -8 présence d’un move sonore, puis -1 à 50 % ; refus -40 si l’IA ≤50 %, Infiltrator adverse ou Substitute déjà présent.
- **Écart / UNKNOWN :** le calculateur ajoute un garde-fou « Substitute déjà présent » et encode le refus à -40 plutôt que -20 ; il ne faut pas attribuer cette différence au runtime. La mécanique réelle de Substitute et les interactions exactes des moves sonores/Infiltrator ne sont pas validées ici.

### B. Imprison
- **SOURCE_DOCUMENTED :** +9 si le Pokémon joueur possède au moins un move en commun avec l’IA ; sinon -20 / non utilisé.
- **SECONDARY_IMPLEMENTATION :** compare les noms de moves des deux sets ; +9 en présence d’un move commun, -20 sinon ou si une option d’état indique que la cible est déjà emprisonnée.
- **UNKNOWN :** traitement des cibles multiples, des doubles et l’éventuelle interaction avec plusieurs adversaires non documentés dans cette règle. Le calculateur ne démontre pas le comportement runtime.

### C. Counter / Mirror Coat
- **SOURCE_DOCUMENTED :** base +6. Si la cible peut mettre K.-O. l’IA et que l’IA ne dispose pas de Sturdy/Focus Sash actif, -20. Si la cible ne peut pas mettre K.-O. l’IA et ne possède que des attaques du split correspondant, +2 dans environ 80 % des cas. Si elle peut mettre K.-O. l’IA, que Sturdy/Focus Sash est actif à 100 % PV et qu’elle n’a que le split correspondant, +2. Deux pénalités probabilistes indépendantes du contexte de base sont décrites : -1 à 25 % si l’IA est plus rapide ; -1 à 25 % si la cible possède des moves de statut.
- **SECONDARY_IMPLEMENTATION :** le calculateur impose Sturdy ou Focus Sash à 100 % PV comme condition d’entrée pour ne pas appliquer -20 ; contrôle split physique pour Counter / spécial pour Mirror Coat ; pénalité si immunité apparente Ghost/Dark ; ajoute les +2 et les pénalités -1 probabilistes.
- **DIVERGENCE IMPORTANTE :** le code secondaire refuse (-20) Counter/Mirror Coat dès que Sturdy/Sash n’est pas actif à 100 % PV, même dans le cas où l’IA ne serait pas mise K.-O. Le guide ne pose pas cette condition générale : il réserve le refus à la situation où l’IA serait mise K.-O. sans Sturdy/Sash. C’est une différence de logique à garder ouverte, pas une correction du guide ni une preuve du runtime.
- **UNKNOWN :** interaction exacte avec Substitute, multi-coups, dégâts de retour, choix du move adverse anticipé et immunités selon génération/format ; la liste Ghost/Dark du calculateur reste une implémentation secondaire.

### D. Confusion
- **SOURCE_DOCUMENTED :** la confusion de la cible est un facteur d’incitation pour certaines attaques de statut, notamment les moves de paralysie (elle peut faire passer le score de +7 à +8). Le guide n’établit pas ici un score universel pour « infliger confusion ».
- **SECONDARY_IMPLEMENTATION :** l’option `playerCharmedOrConfusedAiOpt` est lue comme un facteur d’incitation à la paralysie ; aucun handler générique de move infligeant confusion n’a été identifié dans les zones examinées.
- **UNKNOWN :** score des moves de confusion, cumul avec statut/infatuation, priorité et conditions spécifiques de chaque move non établis. Ne pas confondre « cible déjà confuse » et « move qui inflige confusion ».

### E. Protections
- **SOURCE_DOCUMENTED :** Protect / King’s Shield base +6 ; -2 si l’IA subit poison, burn, curse, infatuation, Perish Song, Leech Seed ou Yawn ; +1 si la cible subit l’un de ces effets ; -1 au premier tour de présence hors double ; aucun usage si les dégâts secondaires mettent l’IA K.-O. ; si Protect a été utilisé au tour précédent, 50 % de chance de refus (-20) ; après deux tours consécutifs, refus systématique. King’s Shield est décrit comme équivalent à Protect pour l’IA.
- **SECONDARY_IMPLEMENTATION :** même famille de moves pour Protect, King’s Shield, Spiky Shield, Baneful Bunker et Detect ; base +6, -2 via un indicateur protectDisincentive ou burn/poison/toxic de l’IA, +1 via protectIncentive ou burn/poison/toxic adverse, -1 premier tour ; -20 si deux protections précédentes ou mort par dégâts secondaires ; -20 à 50 % si protection au tour précédent.
- **Écarts / UNKNOWN :** les effets curse/infatuation/Perish/Leech Seed/Yawn du guide sont représentés dans le code par des options abstraites, sans correspondance démontrée dans cet extrait ; les protections Spiky Shield/Baneful Bunker/Detect sont regroupées sans scoring propre de leurs effets secondaires. Le code signale explicitement un TODO doubles. Ne pas conclure que les protections sont strictement interchangeables en mécanique ou runtime.

### F. Objets et talents observés
- **Rest (SECONDARY_IMPLEMENTATION) :** Lum Berry / Chesto Berry, Sleep Talk / Snore, Shed Skin, Early Bird ou Hydration sous pluie activent un bonus d’incitation séparé ; ce n’est pas une règle générale d’objet. Le guide décrit le principe d’incitation au soin, mais la liste d’objets/talents doit être considérée dans son contexte Rest.
- **Trick / Switcheroo (SOURCE_DOCUMENTED + secondaire) :** Toxic Orb, Flame Orb ou Black Sludge conduisent à une branche +6 (50 %) / +7 (50 %) ; Iron Ball, Lagging Tail ou Sticky Barb +7 ; sinon +5. Le code secondaire reflète ces groupes.
- **Sturdy / Focus Sash :** présents dans les checks de survie et Counter/Mirror Coat du calculateur ; la règle documentée de Counter conditionne explicitement le bonus de survie à leur activation à 100 % PV.
- **Infiltrator / sound moves :** interaction Substitute explicitement documentée ; le code l’encode par le talent de la cible et par recherche de moves sonores dans son moveset.
- **Autres talents :** Contrary, Clear Body et White Smoke apparaissent dans des filtres de réduction de stats/setup ; Unaware dans des filtres de setup. Cela ne constitue pas un inventaire exhaustif des interactions objet/talent.
- **UNKNOWN :** Leftovers, Black Sludge en fin de tour, activation Flame/Toxic Orb, Lum/Chesto hors Rest, Weakness Policy hors cas doubles déjà documentés, effets d’objets défensifs et autres talents ne sont pas couverts de manière générale par cette tranche. Ne pas inférer un scoring IA depuis la seule mécanique Pokémon.

### G. Synthèse probatoire et architecture
- Guide Croven 1.07 : **SOURCE_DOCUMENTED**, non exhaustif.
- `SynchEleven/rnb-calc-ultimate` : **SECONDARY_IMPLEMENTATION / COMMUNITY_TOOL**, avec choix d’implémentation et limites reconnues dans son README.
- Runtime Run & Bun : **UNKNOWN / non inspecté**.
- Conserver des couches distinctes : (1) légalité mécanique, (2) filtre d’utilité, (3) score et branches probabilistes, (4) sélection / tie-break. Les scores -20/-40 du calculateur ne sont pas automatiquement des règles de légalité.
- Aucun test moteur, build, benchmark ou validation runtime n’a été exécuté pour cette tranche. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts ; aucun code du jeu ni fichier P2 modifié.


## 11.52 — Tranche 20 : switch volontaire et remplacement Post-KO

**Périmètre probatoire.** Guide Croven Run & Bun 1.07 et document distinct « Post-KO Switch-in AI » ; confrontation avec le calculateur communautaire `SynchEleven/rnb-calc-ultimate`. Son `calc/src/ai.ts` ne contient pas de moteur de switch volontaire identifiable : les seuls usages « switch » dans le fichier sont des structures de langage / cas de données, tandis que le calcul Post-KO est dans le Battle Planner (`src/js/battle_planner_logic.js`). Ce dernier est une implémentation secondaire, pas une preuve du runtime ROM.

### A. Switch volontaire en combat (guide 1.07)
- **SOURCE_DOCUMENTED :** l’IA n’aime pas les switches directs, mais peut en effectuer dans des circonstances rares.
- Condition 1 : l’IA ne doit pouvoir sélectionner que des moves inefficaces, avec score ≤ -5 (exemples donnés : Encore, PP stalling, objet Choice).
- Condition 2 : au moins un Pokémon de réserve doit satisfaire l’un des deux profils contre le Pokémon joueur actif : (a) être plus rapide et ne pas être OHKO ; ou (b) être plus lent et ne pas être 2HKO.
- Condition 3 : le Pokémon IA actuellement actif ne doit pas être à moins de 50 % de ses PV (formulation du guide : « must not be below 50% health » ; exactement 50 % reste donc admissible selon cette formulation).
- Si les conditions sont remplies, probabilité de switch : 50 %.
- Le candidat entrant est choisi par la logique Post-KO, mais le guide ajoute une exception : ne pas sélectionner un candidat qui échoue à la condition de viabilité de la condition 2.
- **Doubles :** une copie du guide précise que l’IA ne switch normalement pas en double, sauf situations rares (ex. Perish Song). Il faut conserver cette restriction et ne pas généraliser la règle de simple.
- **SOURCE_CONFLICT / nuance documentaire :** une autre transcription de la section décrit un bug de la condition 2 : après avoir trouvé un Pokémon plus rapide dans le banc, l’IA traiterait à tort les suivants comme plus rapides. Cette remarque de copie secondaire n’est pas une preuve indépendante du code runtime ; conserver comme anomalie signalée, à vérifier.

### B. Sélection Post-KO (document dédié)
Le document « Post-KO Switch-in AI » attribue un score à chaque Pokémon de réserve contre le Pokémon joueur encore actif :
- +5 : le candidat est plus rapide et le met OHKO.
- +4 : le candidat est plus lent, met OHKO et n’est pas lui-même OHKO.
- +3 : le candidat est plus rapide et inflige plus de dégâts qu’il n’en reçoit, comparés en pourcentage (pas en dégâts bruts).
- +2 : le candidat est plus lent et inflige plus de dégâts qu’il n’en reçoit, comparés en pourcentage.
- +1 : le candidat est plus rapide.
- 0 : valeur par défaut.
- -1 : le candidat est plus lent et est OHKO.
- Cas spéciaux : Ditto +2 ; Wynaut/Wobbuffet +2 tant qu’ils ne sont pas plus lents que le joueur et OHKO.
- Sélection du score maximal ; en cas d’égalité, premier Pokémon dans l’ordre de l’équipe.

### C. Calculateur communautaire : implémentation Post-KO
- `scoreAISwitchIn` reprend la hiérarchie +5/+4/+3/+2/+1/0/-1, le calcul de dégâts en pourcentage, Ditto +2 et Wynaut/Wobbuffet +2 avec refus si plus lent et OHKO.
- **Écart d’égalité de vitesse :** la branche générique utilise `candidateSpeed > playerSpeed` (strictement plus rapide), tandis que la branche Wynaut/Wobbuffet utilise `>=` (plus rapide ou égal). Le score documenté dit « faster » sans expliciter ce cas dans toutes les branches ; égalité de vitesse générique = UNKNOWN / différence d’implémentation.
- `predictAISwitchIn` écarte le slot K.-O. et les Pokémon à 0 PV ; si un seul candidat est vivant, il est choisi avec score artificiel 0 (« only option »). Plusieurs candidats sont évalués avec les dégâts maximaux calculés dans chaque sens et leurs pourcentages ; le premier candidat rencontré conserve la priorité en cas d’égalité (mise à jour du meilleur seulement si score strictement supérieur), cohérent avec l’ordre de l’équipe.
- La sélection est déterministe dans cet outil ; ce n’est pas un modèle probabiliste du switch volontaire.

### D. Frontière du Battle Planner / absence de preuve
- Le Battle Planner appelle `predictAISwitchIn` lorsqu’un Pokémon adverse est mis K.-O., puis propose le résultat dans l’interface ; l’utilisateur peut résoudre manuellement le remplacement si aucune prédiction n’est disponible.
- Le README du calculateur indique encore « Post-KO switch-in AI — Deterministic switch order display (except for crit variance cases) » et « Switch percentage — Show AI switch probability … » comme éléments manquants. Cela confirme que la probabilité du switch volontaire n’est pas implémentée/affichée dans cet outil.
- Aucun handler de switch volontaire n’a été trouvé dans `calc/src/ai.ts`. L’absence dans ce calculateur secondaire ne prouve pas une absence du jeu.
- Le calculateur Post-KO prend un Pokémon joueur actif, la team adverse et une fonction de dégâts max ; ce périmètre ne démontre pas prise en compte de tous les statuts, capacités, objets, hazards, doubles, restrictions d’équipe, règles de format ou choix de switch propres au runtime.

### E. Synthèse / architecture IA2
1. **Déclencheur volontaire** : vérifier séparément le score maximal disponible des moves (≤ -5), la viabilité d’au moins un candidat de réserve, le seuil PV de l’actif et le contexte simple/double.
2. **Décision probabiliste** : 50 % uniquement après satisfaction de toutes les conditions documentées ; ne pas transformer ce taux en probabilité universelle de switch.
3. **Sélection du remplaçant** : appliquer le classement Post-KO, puis filtre d’éligibilité supplémentaire du switch volontaire ; tie-break ordre de l’équipe.
4. **Post-KO obligatoire** : ne pas confondre remplacement imposé après K.-O. et switch stratégique volontaire.
5. **Dégâts** : la règle Post-KO compare des pourcentages de dégâts reçus/infligés ; conserver dégâts bruts, pourcentages, prédiction OHKO/2HKO et score de switch comme données distinctes.

**Statuts :** guide et document Post-KO = SOURCE_DOCUMENTED ; Battle Planner = SECONDARY_IMPLEMENTATION ; comportement runtime détaillé = UNKNOWN. Les nuances doubles et le bug de condition 2 doivent rester explicitement tracés. Aucun test runtime, build ou benchmark exécuté pour cette tranche ; aucun code du jeu ni fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts.


## 11.53 — Tranche 21 : hazards d'entrée et viabilité des remplaçants

**Question examinée :** le classement Post-KO tient-il compte des hazards, de la perte de PV à l'entrée et des capacités/objets qui modifient la survie ?

### A. Ce que décrit la documentation Run & Bun 1.07
- Le score Post-KO compare le candidat au Pokémon joueur actif : vitesse, capacité d'OHKO et comparaison des dégâts infligés/reçus en pourcentage. La règle publiée ne mentionne pas explicitement une simulation des dégâts de hazards sur le candidat avant le classement.
- Le filtre du switch volontaire exige un candidat plus rapide qui ne serait pas OHKO, ou plus lent qui ne serait pas 2HKO. La documentation ne précise pas dans ce passage si les PV utilisés sont ajustés après hazards.
- La documentation stratégique du jeu décrit les hazards et leur influence sur les entrées, mais cette mécanique générale ne suffit pas à prouver que le calcul Post-KO les incorpore dans son score.
- La documentation 1.07 cite Sturdy/Focus Sash actifs dans des filtres de setup et de contre-attaque ; elle ne fournit pas une formule générale de score Post-KO tenant compte de Sturdy, Focus Sash, Magic Guard, Boots ou des hazards.

### B. Implémentation secondaire Battle Planner
Source : `SynchEleven/rnb-calc-ultimate`, `src/js/battle_planner_logic.js`.
- `predictAISwitchIn` parcourt les candidats vivants (PV > 0), exclut le slot K.-O., calcule vitesse, PV courants et dégâts maximaux dans les deux sens, puis appelle `scoreAISwitchIn`. Le score reprend les catégories +5/+4/+3/+2/+1/0/-1 et les cas Ditto/Wynaut/Wobbuffet.
- Les dégâts comparés pour le score sont les maxima bruts fournis par `calcBestDamage`, convertis en pourcentage des PV max des cibles. Le prédicteur ne fait pas appel à `applyEntryHazards` avant le calcul du score.
- Le remplacement effectif est séparé : `performSwitch` clone le candidat, réinitialise ses boosts puis appelle `applyEntryHazards`. Cela confirme dans cet outil que les hazards sont appliqués après la sélection du candidat, pas intégrés à son classement Post-KO.
- `applyEntryHazards` applique Stealth Rock selon l'efficacité Roche ; Spikes en 1/8, 1/6 ou 1/4 des PV max ; Toxic Spikes poison / grave poison et absorption par type Poison ; Sticky Web baisse la Vitesse d'un cran. Magic Guard annule l'ensemble des effets d'entrée dans ce code.
- Limites visibles du simulateur : Spikes et Toxic Spikes testent Flying et Levitate ; Sticky Web aussi. Toxic Spikes exclut Steel et applique le statut si la cible est sans statut. Les effets ne traitent pas de manière exhaustive toutes les capacités/objets/générations. Aucun traitement Heavy-Duty Boots n'a été trouvé dans ce handler. Ne pas assimiler cette omission à une absence dans le jeu.
- Focus Sash est simulé dans une fonction distincte `simulateHPAfterDamage` (survie à 1 PV si plein PV) ; cette fonction n'est pas appelée par le calcul de score Post-KO montré. Sturdy est visible dans d'autres branches de l'outil, mais pas intégré dans le calcul Post-KO décrit ici.

### C. Conséquence fonctionnelle
- Pour le Battle Planner : **classement Post-KO avant hazards**, puis application des hazards après choix. Il peut donc sélectionner un Pokémon qui perd ensuite des PV, un statut ou de la vitesse à l'entrée, voire qui tombe K.-O. à cause des hazards.
- Pour Run & Bun runtime : **UNKNOWN**. Le document Post-KO ne dit pas si les dégâts d'entrée sont anticipés ; le calculateur communautaire ne peut pas répondre à la place du jeu.
- Pour la reconstruction IA2, ne pas ajouter de pénalité hazards au score Post-KO tant qu'une source primaire ne l'établit pas. Conserver deux opérations séparées dans le modèle : (1) évaluation de viabilité / score du candidat ; (2) simulation d'entrée après sélection, avec hazards et effets d'entrée.

### D. Références mécaniques externes et limites
Les règles générales de hazards (Stealth Rock typé, Spikes selon couches, Toxic Spikes selon immunités/absorption, Sticky Web sur cibles affectées) sont des mécaniques de combat, pas des preuves du calcul décisionnel de l'IA. Les détails varient selon génération et exceptions ; le modèle IA doit suivre les règles de la version cible, non un résumé général.

**Statuts probatoires :** guide/Post-KO Run & Bun = SOURCE_DOCUMENTED pour les scores, mais SILENT sur intégration hazards ; Battle Planner = SECONDARY_IMPLEMENTATION ; runtime = UNKNOWN. Aucun test runtime, build ou benchmark exécuté. Aucun code du jeu ni fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts.

## 11.54. Tranche 22 — Capacités et effets déclenchés à l'entrée (switch-in)

**Question :** les capacités d'entrée interviennent-elles dans le classement Post-KO, la prédiction des dégâts/viabilité, ou seulement après le choix du remplaçant ?

### Sources Run & Bun 1.07
Le guide IA 1.07 et le document Post-KO décrivent le classement des réserves (vitesse, OHKO, ratio de dégâts, exceptions d'espèces), mais ne spécifient pas de branche de score pour Intimidate, Trace, Download, Drizzle, Drought, Sand Stream, Snow Warning ou les capacités de terrain. Ils sont **SILENT** sur leur intégration au classement et sur l'ordre de résolution entre choix, entrée, capacité et effets météo/terrain. Runtime **UNKNOWN**. L'absence de mention dans une source descriptive non exhaustive ne prouve pas l'absence d'un comportement runtime.

### Battle Planner communautaire
- `predictAISwitchIn` construit les candidats vivants puis compare vitesse, PV courants et dégâts maximaux dans les deux sens. `scoreAISwitchIn` reçoit vitesse, PV et dégâts/ratios ; aucun paramètre ne représente une capacité d'entrée, météo/terrain projeté, baisse de stats à l'entrée ou copie de talent.
- `scoreAISwitchIn` classe Ditto (+2), Wynaut/Wobbuffet (branche spéciale), puis les candidats selon vitesse, OHKO et meilleur ratio. Les valeurs sont celles des snapshots ; aucun ajustement explicite Intimidate, Trace, Download, météo ou terrain n'apparaît dans ce chemin.
- `performSwitch` synchronise l'actif sortant, charge le candidat, remet ses boosts à zéro, initialise `turnsOnField` puis appelle `applyEntryHazards`. Aucun appel à un handler de capacités d'entrée n'est visible dans cette séquence.
- `applyEntryHazards` gère hazards et quelques immunités spécifiques ; ce n'est pas un gestionnaire général de capacités switch-in.
- La recherche de `calc/src/ai.ts` ne fait pas ressortir de handlers dédiés à ces capacités. La présence de Drizzle/Drought dans les données d'espèces ou de calcul ne prouve ni leur exécution à l'entrée ni leur prise en compte dans le choix.
- Aucun traitement de Heavy-Duty Boots ou Air Balloon n'a été trouvé dans le handler hazards étudié ; cette absence est limitée au code lu et ne permet aucune conclusion sur Run & Bun.

| Famille | Intégration au score Post-KO Run & Bun | Battle Planner secondaire | Runtime |
|---|---|---|---|
| Intimidate / anti-baisse (Clear Body, White Smoke, Contrary, Defiant, Competitive, Hyper Cutter, Inner Focus selon génération) | Non documentée | Pas d'effet d'entrée/projection visible dans le chemin de sélection | UNKNOWN |
| Trace | Non documentée | Aucun handler switch-in visible | UNKNOWN |
| Download | Non documentée | Aucun calcul projeté visible | UNKNOWN |
| Drizzle / Drought / Sand Stream / Snow Warning | Non documentée | Pas de météo projetée dans `scoreAISwitchIn` | UNKNOWN |
| Electric / Grassy / Misty / Psychic Surge | Non documentée | Pas de terrain projeté dans `scoreAISwitchIn` | UNKNOWN |
| Autres capacités / objets (Air Balloon, Heavy-Duty Boots) | Non documentée | Pas d'intégration visible dans le chemin étudié ; hazards simplifiés | UNKNOWN |

### Conséquence IA2
Conserver trois opérations : (1) classement du candidat avec les variables attestées ; (2) résolution des capacités/effets d'entrée selon les règles de combat de la génération cible ; (3) recalcul de l'état réel après entrée. Ne pas introduire de bonus/malus Intimidate, météo, terrain ou objet dans le score Post-KO sans preuve primaire. Une prédiction prospective de ces effets serait une décision d'architecture distincte, pas une règle démontrée du guide.

**Statuts :** guide/Post-KO = SOURCE_DOCUMENTED pour le barème, SILENT sur ces effets ; Battle Planner = SECONDARY_IMPLEMENTATION, absence de handler observée dans le chemin examiné ; runtime = UNKNOWN. Aucun test moteur, build ou benchmark exécuté. Aucun code du jeu ni fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts.


## 11.55. Tranche 23 — cycle réel de switch-in du Battle Planner : capacités d'entrée, hazards et couverture des tests

**Question :** après la sélection d'un remplaçant, le simulateur secondaire résout-il les capacités déclenchées à l'entrée et dans quel ordre par rapport aux hazards, au prochain choix et à la progression du tour ? Cette analyse prolonge §11.53–11.54 ; elle ne constitue pas une preuve du runtime Run & Bun.

### A. Sources et périmètre contrôlé

Lecture statique du dépôt public `SynchEleven/rnb-calc-ultimate`, branche `main`, fichiers récupérés pendant cette passe :
- `src/js/battle_planner_logic.js`, blob SHA `361ed8e731740f5dd9326b1355fb62efd3069aff` ;
- `src/js/battle_planner_ui.js`, blob SHA `5489098487426325f69a62dbdfcf5ab60f0d2760` ;
- `src/js/__tests__/battle_planner_logic.test.js`, blob SHA `0b1ffb0bb5cff91155fa018c0a07527e9c38b1bd` ;
- `README.md`, blob SHA `c036233261015eb63c5aa77731063f26f11551e7`.

Il s'agit d'une lecture de code et de tests existants, pas d'une exécution du projet. Les blobs sont ceux servis par `main` au moment de la consultation ; aucun commit Git immuable du dépôt tiers n'a été épinglé pendant cette passe. Le README présente explicitement le Battle Planner comme simulateur de combat et répertorie des fonctionnalités manquantes ; il ne le présente pas comme le runtime original du jeu.

### B. Séquence effectivement codée dans `performSwitch`

Le chemin observé effectue les opérations suivantes :
1. synchronise les PV et le statut du Pokémon sortant dans l'équipe ;
2. remet ses boosts enregistrés à zéro ;
3. charge le clone du Pokémon entrant et met son slot actif à jour ;
4. remet les boosts du Pokémon entrant à zéro ;
5. initialise `turnsOnField = -1` ;
6. appelle `applyEntryHazards` et renvoie les descriptions des effets de hazards.

Aucun appel à un dispatcher général de capacités déclenchées à l'entrée n'apparaît dans cette fonction. La recherche ciblée dans le fichier logique n'a trouvé aucune référence à Intimidate, Trace, Download, Drizzle, Drought, Sand Stream, Snow Warning ou aux capacités Surge. Les seules capacités explicitement lues dans le handler hazards sont Magic Guard et Levitate.

### C. Effets d'entrée effectivement présents et limites du handler hazards

- Stealth Rock : dégâts calculés depuis un tableau de type Roche simplifié.
- Spikes : dégâts selon le nombre de couches, avec exclusions Flying et Levitate.
- Toxic Spikes : absorption par type Poison ; sinon poison / grave poison selon les couches, sous les conditions de statut codées.
- Sticky Web : baisse de Vitesse d'un cran, sauf Flying / Levitate.
- Magic Guard : retour anticipé avant le traitement de tous ces effets dans ce handler, y compris Toxic Spikes et Sticky Web ; ce n'est donc pas seulement une immunité aux dégâts de hazards dans cette implémentation.
- Heavy-Duty Boots et Air Balloon ne sont pas traités dans le handler étudié. Cette absence est limitée à ce code et ne prouve rien sur le runtime Run & Bun.

Le tableau de type Roche contient une liste codée de types ; le traitement est explicitement simplifié et ne doit pas être réutilisé comme autorité Gen 9 exhaustive sans audit distinct.

### D. Appels UI et moments de résolution

Les appels UI repérés à `performSwitch` couvrent les switches ordinaires, le remplacement après K.-O., les remplacements U-turn / Volt Switch, les remplacements forcés et la sélection manuelle d'un membre d'équipe. Dans le chemin de fin de tour examiné, `completeTurn` appelle `performSwitch` pour les remplaçants, puis ajoute le nouvel état à l'arbre et navigue vers le nouveau nœud. Aucun traitement de capacité d'entrée n'est intercalé entre ces opérations dans le bloc lu.

Pour un switch exécuté comme première action du tour, l'UI appelle aussi `performSwitch` avant l'action du second combattant. Le code ne montre pas de dispatcher de capacité d'entrée à cet endroit. Il ne faut toutefois pas généraliser cette observation à toutes les routes du programme sans test d'intégration ou audit complet de chaque branche.

### E. Couverture des tests présents — et ce qu'elle ne valide pas

Le fichier de tests contient des cas pour : reset des boosts, synchronisation des PV du sortant, application de Stealth Rock et Spikes, reset de `turnsOnField`, puis interaction Fake Out après le cycle `-1 → fin de tour → 0`. Les tests de hazards couvrent également certaines exceptions, dont Magic Guard et Levitate.

Aucun cas de test trouvé dans les sections `performSwitch` / `applyEntryHazards` ne vérifie l'activation d'Intimidate, Trace, Download, des capacités météo ou des capacités de terrain à l'entrée. Des tests distincts couvrent des capacités de soin de fin de tour (par ex. Rain Dish, Dry Skin, Ice Body, Poison Heal) ; ils ne prouvent pas un déclenchement switch-in.

Le README signale séparément des lacunes du Battle Planner concernant des effets de fin de tour (Wish, Aqua Ring, Ingrain, etc.) et des effets d'objets. Ces déclarations sont des limites annoncées par l'auteur du calculateur, non des preuves sur le jeu original.

### F. Conclusion fonctionnelle et frontières de preuve

| Couche | Constat sur le Battle Planner | Statut Run & Bun |
|---|---|---|
| Sélection du remplaçant | Barème Post-KO documenté aux §11.52–11.54 ; aucune projection d'aptitudes d'entrée visible dans le scorer | SOURCE_DOCUMENTED pour le barème ; SILENT sur les aptitudes ; runtime UNKNOWN |
| Chargement du remplaçant | Clone, reset des boosts, `turnsOnField=-1` | SECONDARY_IMPLEMENTATION ; runtime UNKNOWN |
| Hazards d'entrée | Handler partiel Stealth Rock / Spikes / Toxic Spikes / Sticky Web | SECONDARY_IMPLEMENTATION ; ne pas extrapoler au jeu |
| Capacités switch-in | Aucun dispatcher ni appel visible dans le chemin examiné | SOURCE SILENT / runtime UNKNOWN |
| Tests | Tests unitaires existants sur hazards et état d'entrée, pas sur les capacités switch-in ciblées | Existence des tests vérifiée par lecture ; tests non exécutés pendant cette tranche |

**Conséquence IA2 :** conserver la séparation en quatre opérations : (1) classer le candidat ; (2) charger le remplaçant et résoudre les effets d'entrée selon les règles de combat Gen 9 autoritatives ; (3) recalculer l'état effectif (PV, statut, boosts, météo, terrain, vitesses et immunités) ; (4) reprendre le tour selon l'ordre autoritatif. Ne pas ajouter ces effets au score Post-KO et ne pas déclarer leur absence dans Run & Bun sur la seule base du calculateur.

**Statuts :** guide/Post-KO = SOURCE_DOCUMENTED pour le barème, SILENT sur la séquence des capacités ; Battle Planner = SECONDARY_IMPLEMENTATION ; couverture tests = SOURCE_CODE_REVIEWED, NOT_EXECUTED ; runtime Run & Bun = UNKNOWN. Aucun test, build, benchmark ou test moteur exécuté. Aucun code du jeu, asset ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts.


## 11.56. Tranche 24 — ordre de résolution des capacités switch-in et effets de terrain/météo (référence moteur Gen 9)

**Question :** comment un moteur Gen 9 autoritatif organise-t-il l'entrée simultanée de plusieurs Pokémon, l'ordre des handlers switch-in et les capacités qui modifient l'état global ou les statistiques avant la reprise des actions ? Cette tranche établit une référence de mécanique moteur ; elle ne prouve pas que Run & Bun reproduit Pokémon Showdown.

### A. Sources et épinglage

Lecture statique du dépôt public `smogon/pokemon-showdown`, révision Git `afbe26a9c78cc285ce394a07bd4b69607ef8b91b` :
- `sim/battle-actions.ts`, blob `beb3911089a6936465f7180f47d0f12f1283c4b3` ;
- `sim/battle.ts`, blob `84f14a50c71cb2ded7e26fc62da597e8e9210da5` ;
- `data/abilities.ts`, blob `49bb1d4d99f58fe8a90788d9c9d7c561aca66b9e` ;
- `data/conditions.ts`, blob `c72966a4110abfda861a2867de2e36dfd77e9bbd`.

Référence utilisée pour comprendre une implémentation Gen 9 de moteur de combat open source. Ce n'est ni une source Run & Bun, ni une preuve de la ROM, ni une décision d'architecture approuvée pour Sunset Arise. Lecture statique seulement ; aucune suite de tests ni simulation exécutée pendant cette tranche.

### B. Séquence switch-in dans le moteur de référence

Dans `BattleActions.switchIn`, le moteur :
1. résout la sortie de l'actif, les effets de fin de capacité/objet et les volatiles ;
2. active le nouveau Pokémon, initialise ses compteurs d'activité et ses états de capacité/objet ;
3. exécute `BeforeSwitchIn` ;
4. inscrit une action `runSwitch` dans la file.

Dans `runSwitch`, le moteur regroupe les actions `runSwitch` consécutives, trie les Pokémon actifs par vitesse et construit `speedOrder`, puis déclenche un événement de terrain `SwitchIn` pour le groupe. Le groupement signifie que les entrants du même lot sont présents au moment où les handlers sont évalués ; on ne doit pas modéliser chaque entrée comme un tour indépendant par défaut.

Pour les générations modernes, `getCallback` transforme le callback `onStart` des capacités et objets en callback `onSwitchIn` pendant cet événement, lorsqu'aucun `onSwitchIn` spécialisé n'existe. Cela permet aux effets codés en `onStart` (par ex. météo, terrain, Intimidate, Download) de participer au traitement de l'entrée.

### C. Ordre des handlers : priorité, vitesse et ordre secondaire

`resolvePriority` construit notamment :
- `order` depuis `onSwitchInOrder` ;
- `priority` depuis `onSwitchInPriority` ;
- `subOrder` depuis `onSwitchInSubOrder`, ou une valeur par défaut dépendant du type d'effet ;
- la vitesse du détenteur de l'effet.

Pour les événements SwitchIn, la vitesse des Pokémon est résolue avant les handlers et les égalités sont départagées de manière stable à partir de `speedOrder` ; le code soustrait une petite fraction liée à la position dans l'ordre de vitesse. Les handlers ne sont pas re-triés entre les activations. Les effets peuvent aussi définir une priorité explicite : il n'existe donc pas une règle universelle « capacité A toujours avant capacité B » indépendante des priorités, vitesses et exceptions de chaque handler.

Conséquence : la modélisation Sunset Arise devra préserver l'ordre et les conditions de résolution, pas simplement appliquer une liste fixe Intimidate → météo → terrain → Download. L'ordre exact doit être repris des règles Gen 9 pertinentes et testé sur les cas d'égalité et d'entrées multiples.

### D. Effets concrets observés dans la source Gen 9

| Capacité | Handler observé | Conséquence / dépendance |
|---|---|---|
| Intimidate | `onStart` ; baisse l'Attaque des adversaires adjacents de 1 cran, sauf Substitute | Cible les foes adjacents ; Guard Dog et autres effets de modification peuvent interagir avec la baisse |
| Download | `onStart` ; additionne Défense et Défense Spéciale des adversaires adjacents ; si Défense totale ≥ Déf. Spé. totale, +1 Attaque Spéciale, sinon +1 Attaque | En double, l'évaluation agrège les adversaires adjacents ; ce n'est pas un simple choix fondé sur un seul adversaire |
| Trace | `onStart` puis `onUpdate` ; cherche les capacités copiables des foes adjacents et en choisit une via l'échantillonnage du moteur | Dépend des cibles adjacentes, capacités non copiables et RNG ; ne peut pas être projetée comme une copie déterministe sans modèle d'information |
| Drizzle / Drought | `onStart` ; pose pluie / soleil | Pose l'état météo via le champ ; cas particuliers de Kyogre/Groudon avec orbes primordiales dans le code |
| Sand Stream / Snow Warning | `onStart` ; pose tempête de sable / neige | Même famille d'effet global, avec durée et interactions gouvernées par le moteur |
| Electric / Grassy / Misty / Psychic Surge | `onStart` ; pose le terrain correspondant | Modifie l'état global ; les conséquences sur les actions et Pokémon actifs sont ensuite traitées par les handlers concernés |

Les effets d'entrée ne sont donc pas tous de simples bonus propres au Pokémon entrant : certains modifient les statistiques d'adversaires, d'autres choisissent une capacité adverse, d'autres changent le champ de bataille. En doubles, les cibles adjacentes et les deux adversaires peuvent modifier le résultat.

### E. Conséquences pour la prédiction IA et séparation des couches

Pour une prédiction prospective du switch-in, quatre objets doivent être séparés :
1. **Classement du candidat** : barème Post-KO et filtres de viabilité publiés, sans ajouter de bonus non documenté.
2. **État d'entrée projeté** : entrants simultanés, positions, adversaires adjacents, capacités et objets réellement connus, RNG/choix aléatoires et ordre de handlers.
3. **Résolution effective** : application des changements de stages, capacité copiée, météo/terrain et hazards conformément à l'autorité de combat.
4. **Reprise de décision** : recalcul des dégâts, vitesses, immunités, cibles et actions légales à partir du nouvel état.

Une capacité qui modifie l'Attaque adverse peut changer les dégâts et la viabilité après l'entrée ; une capacité météo/terrain peut modifier les dégâts, la vitesse, les immunités ou les priorités ; Trace peut créer une dépendance RNG. Mais ces effets ne doivent pas être rétroactivement intégrés au score Post-KO Run & Bun sans preuve qu'il les anticipe. Le moteur de référence ne démontre pas non plus que Run & Bun projette ces effets avant de choisir son remplaçant.

### F. Écarts et questions non résolues

- Guide Run & Bun 1.07 et document Post-KO : aucune formule ou séquence contrôlée ne démontre l'intégration d'Intimidate, Trace, Download, météo ou terrain dans le score Post-KO. **SOURCE SILENT ; runtime UNKNOWN.**
- Battle Planner communautaire : le chemin `performSwitch` / `applyEntryHazards` précédemment audité n'expose pas le dispatcher général SwitchIn du moteur Showdown. **SECONDARY_IMPLEMENTATION partielle**, sans équivalence démontrée.
- Pokémon Showdown : ordre et handlers documentés par le code épinglé. **GEN9_REFERENCE_IMPLEMENTATION**, pas preuve de fidélité Run & Bun.
- RNG Trace : sélection via `sample` visible dans le code ; la politique de prédiction Run & Bun et la connaissance que l'IA possède des capacités adverses restent inconnues.
- Ordre en entrée multiple, cas d'égalité de vitesse, priorité de capacité, effets de terrain/météo déjà actifs et interactions entre plusieurs capacités : à couvrir par tests de conformité si une implémentation est autorisée.

**Conclusion IA2 :** ne pas réduire le switch-in à « charger un Pokémon puis appliquer les hazards ». Une référence Gen 9 complète comporte un lot d'entrées, un événement SwitchIn trié, des handlers d'aptitudes et d'objets, des changements d'état globaux et des dépendances RNG. Conserver cette complexité dans la couche de résolution Gen 9, distincte du score de sélection. Aucun arbitrage propriétaire n'est pris.

**Statuts :** guide Run & Bun = SOURCE SILENT sur l'ordre exact et l'intégration au score ; Battle Planner = SECONDARY_IMPLEMENTATION partielle ; Pokémon Showdown = GEN9_REFERENCE_IMPLEMENTATION (code lu, non exécuté) ; runtime Run & Bun = UNKNOWN. Aucun test moteur/build/benchmark exécuté ; aucun code du jeu, fixture, asset ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts.


## 11.57. Tranche 25 — interactions en chaîne autour d'Intimidate : blocage, renvoi et capacités réactives

**Question :** une baisse de statistique provoquée à l'entrée est-elle toujours appliquée, et quelles capacités peuvent l'annuler, la renvoyer ou déclencher un effet secondaire ? Cette tranche étudie le moteur Gen 9 de référence ; elle ne démontre pas que Run & Bun utilise ces règles ou que son IA les anticipe.

### A. Sources et périmètre

Lecture statique du dépôt public `smogon/pokemon-showdown`, révision Git épinglée `afbe26a9c78cc285ce394a07bd4b69607ef8b91b`, fichier `data/abilities.ts`, blob SHA `49bb1d4d99f58fe8a90788d9c9d7c561aca66b9e`. Sections consultées : Clear Body, Competitive, Defiant, Download, Guard Dog, Inner Focus, Intimidate, Mirror Armor, Oblivious, Own Tempo, Rattled, Scrappy et White Smoke. Lecture de code seulement ; tests non exécutés pendant cette tranche.

### B. Événement source : Intimidate

Le handler `Intimidate.onStart` parcourt les adversaires adjacents. Pour chaque cible :
- si elle possède Substitute, la baisse n'est pas envoyée et le moteur signale l'immunité ;
- sinon, le moteur tente une baisse d'Attaque d'un cran via le système général de boosts.

Il ne s'agit donc pas d'une simple écriture directe de la statistique : l'événement passe par le système de modification des boosts, qui déclenche les capacités réactives et les filtres `onTryBoost`.

### C. Familles de réponses au boost négatif

| Capacité ciblée | Mécanisme dans le code | Résultat face à Intimidate |
|---|---|---|
| Clear Body | `onTryBoost` supprime les boosts négatifs venant d'une autre source | La baisse est bloquée |
| White Smoke | Même famille de filtre `onTryBoost` | La baisse est bloquée |
| Inner Focus | Filtre explicitement une baisse d'Attaque dont l'effet est Intimidate | La baisse d'Intimidate est bloquée ; ce n'est pas une immunité générale à tous les boosts négatifs |
| Own Tempo | Filtre explicitement la baisse d'Attaque provenant d'Intimidate | La baisse d'Intimidate est bloquée |
| Oblivious | Filtre explicitement la baisse d'Attaque provenant d'Intimidate | La baisse d'Intimidate est bloquée |
| Scrappy | Filtre explicitement la baisse d'Attaque provenant d'Intimidate | La baisse d'Intimidate est bloquée |
| Mirror Armor | Supprime le boost négatif reçu puis le renvoie à la source si celle-ci est encore présente | Intimidate peut être renvoyé contre son utilisateur ; le code évite la récursion si l'effet est déjà Mirror Armor |
| Guard Dog | Supprime la baisse d'Attaque d'Intimidate et applique +1 Attaque à la cible | La baisse devient un bonus d'Attaque |
| Substitute | Vérifié directement par Intimidate avant l'appel au système de boosts | La cible sous Substitute n'est pas abaissée par ce handler |

Ces comportements sont spécifiques aux handlers observés dans cette révision. Ils ne doivent pas être transformés en une règle simplifiée « toutes les capacités anti-baisse fonctionnent pareil » : certains filtres sont généraux, d'autres testent explicitement l'effet Intimidate.

### D. Capacités réactives après une baisse effective

| Capacité | Handler | Conséquence |
|---|---|---|
| Defiant | `onAfterEachBoost` | Si un adversaire a réellement abaissé au moins une statistique, +2 Attaque |
| Competitive | `onAfterEachBoost` | Si un adversaire a réellement abaissé au moins une statistique, +2 Attaque Spéciale |
| Rattled | `onAfterBoost` | Si Intimidate a effectivement abaissé l'Attaque, +1 Vitesse |

Defiant et Competitive examinent le tableau des boosts effectivement appliqués et vérifient que la source est un adversaire. Rattled teste spécifiquement l'effet Intimidate et la présence d'une baisse d'Attaque dans l'événement. Un filtre qui supprime la baisse avant application ne doit donc pas être supposé déclencher ces réponses.

### E. Interaction à ne pas confondre : Download

Download n'est pas une réponse à Intimidate. C'est une capacité d'entrée distincte : le handler additionne les valeurs de Défense et de Défense Spéciale des adversaires, puis choisit +1 Attaque Spéciale si le total Défense est supérieur ou égal au total Défense Spéciale ; sinon, si le total Défense Spéciale existe, il choisit +1 Attaque. Cette comparaison est agrégée sur les adversaires dans la source examinée.

Il faut donc séparer :
- les capacités qui répondent à un boost négatif reçu (Defiant, Competitive, Rattled) ;
- les capacités qui filtrent ou renvoient ce boost (Clear Body, Mirror Armor, etc.) ;
- les capacités d'entrée autonomes qui calculent leur propre effet (Download).

### F. Conséquence pour le raisonnement de l'IA

Un évaluateur tactique qui prédit un switch-in ne peut pas conclure « Intimidate = -1 Attaque adverse » sans examiner la capacité, Substitute, la source du boost et les réponses réactives. Dans un double, chaque adversaire adjacent doit être traité individuellement : un Pokémon peut bloquer ou renvoyer la baisse tandis que l'autre la reçoit et déclenche Defiant/Competitive/Rattled.

Pour une IA, la séquence correcte de modélisation est :
1. identifier les cibles adjacentes et leurs capacités connues ;
2. vérifier les filtres et protections contre la baisse ;
3. résoudre la tentative de baisse et ses éventuels renvois ;
4. appliquer les réponses réactives déclenchées par les boosts effectivement reçus ;
5. recalculer les statistiques et les dégâts possibles avant le choix d'action suivant.

Ce raisonnement est une conséquence de la référence Gen 9, pas une formule découverte dans le score Post-KO Run & Bun.

### G. Statut de preuve et questions restantes

- Référence moteur Gen 9 : handlers et interactions observés dans le code épinglé. **GEN9_REFERENCE_IMPLEMENTATION**.
- Guide Run & Bun 1.07 / documentation Post-KO : aucune formule contrôlée ne démontre ces interactions dans le score de remplacement. **SOURCE SILENT ; runtime UNKNOWN.**
- Battle Planner communautaire : la tranche 23 a établi que le chemin de switch-in examiné n'expose pas un dispatcher complet de ces capacités. **SECONDARY_IMPLEMENTATION partielle.**
- IA Run & Bun : connaissance des capacités adverses, projection des déclenchements, gestion de l'information cachée et intégration éventuelle au score restent inconnues.
- Tests : aucun test de conformité n'a été exécuté pour cette tranche.

**Conclusion IA2 :** l'évaluation du switch-in doit distinguer le déclencheur initial, les filtres, les renvois et les réactions secondaires. Ne pas intégrer ces effets au score de sélection Run & Bun tant qu'une preuve directe ne l'établit pas. Les cas doubles et les capacités inconnues nécessitent une politique d'information explicite.

**Statuts :** source Gen 9 = code lu, non exécuté ; Run & Bun = SOURCE SILENT / runtime UNKNOWN ; Battle Planner = implémentation secondaire partielle. Aucun test moteur, build ou benchmark exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts.


## 11.58. Tranche 26 — copie, inversion et amplification des boosts (Contrary, Simple, Opportunist, Mirror Herb, Costar)

**Question :** comment le moteur traite-t-il un changement de statistique lorsqu'une capacité l'inverse, l'amplifie ou le copie chez un autre combattant ? Ces interactions sont pertinentes pour les prévisions de dégâts et les évaluations de tour, mais la référence moteur ne prouve pas leur présence dans Run & Bun.

### A. Sources et périmètre

Lecture statique de `smogon/pokemon-showdown`, révision épinglée `afbe26a9c78cc285ce394a07bd4b69607ef8b91b` :
- `data/abilities.ts`, blob `49bb1d4d99f58fe8a90788d9c9d7c561aca66b9e` ;
- `data/items.ts`, blob relevé pendant la tranche (handler Mirror Herb) ;
- `sim/battle.ts`, blob `84f14a50c71cb2ded7e26fc62da597e8e9210da5`, méthode `boost`.

Lecture statique seulement ; aucun test n'a été exécuté.

### B. Ordre général d'application d'un boost

Dans `Battle.boost`, le moteur :
1. déclenche `ChangeBoost` ;
2. plafonne les valeurs via `getCappedBoost` ;
3. déclenche `TryBoost` (filtres/refus/renvois) ;
4. applique chaque statistique individuellement avec `boostBy` ;
5. déclenche `AfterEachBoost` pour chaque statistique effectivement modifiée ;
6. déclenche ensuite `AfterBoost` une fois pour le tableau de boost traité.

Ce séquencement est essentiel : les transformations de Contrary/Simple sont en amont des filtres et de l'application ; les capacités réactives d'après-boost ne doivent pas être évaluées comme si le boost initial avait été appliqué sans modification. La fonction peut aussi recevoir des paramètres `isSecondary` et `isSelf`, ce qui affecte notamment la journalisation et certains cas de traitement.

### C. Inversion et amplification

| Capacité | Événement | Effet constaté |
|---|---|---|
| Contrary | `onChangeBoost` | Multiplie chaque variation par -1 ; exception explicite pour l'effet Z-Power |
| Simple | `onChangeBoost` | Multiplie chaque variation par 2 ; même exception Z-Power |

Exemples de transformation conceptuelle :
- une baisse de -1 devient +1 avec Contrary ;
- une hausse de +1 devient +2 avec Simple ;
- une baisse de -1 devient -2 avec Simple ;
- une baisse de -1 devient +1 avec Contrary, puis le plafond et les filtres restent à traiter dans la séquence générale.

Il ne faut pas supposer que les multiplicateurs contournent les limites de boosts : le moteur plafonne ensuite les valeurs avant le filtre `TryBoost` et l'application.

### D. Copie différée d'une hausse adverse

**Opportunist (capacité)** et **Mirror Herb (objet)** utilisent tous deux `onFoeAfterBoost` dans le code examiné :
- ils ne réagissent qu'aux composantes positives du tableau de boosts adverse ;
- ils accumulent les valeurs positives par statistique ;
- ils ignorent explicitement les boosts dont l'effet est déjà Opportunist ou Mirror Herb, pour éviter une propagation récursive ;
- ils ne copient pas les baisses.

Différence d'exécution :
- Opportunist mémorise les hausses observées, puis les applique à son porteur lors de certains points de synchronisation : entrée sur le terrain, après Méga-Évolution, après Téracristallisation, après un mouvement et en fin de tour (résiduel).
- Mirror Herb accumule également les hausses, puis déclenche l'utilisation de l'objet à certains points : après un mouvement, lors d'une entrée, après Méga-Évolution/Téracristallisation ou au résiduel. Son handler `onUse` applique le tableau accumulé ; l'objet est consommé par le mécanisme normal d'utilisation.

La copie n'est donc pas nécessairement une modification simultanée au moment exact où l'adversaire reçoit son boost. Le moment de synchronisation et l'état de combat entre-temps comptent.

### E. Copie d'un partenaire à l'entrée : Costar

Costar est distinct des deux mécanismes précédents :
- son `onSwitchInPriority` est explicitement fixé à -2 ;
- il choisit le premier allié retourné par `allies()` ;
- il copie directement les niveaux de boosts de cet allié ;
- il copie aussi certains effets critiques temporaires (`dragoncheer`, `focusenergy`, `gmaxchistrike`, `laserfocus`) avec traitement spécifique des données associées.

Costar ne copie donc pas une hausse adverse événement par événement : il reproduit l'état de boosts courant d'un partenaire à son entrée. La sélection de l'allié et le moment de l'entrée sont déterminants.

### F. Conséquences pour les calculs et la décision

Pour un évaluateur tactique, une hausse adverse ne peut pas être considérée comme isolée :
- elle peut être inversée ou amplifiée chez son bénéficiaire ;
- elle peut être copiée par un ou plusieurs adversaires équipés d'Opportunist/Mirror Herb ;
- les boosts d'un partenaire peuvent être reproduits par Costar lors d'une entrée ;
- l'application différée peut faire apparaître le boost copié après une action ou à un point de synchronisation, et donc modifier les dégâts disponibles pour les décisions suivantes plutôt que nécessairement pour l'action déjà résolue.

La projection de dégâts doit utiliser les niveaux de boosts effectifs au moment du calcul, pas uniquement les boosts annoncés par le mouvement initial. En doubles, il faut examiner chaque adversaire et chaque partenaire séparément ; plusieurs copies peuvent être déclenchées, et leurs moments d'application peuvent différer.

### G. Statut de preuve et inconnues Run & Bun

- Référence Gen 9 : handlers et ordre général observés dans le code épinglé. **GEN9_REFERENCE_IMPLEMENTATION**.
- Guide Run & Bun 1.07 / documentation Post-KO : aucune formule examinée ne démontre que le score anticipe ces copies, inversions, amplifications ou applications différées. **SOURCE SILENT ; runtime UNKNOWN.**
- Battle Planner communautaire : les limites déjà relevées sur son cycle switch-in ne permettent pas d'en faire une preuve de couverture complète de ces effets.
- IA Run & Bun : détection des objets/capacités, anticipation des copies, connaissance des boosts futurs et intégration au score restent inconnues.
- Tests : aucun test moteur exécuté dans cette tranche.

**Conclusion IA2 :** la représentation d'un boost doit conserver sa source, sa cible, son tableau par statistique, sa transformation, ses filtres et son moment d'application. Ne pas réduire Opportunist, Mirror Herb et Costar à une fonction générique de « copie de boosts » ; leurs déclencheurs et temporalités sont distincts. Ne pas attribuer ces capacités au score Run & Bun sans preuve directe.

**Statuts :** code Gen 9 lu, non exécuté ; Run & Bun = SOURCE SILENT / runtime UNKNOWN ; aucune clôture de P1.11. P1-11-B et B5-DEC-01..09 restent ouverts. Aucun code du jeu, asset, fixture ou fichier P2 modifié.


## 11.59. Tranche 27 — boosts ignorés, neutralisés, volés ou réinitialisés (Unaware, Mold Breaker, Haze et mouvements associés)

**Question :** les boosts visibles sur le terrain correspondent-ils toujours aux statistiques prises en compte pour les dégâts ? Et quelles actions peuvent supprimer, inverser ou voler ces boosts ? Cette tranche documente la référence moteur Gen 9, sans présumer de la présence de ces règles dans Run & Bun.

### A. Sources et périmètre

Lecture statique de `smogon/pokemon-showdown`, révision épinglée `afbe26a9c78cc285ce394a07bd4b69607ef8b91b` :
- `data/abilities.ts`, blob `49bb1d4d99f58fe8a90788d9c9d7c561aca66b9e` ;
- `data/moves.ts`, source des handlers Haze, Clear Smog, Psych Up, Spectral Thief et Topsy-Turvy ;
- `sim/battle.ts`, source du filtrage des événements Mold Breaker et du pipeline de boosts.

Lecture statique uniquement ; aucun test ou benchmark exécuté.

### B. Unaware : ignorer certains boosts pour le calcul, sans les effacer

Le handler `Unaware.onAnyModifyBoost` modifie les boosts pris en compte dans le contexte d'une attaque :
- quand le porteur d'Unaware est l'attaquant actif et que la cible est l'adversaire, il neutralise les boosts de Défense, Défense Spéciale et Esquive de la cible ;
- quand le porteur d'Unaware est la cible active et que l'attaquant est l'adversaire, il neutralise les boosts d'Attaque, Défense, Attaque Spéciale et Précision de l'attaquant.

Point important : le handler ajuste le tableau de boosts utilisé par l'événement de calcul ; il ne remet pas à zéro les boosts stockés sur le Pokémon. Les boosts restent donc présents et peuvent redevenir pertinents contre un autre adversaire ou lorsque le contexte d'attaque change. Il ne faut pas décrire Unaware comme Haze ni comme une suppression permanente des hausses.

### C. Mold Breaker, Teravolt et Turboblaze : suppression contextuelle des capacités adverses

Mold Breaker, Teravolt et Turboblaze définissent `onModifyMove` pour positionner `move.ignoreAbility = true`. Le moteur utilise ensuite ce marqueur pour supprimer certains handlers de capacités défensives pendant les événements associés à ce mouvement.

La logique de `Battle` consultée montre que la suppression est limitée aux événements considérés comme liés à l'action offensive (par exemple BasePower, Immunity, ModifyAtk/Def/SpA/SpD, ModifyBoost, ModifyDamage, TryHit et certains autres). Ce n'est pas une désactivation générale et permanente de la capacité adverse. Le code prévoit aussi l'exception de l'objet Ability Shield sur la cible.

Conséquence : il faut évaluer la capacité ignorée dans le contexte du mouvement précis, et non retirer globalement la capacité de l'état du combat. Ne pas extrapoler cette règle aux capacités d'entrée, aux effets résiduels ou à tous les événements sans examiner leur type.

### D. Réinitialisation et transformation des boosts par les mouvements

| Mouvement | Traitement observé | Portée |
|---|---|---|
| Haze | Parcourt tous les Pokémon actifs et appelle `clearBoosts()` | Réinitialise les boosts de tous les actifs, alliés et adversaires |
| Clear Smog | Appelle `target.clearBoosts()` sur la cible touchée | Réinitialise les boosts de la cible après le hit |
| Topsy-Turvy | Inverse le signe de chaque boost non nul de la cible | Convertit les hausses en baisses et les baisses en hausses |
| Psych Up | Copie tous les niveaux de boosts de la cible vers l'utilisateur | Copie l'état de boosts, plus certains effets temporaires liés aux coups critiques |
| Spectral Thief | Déclare `stealsBoosts: true` ; vol implémenté dans les scripts du moteur | Vole les boosts de la cible ; détails d'exécution non audités dans cette tranche |

Haze est global aux combattants présents, alors que Clear Smog est ciblé. Clear Smog exige d'abord que le mouvement atteigne sa cible : son handler `onHit` effectue ensuite la réinitialisation. Psych Up copie au lieu de supprimer la source. Topsy-Turvy inverse les valeurs stockées, et n'est pas un simple nettoyage.

### E. Conséquences pour l'évaluation des dégâts et la décision

Un calcul de dégâts robuste doit séparer :
1. les boosts réellement stockés sur chaque combattant ;
2. les boosts pris en compte pour l'attaque considérée (notamment Unaware) ;
3. les capacités défensives éventuellement ignorées par le mouvement (Mold Breaker et apparentés) ;
4. les changements d'état provoqués par l'action (Haze, Clear Smog, Topsy-Turvy, Psych Up, Spectral Thief) ;
5. le nouvel état à utiliser pour les actions suivantes.

Unaware est directionnel et dépend du couple attaquant/cible. Mold Breaker dépend du mouvement source et du type d'événement. Haze et Clear Smog modifient durablement les boosts présents ; Psych Up et Spectral Thief transfèrent de l'avantage ; Topsy-Turvy peut retourner complètement le rapport de force.

En doubles, Haze touche les quatre Pokémon actifs, y compris le partenaire du lanceur ; les mouvements ciblés ne concernent que leur cible. Une évaluation ne doit donc pas supposer qu'un nettoyage global est toujours favorable à l'équipe qui le lance.

### F. Statut Run & Bun

- Référence Gen 9 : handlers et logique de pipeline observés dans le code épinglé. **GEN9_REFERENCE_IMPLEMENTATION**.
- Run & Bun 1.07 / documentation Post-KO : aucune preuve examinée que le calculateur de dégâts ou l'IA applique ces mêmes règles, ni que le score anticipe les réinitialisations/vols de boosts. **SOURCE SILENT ; runtime UNKNOWN.**
- Battle Planner communautaire : ne constitue pas une preuve d'implémentation complète de ces effets.
- Limite de cette tranche : le détail interne de l'implémentation Spectral Thief dans `scripts.ts` n'a pas été poursuivi ; cette ligne est établie au niveau de la déclaration du mouvement seulement.
- Tests : non exécutés.

**Conclusion IA2 :** les boosts affichés, les boosts utilisés pour un calcul particulier et les boosts qui subsisteront après l'action sont trois états conceptuellement distincts. Le moteur Gen 9 les traite par des événements différents. Tant que le runtime Run & Bun n'est pas observé, ces mécanismes restent des références de comparaison, pas des règles à attribuer à son IA.

**Statuts :** code Gen 9 lu, non exécuté ; Run & Bun = SOURCE SILENT / runtime UNKNOWN ; P1.11 reste ouverte. P1-11-B et B5-DEC-01..09 restent ouverts. Aucun code du jeu, asset, fixture ou fichier P2 modifié.



## 11.60. Tranche 28 — pipeline de calcul des dégâts : statistiques, puissance, multiplicateurs et immunités

**Question :** quelles étapes produisent le dégât final, dans quel ordre, et à quels endroits les capacités, objets, statuts, météo, STAB et types interviennent-ils ? Cette tranche établit une référence mécanique Gen 9 et la confronte aux éléments documentés de Run & Bun ; elle ne transforme pas cette référence en preuve du runtime Run & Bun.

### A. Sources et périmètre

Lecture statique de `smogon/pokemon-showdown`, révision épinglée `afbe26a9c78cc285ce394a07bd4b69607ef8b91b` :
- `sim/battle-actions.ts`, blob `beb3911089a6936465f7180f47d0f12f1283c4b3`, méthode `getDamage` / `modifyDamage`, notamment lignes 1643–1898 ;
- `sim/battle.ts`, blob `84f14a50c71cb2ded7e26fc62da597e8e9210da5`, événements, calcul et modification des statistiques ;
- `data/abilities.ts`, blob `49bb1d4d99f58fe8a90788d9c9d7c561aca66b9e` ;
- `data/items.ts`, blob `1d916a98c255ec498cbd723b377e1043e4e3b6c2` ;
- `data/conditions.ts`, blob `c72966a4110abfda861a2867de2e36dfd77e9bbd` ;
- `data/moves.ts`, blob `dbcab2f1ef6d02bee371d669c858410693e734dd`.

Lecture statique uniquement ; aucun test moteur ni benchmark n'a été exécuté. Les règles ci-dessous sont celles du code de référence épinglé, pas une assertion que toutes ces mécaniques sont présentes dans Sunset Arise.

### B. Préconditions et exceptions au calcul standard

Avant la formule ordinaire, `getDamage` :
1. résout l'objet mouvement et ses variantes ;
2. vérifie `target.runImmunity(move)` ; un échec arrête le calcul avec un échec de mouvement ;
3. traite à part les OHKO, les dégâts calculés par callback, les dégâts fixes et les dégâts égaux au niveau ;
4. obtient la catégorie effective du mouvement et sa puissance de base, éventuellement calculée par `basePowerCallback`.

Ces voies spéciales ne doivent pas être forcées dans la formule standard. Une immunité n'est pas une résistance : l'immunité interrompt le chemin de dégâts, tandis qu'une résistance est un modificateur appliqué après le calcul de base et le STAB. Des capacités telles que Water Absorb ou Flash Fire peuvent aussi annuler/absorber une attaque via leurs événements d'immunité ou de hit ; ce traitement est distinct d'un multiplicateur de résistance.

### C. Puissance effective et coup critique

Après la puissance issue du mouvement/callback :
- le moteur détermine le ratio de critique et effectue le tirage éventuel ; le critique est donc établi avant l'événement `BasePower` ;
- l'événement `BasePower` applique les modificateurs de puissance provenant du mouvement, des capacités, objets et conditions ; la puissance est ensuite bornée à au moins 1 dans le chemin ordinaire ;
- des règles de puissance particulières peuvent intervenir, notamment le plancher Tera à 60 dans les conditions précises codées pour les mouvements de faible puissance.

Exemples de handlers observés :
- **Technician** : +50 % si la puissance après le multiplicateur courant est au plus 60 ; priorité d'événement 30.
- **Sheer Force** : +30 % (facteur codé 5325/4096) lorsque le mouvement est marqué comme renforcé par Sheer Force ; la capacité supprime également certains effets secondaires, ce qui constitue un effet distinct du bonus de puissance.
- **Muscle Band / Wise Glasses** : +10 % de puissance pour la catégorie correspondante.
- **Choice Band / Choice Specs** : +50 % à la statistique offensive correspondante, et non au champ de puissance du mouvement.
- **Helping Hand**, certains terrains et les effets propres aux mouvements peuvent également modifier `BasePower`.

Les événements de puissance ont des priorités et des règles d'empilement internes. Il ne faut donc pas additionner naïvement les pourcentages comme s'ils étaient tous appliqués dans un ordre arbitraire, ni déplacer un modificateur de statistique vers la puissance de base.

### D. Statistiques offensives et défensives

Le moteur choisit la statistique offensive et défensive à partir de la catégorie effective du mouvement, sauf surcharge explicite :
- Physique : Attaque contre Défense ;
- Spécial : Attaque Spéciale contre Défense Spéciale.

Il lit les boosts de la statistique concernée. Sur critique, il ignore les baisses offensives de l'attaquant et les hausses défensives de la cible selon les drapeaux du moteur. Il calcule ensuite les statistiques avec les boosts retenus, puis déclenche les événements `ModifyAtk/ModifySpA` et `ModifyDef/ModifySpD`. Les capacités qui modifient directement les statistiques appartiennent à cette étape.

Exemples :
- Huge Power double l'Attaque ; Guts augmente l'Attaque de 50 % si le porteur a un statut ;
- Blaze renforce l'Attaque ou l'Attaque Spéciale des mouvements Feu sous le seuil de PV défini ;
- Thick Fat réduit de moitié la statistique offensive effective des mouvements Feu/Glace contre son porteur ;
- Fur Coat double la Défense ;
- Choice Band et Choice Specs agissent ici, sur la statistique offensive ;
- Unaware et les règles d'ignorance de boosts doivent être traités dans le contexte de l'attaque, conformément à la tranche §11.59.

La formule de base lue dans le code est, avec troncatures entières intermédiaires :
`tr(tr(tr(tr(2 × niveau / 5 + 2) × puissance × Attaque) / Défense) / 50)`.
Le moteur applique ensuite ses modificateurs de dégâts ; ce n'est pas encore le dégât final.

### E. Ordre des modificateurs de dégâts observé en Gen 9

Dans le chemin Gen 9 examiné, `modifyDamage` suit cet ordre général :
1. ajoute 2 au dégât de base ;
2. applique le modificateur de cible multiple (0,75 en double ordinaire ; 0,5 en free-for-all) ou, dans le cas distinct de Parental Bond, son modificateur propre ;
3. déclenche `WeatherModifyDamage` ;
4. applique le multiplicateur de critique (1,5 en Gen 6+ dans ce chemin) ;
5. applique le facteur aléatoire ;
6. applique le STAB, avec traitement spécial de Tera Stellar et l'événement `ModifySTAB` ;
7. applique l'efficacité des types : chaque niveau positif double, chaque niveau négatif divise par deux avec troncature ; le résultat est borné dans la plage de typeMod prévue ;
8. applique la réduction de brûlure aux dégâts physiques, sauf exceptions (Guts et règles propres à Facade) ;
9. déclenche l'événement final `ModifyDamage` ;
10. traite le contournement partiel de protection et les règles de dégâts minimum/troncature finale propres à la génération.

L'ordre est un constat du code Gen 9. Il ne doit pas être transposé tel quel à d'autres générations ni résumé par un produit mathématique sans tenir compte des troncatures et des événements.

### F. STAB, efficacité des types et modificateurs défensifs

- STAB ordinaire : ×1,5 si le type du mouvement correspond à un type du lanceur ; Adaptability porte le STAB ordinaire à ×2 (ou modifie le cas STAB déjà à ×2 selon son handler).
- Le STAB est calculé avant l'efficacité des types dans le chemin consulté.
- L'efficacité est traitée par niveaux de typeMod, et non comme un unique booléen super efficace/résisté. Les doubles types et les effets de mouvements/capacités peuvent changer ce typeMod.
- Delta Stream peut neutraliser une faiblesse Vol dans son contexte ; Tar Shot peut augmenter l'efficacité du Feu sur la cible. Les capacités d'immunité et les capacités qui modifient l'efficacité interviennent dans la résolution de type, pas comme une pénalité générique.
- Solid Rock / Filter / Prism Armor (selon handlers disponibles) réduisent les dégâts super efficaces ; Multiscale réduit les dégâts lorsque le porteur est à ses PV maximum ; Ice Scales réduit les dégâts spéciaux ; Friend Guard protège un allié ; Tinted Lens double les dégâts résistés.
- Thick Fat, Water Bubble et d'autres capacités modifient plutôt la statistique offensive dans l'étape précédente. Ne pas les confondre avec Solid Rock/Multiscale, qui modifient les dégâts plus tard.

### G. Météo, brûlure et objets : étapes distinctes

- Pluie : ×1,5 Eau et ×0,5 Feu ; soleil : ×1,5 Feu et ×0,5 Eau ; Hydro Steam bénéficie d'une règle spécifique sous soleil. Les climats primordiaux peuvent aussi bloquer certains mouvements avant le calcul de dégâts.
- Brûlure : réduction ×0,5 dans l'étape de dégâts physiques observée, avec exceptions codées.
- Life Orb : ×1,3 dans l'événement final `ModifyDamage`, après la vérification de dégâts minimum prévue par le pipeline ; le recul est un effet séparé après le mouvement.
- Expert Belt : ×1,2 dans `ModifyDamage` si l'attaque est super efficace.
- Choice Band/Specs : ×1,5 sur la statistique offensive, donc avant la formule de base.
- Les objets Baies de réduction de type et capacités défensives ont leurs propres handlers de réduction et conditions (efficacité, Substitute, consommabilité, etc.). Leur présence dans le code ne garantit pas leur activation dans chaque situation.

### H. Implications pour le prédicteur et l'IA

Un calculateur fiable doit conserver au minimum :
1. la voie de dégâts (standard, fixe, niveau, callback, OHKO) ;
2. la catégorie, puissance initiale et puissance effective après callbacks/événements ;
3. les statistiques de base, boosts stockés, boosts ignorés, puis statistiques modifiées ;
4. le critique et son éventuel tirage ;
5. le modificateur multi-cible ;
6. la météo, le STAB, le typeMod détaillé et les immunités ;
7. la brûlure et les modificateurs finaux ;
8. les troncatures intermédiaires et les distributions aléatoires ;
9. les effets post-dégâts (recul Life Orb, effets secondaires, déclenchements défensifs), séparés du montant infligé.

Il faut calculer par cible en doubles : une même attaque de zone peut subir un modificateur multi-cible, mais chaque cible conserve ses propres statistiques, typeMod, immunités, capacités défensives et PV. Un seul « multiplicateur global » appliqué à toutes les cibles serait incorrect.

### I. Confrontation à Run & Bun 1.07 et au calculateur secondaire

- Le guide Run & Bun 1.07 décrit des décisions de scoring qui dépendent des dégâts estimés, des K.-O., de la vitesse et des ratios de dégâts. Les éléments déjà transcrits ne suffisent pas à établir l'ordre exact de toutes les opérations ci-dessus, les arrondis, les jets aléatoires, ni la couverture exhaustive des capacités/objets.
- La documentation Post-KO exploite des dégâts/ratios, mais ne constitue pas à elle seule une spécification complète du moteur de dégâts.
- Le Battle Planner communautaire et `rnb-calc-ultimate` restent des implémentations secondaires. Leur code peut aider à localiser les approximations, mais ne prouve ni la formule runtime de Run & Bun ni sa politique de scoring.
- **Run & Bun : SOURCE PARTIAL pour l'usage de dégâts dans les décisions ; formule exacte, ordre interne, RNG, arrondis et couverture réelle des modificateurs : UNKNOWN.**
- Le code Pokémon Showdown est une référence mécanique Gen 9 épinglée, pas une preuve que Run & Bun utilise le même moteur, ni une adoption automatique de ces règles pour Sunset Arise.

**Conclusion IA2 :** séparer strictement puissance, statistiques, modificateurs de dégâts, type/effectiveness, immunité, RNG et effets post-hit. La formule de base seule ne suffit pas ; l'ordre et les troncatures font partie de la règle. Aucune formule ou capacité n'est adoptée pour Sunset Arise par cette comparaison.

**Statuts :** Gen 9 = référence code lue statiquement ; Run & Bun = SOURCE PARTIAL / runtime UNKNOWN ; calculateur communautaire = SECONDARY_IMPLEMENTATION ; tests moteur et benchmark non exécutés. P1.11 reste ouverte ; P1-11-B et B5-DEC-01..09 restent ouverts. Aucun code du jeu, asset, fixture ou fichier P2 modifié.



## 11.61. Tranche 29 — distribution des dégâts, critiques, précision et probabilité de K.-O.

**Question :** comment les jets aléatoires deviennent-ils une probabilité de K.-O., et quelles approximations apparaissent lorsqu'une IA ne conserve que les dégâts minimum/maximum ?

### A. Références et méthode

Lecture statique de Pokémon Showdown, révision `afbe26a9c78cc285ce394a07bd4b69607ef8b91b` :
- `sim/battle-actions.ts`, blob `beb3911089a6936465f7180f47d0f12f1283c4b3` : `getDamage`, tirage critique, pipeline de dégâts et étape de précision ;
- `sim/battle.ts`, blob `84f14a50c71cb2ded7e26fc62da597e8e9210da5` : `randomizer`, `randomChance`, PRNG ;
et lecture comparative du calculateur communautaire `SynchEleven/rnb-calc-ultimate`, commit `830b4c1f807299f25f7d8d88ed6f393e099e236e` :
- `src/js/battle_planner_logic.js`, blob `361ed8e731740f5dd9326b1355fb62efd3069aff` ;
- `src/js/calc_integration.js`, blob `2f5221585f4da2263ab638caa1cffac66d17e81a` ;
- `src/js/range_compare.js`, blob `1931258535cd8c9d2476f21052aeb0118c3c27f9` ;
- `calc/src/ai.ts`, blob `f60db1264b0a53b10f7e5c9ebec224ffc4bc5c28` ;
- `src/js/battle_planner_ui.js`, blob `5489098487426325f69a62dbdfcf5ab60f0d2760`.

Analyse statique ; les tests du calculateur et du moteur n'ont pas été exécutés. Le calculateur est une implémentation communautaire secondaire, pas le runtime Run & Bun.

### B. Jet aléatoire de dégâts dans la référence Gen 9

Le code de `Battle.randomizer` applique :
`tr(tr(baseDamage × (100 - random(16))) / 100)`.
Le tirage produit 16 facteurs entiers équiprobables de 100 % à 85 % inclus. Le calcul comporte des troncatures entières ; les dégâts entiers finaux ne sont donc pas nécessairement 16 nombres distincts. Plusieurs facteurs peuvent produire le même montant après troncature : pour une probabilité, il faut compter les occurrences, pas seulement les valeurs uniques.

Pour un calcul donné et en l'absence d'autres aléas, la probabilité d'un montant (d) est :
`nombre de tirages produisant d / 16`.
Le minimum et le maximum décrivent les bornes, pas la distribution. La moyenne arithmétique des bornes n'est pas nécessairement l'espérance exacte des dégâts lorsque les valeurs intermédiaires/troncatures ne sont pas uniformément réparties.

### C. Critique : tirage séparé du facteur de dégâts

Dans `getDamage`, le moteur :
1. déclenche `ModifyCritRatio` ;
2. borne le niveau de critique ;
3. tire le critique via `randomChance` (sauf critique forcé ou interdit) ;
4. déclenche `CriticalHit` ;
5. calcule ensuite `BasePower`, statistiques et dégâts ;
6. applique le multiplicateur critique dans `modifyDamage`, avant le facteur aléatoire.

En Gen 9, la table de dénominateurs de critique observée est `[0, 24, 8, 2, 1]` pour les niveaux de ratio 0 à 4 : niveau 0 = aucun tirage critique, niveau 1 = 1/24, niveau 2 = 1/8, niveau 3 = 1/2, niveau 4 = critique garanti. D'autres générations utilisent des tables différentes. Des capacités défensives peuvent annuler le critique après le tirage.

Un modèle de probabilité complet doit donc distinguer au moins la branche critique et la branche non critique, chacune avec sa propre distribution de dégâts. Il ne faut pas appliquer un simple « bonus moyen de critique » à tous les dégâts si le K.-O. dépend du seuil.

### D. Précision : événement indépendant du montant des dégâts

L'étape de précision est exécutée dans le pipeline de résolution du mouvement, séparément du calcul de dégâts. Elle tient compte notamment de la précision du mouvement, des événements `ModifyAccuracy`, des boosts de précision et d'esquive, des règles d'ignorance, et du tirage de toucher. Un mouvement qui rate inflige zéro dégât, mais cela ne transforme pas les 16 jets de dégâts en jets de précision.

Pour estimer la probabilité qu'une attaque mette K.-O. :
- (P(	ext{K.-O.}) = P(	ext{touche}) × P(	ext{K.-O.} mid 	ext{touche})) ;
- si critique possible, la probabilité conditionnelle se décompose en branches critique/non critique ;
- les immunités, protections et échecs doivent être traités comme des branches nulles/échec avant de sommer les dégâts.

Cette factorisation suppose que les événements sont traités selon les règles du moteur et que les probabilités conditionnelles sont correctement paramétrées ; elle ne dispense pas de gérer les exceptions et les mouvements multi-coups.

### E. Calcul exact d'une probabilité de K.-O.

Pour une cible à (H) PV actuels, une liste de jets ([d_1,ldots,d_n]) équiprobables donne :
`P(KO | hit) = count(d_i >= H) / n`.
Si les jets ont des poids différents, utiliser la somme de leurs probabilités, pas le nombre de valeurs distinctes.

Pour critique et non-critique :
`P(KO | hit) = (1 - pCrit) × P(KO | nonCrit) + pCrit × P(KO | crit)`.
Puis intégrer la précision et les branches d'immunité/protection au niveau approprié.

Pour plusieurs attaques successives, les distributions doivent être convoluées ou propagées sur les états de PV. Chaque étape doit appliquer les objets et soins déclenchés au seuil (Baies, Ceinture Force, etc.), les effets de dégâts résiduels et les changements d'état pertinents. Additionner uniquement les dégâts minimums entre eux et les maximums entre eux ne donne pas la distribution de PV finale.

### F. Constat sur le calculateur communautaire

**Range Compare** :
- extrait séparément les jets normaux et critiques du calculateur de dégâts ;
- construit une distribution avec `(1 - critRate) / nombreDeJets` pour les jets normaux et `critRate / nombreDeJetsCrit` pour les jets critiques ;
- combine deux distributions par produit des probabilités, puis propage une distribution de PV et les déclenchements d'objets.
- Limite observée : `prefillEntryFromCalc` inscrit explicitement `critRate = 1/16` et le code local contient sa propre table de critique ; cette valeur fixe ne reflète pas la table Gen 9 épinglée (où le ratio standard niveau 1 est 1/24) et ne couvre pas universellement les ratios de critique. Il faut donc considérer cette partie comme une approximation/version-dépendante, pas comme un oracle.

**Battle Planner** :
- affiche les 16 jets, leurs valeurs et un compteur de K.-O. ;
- `detectMeaningfulVariance` calcule une probabilité à partir de la fréquence des jets, puis ne crée une bifurcation principale que si min et max diffèrent sur le K.-O., un déclenchement d'objet, ou si l'écart de PV dépasse 15 % ;
- si aucun tableau de jets n'est fourni, la fonction commence par défaut à 50/50 ;
- `checkAccumulatedVariance` additionne les bornes min/max de dégâts entre les tours et détecte si les bornes cumulées encadrent un K.-O. Cette approche ne conserve pas la distribution complète ni les dépendances d'état entre tours : elle sert à décider quand une divergence mérite une branche, pas à calculer une probabilité exacte de K.-O. multi-tour.

**Moteur de scoring communautaire `calc/src/ai.ts`** :
- appelle `damageRolls()` pour les coups possibles, transforme chaque liste en distribution de fréquences, puis énumère les combinaisons de dégâts pour estimer la distribution des choix associés au maximum de dégâts et aux bonus de K.-O. ;
- prend en compte la vitesse et certaines catégories/attaques spéciales dans le traitement du maximum ;
- comporte un traitement particulier des coups critiques élevés, mais son commentaire TODO indique que la neutralisation/activation des critiques reste un point de travail dans ce calcul ;
- cette logique est un modèle secondaire d'aide à la prédiction/scoring, pas la preuve que Run & Bun suit la même distribution ou le même parcours de décision.

### G. Exemple numérique minimal

Si une attaque a 16 jets équiprobables et que 5 jets atteignent les PV restants de la cible, alors :
`P(KO | hit, branche non critique) = 5/16 = 31,25 %`.
Si sa probabilité de toucher est 90 % et qu'aucune branche critique n'est considérée :
`P(KO) = 0,90 × 5/16 = 28,125 %`.
Ce calcul n'est valable que pour cette branche conditionnelle : il faut ajouter séparément la branche critique, les immunités, les protections et les effets qui changent les PV.

### H. Conséquences pour le modèle IA

- **Ne pas confondre** dégâts min/max, dégâts moyens, espérance, probabilité de K.-O. et probabilité de toucher.
- Pour les choix tactiques, la métrique utile peut être la probabilité de K.-O. avant que la cible agisse, et non simplement la probabilité de K.-O. tout court : il faut intégrer l'ordre de vitesse, la priorité, les éventuels changements de vitesse et les effets de flinch.
- En doubles, calculer la distribution par cible ; les jets et effets de zone ne dispensent pas d'évaluer séparément PV, capacités, objets et ordre d'action de chaque cible.
- Pour plusieurs coups, plusieurs attaques ou plusieurs tours, propager les distributions d'état (PV, objets consommés, statut, boosts, KO) au lieu de sommer des bornes indépendantes.
- Les branches peuvent être fusionnées si elles conduisent au même état tactique ; cette compression doit préserver la probabilité totale.
- Une IA peut utiliser une approximation si le coût de calcul l'exige, mais elle doit signaler si elle utilise max, moyenne, seuil de K.-O. ou probabilité exacte.

### I. Confrontation à Run & Bun 1.07

Le guide Run & Bun déjà transcrit permet de constater que les dégâts estimés et les K.-O. participent aux décisions/scorings. Les éléments disponibles ne prouvent pas que l'IA interne énumère 16 jets, calcule une distribution, intègre le critique à la même granularité, ou multiplie la probabilité de toucher par la probabilité conditionnelle de K.-O. Aucun élément ne permet de conclure qu'elle choisit sur une espérance, un maximum, ou une probabilité exacte.

**Run & Bun : SOURCE PARTIAL pour l'utilisation des dégâts et des K.-O. dans le scoring ; granularité RNG, distribution, intégration critique/précision et calcul exact de probabilité : UNKNOWN.** Le calculateur communautaire ne lève pas ces inconnues.

**Statuts :** Showdown Gen 9 = référence code ; Battle Planner / Range Compare / calc AI = SECONDARY_IMPLEMENTATION avec limites identifiées ; Run & Bun runtime = UNKNOWN sur les probabilités. Aucun test n'a été exécuté. P1.11 reste ouverte ; P1-11-B et B5-DEC-01..09 restent ouverts. Aucun code du jeu, asset, fixture ou fichier P2 modifié.


## 11.62. Tranche 30 — comparaison des attaques, bonus de K.-O., vitesse et sélection de cible

**Question :** comment l'IA transforme-t-elle les estimations de dégâts en une préférence entre plusieurs mouvements, et comment cette préférence tient-elle compte de la vitesse, des effets secondaires et des cibles en doubles ?

### A. Sources examinées et statut des preuves

- Guide Run & Bun 1.07 et transcriptions déjà consignées dans les sections offensives/non offensives et doubles, notamment §11.43–§11.50.
- Profil de conception IA Gen 9 du dépôt : génération des candidats, filtre de légalité/utilité, calcul des dégâts et couples action-cible, évaluation, classement et départage.
- SynchEleven/rnb-calc-ultimate, commit 830b4c1f807299f25f7d8d88ed6f393e099e236e : src/js/battle_planner_logic.js (blob 361ed8e731740f5dd9326b1355fb62efd3069aff), calc/src/ai.ts (blob f60db1264b0a53b10f7e5c9ebec224ffc4bc5c28) et src/js/battle_planner_ui.js (blob 5489098487426325f69a62dbdfcf5ab60f0d2760).
- Lecture statique uniquement ; ni tests, ni build, ni benchmark, ni exécution runtime. Le dépôt communautaire reste une implémentation secondaire, non une preuve du runtime Run & Bun.

### B. Ce que le guide Run & Bun permet déjà d'affirmer

Les sections du guide déjà transcrites établissent plusieurs composantes distinctes, et non un simple classement par dégâts bruts :

1. **Meilleure attaque** : bonus de base documenté de +6, avec une branche supérieure à +8 dans le cas probabiliste 80/20 déjà relevé en §11.43 et §11.47. Les égalités entre attaques létales peuvent être conservées ; le guide ne justifie pas de réduire systématiquement le choix à une seule attaque ayant le maximum brut.
2. **K.-O.** : bonus additif conditionné par l'ordre d'action, typiquement +6 si l'IA peut agir avant la cible (ou par priorité pertinente) et +3 si elle agit après. Ce bonus est distinct du bonus de meilleure attaque.
3. **Priorité défensive** : cas documenté de +11 lorsque l'IA est plus lente et menacée de K.-O. par l'adversaire ; il ne faut pas le confondre avec le bonus offensif de K.-O. d'un mouvement prioritaire.
4. **Handlers spécifiques** : plusieurs mouvements ont des règles propres (attaques de piégeage, Future Sight, Pursuit, Fell Stinger, Fake Out, setup ou statut). Les effets secondaires ne forment donc pas nécessairement un bonus générique uniforme.
5. **Doubles** : le guide comporte des évaluations action-cible, des effets sur partenaires, des attaques de zone et des synergies. Les transcriptions antérieures signalent toutefois des zones encore inconnues, notamment la généralisation du ciblage et certaines interactions multi-cibles.

Ces éléments sont SOURCE_DOCUMENTED pour les comportements explicitement transcrits. Ils ne révèlent pas à eux seuls toutes les opérations internes, leur ordre exhaustif, ni la façon dont chaque candidat est départagé en runtime.

### C. Ce que le Battle Planner communautaire implémente effectivement

Dans scoreAIMoves(aiMon, playerMon, state, calcDamage), la fonction reçoit un seul Pokémon joueur actif comme adversaire et calcule les dégâts de chaque mouvement IA contre cette cible. Le code :
- estime la vitesse effective des deux combattants et le contexte Distorsion ;
- analyse les mouvements adverses pour estimer dégâts max, OHKO/2HKO/3HKO, capacités physiques/spéciales, statut et flinch ;
- calcule les dégâts de chaque mouvement IA ;
- détermine une famille « highest damage » à partir du maximum, puis ajoute également les mouvements qui peuvent K.-O. selon leur dégât maximal ;
- attribue ensuite des scores spécifiques à chaque famille.

Pour les mouvements offensifs standards, le code attribue +6 au(x) mouvement(s) identifié(s) comme meilleur(s) dégât(s), puis ajoute +6 pour un K.-O. si l'IA agit avant (ou si la priorité lui permet de passer avant), sinon +3. Des talents de snowball listés (Moxie, Beast Boost, Chilling Neigh, Grim Neigh) ajoutent +1 sur K.-O. Le code possède aussi un bonus distinct de +11 pour un mouvement prioritaire lorsque l'IA est plus lente et que l'analyse des attaques adverses indique qu'elle peut être mise K.-O. Plusieurs mouvements ont cependant des retours anticipés et des scores propres, avant le barème standard.

**Limites importantes observées :**
- La fonction utilise dmg.max >= playerHP comme prédicat de K.-O. pour les handlers de ce chemin ; ce n'est pas une probabilité de K.-O. exacte. Un seul jet maximal suffisant peut donc déclencher le bonus dans cette implémentation.
- Le score standard valorise le statut « meilleur dégât » et le K.-O. ; il ne convertit pas uniformément chaque point de dégât en points de score.
- Les effets secondaires ne sont pas évalués par un moteur universel de valeur attendue dans ce chemin : plusieurs mouvements/effets sont traités par listes et handlers dédiés, tandis que le statut générique retombe sur un score par défaut. L'existence d'effets dans MoveDB ne prouve pas qu'ils sont tous valorisés tactiquement.
- La comparaison de vitesse utilise notamment >= pour considérer l'IA comme plus rapide ; le départage des égalités de vitesse et le RNG ne doivent pas être extrapolés de ce seul booléen.
- L'UI peut créer des branches lorsque plusieurs mouvements ont exactement le meilleur score. Cela décrit le comportement du planificateur secondaire, pas nécessairement le tirage ni le tie-break de Run & Bun.

### D. Distributions et comparaison probabiliste dans calc/src/ai.ts

La fonction calculateHighestDamage consomme les damageRolls() de chaque mouvement, plafonne chaque jet aux PV restants de la cible, transforme chaque liste en distribution de fréquences, puis énumère le produit cartésien des résultats possibles pour plusieurs mouvements. Pour chaque combinaison, elle identifie le maximum, marque les mouvements qui atteignent le K.-O. et leur associe un bonus dépendant de la vitesse/priorité ; les probabilités des combinaisons sont ensuite agrégées. Les égalités au maximum sont réparties au sein des clés de résultat.

Cette approche montre comment un outil secondaire peut transformer plusieurs distributions de dégâts en une distribution de préférences entre mouvements. Elle ne constitue toutefois pas une formule de scoring Run & Bun :
- le code compare les mouvements contre un même défenseur dans la fonction étudiée ; il ne réalise pas une recherche générale des cibles possibles en doubles ;
- plusieurs mouvements spéciaux sont exclus ou traités séparément ;
- des TODO explicites subsistent, notamment pour les multi-coups et certains traitements de critiques ;
- la distribution des choix issue du modèle n'est pas une observation du RNG runtime du jeu.

### E. Cibles multiples et doubles : ce qui est démontré et ce qui ne l'est pas

Le Battle Planner audité expose un score par mouvement pour un couple aiMon/playerMon, pas un tableau de scores indexé par cible. La fonction de scoring observée n'énumère donc pas elle-même les couples mouvement × cible, les partenaires alliés, ni les effets conjoints de deux actions. Les mécanismes de simulation et l'interface savent représenter certains états de combat, mais cela ne démontre pas une politique complète de choix de cible par l'IA.

Le guide Run & Bun et les sections antérieures établissent des règles et interactions spécifiques aux doubles ; ils ne suffisent pas à reconstruire une fonction générale de sélection multi-cible, ses tie-breaks et toutes les dépendances entre actions. La spécification de conception du dépôt prévoit, elle, l'évaluation conjointe des couples action-cible et des deux actions alliées comme objectif d'architecture ; cette prescription est une décision de conception du projet, pas une preuve du code Run & Bun.

### F. Séparation requise pour la suite de P1.11

Conserver quatre étages distincts :
1. **Génération/filtrage** : mouvements légaux, cibles valides, actions exclues pour inutilité ou règles de rencontre.
2. **Évaluation par branche** : dégâts et probabilités (si attestées), K.-O. possible/probable/garanti, vitesse/priorité, risques de riposte, effets secondaires et conséquences sur les états.
3. **Agrégation et classement** : bonus documentés, cumuls, égalités et éventuel tirage ; aucune valeur inconnue ne doit être remplacée implicitement par zéro.
4. **Résolution moteur** : le moteur revalide le mouvement et la cible, puis résout priorité, vitesse, précision, dégâts et effets. Le score IA ne doit pas se substituer à cette autorité.

Pour les doubles, l'unité de comparaison doit pouvoir être le couple **action × cible**, puis la combinaison des actions des deux partenaires lorsque le format et la politique le requièrent. Cette recommandation suit le contrat de conception existant ; elle n'affirme pas que Run & Bun utilise exactement cet algorithme.

### G. Matrice de preuve et inconnues conservées

| Élément | État de preuve | Conclusion |
|---|---|---|
| Bonus meilleure attaque et bonus K.-O. conditionné par vitesse/priorité | SOURCE_DOCUMENTED dans les transcriptions du guide 1.07 | Barème fonctionnel partiellement connu ; pas de formule exhaustive |
| Bonus défensif de priorité +11 | SOURCE_DOCUMENTED dans les transcriptions du guide 1.07 | Cas distinct du bonus offensif de K.-O. |
| Handlers spécifiques et score des mouvements non offensifs | SOURCE_DOCUMENTED mais non exhaustif | Ne pas généraliser un bonus d'effet secondaire |
| Distribution de préférences issue des jets de dégâts | SECONDARY_IMPLEMENTATION (calc/src/ai.ts) | Modèle comparatif, non preuve runtime |
| Score par mouvement, meilleur dégât, K.-O. max, vitesse et handlers dédiés | SECONDARY_IMPLEMENTATION (scoreAIMoves) | Approximation observable, notamment K.-O. fondé sur le maximum |
| Choix général de cible en doubles et combinaison des deux actions | SOURCE PARTIAL / UNKNOWN pour Run & Bun | Aucune fonction runtime complète établie |
| Tie-break exact entre scores égaux, RNG et pondération de tous les effets secondaires | UNKNOWN | À établir par preuve primaire ou validation runtime |
| Ordre exact de score, filtres, sélection puis résolution | PARTIAL | Garder le pipeline explicite et ne pas fusionner ses couches |

**Conclusion IA2 :** le choix d'une attaque ne peut pas être réduit à « prendre le plus gros dégât ». Les éléments du guide distinguent meilleure attaque, K.-O. et ordre d'action, avec des handlers particuliers. Le code communautaire confirme une implémentation possible de ces familles, mais révèle aussi une approximation importante : dans le scorer observé, le K.-O. est fondé sur le dégât maximal et le ciblage reste limité à un adversaire fourni en entrée. Il ne prouve ni le calcul probabiliste ni le choix multi-cible du runtime Run & Bun.

**Statuts :** guide Run & Bun 1.07 = SOURCE_DOCUMENTED sur les familles déjà transcrites, mais non exhaustif ; Battle Planner / calc/src/ai.ts = SECONDARY_IMPLEMENTATION ; conception Sunset Arise = contrat d'architecture, non preuve runtime ; Run & Bun runtime = UNKNOWN sur l'agrégation exacte, les tie-breaks et la sélection générale des cibles en doubles. Aucun test, build, benchmark ou exécution runtime effectué. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts.


## 11.63. Tranche 31 — génération des cibles, redirection et coordination des actions en doubles

**Question :** comment distinguer le choix tactique de la cible par l'IA, la légalité mécanique de cette cible, la redirection pendant la résolution et la coordination des deux partenaires ?

### A. Règle Run & Bun déjà documentée : le couple attaque-cible

La transcription du guide Croven 1.07 en §11.45–§11.46 indique que l'IA calcule un score pour chaque mouvement sur chaque cible possible en double, puis sélectionne le couple mouvement + cible ayant le score maximal ; les égalités sont départagées aléatoirement. Cette règle établit le modèle décisionnel **action-cible**. Elle ne décrit pas :
- l'algorithme exhaustif qui génère les cibles légales pour chaque catégorie de mouvement ;
- si une attaque de zone est représentée comme un seul candidat ou comme plusieurs évaluations de cible ;
- si sa valeur est une somme, un maximum, une moyenne ou une évaluation distincte par cible touchée ;
- si la cible choisie par l'IA peut ensuite être redirigée par Follow Me / Rage Powder ou une autre mécanique ;
- comment l'IA anticipe une cible qui sera mise K.-O. par l'action du partenaire avant que son propre mouvement se résolve.

Ces questions restent distinctes de la règle documentée « meilleur couple action-cible ».

### B. Règles doubles documentées par handlers : effets sur le partenaire

Les cas déjà transcrits en §11.45–§11.46 montrent que l'IA peut choisir une action en fonction de l'état de son partenaire, et pas seulement du Pokémon adverse ciblé :
- Earthquake / Magnitude : le score dépend de l'immunité ou de l'exposition du partenaire, de son type et de son état de lévitation / Magnet Rise ; les pénalités documentées diffèrent selon le risque de dégâts alliés.
- Shadow Sneak / Aqua Jet / Ice Shard : le mouvement peut recevoir un score élevé lorsqu'il frappe volontairement le partenaire porteur de Weakness Policy et lui est super efficace.
- Fling : l'effet appliqué au partenaire et la combinaison Weakness Policy / efficacité super efficace déterminent le score documenté.
- Helping Hand / Follow Me : leurs scores et filtres dépendent de l'action ou du choix de mouvement du partenaire.
- Coaching : la valeur dépend des boosts déjà présents sur le partenaire et de Contrary.
- Tailwind / Trick Room : le guide évalue le besoin de contrôle de vitesse de l'équipe, pas uniquement la vitesse du lanceur face à une cible isolée.
- Icy Wind / Electroweb et autres attaques spread citées : bonus spécifiques, non universels.

**Conséquence :** le contexte partenaire est une entrée du scoring de certains handlers. Cela ne prouve pas que Run & Bun simule systématiquement toutes les combinaisons d'actions alliées avant de choisir ; la règle générale de planification conjointe reste UNKNOWN.

### C. Audit de l'implémentation communautaire : lacunes doubles explicites

Dépôt secondaire `SynchEleven/rnb-calc-ultimate`, commit `830b4c1f807299f25f7d8d88ed6f393e099e236e` :
- `src/js/battle_planner_logic.js`, blob `361ed8e731740f5dd9326b1355fb62efd3069aff` : `scoreAIMoves(aiMon, playerMon, state, calcDamage)` reçoit un unique défenseur `playerMon`. Le calcul de dégâts et le classement « highest damage » portent sur ce défenseur ; la fonction n'itère pas sur les positions/cibles doubles et ne construit pas de matrice mouvement × cible. Elle utilise `dmg.max >= playerHP` pour le prédicat K.-O. dans le chemin standard.
- `src/js/battle_planner_ui.js`, blob `5489098487426325f69a62dbdfcf5ab60f0d2760` : les appels observés transmettent le Pokémon actif de chaque côté comme couple attaquant/défenseur ; l'interface recherche les meilleurs scores et crée des branches en cas d'égalité de score. Cela ne constitue pas un moteur de choix des cibles en double.
- `calc/src/ai.ts`, blob `f60db1264b0a53b10f7e5c9ebec224ffc4bc5c28` : plusieurs TODO doubles sont explicites : bonus Icy Wind / Electroweb, bonus des attaques spread, mise à jour de Protect, Helping Hand / Follow Me traités comme -6 « since no doubles », ainsi que des TODO doubles sur d'autres familles. Le commentaire laisse Fling, Role Play, Weakness Policy doubles, Magnitude et Earthquake de côté comme cas doubles. Le calculateur est donc incomplet pour ce périmètre.

**Conclusion sur l'outil :** le Battle Planner audité n'est pas une implémentation de la règle générale Run & Bun de choix action-cible en double. Les handlers doubles visibles dans le guide et les approximations/TODO du calculateur ne doivent pas être fusionnés. SECONDARY_IMPLEMENTATION, couverture doubles partielle et explicitement incomplète.

### D. Référence mécanique indépendante : validation et résolution des cibles en Gen 9

Lecture statique de Pokémon Showdown, révision `afbe26a9c78cc285ce394a07bd4b69607ef8b91b` :
- `sim/battle.ts`, blob `84f14a50c71cb2ded7e26fc62da597e8e9210da5`, méthodes `validTargetLoc`, `getTarget` et `getRandomTarget` :
  - vérification de la position, de l'adjacence, du côté allié/adverse et de la catégorie de cible (`normal`, `adjacentAlly`, `adjacentAllyOrSelf`, `adjacentFoe`, `any`) ;
  - une cible choisie invalide ou absente peut conduire à une sélection aléatoire parmi les cibles permises ;
  - la sélection automatique d'un mouvement pouvant viser alliés ou adversaires privilégie les adversaires, plutôt qu'un allié par défaut ;
  - le traitement d'une cible alliée déjà K.-O. et d'une cible adverse K.-O. n'est pas identique.
- `sim/battle-actions.ts`, blob `beb3911089a6936465f7180f47d0f12f1283c4b3`, `trySpreadMoveHit` et pipeline de hit :
  - le moteur prépare une liste de cibles, puis applique les étapes de protection, immunité, précision et résolution à chaque cible encore valide ;
  - une action peut ainsi toucher plusieurs cibles, dont les résultats individuels peuvent diverger ;
  - le modificateur de dégâts multi-cible est appliqué lorsque `spreadHit` est actif et que plusieurs cibles sont effectivement concernées ; en double ordinaire, la référence consultée utilise 0,75.
- `data/moves.ts`, blob `dbcab2f1ef6d02bee371d669c858410693e734dd`, handler Follow Me : priorité de redirection documentée ; le handler redirige un mouvement adverse vers son porteur si la cible reste valide.

Cette référence démontre que **cible tactique choisie**, **cible mécanique valide**, **cible redirigée** et **ensemble des cibles effectivement touchées** sont quatre états distincts. Elle ne prouve pas que Run & Bun utilise le même moteur, ni que son IA anticipe ou score la redirection.

### E. Modèle de données et pipeline à préserver pour Sunset Arise

Pour éviter de confondre ces couches, un candidat double doit au minimum conserver :
1. **Acteur** : partenaire IA qui choisit et son emplacement.
2. **Action** : mouvement, catégorie de cible, priorité, propriétés mono-cible / spread / allié / soi-même.
3. **Cible tactique** : emplacement proposé par l'IA et raison du choix.
4. **Contexte partenaire** : PV, immunités, type, talent, objet, boosts, mouvement choisi / action en attente et risque de friendly fire.
5. **Projection d'équipe** : effets attendus de la combinaison des deux actions, y compris une cible qui peut tomber K.-O. avant la seconde action.
6. **Résolution autoritative** : revalidation de la cible, redirection, ordre de priorité/vitesse, immunités, protections, précision, dégâts par cible et effets secondaires.

La sélection et le scoring peuvent produire un couple action-cible ; le moteur reste responsable de valider et résoudre la cible réelle. Une cible tactique devenue invalide après l'action du partenaire ne doit pas être traitée comme si l'attaque avait automatiquement touché une autre cible : la règle de retarget doit venir du moteur cible.

### F. Matrice de preuve

| Élément | État | Conclusion |
|---|---|---|
| Score par mouvement et par cible possible en double | SOURCE_DOCUMENTED, guide 1.07 (§11.45–§11.46) | Le couple action-cible est l'unité de décision documentée |
| Égalité de scores action-cible | SOURCE_DOCUMENTED | Départage aléatoire décrit par le guide |
| Handlers partenaires Earthquake, Fling, Weakness Policy, Coaching, Follow Me / Helping Hand | SOURCE_DOCUMENTED, couverture ciblée | Contexte partenaire réellement utilisé dans certains handlers |
| Recherche conjointe exhaustive des deux actions alliées | UNKNOWN pour Run & Bun | Pas de preuve d'une planification exhaustive ou d'un ordre de résolution simulé |
| Agrégation générique de valeur des attaques spread | UNKNOWN | Ne pas inventer somme, moyenne ou score universel |
| Battle Planner : sélection générale de cibles doubles | NON IMPLÉMENTÉE dans le chemin audité | Fonction scorer mono-défenseur |
| Calculateur communautaire : couverture doubles | SECONDARY_IMPLEMENTATION partielle / TODO explicites | Ne peut pas servir d'oracle |
| Légalité, redirection, retarget et résolution multi-cible Gen 9 | GEN9_REFERENCE_IMPLEMENTATION | Règles moteur indépendantes du choix IA |
| Anticipation Run & Bun de Follow Me / Rage Powder et des cibles déjà K.-O. par le partenaire | UNKNOWN | À vérifier par preuve primaire ou runtime |

**Conclusion IA2 :** Run & Bun documente le choix du meilleur couple mouvement-cible et des handlers qui tiennent compte du partenaire. Il ne documente pas suffisamment une optimisation conjointe exhaustive des deux actions, l'agrégation des attaques spread ou la prédiction générale des redirections. Le calculateur communautaire confirme surtout la limite de couverture : son scorer principal est mono-défenseur et plusieurs règles doubles sont des TODO. La référence Gen 9 montre pourquoi le moteur doit rester distinct du choix tactique : une cible choisie peut être invalidée, redirigée ou faire partie d'une résolution spread multi-cible.

**Statuts :** guide Run & Bun 1.07 = SOURCE_DOCUMENTED sur couple action-cible et handlers doubles ciblés ; Battle Planner / calc AI = SECONDARY_IMPLEMENTATION partielle ; Pokémon Showdown = GEN9_REFERENCE_IMPLEMENTATION, code lu statiquement et non exécuté ; runtime Run & Bun = UNKNOWN sur la recherche conjointe, l'agrégation spread, les redirections anticipées et le tie-break complet. Aucun test/build/benchmark ou exécution runtime effectué. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts.



## 11.64. Tranche 32 — ordre d'action et K.-O. successifs en double

**Question :** Run & Bun anticipe-t-il l'ordre d'action des deux partenaires, prévoit-il qu'un partenaire mette une cible K.-O. avant l'action de l'autre, puis replanifie-t-il ou conserve-t-il la seconde action ?

### A. Ce que les règles Run & Bun permettent d'affirmer

Les transcriptions du guide Run & Bun 1.07 déjà confrontées en §11.45–§11.46 établissent :
- l'évaluation des couples mouvement-cible possibles en double, avec sélection du meilleur score et départage aléatoire des égalités ;
- plusieurs handlers dont le résultat dépend d'une action, d'un choix ou de l'état du partenaire (notamment Helping Hand / Follow Me, Earthquake / Magnitude, Fling, Weakness Policy, Coaching, Tailwind / Trick Room) ;
- des bonus de K.-O. et des bonus dépendant de l'ordre d'action dans le scoring général, transcrits et confrontés en §11.62.

En revanche, ces règles ne donnent pas, dans les éléments primaires disponibles, une procédure générale qui :
1. construit l'ordre prévisionnel des quatre combattants ;
2. projette le résultat de la première action alliée sur les cibles et options de la seconde ;
3. évalue les deux actions alliées comme une paire coordonnée ;
4. recalcule ou remplace la seconde action après le premier K.-O. ;
5. précise le comportement lorsque la cible tactique de la seconde action est déjà K.-O. au moment de sa résolution.

**Statut Run & Bun : SOURCE PARTIAL sur le scoring action-cible, bonus de K.-O. et handlers contextuels ; UNKNOWN sur la planification temporelle conjointe, les K.-O. successifs et la replanification.** Il ne faut pas déduire une simulation complète de l'ordre des quatre combattants à partir du seul bonus de K.-O. conditionné par vitesse/priorité.

### B. Audit du Battle Planner communautaire : le moteur de tour est mono-combattant par côté

Dépôt secondaire `SynchEleven/rnb-calc-ultimate`, commit épinglé `830b4c1f807299f25f7d8d88ed6f393e099e236e` :
- `src/js/battle_planner_logic.js`, blob `361ed8e731740f5dd9326b1355fb62efd3069aff` : `scoreAIMoves(aiMon, playerMon, state, calcDamage)` reçoit un seul Pokémon défenseur. Le score ne reçoit pas de partenaire allié ni de liste des actions en attente.
- `src/js/battle_planner_ui.js`, blob `5489098487426325f69a62dbdfcf5ab60f0d2760` : l'appel de scoring prend `state.p2.active` contre `state.p1.active`. La branche des égalités remplace l'action IA par chacun des mouvements ex aequo, puis relance le tour.
- La fonction `executeTurn()` ne traite que `p1Action` et `p2Action`, calcule leur priorité et leur vitesse, tient compte de Trick Room, et tire au sort le premier acteur en cas d'égalité de vitesse.
- Le premier mouvement est appliqué à l'état cloné ; le second mouvement préalablement choisi est ensuite appliqué à l'état résultant. Le second n'est pas rescored. Il est sauté si son lanceur a été mis K.-O., s'il est forcé de switcher ou s'il est empêché par un flinch garanti.
- Il n'existe dans ce chemin qu'un adversaire actif pour chaque action. Ce moteur de tour est une simulation séquentielle d'un duel à deux actifs, pas une simulation de deux partenaires par côté. Il ne permet donc pas de conclure sur la gestion d'une cible éliminée par le premier partenaire en double.

**Conclusion secondaire :** l'outil illustre une exécution séquentielle d'actions préchoisies et une suppression de l'action d'un lanceur mis K.-O. Il ne fournit ni modèle des quatre combattants, ni preuve d'une replanification tactique en double. SECONDARY_IMPLEMENTATION, périmètre mono-actif par côté.

### C. Référence indépendante : file d'actions et résolution Gen 9 de Pokémon Showdown

Révision épinglée `smogon/pokemon-showdown` : `afbe26a9c78cc285ce394a07bd4b69607ef8b91b`.
- `sim/battle-queue.ts`, blob `5cbc5c1a58fb2a7dd6d2773852b4a356fd303506` : les choix sont convertis en actions, puis triés dans la file. Les méthodes `willMove`, `cancelAction` et `cancelMove` permettent de vérifier ou retirer les actions planifiées d'un Pokémon.
- `sim/battle.ts`, blob `84f14a50c71cb2ded7e26fc62da597e8e9210da5` : `comparePriority` ordonne les actions par ordre, priorité décroissante, vitesse décroissante, sous-ordre puis ordre d'effet. `speedSort` départage aléatoirement les égalités de comparaison.
- Dans `runAction`, une action de mouvement n'est exécutée que si son Pokémon est encore actif et n'est pas K.-O. Une action déjà dans la file n'entraîne pas, par elle-même, une nouvelle décision de l'IA.
- `sim/battle-actions.ts`, blob `beb3911089a6936465f7180f47d0f12f1283c4b3` : `runMove` récupère la cible à partir de la position de cible et des règles du mouvement ; `getMoveTargets` applique les règles de cible et les éventuelles redirections. Si aucune cible valide n'est disponible, le mouvement peut échouer ; les cas de sélection aléatoire sont gouvernés par les règles mécaniques concernées, et ne constituent pas une replanification tactique de l'IA.
- La résolution du mouvement et des K.-O. intervient au fil de l'exécution, avant le passage aux actions suivantes. Le moteur peut donc constater qu'un acteur est K.-O. et ne pas exécuter son action restante ; cela est distinct d'un recalcul des choix de mouvements de tous les partenaires.

Cette référence décrit une autorité moteur Gen 9, pas la politique Run & Bun. Elle montre pourquoi il faut séparer la file des actions sélectionnées, leur admissibilité au moment d'agir, la cible effective après validation/redirection et une éventuelle nouvelle décision IA.

### D. Réponses aux questions de la tranche

| Question | État de preuve | Conclusion |
|---|---|---|
| Run & Bun calcule-t-il la séquence des quatre combattants ? | UNKNOWN | Le scoring par action-cible et les bonus de vitesse ne démontrent pas une simulation de file à quatre acteurs. |
| Le premier partenaire est-il scoré en tenant compte du K.-O. que son attaque pourrait produire pour le second ? | UNKNOWN | Les handlers dépendant du partenaire sont attestés ; l'anticipation générale de l'action alliée ne l'est pas. |
| Après le premier K.-O., l'IA replanifie-t-elle le second mouvement ? | UNKNOWN | Aucun mécanisme primaire de replanification n'est établi. |
| Une cible déjà K.-O. est-elle retargetée, l'action échoue-t-elle ou choisit-elle une autre cible ? | UNKNOWN pour Run & Bun | Cela doit être établi par les règles du moteur Run & Bun, pas extrapolé de Showdown. |
| Le moteur résout-il chaque mouvement après sélection, ou réévalue-t-il les décisions ? | PARTIAL / UNKNOWN pour Run & Bun | Le guide décrit des scores et des choix, mais pas le protocole complet de résolution et de re-décision. |
| Le Battle Planner secondaire représente-t-il les quatre combattants ? | NON dans le chemin audité | Un actif par côté ; pas une implémentation de doubles coordonnés. |
| Showdown Gen 9 exécute-t-il les actions selon une file puis vérifie l'état de l'acteur ? | GEN9_REFERENCE_IMPLEMENTATION | Oui ; ordre/priorité/vitesse puis vérification actif/non-K.-O. à l'exécution. |

### E. Conséquences d'architecture à conserver pour Sunset Arise

Le système doit distinguer au minimum :
1. **Sélection tactique** : actions et cibles choisies par chaque partenaire, avec les raisons et scores.
2. **Projection de tour** : ordre probable des quatre acteurs selon priorité, vitesse, effets et éventuels tie-breaks ; conséquences conditionnelles de chaque action.
3. **Plan coordonné** : évaluation des combinaisons d'actions alliées, y compris redondance de dégâts, K.-O. probable avant l'action suivante, cible alternative et actions de soutien.
4. **File d'exécution** : actions réellement retenues par le moteur et ordre effectif après application des règles.
5. **Validation au moment d'agir** : acteur toujours actif et apte, cible encore valide, redirection, protection, immunité et autres règles.
6. **Réévaluation éventuelle** : uniquement si une politique IA approuvée prévoit explicitement une nouvelle décision après événement ; ne pas confondre cette politique avec la simple validation moteur.

Une projection utile peut calculer qu'un adversaire sera probablement mis K.-O. avant la seconde action alliée, mais elle ne doit pas changer silencieusement une cible ou une action. Le comportement de repli, de retarget ou de replanification doit être décidé et testé explicitement.

### F. Conclusion IA2 et limites

Le guide Run & Bun établit un scoring action-cible, des bonus de K.-O. conditionnés par l'ordre d'action et des handlers qui exploitent certains éléments du partenaire. Il ne permet pas de reconstruire le planificateur complet des quatre combattants, la projection des K.-O. successifs ou une replanification après la première attaque. Le Battle Planner secondaire n'est pas un témoin de doubles : son scorer et son exécuteur de tour ne représentent qu'un actif par côté. Pokémon Showdown Gen 9 confirme, à titre de référence mécanique indépendante, le fonctionnement d'une file d'actions triée puis vérifiée à l'exécution, sans que cela prouve la politique Run & Bun.

**Statuts :** Run & Bun 1.07 = SOURCE PARTIAL / UNKNOWN sur planification temporelle double ; Battle Planner communautaire = SECONDARY_IMPLEMENTATION mono-actif par côté ; Pokémon Showdown = GEN9_REFERENCE_IMPLEMENTATION, lecture statique ; runtime Run & Bun = UNKNOWN sur la séquence à quatre, l'anticipation des K.-O. alliés, la replanification et le retarget exact. Aucun test, build, benchmark ou runtime exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts.



## 11.65. Tranche 33 — remplacement après K.-O., slots multiples et reprise du tour

**Question :** lorsqu'un ou plusieurs Pokémon tombent K.-O. en double, comment les remplaçants sont-ils choisis, dans quel ordre les slots sont-ils rétablis, et que devient la file d'actions déjà sélectionnées ?

### A. Run & Bun : la décision Post-KO est documentée, son orchestration double ne l'est pas

Les éléments primaires transcrits du guide 1.07 et la feuille distincte « Post-KO Switch-in AI », déjà détaillés en §11.15, établissent un mécanisme de sélection du remplaçant :
- les candidats K.-O., déjà actifs ou illégaux sont écartés avant le classement ;
- le barème documenté va de +5 à -1 selon vitesse, capacité de K.-O., survie et comparaison des dégâts en pourcentage ;
- Ditto reçoit +2 ; Wynaut/Wobbuffet ont un traitement spécial sous condition ;
- le candidat au score maximal entre ; une égalité est départagée par le premier Pokémon dans l'ordre d'équipe.

La feuille décrit le calcul contre « le Pokémon du joueur présent sur le terrain à ce moment » au singulier. Elle ne précise pas :
- si deux slots IA vides sont remplis simultanément ou successivement ;
- quel slot est traité en premier si les deux actifs sont K.-O. ;
- si le premier remplaçant est intégré à l'état avant le scoring du second ;
- si le scoring du second candidat prend en compte les deux adversaires encore actifs, un seul adversaire, ou une priorité de slot ;
- comment sont appliqués hazards et effets d'entrée dans le score Post-KO ;
- comment les commandes encore en attente sont suspendues, conservées, annulées ou recalculées pendant les remplacements.

**Statut Run & Bun : SOURCE_VERIFIED sur le barème de remplacement et le départage par ordre d'équipe, via la feuille publiée et ses transcriptions ; UNKNOWN sur l'orchestration multi-slots, le calcul conjoint ou séquentiel des remplaçants et la reprise de la file.** La feuille Post-KO est une source distincte du guide IA ; ni l'une ni l'autre n'est le code source runtime.

### B. Battle Planner communautaire : prédicteur Post-KO simple et UI à deux actifs au total

Dépôt secondaire `SynchEleven/rnb-calc-ultimate`, commit épinglé `830b4c1f807299f25f7d8d88ed6f393e099e236e`.

**Helper de sélection**
- `src/js/battle_planner_logic.js`, blob `361ed8e731740f5dd9326b1355fb62efd3069aff`, fonctions `scoreAISwitchIn` et `predictAISwitchIn` :
  - exclut le slot K.-O. indiqué et les Pokémon à 0 PV ;
  - si un seul candidat subsiste, le retourne directement ;
  - sinon compare chaque candidat à un seul Pokémon actif joueur ;
  - estime le meilleur dégât de chaque côté, puis applique le barème de remplacement ;
  - conserve le premier candidat de l'équipe lorsque le score est égal, car le meilleur n'est remplacé que si le score suivant est strictement supérieur ;
  - le helper n'intègre pas un modèle de deux slots adverses, de deux remplaçants coordonnés, ni un score d'entrée multi-cible.
- `calcBestDamageForAI` dans `src/js/battle_planner_ui.js`, blob `5489098487426325f69a62dbdfcf5ab60f0d2760`, parcourt les attaques offensives et conserve le jet maximal du calculateur. Ce raccourci n'est pas une distribution de dégâts ni une simulation complète de précision, PP, effets résiduels ou hazards.

**Orchestration de l'interface**
- Le planner représente un seul actif P1 et un seul actif P2 ; ses indicateurs `needsP1Replacement` / `needsP2Replacement` sont des booléens, pas des tableaux de positions doubles.
- Si les deux côtés doivent remplacer un Pokémon, l'interface affiche d'abord le remplacement P1, puis lance le prédicteur ou le choix manuel P2. Les remplacements ne sont appliqués à l'état qu'ensuite dans `completeTurn`.
- Conséquence observable : lors du calcul du remplaçant P2 dans cette branche à deux remplacements, `tryPredictP2SwitchIn(newState)` reçoit encore l'état antérieur à l'application de `p1Rep`. Si P1 était K.-O., le prédicteur P2 compare donc ses candidats à l'ancien actif P1 encore présent dans l'instantané, potentiellement à 0 PV. Ce chemin est une limite de l'outil secondaire, pas une règle Run & Bun.
- Pendant les branches d'égalité IA, les K.-O. sont consignés comme `pendingKO` ; la résolution du remplacement est différée jusqu'à la navigation sur la branche. Lorsque les deux côtés ont un K.-O. en attente, le planner traite P1 puis P2. C'est un mécanisme d'interface pour explorer des branches, pas une preuve de scheduler original.

**Conclusion secondaire :** le helper communautaire reproduit un barème de sélection Post-KO en duel simple, tandis que son interface diffère le remplacement dans l'arbre de branches. Il ne fournit pas une politique de remplacement double multi-slots. SECONDARY_IMPLEMENTATION, périmètre mono-actif par côté.

### C. Référence indépendante : remplacement et reprise de la file dans Pokémon Showdown Gen 9

Révision épinglée `smogon/pokemon-showdown` : `afbe26a9c78cc285ce394a07bd4b69607ef8b91b`.

- `sim/battle.ts`, blob `84f14a50c71cb2ded7e26fc62da597e8e9210da5`, `checkFainted()` parcourt chaque côté puis chaque position active ; chaque actif K.-O. reçoit un `switchFlag` si le côté peut encore remplacer.
- `getRequests('switch')` construit pour chaque côté un tableau `forceSwitch` aligné sur les positions actives. Si plusieurs positions du même côté doivent être remplacées, plusieurs cases peuvent donc être vraies dans une seule requête de remplacement. Le moteur signale les slots à remplir ; il ne choisit pas la politique stratégique du remplaçant.
- `makeRequest('switch')` suspend la boucle en installant les requêtes de switch. `turnLoop()` s'arrête lorsqu'une requête est active. Les choix sont ensuite soumis et validés par les règles de l'équipe.
- `commitChoices()` conserve la file restante, trie les nouvelles actions de remplacement, les place avant les actions déjà en attente, puis reprend `turnLoop()`. La reprise n'est donc pas une réinitialisation complète du tour : les choix de remplacement interviennent au milieu de la résolution et les actions restantes sont conservées, sous réserve des annulations propres au moteur.
- `sim/battle-actions.ts`, blob `beb3911089a6936465f7180f47d0f12f1283c4b3`, `switchIn` gère le départ de l'ancien actif, l'annulation de son action lorsqu'il est forcé de sortir, l'entrée du nouveau Pokémon et les effets de switch-in. `runSwitch` regroupe les entrées contiguës et déclenche l'événement `SwitchIn` pour les Pokémon entrants.
- La file et les demandes du moteur sont des règles de résolution Gen 9. Elles ne définissent pas comment une IA doit classer ses remplaçants, ni si elle doit optimiser conjointement plusieurs slots.

**Conclusion mécanique :** Showdown distingue le signalement des positions à remplacer, la sélection des candidats par le côté, l'insertion des switches dans la file restante et les effets d'entrée. La requête multi-slot fournit une référence utile pour le contrat moteur ; elle ne prouve pas que Run & Bun adopte ce protocole.

### D. Réponses aux questions de la tranche

| Question | État de preuve | Conclusion |
|---|---|---|
| Run & Bun possède-t-il un barème Post-KO distinct du scoring des attaques ? | SOURCE_VERIFIED documentaire | Oui, score d'entrée +5 à -1, cas spéciaux, égalité par ordre d'équipe. |
| Le barème calcule-t-il le meilleur remplaçant contre plusieurs adversaires en double ? | UNKNOWN | La feuille décrit un seul Pokémon joueur actif ; aucune agrégation multi-cible n'est spécifiée. |
| Deux slots IA K.-O. sont-ils remplis conjointement ou séquentiellement ? | UNKNOWN | Ni ordre des slots ni méthode de coordination ne sont documentés. |
| Le premier remplaçant influence-t-il le score du second ? | UNKNOWN | Aucun protocole d'état intermédiaire n'est établi. |
| Les actions alliées en attente sont-elles conservées, annulées ou recalculées ? | UNKNOWN | La feuille Post-KO n'est pas une spécification de scheduler. |
| Le Battle Planner représente-t-il plusieurs slots actifs et remplacements doubles ? | NON dans le chemin audité | Un actif par côté ; booléens de remplacement P1/P2. |
| Showdown signale-t-il plusieurs slots K.-O. à remplacer ? | GEN9_REFERENCE_IMPLEMENTATION | Oui, tableau `forceSwitch` par position active et requête de switch par côté. |
| Showdown reprend-il la file après les choix de remplacement ? | GEN9_REFERENCE_IMPLEMENTATION | Oui, les nouveaux choix sont insérés avant les actions conservées de la file restante. |

### E. Contrats à préserver pour Sunset Arise

1. **Slot vacant** : identifier explicitement chaque position active K.-O. et chaque remplacement requis.
2. **Candidats légaux** : exclure les Pokémon K.-O., déjà actifs ou autrement indisponibles ; faire valider les choix par le moteur.
3. **Politique Post-KO** : conserver le barème, sa provenance, les calculs de dégâts et le départage comme paramètres distincts et arbitrables.
4. **Politique multi-slot** : décider explicitement si les remplaçants sont choisis conjointement ou dans un ordre déterministe ; si séquentiellement, recalculer le candidat suivant à partir de l'état réellement mis à jour.
5. **Projection d'entrée** : prendre en compte hazards, capacités et effets d'entrée selon les règles moteur, sans inventer leur intégration au score Run & Bun.
6. **Actions en attente** : le moteur doit conserver, annuler ou revalider les actions selon son contrat ; l'IA ne doit pas réécrire implicitement une commande déjà soumise.
7. **Reprise de décision** : distinguer la reprise de la file de combat et une nouvelle décision tactique après remplacement. L'une n'implique pas automatiquement l'autre.
8. **Trace** : journaliser slot remplacé, candidats admissibles, scores/composantes, tie-break, état de référence et version de politique.

Les arbitrages B5-DEC-05/06 (Post-KO et bonus d'espèces) et B5-DEC-08 (doubles) demeurent nécessaires. Aucun score communautaire n'est adopté comme valeur Sunset Arise.

### F. Conclusion IA2 et limites

La politique Post-KO Run & Bun est documentée séparément et son barème est recoupé par les transcriptions disponibles. Elle choisit un remplaçant par score maximal et départage par ordre d'équipe. Mais les sources ne démontrent pas comment elle gère plusieurs slots vacants en double, l'état de référence du second remplaçant ou les actions encore en attente. Le Battle Planner secondaire n'est pas une preuve de doubles : il a un seul actif par côté et son chemin à deux remplacements est séquentiel, avec une prédiction P2 calculée avant l'application de la sélection P1. Showdown Gen 9 apporte seulement un contrat moteur indépendant : plusieurs positions peuvent être signalées dans une requête `forceSwitch`, les remplacements sont soumis, puis les nouvelles actions sont insérées avant la file restante.

**Statuts :** Run & Bun = SOURCE_VERIFIED sur le barème Post-KO, UNKNOWN sur multi-slots et reprise des actions ; Battle Planner = SECONDARY_IMPLEMENTATION mono-actif par côté ; Pokémon Showdown = GEN9_REFERENCE_IMPLEMENTATION, lecture statique ; runtime Run & Bun = UNKNOWN sur orchestration double. Aucun test, build, benchmark ou runtime exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts.



## 11.66. Tranche 34 — périmètre des entrées du score Post-KO et distinction avec l'état réel d'entrée

**Question :** le score Post-KO Run & Bun tient-il compte des hazards, des objets, des capacités d'entrée et des effets qui peuvent modifier les PV ou les statistiques du remplaçant avant son premier choix ?

### A. Contrat documentaire Run & Bun

La feuille « Post-KO Switch-in AI », transcrite en §11.15, spécifie les éléments comparés :
- vitesse du candidat et vitesse du Pokémon joueur présent ;
- capacité du candidat à mettre K.-O. le Pokémon joueur ;
- capacité du Pokémon joueur à mettre K.-O. le candidat ;
- comparaison des dégâts en pourcentage des PV max ;
- cas spéciaux Ditto, Wynaut et Wobbuffet ;
- départage par ordre d'équipe.

Le barème ne mentionne pas explicitement, dans sa formule transcrite, une projection préalable des dégâts de hazards, des statuts appliqués à l'entrée, des objets consommés, des capacités switch-in, des boosts provoqués à l'entrée ou des modifications météo/terrain. La formulation disponible ne précise pas non plus si les PV utilisés sont les PV courants avant l'entrée ou une projection après hazards.

**Statut Run & Bun : SOURCE_VERIFIED sur les variables nommées dans la feuille ; SOURCE SILENT / UNKNOWN sur l'intégration des hazards, des capacités switch-in et des autres effets d'entrée au score.** Le silence d'une feuille de score n'est pas une preuve que le moteur ne résout pas ces effets après le choix.

### B. Vérification du calculateur communautaire

Dépôt secondaire `SynchEleven/rnb-calc-ultimate`, commit épinglé `830b4c1f807299f25f7d8d88ed6f393e099e236e`.

- `src/js/battle_planner_logic.js`, blob `361ed8e731740f5dd9326b1355fb62efd3069aff`, `scoreAISwitchIn(params)` consomme le nom du candidat, sa vitesse et ses PV, la vitesse et les PV du joueur, les meilleurs dégâts estimés dans les deux sens et les dégâts en pourcentage.
- `predictAISwitchIn(playerActive, p2Team, faintedSlot, gen, calcBestDamage)` filtre le slot K.-O. et les candidats à 0 PV, puis appelle le scorer. Le helper n'accepte aucun paramètre de hazards, statut, météo, terrain, capacités d'entrée, objet ou état de slot double.
- Le prédicteur appelle `calcBestDamage(candidat, joueur)` et `calcBestDamage(joueur, candidat)`. Le callback UI `calcBestDamageForAI` parcourt les attaques offensives, ignore les mouvements de statut et conserve le maximum de la plage de dégâts du calculateur. Le champ passé à `window.calc.calculate` est construit par `window.createField()` sans état de hazards documenté dans ce chemin.
- La branche « un seul candidat disponible » retourne directement ce candidat avec score 0, sans comparer ses dégâts ou sa viabilité.
- La comparaison de vitesse est stricte (`candidateSpeed > playerSpeed`) dans le scorer : une égalité n'est donc pas considérée comme « plus rapide » dans ce helper. En cas d'égalité des scores entre candidats, le premier de l'équipe reste le meilleur, le remplacement n'ayant lieu que si le nouveau score est strictement supérieur.

**Conclusion secondaire :** ce prédicteur communautaire implémente une version compacte du barème, fondée sur les dégâts maximaux et un duel candidat contre un actif. Il n'intègre pas explicitement l'état hazards/entrée au calcul Post-KO. Cette absence décrit uniquement ce helper, et non le runtime Run & Bun.

### C. Séparer score de sélection et survie effective après entrée

Le score Post-KO ne doit pas être confondu avec le résultat effectif de l'entrée. Au minimum, les couches suivantes sont distinctes :
1. **Admissibilité** : le candidat existe, n'est pas K.-O., n'occupe pas déjà un slot actif et peut légalement entrer.
2. **Score de sélection** : seules les variables explicitement attestées par la feuille sont utilisées ; les variables supplémentaires restent non confirmées.
3. **Résolution d'entrée** : hazards, statut, capacités, objets, météo/terrain et autres effets sont résolus par le moteur de combat selon les règles autoritatives.
4. **État effectif** : PV, statut, boosts, vitesse, capacités/objets actifs et terrain sont recalculés après l'entrée.
5. **Reprise tactique** : le choix de la première action du remplaçant utilise l'état effectif, pas un état pré-hazards ou une projection non confirmée.

Un Pokémon peut donc être classé en tête par le barème, puis entrer avec des PV réduits ou un statut causé par le terrain. Rien dans la feuille ne permet de dire que Run & Bun anticipe ou compense ce résultat dans son score.

### D. Référence mécanique indépendante et limites

Les tranches §11.55–§11.60 ont déjà établi :
- le chemin communautaire `performSwitch` applique un handler hazards simplifié (Stealth Rock, Spikes, Toxic Spikes, Sticky Web) après chargement du remplaçant ;
- ce même chemin ne démontre pas un dispatcher général de capacités d'entrée ;
- Showdown Gen 9 dispose d'une séquence switch-in et d'événements d'entrée, mais cette référence ne prouve pas l'intégration de ces effets dans le score Run & Bun.

La tranche présente ne réutilise pas la référence Gen 9 comme preuve de politique IA. Elle s'en sert uniquement pour préserver le contrat de séparation : le moteur résout les effets d'entrée après qu'un candidat a été sélectionné, sauf preuve directe d'une projection anticipée par l'IA.

### E. Probes runtime à conserver

1. Comparer le classement Post-KO du même candidat sur terrain neutre puis avec Stealth Rock/Spikes ; vérifier si le score ou seulement les PV d'entrée changent.
2. Répéter avec Toxic Spikes et Sticky Web ; distinguer statut/vitesse après entrée et score initial.
3. Comparer Heavy-Duty Boots, Magic Guard et immunités de type ; observer leur effet sur l'entrée et sur le classement.
4. Faire entrer un candidat avec Intimidate, Drizzle ou une capacité de terrain ; déterminer si l'effet est anticipé dans le score ou seulement résolu après sélection.
5. Mesurer le score quand le candidat n'a plus qu'un faible nombre de PV ; vérifier si les PV courants sont utilisés dans les seuils de K.-O.
6. Vérifier si les dégâts maximaux du meilleur mouvement ou une distribution probabiliste sont utilisés par le runtime.
7. Vérifier l'ordre de sélection puis d'application des hazards et des capacités d'entrée, sans présumer un ordre fixe.
8. Refaire les probes avec deux adversaires actifs en double pour déterminer la cible et l'agrégation utilisées.

### F. Conclusion IA2

La feuille Post-KO Run & Bun documente une comparaison vitesse / capacité de K.-O. / dégâts relatifs et des cas spéciaux, mais ne nomme pas les hazards ni les effets switch-in comme entrées du score. Le Battle Planner communautaire reproduit un sous-ensemble de ces variables et n'intègre pas explicitement les hazards, les capacités d'entrée ou les états de terrain dans son helper de sélection. Cela ne permet pas d'affirmer que le runtime Run & Bun les ignore : il peut résoudre ces effets après avoir choisi le remplaçant, ou les anticiper selon une logique non documentée.

**Statuts :** Run & Bun = SOURCE_VERIFIED sur les variables explicitement décrites, SOURCE SILENT / UNKNOWN sur projection des effets d'entrée ; Battle Planner = SECONDARY_IMPLEMENTATION partielle, scorer sans paramètres explicites d'entrée ; Showdown = GEN9_REFERENCE_IMPLEMENTATION déjà analysée dans les tranches précédentes ; runtime Run & Bun = UNKNOWN. Lecture statique seulement ; aucun test, build, benchmark ou runtime exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts.


## 11.67. Tranche 35 — réévaluation tactique après les effets d'entrée et validité des actions en attente

**Question :** après le choix et l'entrée d'un remplaçant, l'IA recalcule-t-elle les PV, statuts, capacités, vitesses, dégâts et cibles avant de choisir ou d'exécuter l'action suivante ? Les actions déjà sélectionnées sont-elles conservées ou réévaluées ?

### A. Preuve Run & Bun 1.07 : limite documentaire

Le guide 1.07 documente des scores d'attaques qui dépendent notamment des dégâts estimés, de la vitesse/priorité et de la possibilité de K.-O. Il documente séparément le barème Post-KO de sélection du remplaçant. Les passages transcrits et contrôlés jusqu'ici ne décrivent toutefois pas le cycle complet suivant un switch-in : résolution des hazards et capacités d'entrée, recalcul des statistiques effectives, nouveau calcul des dégâts, puis nouvelle sélection d'action.

La feuille Post-KO ne décrit que le classement du candidat ; elle n'établit ni la décision de sa première attaque, ni une réévaluation de l'action d'un partenaire déjà choisie, ni le recalcul de la file d'actions. Les effets d'entrée peuvent être résolus par le moteur avant la décision suivante sans être inclus dans le score Post-KO. Il est donc incorrect de déduire du silence documentaire que Run & Bun ignore ces effets, ou qu'il replanifie nécessairement toutes les actions.

**Statut Run & Bun : SOURCE_VERIFIED** pour l'existence de scores tactiques sensibles à la vitesse et aux dégâts et d'une politique Post-KO distincte ; **SOURCE SILENT / UNKNOWN** pour le déclenchement, le périmètre et le moment d'une réévaluation après entrée.

### B. Battle Planner communautaire — état projeté et action déjà choisie

Dépôt secondaire SynchEleven/rnb-calc-ultimate, commit épinglé 830b4c1f807299f25f7d8d88ed6f393e099e236e :

- performSwitch(state, side, targetSlot) synchronise les PV/statut de l'actif sortant, charge le candidat, remet ses boosts à zéro, fixe turnsOnField=-1, puis appelle applyEntryHazards. Le handler modifie effectivement les PV ou le statut du candidat dans les cas qu'il couvre. Il n'exécute pas de dispatcher général des capacités switch-in ; les lacunes déjà relevées en §11.55–§11.56 demeurent.
- scoreAIMoves(aiMon, playerMon, state, calcDamage) lit les vitesses effectives, PV, capacités/objets et calcule les dégâts à partir des objets Pokémon et de l'état qui lui sont fournis. Le scorer ne s'appelle pas lui-même depuis performSwitch et ne déclenche pas de cycle de replanification.
- Dans l'interface, scoreAIMoves est appelé au moment de construire/recommander les choix de mouvements à partir de l'état courant du nœud. Dans executeTurn, les priorités et vitesses des deux actifs sont calculées avant l'exécution de la première action. Si cette action est un switch, performSwitch applique le remplacement et les hazards, mais la seconde action reste l'objet d'action déjà sélectionné ; elle n'est pas rescored. Le chemin audité ne recalcule donc pas l'ordre de ce tour à partir de la vitesse du nouveau remplaçant.
- Lors de l'exécution de la seconde action, le défenseur est récupéré depuis l'état actualisé (newState[firstMover].active). Le calculateur peut donc appliquer le mouvement déjà choisi contre le nouvel actif, mais cela ne constitue pas une nouvelle sélection tactique ni une revalidation complète de la politique de cible.
- Les capacités d'entrée et leurs conséquences sur les adversaires/partenaires ne sont pas modélisées de façon générale par ce chemin. La conclusion porte sur cet outil secondaire uniquement.

**Conclusion secondaire :** l'état local du remplaçant est partiellement actualisé par les hazards, mais l'action déjà choisie et l'ordre du tour ne sont pas recalculés après le switch dans le chemin executeTurn examiné. Le scorer peut être rappelé ultérieurement sur un nouvel état de nœud lors d'une nouvelle phase de choix ; ce rappel ultérieur ne prouve pas un replanning intra-tour.

### C. Référence mécanique indépendante : Pokémon Showdown Gen 9

Révision de référence épinglée : afbe26a9c78cc285ce394a07bd4b69607ef8b91b.

- BattleActions.switchIn met à jour les positions actives et résout les événements de switch-out/entrée et les hazards selon les règles moteur ; il programme ensuite runSwitch pour le traitement des capacités d'entrée.
- runSwitch regroupe les entrées contiguës, trie les Pokémon actifs selon leur vitesse effective, met à jour speedOrder, puis déclenche l'événement SwitchIn. Les handlers d'entrée peuvent donc modifier l'état du terrain ou des Pokémon après l'application des hazards. Le tri utilisé pour ordonner les événements d'entrée ne doit pas être confondu avec une re-sélection tactique de l'IA.
- Les actions de mouvement sont résolues à partir des choix soumis et de la file du moteur. Le code audité ne fournit pas de politique IA qui réévalue spontanément le choix stratégique d'un acteur à la suite de chaque effet d'entrée. La vitesse d'entrée utilisée pour ordonner les événements SwitchIn n'est pas, à elle seule, la preuve que toutes les actions déjà en file sont reclassées.
- Au moment de résoudre un mouvement, getTarget vérifie la position choisie et la validité de la cible dans l'état courant. Si la cible n'est plus valide ou est K.-O., le moteur peut sélectionner une cible valide selon les règles de getRandomTarget. C'est une validation/retarget mécanique à l'exécution, pas une nouvelle évaluation de la meilleure action par l'IA.
- Le moteur peut annuler l'action d'un Pokémon qui quitte le terrain ; les actions d'autres acteurs et les règles de reprise restent gérées par la file et les requêtes du moteur. Il faut distinguer annulation mécanique, retarget de cible et replanification stratégique.

**Limite :** Showdown est une référence mécanique Gen 9 indépendante. Ses événements d'entrée et sa validation de cible ne démontrent pas le comportement du runtime Run & Bun.

### D. Réponses aux questions de la tranche

| Question | État de preuve | Conclusion |
|---|---|---|
| Run & Bun choisit-il la première attaque du remplaçant après résolution de tous les effets d'entrée ? | UNKNOWN | La séquence décisionnelle complète après entrée n'est pas spécifiée dans les sources contrôlées. |
| Run & Bun recalcule-t-il vitesse et dégâts après hazards/capacités d'entrée ? | UNKNOWN | Aucun déclencheur de recalcul après entrée n'est explicitement établi. |
| Le Battle Planner secondaire applique-t-il des effets d'entrée avant le choix du remplaçant ? | PARTIEL | Il applique des hazards après chargement ; les capacités switch-in générales ne sont pas couvertes. |
| Le Battle Planner rescoring la seconde action après un switch prioritaire ? | NON dans le chemin audité | Priorité/vitesse sont calculées avant la première action ; l'action suivante reste celle déjà choisie. |
| Le Battle Planner utilise-t-il le nouvel actif comme cible de la seconde action ? | OUI dans le chemin audité | Il récupère le défenseur depuis l'état mis à jour, sans replanifier l'action. |
| Showdown réordonne-t-il les événements switch-in selon la vitesse effective ? | GEN9_REFERENCE_IMPLEMENTATION | Oui, runSwitch met à jour speedOrder et déclenche SwitchIn. |
| Showdown revalide-t-il la cible au moment d'exécuter le mouvement ? | GEN9_REFERENCE_IMPLEMENTATION | Oui, getTarget valide la position/cible et applique les règles de retarget. |
| Cette validation de cible équivaut-elle à une nouvelle décision IA ? | NON | C'est une règle moteur d'exécution, distincte du scoring tactique. |

### E. Contrat de conception à préserver pour Sunset Arise

1. **Résoudre avant de décider :** après l'entrée, obtenir l'état effectif validé par le moteur (PV après hazards, statut, boosts, capacité/objet actifs, météo/terrain et vitesses effectives) avant toute nouvelle décision de l'acteur entrant.
2. **Déclencheur explicite :** distinguer une décision initiale, une décision post-switch/post-KO, une réévaluation autorisée après événement et une action déjà soumise qui doit rester en attente.
3. **Recalcul ciblé :** si la politique autorise une réévaluation, recalculer dégâts, vitesse/priorité pertinente, survie et utilité depuis l'état effectif, sans réutiliser des résultats calculés avant l'entrée.
4. **Actions alliées :** ne pas modifier silencieusement l'action d'un partenaire déjà engagée. Définir séparément les événements qui l'annulent, la conservent ou autorisent une nouvelle décision ; préserver la cohérence des doubles.
5. **Cibles :** conserver la cible tactique choisie dans la trace, puis laisser le moteur revalider la cible effective à l'exécution selon le contrat de combat. Une redirection/retarget moteur ne doit pas être présentée comme un nouveau choix IA.
6. **Ordre d'action :** séparer le classement initial de la file, les événements d'entrée ordonnés selon les règles moteur et toute politique explicite de recalcul de l'ordre. Ne pas réordonner arbitrairement une file déjà soumise.
7. **Traçabilité :** journaliser l'état avant/après entrée, les effets déclenchés, la version de l'état utilisée pour le scoring, les actions conservées/annulées/recalculées et le motif de toute réévaluation.

### F. Probes runtime à conserver

1. Remplaçant entrant sous Stealth Rock/Spikes : comparer la décision de sa première action à celle obtenue sur terrain neutre.
2. Entrée avec Toxic Spikes ou Sticky Web : vérifier si statut/vitesse post-entrée sont intégrés aux dégâts et au score de la première décision.
3. Entrée avec Intimidate, Download, Trace, Drizzle ou capacité de terrain : relever l'ordre des effets et le moment du calcul de la première action.
4. En double, switch prioritaire d'un côté puis action de l'autre : vérifier si l'action adverse est conservée, si sa cible est revalidée et si son calcul de dégâts utilise le nouveau défenseur.
5. Si un partenaire allié change de statistiques ou de statut à l'entrée, vérifier si l'action déjà choisie par l'autre allié est maintenue ou réévaluée.
6. Vérifier les changements de vitesse dus aux capacités, boosts, paralysie, météo/terrain et Distorsion ; distinguer l'ordre des événements d'entrée de l'ordre des attaques déjà soumises.
7. Provoquer une cible K.-O. ou indisponible entre sélection et résolution : distinguer retarget moteur, échec de mouvement et nouvelle sélection tactique.
8. Répéter les probes avec un switch forcé et un switch volontaire ; ne pas présumer qu'ils partagent le même point de reprise.

### G. Conclusion IA2 et limites

Les sources primaires Run & Bun disponibles ne révèlent pas si le runtime replanifie après l'entrée d'un remplaçant. Le calculateur communautaire montre un chemin concret plus limité : hazards appliqués au remplaçant, vitesses/priorités du tour calculées avant le switch, seconde action déjà sélectionnée conservée, mais défenseur actualisé au moment de son exécution. Showdown Gen 9 apporte une référence distincte : effets d'entrée ordonnés par vitesse, puis validation de la cible à l'exécution ; cela ne signifie pas que le moteur refait le choix stratégique de l'IA.

Pour Sunset Arise, la règle sûre est de résoudre d'abord les effets d'entrée et de baser toute nouvelle décision sur l'état effectif, tout en conservant les actions déjà soumises sauf annulation ou replanification explicitement autorisée. La politique de réévaluation et son périmètre restent à arbitrer et à prouver par runtime.

**Statuts :** Run & Bun = SOURCE_VERIFIED sur scoring vitesse/dégâts et sélection Post-KO séparée, UNKNOWN sur le cycle de réévaluation ; Battle Planner = SECONDARY_IMPLEMENTATION, hazards partiels et absence de rescoring intra-tour dans le chemin audité ; Showdown = GEN9_REFERENCE_IMPLEMENTATION, lecture statique ; runtime Sunset Arise = NON TESTÉ. Aucun test, build, benchmark ou runtime exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts.


## 11.68. Tranche 36 — K.-O. en cours de tour, annulation de l'action et décision de remplacement

**Question :** lorsqu'un Pokémon est mis K.-O. avant son action prévue, l'action est-elle annulée ? L'IA choisit-elle immédiatement une action pour le remplaçant dans le même créneau, ou attend-elle une phase de remplacement/nouveau choix ? Un K.-O. modifie-t-il les actions restantes des autres combattants ?

### A. Run & Bun 1.07 — preuve limitée

Le guide 1.07 documente un bonus de K.-O. dans le scoring des mouvements, modulé par la vitesse/priorité (bonus différent selon que l'IA agit avant ou après la cible), ainsi que des branches tactiques et handlers spécifiques. La feuille Post-KO documente séparément le classement des remplaçants. Ces deux éléments établissent que le K.-O. intervient dans le raisonnement offensif et qu'il existe une politique de choix du remplaçant.

Les sources Run & Bun contrôlées ne décrivent cependant pas le protocole complet d'un K.-O. en cours de tour : annulation de l'action déjà choisie du Pokémon vaincu, moment exact de la demande de remplacement, conservation des actions des autres combattants, et éventuelle décision du remplaçant avant la fin du tour. Le bonus K.-O. du scorer ne doit pas être confondu avec un mécanisme de replanification post-K.-O.

**Statut Run & Bun : SOURCE_VERIFIED** pour le bonus de K.-O. dans le scoring et l'existence d'une politique Post-KO distincte ; **SOURCE SILENT / UNKNOWN** pour le cycle d'exécution et de replanification après K.-O. en cours de tour.

### B. Battle Planner communautaire — annulation de la seconde action et remplacement différé

Dépôt secondaire SynchEleven/rnb-calc-ultimate, commit épinglé 830b4c1f807299f25f7d8d88ed6f393e099e236e :

- Dans executeTurn, après la première action, le calculateur mesure firstKO et poursuit avec executeSecondAction.
- executeSecondAction lit le Pokémon actif du second côté dans l'état courant et calcule secondAttackerKO à partir de ses PV. Si ce Pokémon est à 0 PV, le bloc d'exécution de sa seconde action n'est pas exécuté. Il n'y a pas de substitution de l'action par une attaque du remplaçant dans le même créneau.
- Le calculateur exécute ensuite la continuation de tour, applique les effets de fin de tour et établit les besoins de remplacement. Les K.-O. sont transformés en demandes/modalités de remplacement ; les remplacements sont appliqués dans completeTurn.
- Pour P2, handleP2Replacement appelle tryPredictP2SwitchIn et affiche une prédiction de remplaçant. Le nouveau Pokémon est chargé dans l'état avant la création du nouveau nœud de l'arbre.
- completeTurn crée un nouveau nœud, navigue vers cet état et remet p1Action/p2Action à null. Les sélections sont donc réinitialisées pour le prochain tour/choix. Le remplaçant ne récupère pas l'action du Pokémon mis K.-O. dans le créneau déjà passé.
- Lors d'une nouvelle phase de sélection, le scorer scoreAIMoves peut être invoqué à partir du nouvel état du nœud. C'est une nouvelle phase de choix, pas une replanification rétroactive de l'action annulée.
- Limite : cet outil est un calculateur communautaire mono-actif par côté et ne prouve pas la politique runtime Run & Bun.

**Conclusion secondaire :** le Pokémon mis K.-O. avant sa seconde action ne joue pas ; le calculateur ne donne pas ce créneau à son remplaçant. Le remplaçant est choisi ensuite, l'état est mis à jour, les choix sont réinitialisés, puis une nouvelle décision de mouvement peut être produite.

### C. Pokémon Showdown Gen 9 — résolution du K.-O. et file d'actions

Révision épinglée : afbe26a9c78cc285ce394a07bd4b69607ef8b91b.

- Pokemon.faint() place le Pokémon dans la faintQueue et met ses PV à zéro ; la résolution effective est différée à Battle.resolveFaints().
- resolveFaints traite les événements BeforeFaint/Faint, termine les effets/capacités/objets du Pokémon, nettoie ses états volatils puis marque le Pokémon fainted et non actif. La vérification de victoire est effectuée selon les règles moteur.
- runAction('move') vérifie que l'acteur est toujours actif et n'est pas fainted. Une action déjà présente dans la file pour un Pokémon tombé K.-O. est donc ignorée à son tour d'exécution. Cela n'attribue pas automatiquement son action à un remplaçant.
- En Gen 5+, la résolution d'un K.-O. ne signifie pas que toute la file restante est annulée. Les autres actions déjà soumises peuvent continuer. Quand une action reste en file, le moteur Gen 8+ met à jour les vitesses effectives des actions restantes et retrie la file ; il s'agit d'un recalcul mécanique de l'ordre, pas d'un nouveau choix tactique des mouvements.
- La phase de remplacement est gérée par les switch flags, checkFainted et les requêtes de switch. Elle est distincte du simple fait de marquer le Pokémon K.-O. et du skip de son action.
- La file expose aussi des opérations explicites cancelAction/changeAction ; elles sont des mécanismes de moteur/effets, et ne signifient pas que l'IA stratégique rescoring systématiquement les autres combattants après chaque K.-O.

**Limite :** cette description est une référence mécanique indépendante Gen 9. Elle ne démontre pas le runtime Run & Bun ni la politique de décision de son IA.

### D. Tableau de conclusions

| Question | État de preuve | Conclusion |
|---|---|---|
| Run & Bun valorise-t-il le K.-O. dans le score offensif ? | SOURCE_VERIFIED | Oui, bonus lié au K.-O. et à l'ordre vitesse/priorité dans le guide 1.07. |
| Run & Bun documente-t-il une politique de sélection Post-KO ? | SOURCE_VERIFIED | Oui, barème de sélection du remplaçant documenté séparément. |
| Run & Bun annule-t-il l'action d'un Pokémon K.-O. avant son tour ? | UNKNOWN | Le protocole runtime n'est pas spécifié dans les sources contrôlées. |
| Le Battle Planner exécute-t-il la seconde action si son acteur a été mis K.-O. ? | NON | secondAttackerKO bloque le bloc d'exécution. |
| Le Battle Planner donne-t-il ce créneau au remplaçant ? | NON | Le remplaçant est chargé ensuite ; les actions sont réinitialisées dans le nouveau nœud. |
| Showdown ignore-t-il l'action en file d'un acteur K.-O. ? | GEN9_REFERENCE_IMPLEMENTATION | Oui, runAction vérifie actif et fainted avant runMove. |
| Les autres actions en file sont-elles nécessairement annulées ? | NON en Gen 9 | Elles peuvent continuer ; le moteur met à jour l'ordre/vitesse des actions restantes Gen 8+. |
| Le moteur choisit-il automatiquement une nouvelle attaque pour le remplaçant ? | NON démontré | Le remplacement est une requête/phase distincte ; le choix stratégique dépend du contrôleur/IA. |

### E. Contrat de conception à préserver pour Sunset Arise

1. **Invalidation de l'acteur :** dès que l'état autoritatif confirme un K.-O., l'action de cet acteur ne doit pas être exécutée ; ne pas transférer implicitement son mouvement au remplaçant.
2. **File restante :** préserver les actions des autres acteurs, sauf invalidation mécanique ou règle explicite. Après un K.-O., vérifier les acteurs vivants, les conditions d'action, la validité de cible et l'ordre restant.
3. **Réévaluation séparée :** distinguer la simple suppression d'une action devenue impossible, la mise à jour mécanique de l'ordre, le retarget d'une cible et une décision stratégique nouvelle.
4. **Remplaçant :** résoudre les remplacements obligatoires/volontaires selon la phase prévue, appliquer les effets d'entrée, puis lancer une nouvelle décision IA sur l'état actualisé. Ne pas consommer rétroactivement un créneau déjà passé.
5. **Bonus K.-O. :** le bonus du scorer évalue l'utilité d'une action avant son exécution ; il ne définit pas à lui seul le traitement de la file après que le K.-O. s'est produit.
6. **Doubles :** après le K.-O. d'un acteur, l'action du partenaire vivant ne doit pas être automatiquement effacée. Son action et sa cible doivent être validées selon les règles explicites de résolution, avec traçabilité.
7. **État et journal :** enregistrer l'acteur K.-O., l'action devenue inexécutable, les actions restantes conservées/annulées, les changements d'ordre, le moment du remplacement et l'état exact utilisé pour la nouvelle décision.

### F. Probes runtime à conserver

1. K.-O. du second acteur avant son action : vérifier qu'il ne joue pas et déterminer si un remplaçant est demandé immédiatement ou à la phase prévue.
2. K.-O. du premier acteur après qu'il a agi : vérifier que la seconde action de l'autre côté continue si son acteur est vivant.
3. En doubles, K.-O. d'un Pokémon alors que son partenaire a une action déjà soumise : vérifier conservation, cible et ordre de cette action.
4. K.-O. d'une cible déjà choisie par un autre acteur : distinguer action maintenue avec retarget moteur, échec et nouvelle sélection IA.
5. K.-O. simultanés : déterminer l'ordre des événements, la demande de remplacement multi-slot et la projection d'équipe.
6. K.-O. suivi de capacités/effets déclenchés (talent de K.-O., effets après K.-O., Destiny Bond ou effets similaires) : distinguer la résolution de ces événements de la décision IA.
7. Après remplacement : vérifier si le remplaçant reçoit une décision neuve et si son score utilise les PV, statuts, boosts, capacités, terrain et cibles effectifs.
8. Vérifier séparément K.-O. en milieu de file, K.-O. sur la dernière action et K.-O. par dégâts de fin de tour.

### G. Conclusion IA2 et limites

Le guide Run & Bun 1.07 confirme que le K.-O. est une donnée de scoring offensif et que le choix Post-KO possède un barème séparé ; il ne documente pas le cycle d'exécution complet après un K.-O. en cours de tour. Le Battle Planner communautaire saute la seconde action lorsque son acteur est K.-O., ne transfère pas ce créneau au remplaçant, puis effectue le remplacement, crée un nouveau nœud et réinitialise les sélections. Showdown Gen 9 confirme une distinction mécanique analogue entre acteur K.-O. (action ignorée), actions restantes (conservées et ordre mis à jour selon les règles moteur) et requête de remplacement.

Pour Sunset Arise, le contrat robuste est : invalider l'action du Pokémon K.-O., préserver les actions valides des autres acteurs, laisser le moteur vérifier l'ordre et les cibles, traiter le remplacement comme une phase distincte, puis effectuer une nouvelle décision sur l'état post-remplacement. La politique Run & Bun correspondante reste à établir par preuve runtime.

**Statuts :** Run & Bun = SOURCE_VERIFIED sur bonus K.-O. et barème Post-KO, UNKNOWN sur l'ordonnancement runtime ; Battle Planner = SECONDARY_IMPLEMENTATION, skip explicite de la seconde action et remplacement différé ; Showdown = GEN9_REFERENCE_IMPLEMENTATION, lecture statique ; runtime Sunset Arise = NON TESTÉ. Aucun test, build, benchmark ou runtime exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts.


## 11.69. Tranche 37 — effets déclenchés par un K.-O. : boosts, Soul-Heart et Destiny Bond

**Question :** les effets déclenchés par le K.-O. modifient-ils le score tactique, l'état des combattants ou la file d'actions ? Sont-ils résolus avant l'action suivante ? Un effet de K.-O. peut-il provoquer un K.-O. en chaîne ?

### A. Run & Bun 1.07 — bonus de scoring et limite documentaire

La table des handlers offensifs déjà transcrite en §11.9 nomme explicitement Moxie, Beast Boost, Chilling Neigh et Grim Neigh : lorsqu'un mouvement candidat met K.-O. la cible et que le lanceur possède l'un de ces talents, le guide ajoute **+1** au bonus générique de K.-O. Il s'agit d'une composante additive du score du mouvement, non d'une preuve que l'IA simule le boost qui sera effectivement gagné après le K.-O.

Le guide documente aussi une branche de scoring distincte pour Destiny Bond (§4, RB-COV-NO-15), conditionnée par la vitesse et la menace de K.-O. En revanche, les sources Run & Bun contrôlées ne détaillent pas le traitement runtime de l'événement de K.-O. pour Moxie/Beast Boost/Chilling Neigh/Grim Neigh, ne mentionnent pas Soul-Heart dans cette branche, et ne décrivent pas les chaînes de K.-O. via Destiny Bond. Elles ne permettent donc pas d'affirmer si les boosts sont appliqués avant une action restante, s'ils changent l'ordre effectif, ou si le scorer réévalue une action déjà choisie.

**Statut Run & Bun : SOURCE_VERIFIED** pour le +1 de scoring des quatre talents cités et pour la branche de score Destiny Bond ; **SOURCE SILENT / UNKNOWN** pour l'orchestration runtime des effets post-K.-O., Soul-Heart et les enchaînements.

### B. Battle Planner communautaire — bonus anticipé dans le score, pas de simulation d'état post-K.-O.

Dépôt secondaire SynchEleven/rnb-calc-ultimate, commit épinglé `830b4c1f807299f25f7d8d88ed6f393e099e236e`, fichier `calc/src/ai.ts` :

- `scoreAIMoves` ajoute +1 au score de tout mouvement offensif qui atteint le seuil de K.-O. si le lanceur possède Moxie, Beast Boost, Chilling Neigh ou Grim Neigh. Le helper `getAISeesKill` décale également les seuils de score considérés comme K.-O. pour ces quatre talents.
- Cette valorisation est une anticipation statique du bénéfice du talent dans le score courant. Le chemin de génération de distribution conserve des scores de mouvement et probabilités ; l'audit ne montre pas qu'il applique réellement le boost au clone du lanceur puis recalcule les dégâts des autres mouvements ou des actions restantes.
- Aucun traitement Soul-Heart n'a été trouvé dans les occurrences pertinentes du scorer audité. Destiny Bond possède un handler de score dédié, mais cela ne simule pas la résolution de l'effet moteur ni un K.-O. mutuel.
- Le simulateur reste une implémentation communautaire secondaire, mono-actif dans le chemin étudié ; il ne constitue pas une preuve du runtime Run & Bun.

**Statut : SECONDARY_IMPLEMENTATION** pour le bonus +1 anticipé ; **NON DÉMONTRÉ** pour une projection du boost post-K.-O., un recalcul tactique en cours de file, Soul-Heart ou les chaînes Destiny Bond.

### C. Pokémon Showdown Gen 9 — résolution effective des effets

Révision épinglée : `afbe26a9c78cc285ce394a07bd4b69607ef8b91b`.

- `Pokemon.faint()` met les PV à zéro et place le Pokémon dans `faintQueue`; le drapeau final `fainted` est traité par la résolution différée. Après la résolution du mouvement, le chemin `useMove`/actions traite les événements liés aux K.-O. puis appelle `resolveFaints()` avant la poursuite normale de la file.
- Moxie, Beast Boost, Chilling Neigh et Grim Neigh utilisent `onSourceAfterFaint` : si le K.-O. provient d'un mouvement, le Pokémon source reçoit respectivement +1 Attaque, +1 dans sa meilleure statistique, +1 Attaque ou +1 Attaque Spéciale. Beast Boost détermine sa statistique via `getBestStat` au moment du déclenchement.
- Soul-Heart utilise `onAnyFaint` et accorde +1 Attaque Spéciale à son porteur lors d'un événement de K.-O. C'est une réaction à un K.-O. quelconque, pas uniquement au K.-O. infligé par son propre mouvement.
- Destiny Bond est un effet volatile avec un handler `onFaint`. Dans le cas documenté où le porteur est mis K.-O. par un mouvement adverse admissible, et où la source adverse est encore vivante, le handler met aussi cette source K.-O. ; certaines exceptions sont vérifiées (notamment attaque différée et Dynamax). Cela peut créer un second événement de K.-O. et donc d'autres réactions déclenchées par K.-O.
- Ces boosts et K.-O. secondaires modifient l'état de combat autoritatif avant la reprise normale des actions suivantes. Les actions restantes peuvent être réordonnées par les règles mécaniques de vitesse déjà étudiées en §11.68. Cela ne signifie pas que l'IA stratégique recalcule automatiquement ses scores ou choisit de nouveaux mouvements.

**Limite :** référence d'implémentation Gen 9 indépendante ; elle décrit la mécanique et le séquencement Showdown, pas le runtime Run & Bun.

### D. Tableau de conclusions

| Question | État de preuve | Conclusion |
|---|---|---|
| Le guide Run & Bun ajoute-t-il un bonus pour les talents après K.-O. ? | SOURCE_VERIFIED | Oui : +1 pour Moxie, Beast Boost, Chilling Neigh et Grim Neigh dans la branche documentée. |
| Le Battle Planner projette-t-il le boost dans les dégâts suivants ? | NON DÉMONTRÉ | Il ajoute +1 au score courant ; aucune projection d'état post-K.-O. n'est établie dans le chemin audité. |
| Showdown applique-t-il les boosts avant la suite normale de la file ? | GEN9_REFERENCE_IMPLEMENTATION | Oui, via les événements de K.-O. résolus après le mouvement ; ce n'est pas un rescoring IA. |
| Soul-Heart réagit-il à un K.-O. quelconque ? | GEN9_REFERENCE_IMPLEMENTATION | Oui, +1 Attaque Spéciale à son porteur sur AnyFaint. Run & Bun reste silencieux dans les sources contrôlées. |
| Destiny Bond peut-il provoquer un K.-O. en chaîne ? | GEN9_REFERENCE_IMPLEMENTATION | Oui, le porteur peut entraîner le K.-O. de l'attaquant adverse sous conditions ; les événements résultants sont résolus par le moteur. |
| Les effets déclenchés imposent-ils une nouvelle décision IA ? | UNKNOWN / NON DÉMONTRÉ | Une mise à jour d'état ou de vitesse moteur n'est pas une nouvelle sélection stratégique. |

### E. Contrat de conception à préserver pour Sunset Arise

1. Résoudre les événements post-K.-O. et les chaînes d'événements jusqu'à stabilisation de l'état avant de reprendre la file normale, conformément au moteur retenu.
2. Distinguer **bonus prédictif de scoring** (+1 documenté Run & Bun), **effet réel du talent** (boost effectif) et **recalcul tactique** (nouveau choix IA). Aucun de ces trois éléments ne doit être déduit automatiquement des deux autres.
3. Appliquer la statistique réellement déterminée par le talent : meilleure statistique pour Beast Boost, pas un boost générique arbitraire ; préserver plafonds, capacités de blocage/inversion et règles moteur.
4. Traiter Soul-Heart comme une réaction à l'événement K.-O. si le talent est retenu dans le contenu, sans lui attribuer le +1 de score Run & Bun réservé aux quatre talents nommés.
5. Traiter Destiny Bond comme un effet de résolution moteur pouvant provoquer un K.-O. secondaire ; réévaluer les acteurs et actions invalidés, mais ne pas attribuer automatiquement une nouvelle action à un remplaçant.
6. Après les boosts/K.-O. en chaîne, distinguer mise à jour mécanique de l'ordre restant et décision stratégique nouvelle. Toute politique de rescoring doit être explicite et traçable.
7. Journaliser la chaîne : K.-O. initial, source/effet, réactions déclenchées, boosts appliqués/refusés, K.-O. secondaires, acteurs/actions invalidés, ordre final et éventuelle nouvelle phase de décision.

### F. Probes runtime à conserver

1. K.-O. par mouvement avec Moxie/Chilling Neigh/Grim Neigh : vérifier le boost réel, ses plafonds et le moment où il est appliqué.
2. Beast Boost avec plusieurs statistiques candidates proches : vérifier la statistique sélectionnée et les tie-breaks.
3. Soul-Heart lorsque le K.-O. concerne un adversaire, un allié ou le porteur lui-même ; vérifier les événements réellement couverts.
4. Destiny Bond : K.-O. direct par mouvement, attaque différée, source déjà K.-O., allié comme source, Dynamax si applicable, et état du volatile après tentative.
5. Destiny Bond + Moxie/Beast Boost/Soul-Heart : vérifier la chaîne et l'ordre des événements pour les deux K.-O.
6. K.-O. avec action d'un autre acteur déjà en file : vérifier boosts, changement de vitesse, tri de la file et validité de l'action restante.
7. Vérifier séparément si l'IA Run & Bun recalcule les scores après le boost ou conserve les décisions déjà soumises.
8. Tester les cas de boost bloqué, inversé, plafonné ou supprimé, sans confondre l'absence de gain effectif avec le bonus prédictif du scorer.

### G. Conclusion IA2 et limites

Les sources Run & Bun contrôlées confirment un +1 de scoring sur K.-O. pour quatre talents précis et un score Destiny Bond distinct ; elles ne prouvent pas le séquencement runtime des boosts, Soul-Heart ou des chaînes Destiny Bond. Le Battle Planner reproduit le +1 comme anticipation dans le score, sans preuve d'une simulation du boost réel dans l'état tactique suivant. Showdown Gen 9 montre que les capacités post-K.-O. peuvent modifier l'état avant la reprise de la file et que Destiny Bond peut provoquer un K.-O. secondaire ; ce traitement moteur n'implique pas de rescoring IA automatique.

Pour Sunset Arise, résoudre d'abord les effets de K.-O. et leurs chaînes, puis valider la file restante ; n'effectuer une nouvelle décision IA que selon une règle explicite. Le comportement exact Run & Bun reste à établir par preuve runtime.

**Statuts :** Run & Bun = SOURCE_VERIFIED sur le bonus +1 de quatre talents et le scoring Destiny Bond, UNKNOWN sur la résolution runtime ; Battle Planner = SECONDARY_IMPLEMENTATION, bonus prédictif +1 sans projection post-K.-O. démontrée ; Showdown = GEN9_REFERENCE_IMPLEMENTATION, lecture statique ; runtime Sunset Arise = NON TESTÉ. Aucun test, build, benchmark ou runtime exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts.


## 11.70. Tranche 38 — K.-O. indirects, dégâts de contact et représailles

**Question :** comment traiter les K.-O. provoqués par une réaction au contact, une représaille après K.-O., un objet défensif, le recul ou des dégâts secondaires ? Le score du mouvement initial tient-il compte du risque de K.-O. de son propre lanceur ?

### A. Run & Bun 1.07 — preuve disponible et limites

Les sections du guide déjà transcrites établissent des branches de scoring pour les attaques, les K.-O., les mouvements sacrificiels et Destiny Bond. Dans les sources Run & Bun contrôlées pour cette tranche, aucune formule vérifiée ne décrit explicitement Aftermath, Innards Out, Rough Skin, Iron Barbs, Rocky Helmet, ou l'agrégation générique des dégâts de contact/recul dans le score d'une attaque.

Il faut donc distinguer deux questions non résolues : (1) le scorer estime-t-il les dégâts indirects probables/garantis subis par son propre lanceur avant de choisir une attaque de contact ? (2) une fois ces dégâts réellement appliqués et un K.-O. éventuel survenu, comment le runtime résout-il les événements et poursuit-il les actions restantes ? Le silence du guide ne permet pas de répondre non à la première ni de supposer un ordre à la seconde.

**Statut Run & Bun : SOURCE SILENT / UNKNOWN** pour les modificateurs de score dus aux représailles/contact et pour le séquencement runtime des K.-O. indirects.

### B. Battle Planner communautaire — couverture partielle du risque indirect

Dépôt secondaire SynchEleven/rnb-calc-ultimate, commit épinglé `830b4c1f807299f25f7d8d88ed6f393e099e236e` :

- Le scorer `calc/src/ai.ts` possède une branche de K.-O. qui valorise certains talents offensifs, mais l'audit de ce chemin ne montre pas d'intégration générale des dégâts Aftermath/Innards Out, Rough Skin/Iron Barbs ou Rocky Helmet dans le score des couples mouvement-cible.
- Les données du calculateur référencent plusieurs talents/objets (notamment Aftermath, Innards Out, Rough Skin, Iron Barbs et Rocky Helmet). Leur présence dans les données ou dans une liste de contenu n'est pas la preuve que le chemin de décision IA simule leurs représailles.
- Le moteur de calcul de dégâts et les descriptions peuvent traiter certains dégâts/reculs ou propriétés de contact ; cela ne démontre pas une résolution événementielle complète de ces représailles, leur attribution de K.-O. ou une mise à jour de la file d'actions.
- Le dépôt reste une référence secondaire, pas l'oracle Run & Bun.

**Statut : SECONDARY_IMPLEMENTATION / PARTIAL** pour la présence de données et de métadonnées de contact ; **NON DÉMONTRÉ** pour un modèle stratégique complet des dégâts indirects et leurs conséquences sur la file.

### C. Pokémon Showdown Gen 9 — représailles, contact et séquencement

Révision épinglée : `afbe26a9c78cc285ce394a07bd4b69607ef8b91b`.

- **Aftermath** : handler `onDamagingHit` prioritaire ; si le porteur vient d'être mis K.-O. et que le mouvement fait contact, il inflige au lanceur des dégâts égaux à 1/4 de ses PV max de base. Ce dommage peut à son tour mettre le lanceur K.-O.
- **Innards Out** : si le porteur est mis K.-O. par l'attaque, il renvoie au lanceur des dégâts fondés sur les dégâts reçus, avec traitement spécifique du total pour les mouvements multi-cibles. Le dommage renvoyé peut provoquer un K.-O. secondaire.
- **Rough Skin / Iron Barbs** : sur mouvement de contact, infligent chacun 1/8 des PV max de base du lanceur ; la condition n'exige pas que le porteur soit K.-O.
- **Rocky Helmet** : sur contact, inflige 1/6 des PV max de base du lanceur ; la condition n'exige pas le K.-O. du porteur.
- **Static, Flame Body, Poison Point et Effect Spore** : autres réactions au contact qui peuvent modifier le statut du lanceur et donc sa capacité à exécuter les actions suivantes, sans être en elles-mêmes des dégâts de K.-O. immédiats. Gooey/Tangling Hair et Perish Body modifient également l'état tactique après contact.
- Le pipeline de résolution distingue les événements `onDamagingHit`, le traitement des effets secondaires et les dégâts de recul ; les K.-O. sont mis en file puis résolus. Un K.-O. secondaire dû à une représaille ne doit pas être confondu avec le K.-O. direct de la cible par l'attaque initiale.
- Le contrôle de l'acteur au moment d'exécuter une action restante et la mise à jour mécanique de l'ordre restent des responsabilités du moteur. La survenue d'un K.-O. indirect ne signifie pas que l'IA recalcule automatiquement les choix stratégiques des autres acteurs.

**Limite :** référence d'implémentation Gen 9 indépendante ; elle ne démontre ni les règles Run & Bun ni la prise en compte de ces dommages par son scorer.

### D. Tableau de conclusions

| Question | État de preuve | Conclusion |
|---|---|---|
| Run & Bun pénalise-t-il les attaques de contact contre Aftermath/Rough Skin/Rocky Helmet ? | UNKNOWN | Aucun barème explicite vérifié dans les sources contrôlées. |
| Aftermath peut-il mettre K.-O. l'attaquant après le K.-O. du porteur ? | GEN9_REFERENCE_IMPLEMENTATION | Oui, si contact et dégâts de représaille suffisants. |
| Innards Out peut-il provoquer un K.-O. secondaire ? | GEN9_REFERENCE_IMPLEMENTATION | Oui, dégâts renvoyés au lanceur après le K.-O. du porteur. |
| Rough Skin, Iron Barbs et Rocky Helmet exigent-ils le K.-O. du défenseur ? | GEN9_REFERENCE_IMPLEMENTATION | Non : la condition est le contact. |
| Les statuts/baisses déclenchés au contact peuvent-ils invalider ou modifier l'action suivante ? | GEN9_REFERENCE_IMPLEMENTATION | Ils modifient l'état ; la légalité de l'action suivante doit être vérifiée au moment prévu par le moteur. |
| Le Battle Planner modélise-t-il complètement ces réactions dans le score IA ? | NON DÉMONTRÉ | Présence de données ≠ simulation du risque et du K.-O. indirect dans le scorer. |

### E. Contrat de conception à préserver pour Sunset Arise

1. Distinguer dégâts directs sur la cible, dégâts de contact au lanceur, représailles conditionnées par le K.-O. du défenseur, dégâts de recul/crash et dégâts résiduels de fin de tour.
2. Le scorer peut estimer le risque indirect uniquement à partir d'informations légalement connues et d'effets effectivement présents ; ne pas pénaliser un contact sur une capacité/objet caché non révélé dans un profil qui n'autorise pas cette connaissance.
3. Séparer estimation pré-action (risque attendu ou distribution de dégâts indirects) et résolution autoritative post-action (dégâts réels, K.-O., effets secondaires, source/attribution).
4. Après représaille, résoudre les K.-O. en chaîne et leurs événements avant de reprendre la file ; invalider toute action dont l'acteur est K.-O. et conserver les autres actions valides sous réserve de leur légalité actualisée.
5. Une capacité de représaille qui ne nécessite pas le K.-O. du porteur (Rough Skin, Iron Barbs, Rocky Helmet) doit rester distincte d'Aftermath/Innards Out qui exigent un porteur K.-O. dans les handlers étudiés.
6. Journaliser la cause précise du dommage et le déclencheur : contact, cible K.-O., dégâts renvoyés, recul, statut ou effet résiduel ; ne pas attribuer un K.-O. indirect au mouvement comme s'il s'agissait du K.-O. direct de la cible.
7. Ne pas lancer de rescoring global automatique à chaque réaction. Définir séparément si une politique choisit de réévaluer les acteurs encore capables d'agir après stabilisation de l'état.

### F. Probes runtime à conserver

1. Attaque de contact qui met K.-O. un porteur Aftermath : dégâts renvoyés, K.-O. éventuel du lanceur et ordre des événements.
2. Attaque qui met K.-O. un porteur Innards Out : dégâts renvoyés en mono-cible et en spread/multi-cibles.
3. Attaque de contact contre Rough Skin, Iron Barbs et Rocky Helmet sans K.-O. du défenseur ; puis avec K.-O. du défenseur si les règles permettent le cumul.
4. Cumul de plusieurs représailles de contact et interaction avec immunité/protection/effets qui empêchent ou réduisent le dommage.
5. Représaille qui met K.-O. le lanceur alors qu'une autre action de ce même acteur est en file ; vérifier invalidation.
6. Représaille qui met K.-O. un autre acteur ou déclenche Destiny Bond/une capacité post-K.-O. ; vérifier la chaîne complète.
7. Recul (Struggle, attaque à recul, Mind Blown/Chloroblast) et crash : attribution, timing et conséquences distincts des représailles du défenseur.
8. Static/Flame Body/Poison Point/Effect Spore/Gooey/Perish Body : statut ou baisse appliqué avant la prochaine action, et légalité effective de cette action.
9. Vérifier si l'IA Run & Bun anticipe le risque de contact à partir des informations visibles, ou si ce facteur n'intervient qu'au runtime.

### G. Conclusion IA2 et limites

Aucune formule Run & Bun contrôlée ne confirme que le score des attaques intègre les représailles de contact ou les K.-O. indirects ; ce point reste UNKNOWN. Le Battle Planner secondaire contient des données de capacités/objets et des métadonnées de contact, mais l'audit n'établit pas une simulation événementielle de ces dommages dans le scorer. Showdown Gen 9 démontre des chemins distincts : Aftermath et Innards Out peuvent infliger des dégâts après le K.-O. du défenseur, tandis que Rough Skin, Iron Barbs et Rocky Helmet réagissent au contact même si le défenseur survit ; d'autres capacités appliquent statut ou baisse.

Pour Sunset Arise, calculer séparément le risque connu avant l'action, résoudre les dégâts et représailles réels après l'impact, stabiliser les K.-O. en chaîne, puis vérifier les acteurs et actions restantes. L'implémentation Run & Bun et la politique de rescoring restent à établir par preuve runtime.

**Statuts :** Run & Bun = SOURCE SILENT / UNKNOWN sur le scoring et le séquencement des représailles ; Battle Planner = SECONDARY_IMPLEMENTATION / PARTIAL, présence de données sans simulation stratégique complète démontrée ; Showdown = GEN9_REFERENCE_IMPLEMENTATION, lecture statique ; runtime Sunset Arise = NON TESTÉ. Aucun test, build, benchmark ou runtime exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts.


## 11.71. Tranche 39 — dégâts résiduels et K.-O. de fin de tour

**Question :** quels effets persistants infligent des dégâts ou rendent des PV à la fin du tour, dans quel ordre sont-ils résolus, comment les K.-O. intermédiaires affectent-ils les effets suivants et les décisions du tour suivant ?

### A. Run & Bun 1.07 — ce qui est documenté et ce qui reste inconnu

- La matrice §11.44 transcrit déjà une preuve utile côté **scoring** : le filtre Protect / King's Shield tient compte de plusieurs effets persistants ou différés (poison, brûlure, malédiction, attraction, Perish Song, Vampigraine/Leech Seed et Yawn), avec pénalité si l'IA en souffre et refus de protéger si les dégâts résiduels après l'action provoqueraient son K.-O. Cela prouve que le guide fait intervenir le risque résiduel dans certaines décisions défensives.
- Cette règle de scoring ne donne toutefois ni le détail du moteur de dégâts de fin de tour, ni la séquence complète entre poison, météo, capacités, objets, Vampigraine, malédiction, piégeage, Perish Song et soins.
- Les sources primaires contrôlées ne permettent pas de vérifier les formules runtime, les arrondis, les immunités exactes, les cumuls, l'ordre des déclenchements, le moment de résolution des K.-O. ni le traitement d'un remplaçant. La présence d'un effet dans le filtre Protect n'est pas la preuve d'une simulation complète dans le scorer.
- **Statut Run & Bun : SOURCE_VERIFIED** pour la prise en compte de certains résiduels dans le scoring de Protect ; **SOURCE SILENT / UNKNOWN** pour le pipeline runtime complet et les règles détaillées de fin de tour.

### B. Battle Planner communautaire — pipeline codé et lacunes explicites

Dépôt secondaire SynchEleven/rnb-calc-ultimate, commit épinglé 830b4c1f807299f25f7d8d88ed6f393e099e236e, fichier src/js/battle_planner_logic.js (applyEndOfTurnEffects) :

- Le helper applique dans un ordre séquentiel codé : statuts (poison, poison grave, brûlure ; Poison Heal), dégâts météo (tempête de sable/grêle), interactions météo/capacités (Rain Dish, Dry Skin, Ice Body), Leftovers / Black Sludge, baies de soin, Flame Orb / Toxic Orb, effets volatils (Leech Seed, Curse, Aqua Ring, Ingrain), soin Grassy Terrain, puis décrément des durées météo/écrans/Trick Room.
- Les statuts et dégâts météo utilisent Magic Guard dans les branches correspondantes ; les immunités de tempête de sable/grêle reposent sur les types et une liste simplifiée de capacités. Leech Seed et Curse sont codés à 1/8 et 1/4 des PV max ; Leech Seed transfère les dégâts à l'actif opposé si celui-ci peut récupérer des PV.
- La fonction ignore les Pokémon déjà à 0 PV au début de chaque sous-étape, et pose hasFainted lorsque certaines pertes de PV atteignent zéro. Mais les effets sont traités par grands blocs fixes, non par un ordonnanceur événementiel générique ; l'implémentation ne prouve pas la fidélité à l'ordre moteur.
- Le README du même commit classe explicitement Leech Seed, Curse, Grassy Terrain, Rain Dish / Ice Body, Dry Skin, Poison Heal, Wish, Aqua Ring, Ingrain et la distinction Snow/Hail parmi les effets de fin de tour manquants du Battle Planner. Cette déclaration de lacunes coexiste avec le helper ci-dessus : la présence d'un chemin partiel ou d'un test isolé ne signifie pas que l'ensemble du Battle Planner est complet ou cohérent.
- Le README indique aussi que seuls Leftovers, Black Sludge, Sitrus Berry et Oran Berry ont des effets de fin de tour parmi les objets, et liste Flame Orb / Toxic Orb et les autres objets passifs comme manquants ; cela contredit le chemin partiel Flame Orb/Toxic Orb du helper. Enregistrer cette divergence interne plutôt que choisir arbitrairement l'un des deux.
- Les tests statiques couvrent quelques cas météo / immunités, mais aucun test n'a été exécuté dans cette tranche. La lecture du code ne démontre pas que ce helper est appelé par chaque chemin de combat, ni qu'il commande la décision IA Run & Bun.

**Statut : SECONDARY_IMPLEMENTATION / PARTIAL / INTERNAL_DOC_CODE_CONFLICT.** Le calculateur secondaire n'est pas un oracle Run & Bun.

### C. Pokémon Showdown Gen 9 — référence indépendante du pipeline résiduel

Révision épinglée : afbe26a9c78cc285ce394a07bd4b69607ef8b91b, principalement sim/battle.ts, data/conditions.ts et data/moves.ts.

- L'action de fin de tour appelle fieldEvent('Residual'). Les handlers résiduels du terrain, des côtés, des Pokémon et des effets sont rassemblés puis triés selon les métadonnées d'événement (priorité, ordre, sous-ordre et vitesse / tie-break moteur). Après chaque handler exécuté, resolveFaints() est appelé : les K.-O. intermédiaires sont donc stabilisés avant de poursuivre les handlers restants. Un handler lié à un Pokémon déjà K.-O. est ignoré, sauf cas de condition de slot.
- Ordres observés dans les handlers Gen 9 épinglés : météo de terrain 1 ; Grassy Terrain 5 (sous-ordre 2) ; Leech Seed 8 ; poison et Toxic 9 ; brûlure 10 ; Curse 12 ; piégeage partiel 13 ; Perish Song 24. Ces valeurs ordonnent des familles de handlers, pas une liste universelle exhaustive : les priorités et sous-ordres peuvent départager des effets supplémentaires.
- Formules observées : poison 1/8 PV max ; brûlure 1/16 ; Toxic augmente son palier à chaque fin de tour jusqu'à 15, avec base 1/16 ; Leech Seed draine 1/8 et soigne son lanceur si la cible-source existe encore et peut être soignée ; Curse (branche Ghost) inflige 1/4 ; piégeage partiel utilise 1/8, ou 1/6 avec Binding Band.
- Sandstorm inflige 1/16 aux Pokémon non immunisés ; Hail inflige 1/16 selon les règles Gen 9 de cette révision. Les types et capacités peuvent immuniser ; Magic Guard et d'autres protections d'effets indirects interviennent via les événements d'immunité. Snow (neige) n'est pas Hail : elle n'applique pas ces dégâts résiduels.
- Grassy Terrain soigne 1/16 les Pokémon au sol non semi-invulnérables. Perish Song décrémente son compteur résiduel et, à expiration, appelle le K.-O. via faint(). Les effets persistants ne se réduisent donc pas aux dégâts : soins, compteurs, expirations et K.-O. différés font partie du pipeline.
- Le moteur vérifie l'état K.-O. après chaque handler, puis poursuit les effets restants encore valides. Le remplacement est traité par les mécanismes de faint / switch du moteur ; ce pipeline ne signifie pas que l'IA recalcule automatiquement ses scores au milieu de la séquence résiduelle ou après chaque K.-O.

**Limite :** cette révision est une référence d'implémentation Gen 9 indépendante, non une preuve des règles Run & Bun ou du runtime Sunset Arise.

### D. Comparaison et conséquences pour Sunset Arise

| Question | Run & Bun 1.07 | Battle Planner secondaire | Showdown Gen 9 |
|---|---|---|---|
| Scoring sensible au risque résiduel | Partiel : branche Protect | Partiel / non démontré comme politique générale | Hors périmètre du moteur |
| Poison / Toxic / brûlure | Formule runtime UNKNOWN | Codés partiellement | Handlers dédiés et ordonnés |
| Météo et immunités | Runtime UNKNOWN | Modèle simplifié | Handlers Gen 9 |
| Leech Seed / Curse | Mention dans filtre Protect ; résolution UNKNOWN | Code partiel, README signale lacunes | Handlers dédiés |
| Perish Song / compteurs | Mention de scoring ; runtime UNKNOWN | Pas de résolution démontrée dans le helper | Expiration déclenche faint |
| K.-O. après chaque effet | UNKNOWN | Pas de scheduler événementiel générique démontré | resolveFaints() après chaque handler |
| Rescoring IA automatique | UNKNOWN | Aucun lien général démontré | Non impliqué par le moteur |

Contrat de conception à conserver :

1. Définir un ordonnanceur résiduel explicite ; ne pas coder un ordre implicite en blocs fixes non documentés.
2. Chaque effet doit déclarer sa cible, sa source, sa condition d'application, son ordre/sous-ordre, sa formule, ses immunités et son comportement en cas de K.-O.
3. Résoudre les K.-O. et les déclencheurs associés après chaque effet selon le moteur autoritatif ; ignorer ensuite les handlers dont le porteur n'est plus valide.
4. Séparer dégâts, soins, drains/transferts, compteurs, expirations, statuts et K.-O. différés.
5. Préserver l'identité de la source pour Leech Seed, effets de piégeage et autres drains ; si la source est K.-O. ou absente, appliquer la règle propre à l'effet.
6. Calculer les décisions IA sur l'état post-résiduel stabilisé ; ne pas attribuer un rescoring à Run & Bun sans preuve runtime. Une éventuelle politique Sunset Arise doit être explicite et arbitrée.
7. Tester les cumuls et seuils : résiduel seul, cumul poison + météo + objet + Leech Seed/Curse, soin qui compense partiellement les dégâts, K.-O. à chaque position de l'ordre, Perish Song simultané, source Leech Seed K.-O. ou remplacée, et changement météo/terrain à expiration.

### E. Probes runtime à conserver

1. Poison, Toxic (stades successifs) et brûlure : formules, arrondis, immunités, Magic Guard et effets de soin.
2. Sandstorm, Hail et Snow : immunités par type/talent/objet et distinction Gen 9 entre grêle et neige.
3. Leech Seed : source vivante/K.-O./remplacée, cible K.-O., transfert de soin, Magic Guard et ordre avec autres drains.
4. Curse Ghost : dégâts, Magic Guard et cumul avec statuts/météo/soins.
5. Piégeage partiel : 1/8, Binding Band, source qui quitte le terrain ou est K.-O.
6. Grassy Terrain, Aqua Ring, Ingrain, Rain Dish, Dry Skin, Ice Body, Poison Heal, Leftovers, Black Sludge, baies et orbes.
7. Perish Song : compte à rebours, expiration, K.-O. simultanés, effets post-K.-O. et remplacement.
8. Plusieurs K.-O. résiduels dans un combat double : slots concernés, ordre des remplacements, conservation des actions et moment de reprise du tour.
9. Vérifier si Run & Bun re-sélectionne les actions après stabilisation du tour résiduel ou conserve une décision déjà soumise.

### F. Conclusion IA2 et limites

La source Run & Bun 1.07 prouve au moins que le risque résiduel est pris en compte dans certaines branches Protect, mais elle ne permet pas de reconstituer le scheduler ou les dégâts runtime de fin de tour. Le Battle Planner contient un helper partiel qui traite certains effets, tandis que son README documente explicitement des lacunes qui contredisent plusieurs de ces chemins partiels. Showdown Gen 9 fournit une référence événementielle claire : handlers ordonnés, résolution des K.-O. après chaque handler et compteurs différés tels que Perish Song.

Pour Sunset Arise, l'exigence architecturale est un pipeline résiduel explicite et traçable, suivi d'une décision IA sur l'état stabilisé selon une politique séparée. **P1.11 ne peut pas être clôturée sur cette seule analyse documentaire.**

**Statuts :** Run & Bun = SOURCE_VERIFIED sur le filtre Protect / UNKNOWN sur le runtime résiduel ; Battle Planner = SECONDARY_IMPLEMENTATION / PARTIAL / INTERNAL_DOC_CODE_CONFLICT ; Showdown = GEN9_REFERENCE_IMPLEMENTATION, lecture statique ; runtime Sunset Arise = NON TESTÉ. Aucun test, build, benchmark ou runtime exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts.


## 11.72. Tranche 40 — K.-O. résiduels multiples et remplacements en combat double

**Question :** lorsqu'un ou plusieurs Pokémon actifs sont mis K.-O. par les effets résiduels, comment le moteur identifie-t-il les emplacements à remplacer, demande-t-il plusieurs remplacements, les résout-il avant la reprise du combat et conserve-t-il le reste de la boucle ?

### A. Run & Bun 1.07 — scoring résiduel et orchestration des remplacements

- La preuve Run & Bun déjà transcrite en §11.44 et approfondie en §11.71 montre que certains choix défensifs (Protect / King's Shield) tiennent compte du risque de K.-O. provoqué par des effets persistants, notamment poison, brûlure, malédiction, Perish Song et Leech Seed.
- Cette preuve porte sur une branche de scoring. Elle ne décrit pas l'ordonnancement des effets résiduels, le traitement de deux K.-O. dans des slots distincts, les remplacements simultanés des deux camps, ni l'ordre d'entrée des nouveaux Pokémon.
- Les sources primaires Run & Bun 1.07 contrôlées ne permettent pas de confirmer si un combat double peut déclencher plusieurs remplacements dans une même phase résiduelle, si les choix de remplaçants sont évalués ensemble ou séquentiellement, ni si le premier entrant modifie l'évaluation du second.
- **Statut Run & Bun : SOURCE_VERIFIED** pour l'anticipation de certains risques résiduels dans le scoring Protect ; **SOURCE SILENT / UNKNOWN** pour la procédure de remplacement multiple et la reprise de tour en doubles.

### B. Battle Planner communautaire — limite structurelle mono-actif

Dépôt secondaire SynchEleven/rnb-calc-ultimate, commit épinglé 830b4c1f807299f25f7d8d88ed6f393e099e236e :

- applyEndOfTurnEffects(state, gen) itère uniquement sur p1 et p2, et ne lit que state[side].active. Il n'existe pas de boucle de slots actifs alliés/adverses dans ce helper.
- Après les effets, continueTurnAfterActions lit deux booléens seulement (p1FaintedAfterEOT, p2FaintedAfterEOT), puis calcule needsP1Replacement et needsP2Replacement. Le flux n'identifie donc qu'un remplacement par camp.
- completeTurn applique le remplacement P1, puis P2, avec performSwitch ; il crée ensuite un nouveau nœud et remet les choix d'action à null pour la décision suivante. Ce n'est pas une orchestration de plusieurs slots simultanément.
- Le tour UI conserve les deux actions déjà sélectionnées, applique les effets de fin de tour après leur résolution, puis collecte les remplacements. Le modèle est mono-actif : il ne peut pas prouver l'ordre des remplacements ou la coordination d'un double K.-O. dans un vrai combat double.
- Le helper est exposé par le wrapper UI et appelé dans continueTurnAfterActions. Les tests de logique contiennent des cas unitaires et scénarios de fin de tour, mais ils n'établissent pas un comportement multi-slot doubles. Le rapport de couverture épinglé affiche FNDA:0 pour applyEndOfTurnEffects ; cette donnée est à distinguer de la présence de tests source et ne prouve pas à elle seule leur exécution dans cette tranche.
- Le README du même commit indique explicitement que le support doubles IA comporte de nombreux TODO et que le Battle Planner ne gère pas plusieurs effets de fin de tour importants. Ce dépôt est un modèle secondaire partiel, pas une preuve Run & Bun.

**Statut : SECONDARY_IMPLEMENTATION / MONO_ACTIVE / NOT_A_DOUBLES_ORACLE.**

### C. Pokémon Showdown Gen 9 — slots, faint queue et reprise de la boucle

Révision indépendante épinglée : afbe26a9c78cc285ce394a07bd4b69607ef8b91b, notamment sim/battle.ts, sim/side.ts et sim/pokemon.ts.

- La boucle insère une action residual à la fin de la file du tour. Cette action appelle fieldEvent('Residual'), qui collecte les handlers résiduels et les ordonne par leurs métadonnées d'événement.
- Après chaque handler résiduel, le moteur appelle resolveFaints(). Pokemon.faint() place le Pokémon dans faintQueue, met ses PV à zéro et marque faintQueued ; la résolution de la file exécute les événements de K.-O., finalise l'état fainted et vérifie la fin du combat. Les K.-O. sont donc traités au fil des handlers, pas seulement comme un booléen final.
- Après l'action résiduelle, runAction inspecte les flags de switch des Pokémon actifs. checkFainted() parcourt les slots actifs de chaque camp et pose switchFlag sur chaque Pokémon K.-O. si le camp peut encore remplacer.
- En doubles, la requête de switch est un tableau forceSwitch : une valeur booléenne par emplacement actif. Deux slots K.-O. du même camp peuvent donc être signalés dans la même requête. Les deux camps peuvent également nécessiter un remplacement.
- makeRequest('switch') suspend la boucle. Lorsque les choix requis sont reçus, commitChoices() insère les actions de remplacement avant les actions encore en attente, puis rappelle turnLoop(). Le tour n'est donc pas implicitement terminé au moment où un remplacement est demandé.
- La boucle n'insère beforeTurn et residual que lorsque midTurn est faux. À la reprise après la requête de switch, midTurn reste vrai : le moteur reprend la file conservée au lieu de recommencer le tour et de rejouer les résiduels.
- Une fois la file épuisée, endTurn() clôt le tour et midTurn repasse à faux. Effets résiduels, résolution des K.-O., requête de remplacement, effets d'entrée et clôture du tour sont des étapes séparées.
- Cette mécanique décrit Showdown Gen 9. Elle ne prouve ni que Run & Bun utilise la même architecture, ni que son IA rescrore automatiquement ses actions après les remplacements.

**Limite :** référence indépendante du moteur Gen 9, pas oracle Run & Bun et pas spécification runtime de Sunset Arise.

### D. Comparaison

| Question | Run & Bun 1.07 | Battle Planner secondaire | Showdown Gen 9 |
|---|---|---|---|
| Risque de K.-O. résiduel pris en compte | Oui, branche Protect | Résolution partielle | Moteur, pas politique IA |
| Plusieurs slots actifs par camp | Combat double documenté, orchestration UNKNOWN | Non, un actif par camp | Oui |
| Deux K.-O. résiduels sur le même camp | UNKNOWN | Non représentés | Plusieurs entrées dans forceSwitch[] |
| K.-O. résiduels sur les deux camps | UNKNOWN | Deux booléens mono-actifs | Requêtes de switch pour chaque camp |
| Résolution des K.-O. au cours du pipeline | UNKNOWN | Flags PV/hasFainted | Faint queue et resolveFaints() après chaque handler |
| Suspension puis reprise du tour | UNKNOWN | Remplacement puis nouveau nœud | Requête switch, reprise turnLoop() avec file restante |
| Rescoring IA après remplacement | UNKNOWN | Nouvelle sélection au nœud suivant, mono-actif | Non impliqué par le moteur |

### E. Contrat de conception pour Sunset Arise

1. Représenter les actifs par camp et par slot, et non par un unique active par équipe.
2. Après chaque handler résiduel, résoudre les K.-O. et leurs déclencheurs selon le moteur autoritatif ; conserver une liste ordonnée des slots devenus invalides.
3. Calculer un masque de remplacement par camp (forceSwitch[slot] ou structure équivalente), afin de représenter zéro, un ou plusieurs slots à remplacer.
4. Distinguer le remplacement multiple d'un camp du remplacement simultané des deux camps. Définir si les choix sont collectés en une requête, en plusieurs requêtes ou par lots.
5. Préserver les actions valides restantes dans la file ; ne pas rejouer les actions exécutées, ne pas redémarrer les résiduels et ne pas transférer l'action d'un Pokémon K.-O. à son remplaçant sans règle explicite.
6. Résoudre les effets d'entrée des nouveaux Pokémon avant toute décision tactique dépendant de leur état réel. Distinguer retarget moteur, reprise mécanique de la file et nouvelle sélection IA.
7. Définir explicitement le point de clôture du tour : après tous les remplacements requis et leurs effets d'entrée, puis après épuisement de la file et des événements restants.
8. Tracer par slot : état avant résiduel, effet ayant causé le K.-O., ordre de résolution, réserve choisie, hazards/capacités d'entrée, état stabilisé et décisions suivantes.

### F. Probes et tests à conserver

1. Un seul slot K.-O. par résiduel en double.
2. Deux slots alliés K.-O. par deux handlers différents du même pipeline résiduel.
3. Deux slots adverses K.-O. dans le même pipeline.
4. Un slot K.-O. de chaque camp, simultanément ou à des positions différentes de l'ordre résiduel.
5. Un effet résiduel met K.-O. le premier actif ; vérifier que les handlers suivants visant ce slot sont ignorés, mais que les handlers valides sur les autres slots continuent.
6. Perish Song expire sur plusieurs Pokémon ; vérifier compteurs, ordre des faint events, fin de combat et nombre de réserves disponibles.
7. Leech Seed : K.-O. de la cible ou de la source avant le handler, et remplacement ultérieur ; vérifier que le soin ne cible pas par erreur un nouveau Pokémon entrant.
8. Un camp ne dispose pas d'assez de réserves pour remplacer tous ses slots K.-O. ; vérifier la requête, les slots passés et la condition de victoire.
9. Les deux camps reçoivent des demandes de remplacement ; vérifier collecte des choix, ordre des switch-ins et résolution des capacités/hazards.
10. Après remplacement, vérifier que la file restante reprend sans rejouer les actions déjà exécutées ni réexécuter le pipeline résiduel.
11. Après l'entrée, vérifier si une nouvelle décision IA est demandée et si elle concerne uniquement les slots qui doivent encore agir.
12. Vérifier l'égalité de traitement entre K.-O. direct, K.-O. par contact, K.-O. résiduel et chaîne de K.-O. indirects.

### G. Conclusion IA2 et limites

Showdown Gen 9 fournit un modèle clair de gestion multi-slot : les K.-O. sont résolus dans une faint queue après les handlers résiduels ; chaque slot K.-O. devient un indicateur de remplacement ; une requête forceSwitch[] peut couvrir plusieurs emplacements ; la boucle est suspendue puis reprise avec la file restante, sans rejouer le début du tour. Le Battle Planner secondaire ne couvre pas ce problème : son état, ses booléens et son flux de remplacement sont mono-actifs. Run & Bun 1.07 prouve la prise en compte de certains risques résiduels dans le scoring Protect, mais pas le protocole runtime de remplacements multiples en doubles.

Pour Sunset Arise, le contrat doit être multi-slot, explicite et traçable. La reprise mécanique de la file, les effets d'entrée et une éventuelle nouvelle décision IA doivent être trois étapes distinctes. **P1.11 reste ouverte : cette tranche apporte une spécification comparative, pas une validation runtime.**

**Statuts :** Run & Bun = SOURCE_VERIFIED sur filtre Protect / UNKNOWN sur orchestration multi-slot ; Battle Planner = SECONDARY_IMPLEMENTATION / MONO_ACTIVE ; Showdown = GEN9_REFERENCE_IMPLEMENTATION, lecture statique ; runtime Sunset Arise = NON TESTÉ. Aucun test, build, benchmark ou runtime exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts.


## 11.73. Tranche 41 — effets d'entrée après remplacements multiples en combat double

**Question :** après un ou plusieurs remplacements en doubles, quand les hazards sont-ils appliqués, comment sont ordonnés les effets de capacités/objets à l'entrée, quels Pokémon déjà présents sont visibles par ces effets, et l'IA choisit-elle de nouveau ses actions sur l'état ainsi modifié ?

### A. Run & Bun 1.07 — décision Post-KO versus résolution effective d'entrée

- La feuille distincte « Post-KO Switch-in AI », déjà transcrite en §11.15.2, documente le calcul d'un score pour chaque candidat de remplacement contre le Pokémon du joueur alors présent, puis le choix du score maximal et le départage par ordre d'équipe.
- Cette feuille ne décrit pas l'application effective des hazards au nouveau Pokémon, les capacités/objets déclenchés à l'entrée, l'ordre de ces déclencheurs, ni la façon dont un entrant modifie l'évaluation ou l'état d'un autre entrant.
- Le guide 1.07 documente ailleurs des interactions d'Intimidate et des effets du partenaire dans le scoring des mouvements. Cela ne prouve pas que la feuille Post-KO intègre les effets d'entrée ni qu'elle simule le runtime de ces effets.
- Les sources primaires Run & Bun contrôlées ne permettent pas de confirmer si, en doubles, les remplacements sont évalués conjointement ou successivement, si le premier entrant est déjà pris en compte pour le second, ni si les décisions d'action restantes sont rescorrées après hazards et capacités d'entrée.

**Statut Run & Bun : SOURCE_VERIFIED** pour le barème de choix Post-KO et le départage par ordre d'équipe (§11.15) ; **SOURCE SILENT / UNKNOWN** pour le pipeline runtime hazards → capacités/objets → état stabilisé, l'ordre des entrants et le rescoring après entrée.

### B. Battle Planner communautaire — application partielle et ordre P1 puis P2

Dépôt secondaire SynchEleven/rnb-calc-ultimate, commit épinglé `830b4c1f807299f25f7d8d88ed6f393e099e236e`, principalement `battle_planner_logic.js` et `battle_planner_ui.js`.

- `performSwitch(state, side, targetSlot)` synchronise les PV/statut de l'actif sortant, remet ses boosts à zéro, clone le remplaçant, initialise ses boosts et met `turnsOnField=-1`, puis appelle `applyEntryHazards`.
- Les hazards codés sont Stealth Rock (table de type simplifiée), Spikes (1/8, 1/6, 1/4), Toxic Spikes (poison/toxique et absorption Poison) et Sticky Web (-1 Vitesse). Le helper court-circuite tous les hazards si le Pokémon a Magic Guard ; il ne représente pas correctement tous les critères de terrain/groundedness et ne traite pas Heavy-Duty Boots. Ce n'est donc qu'une implémentation partielle.
- Aucun dispatcher général d'effets switch-in n'est appelé par `performSwitch` : la présence des données de talents/objets ailleurs dans le dépôt ne prouve pas que Intimidate, Trace, Download, météo, terrains ou autres capacités sont déclenchés par ce chemin.
- Dans `completeTurn`, le remplacement P1 est appliqué à `newState` avant le remplacement P2. Le second appel reçoit donc l'objet d'état déjà muté par le premier : le premier entrant est présent lorsque le second est chargé. Mais le code ne relance pas une sélection Post-KO complète entre ces deux appels et n'applique pas un dispatcher général de capacités d'entrée.
- Si P1 et P2 doivent tous deux être remplacés, l'interface recueille le choix P1 puis demande/prédit le choix P2 ; le calcul de prédiction P2 reçoit `newState` avant que `completeTurn` ait appliqué le remplacement P1. Il faut donc distinguer l'ordre de collecte/prédiction des choix (P1 puis prédiction P2 sur l'état antérieur au switch P1) de l'ordre d'application final (P1 puis P2 sur l'état partagé).
- Le modèle ne représente qu'un actif par camp ; il ne permet pas de conclure sur deux entrants alliés, deux slots vacants ou des doubles remplacements multi-slot.

**Statut : SECONDARY_IMPLEMENTATION / PARTIAL_ENTRY_HAZARDS / NO_GENERAL_SWITCH_IN_DISPATCHER / MONO_ACTIVE.** Le planner n'est ni un oracle doubles ni une preuve Run & Bun. Analyse statique ; tests non exécutés.

### C. Pokémon Showdown Gen 9 — hazards et capacités dans l'événement SwitchIn

Révision indépendante épinglée : `afbe26a9c78cc285ce394a07bd4b69607ef8b91b`, principalement `sim/battle-actions.ts`, `sim/battle-queue.ts`, `sim/battle.ts`, `data/moves.ts` et `data/abilities.ts`.

- En Gen 9, `switchIn` installe le nouveau Pokémon dans son emplacement, initialise les états d'effet et déclenche `BeforeSwitchIn`, puis insère une action `runSwitch`. L'appel direct `EntryHazard` dans `switchIn` est limité aux générations 1–4 ; en Gen 9, les hazards sont des side conditions dont les handlers `onSwitchIn` sont collectés pendant l'événement `SwitchIn`.
- Les handlers des hazards sont dans les conditions de Stealth Rock, Spikes, Toxic Spikes et Sticky Web de `data/moves.ts`. Les règles incluent notamment Heavy-Duty Boots, groundedness, types, immunités, couches et absorption des Toxic Spikes par un entrant Poison au sol. Ce traitement est distinct du choix tactique du remplaçant.
- `runSwitch` collecte les actions `runSwitch` consécutives déjà en tête de file, récupère les actifs présents, les trie par vitesse et établit `speedOrder`, puis appelle `fieldEvent('SwitchIn', switchersIn)`. Si plusieurs entrants sont dans le même lot, leurs handlers sont donc agrégés dans un événement commun ; l'ordre des handlers switch-in utilise la vitesse et la position des Pokémon.
- Le tri des événements attribue par défaut le sous-ordre 4 aux side conditions, 5 aux effets de terrain, 7 aux capacités et 8 aux objets. Les hazards (side conditions) passent donc avant les handlers d'Ability/Item lorsque ces handlers partagent le même événement, sauf priorité/sous-ordre explicitement spécialisé. Les hazards ayant égalité de vitesse/priorité/sous-ordre utilisent aussi l'ordre de création de l'effet (`effectOrder`).
- Pour les événements `SwitchIn`, les vitesses des Pokémon actifs sont préparées avant les handlers et ne sont pas recalculées entre chaque handler. Le code ajoute une fraction liée à `speedOrder` afin de départager les entrants à vitesse égale de façon stable dans l'événement.
- Pour les capacités/objets qui n'ont pas de handler `onSwitchIn` dédié, `getCallback` utilise leur `onStart` comme callback de SwitchIn. C'est notamment le chemin utilisé par Download dans les données Gen 9 ; Download compare en doubles les totaux Défense et Défense Spéciale des Pokémon adverses présents au moment de son activation. Intimidate, Trace et plusieurs capacités météorologiques sont également des effets d'entrée ; leurs conditions et priorités propres restent à respecter.
- **Ordre des remplacements ordinaires en cours de tour :** la file attribue l'ordre 103 à l'action `switch` et 101 à `runSwitch`. Comme `switchIn` insère `runSwitch` pendant le traitement du switch, ce traitement d'entrée est prioritaire sur les actions `switch` ordinaires restantes dans la file. Cela implique qu'un remplacement ordinaire peut résoudre ses effets d'entrée avant le switch ordinaire suivant. En revanche, lorsque plusieurs actions `runSwitch` sont déjà contiguës, `runSwitch` les regroupe dans un même lot. Il faut donc distinguer les remplacements ordinaires successifs d'un lot d'entrées déjà contiguës ; ne pas supposer que tous les remplacements multi-slot partagent automatiquement un seul événement SwitchIn.
- Conséquence tactique : un entrant dont les effets sont résolus avant l'arrivée du prochain remplaçant peut modifier l'état vu par les effets du prochain entrant (ex. un changement de météo persistant, ou une baisse d'Attaque appliquée aux adversaires déjà actifs). Le second entrant n'est pas rétroactivement présent pour les effets du premier événement. Si plusieurs entrants sont dans le même lot, ils sont tous présents lors de l'événement partagé et l'ordre de vitesse des handlers devient déterminant.
- Ce scheduler moteur ne prouve pas que l'IA rescrore les actions restantes. Le tri, l'application des hazards, les capacités d'entrée, le retargeting et la nouvelle sélection stratégique restent des responsabilités distinctes.

**Limite :** Showdown Gen 9 est une référence indépendante d'ordonnancement et d'effets ; ce n'est pas une preuve du comportement Run & Bun ni la spécification runtime déjà validée de Sunset Arise.

### D. Comparaison

| Question | Run & Bun 1.07 | Battle Planner secondaire | Showdown Gen 9 |
|---|---|---|---|
| Barème de sélection du remplaçant | Oui, feuille Post-KO | Oui, simplifié | Hors périmètre du moteur |
| Hazards appliqués à l'entrée | Runtime UNKNOWN | Partiels | Handlers SwitchIn Gen 9 |
| Capacités/objets généraux à l'entrée | UNKNOWN dans le chemin Post-KO | Pas de dispatcher général | Événement SwitchIn ordonné |
| Plusieurs entrants visibles dans un même événement | UNKNOWN | Non représentés | Oui si actions runSwitch contiguës |
| Ordre des entrants ordinaires successifs | UNKNOWN | Application finale P1 puis P2 | switch (103) puis runSwitch (101) inséré avant les switchs restants |
| État du premier entrant visible au second | UNKNOWN | Oui à l'application ; non dans la prédiction P2 préalable | Selon lot/scheduler : oui si le premier événement s'est déjà résolu |
| Rescoring IA après effets d'entrée | UNKNOWN | Non démontré | Non impliqué par le moteur |

### E. Contrat de conception pour Sunset Arise

1. Séparer le **choix du remplaçant** (politique IA), l'**installation dans le slot**, les **hazards**, les **handlers SwitchIn** et la **reprise/éventuelle nouvelle décision**.
2. Appliquer une fois les hazards de chaque entrant selon les règles autoritatives : terrain, Boots, Magic Guard, immunités, couches, absorption Toxic Spikes, dégâts/KO et Sticky Web.
3. Définir explicitement si les remplacements d'une même requête forment un lot atomique ou sont résolus séquentiellement. Ne pas choisir implicitement l'un des modèles.
4. Si les entrées sont séquentielles, le deuxième entrant doit voir l'état réellement produit par le premier (météo, terrain, boosts/statuts, effets de capacité/objet, hazards éventuellement retirés), et non un état théorique calculé avant le premier switch.
5. Si les entrées sont groupées, définir la collecte des handlers, leur ordre de priorité/sous-ordre/vitesse, et les interactions entre entrants présents simultanément.
6. Résoudre les K.-O. provoqués par hazards avant de continuer les handlers qui ne peuvent plus s'appliquer ; tracer les handlers ignorés et l'état du slot.
7. Distinguer l'ordre des switchs, l'ordre des handlers d'entrée et l'ordre des prochaines actions. Une capacité qui modifie le terrain ou les statistiques ne doit pas déclencher automatiquement un rescoring si la politique IA ne le prévoit pas.
8. Ne rescorrer les actions encore en attente qu'à un point explicite et documenté ; conserver sinon les actions valides déjà soumises, selon les règles du scheduler.
9. Le profil fidèle et le profil inspiré doivent partager le même runtime d'entrée, mais peuvent appliquer des politiques de sélection différentes selon les décisions P1-11-A/B approuvées.

### F. Probes runtime à conserver

1. Stealth Rock + Spikes + Toxic Spikes + Sticky Web sur un entrant ; vérifier l'ordre, les cumuls, les arrondis, les immunités, Boots et Magic Guard.
2. Entrant Poison au sol absorbant Toxic Spikes : vérifier si l'effet est appliqué avant ou après les autres hazards et si le retrait profite aux entrants suivants.
3. Deux remplaçants d'un même camp : déterminer si le premier SwitchIn est résolu avant que le second quitte la réserve.
4. Remplacements sur les deux camps : faire varier la vitesse des candidats et vérifier quel entrant est installé/activé en premier.
5. Intimidate : deux entrants porteurs du talent ; vérifier les adversaires effectivement présents à chaque déclenchement, Substitute, immunités et talents de riposte.
6. Download en doubles : vérifier quels adversaires sont comptés si un autre slot est encore en attente de remplacement.
7. Trace : vérifier le talent copié, les capacités incompatibles et l'état disponible au moment du déclenchement.
8. Drizzle/Drought et capacités analogues : vérifier si le changement météo du premier entrant modifie l'entrée et les handlers du suivant.
9. Plusieurs capacités d'entrée de vitesses différentes ou égales : vérifier priorité, sous-ordre, vitesse et départage exact.
10. Un entrant K.-O. par hazards : vérifier si ses capacités/objets d'entrée se déclenchent, sont ignorés ou partiellement résolus.
11. Un entrant retire Toxic Spikes ; vérifier l'état de la side condition pour le second entrant selon le mode séquentiel ou groupé.
12. Après tous les switch-ins, vérifier séparément la reprise de la file et l'existence (ou non) d'une nouvelle décision IA ; aucun rescoring implicite.

### G. Conclusion IA2 et limites

Run & Bun 1.07 permet de documenter le choix Post-KO, mais pas la résolution des effets d'entrée ni leur séquencement en doubles. Le Battle Planner applique quatre hazards de manière partielle et charge les remplaçants P1 puis P2 dans un état partagé, sans dispatcher les capacités d'entrée ; sa prédiction P2 est cependant calculée avant l'application du remplacement P1. Showdown Gen 9 distingue l'installation du Pokémon et l'événement SwitchIn : les hazards sont des handlers de side conditions, ordonnés avant les capacités/objets par sous-ordre par défaut ; les capacités sont ensuite ordonnées selon les métadonnées et la vitesse. La file peut résoudre un switch ordinaire et son runSwitch avant le switch ordinaire restant, tandis que les runSwitch contigus sont regroupés.

Pour Sunset Arise, le point à arbitrer n'est donc pas seulement « quels hazards appliquer », mais **le caractère séquentiel ou groupé des entrées**, l'état visible par chaque handler et le point où une décision IA peut être reprise. **P1.11 reste ouverte : cette tranche est une analyse documentaire comparative, pas une validation runtime.**

**Statuts :** Run & Bun = SOURCE_VERIFIED sur scoring Post-KO / UNKNOWN sur résolution d'entrée ; Battle Planner = SECONDARY_IMPLEMENTATION / PARTIAL / MONO_ACTIVE ; Showdown = GEN9_REFERENCE_IMPLEMENTATION, lecture statique ; runtime Sunset Arise = NON TESTÉ. Aucun test, build, benchmark ou runtime exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts.


## 11.74. Tranche 42 — interactions entre capacités d'entrée et état déjà actif

**Question :** lorsqu'un Pokémon entre, comment Intimidate, Download, Trace et les capacités de météo/terrain lisent-ils ou modifient-ils l'état du combat, particulièrement si plusieurs entrants arrivent en séquence ou dans un même lot ? Ces modifications impliquent-elles une nouvelle décision IA ?

### A. Run & Bun 1.07 — limite des preuves primaires

- Les éléments Run & Bun 1.07 déjà transcrits documentent des branches de scoring tenant compte d'Intimidate, des boosts, du partenaire et du contexte de combat. La feuille Post-KO documente le choix du remplaçant, mais ne décrit pas la résolution runtime des handlers d'entrée.
- Les sources primaires contrôlées ne donnent pas de séquence vérifiable qui précise, pour plusieurs entrants, quels adversaires sont déjà présents lors d'Intimidate ou Download, quels Pokémon Trace peut copier, si une météo/un terrain posé par le premier entrant affecte le second, ou si les scores des actions restantes sont recalculés.
- Il faut donc maintenir la séparation : **preuve de prise en compte d'une capacité dans un score** ≠ **preuve de son déclenchement runtime à l'entrée** ≠ **preuve d'une nouvelle décision IA après son déclenchement**.

**Statut Run & Bun : SOURCE_VERIFIED** pour certaines branches de scoring et interactions documentées antérieurement ; **SOURCE SILENT / UNKNOWN** pour le séquencement runtime multi-entrant de ces capacités et le rescoring après entrée.

### B. Battle Planner communautaire — pas de simulation générale des capacités d'entrée

Dépôt secondaire SynchEleven/rnb-calc-ultimate, commit épinglé `830b4c1f807299f25f7d8d88ed6f393e099e236e`.

- La fonction `performSwitch` appelle le helper `applyEntryHazards`, mais aucune résolution générale des handlers Intimidate, Download, Trace, Drizzle/Drought, Sand Stream/Snow Warning ou Surge n'est appelée dans ce chemin.
- Le helper hazards peut modifier PV, statut, boosts de Vitesse et side condition Toxic Spikes. Ces modifications ne sont pas équivalentes à la simulation des capacités d'entrée.
- Le flux mono-actif et l'application P1 puis P2 déjà décrits en §11.73 ne fournissent pas de représentation fiable de plusieurs alliés entrants, ni de collecte/ordonnancement global de leurs handlers.
- Ce calculateur ne peut donc servir à vérifier ni les chaînes d'Intimidate, ni les sommes de statistiques de Download en doubles, ni le choix aléatoire de Trace, ni les interactions météo/terrain entre entrants.

**Statut : SECONDARY_IMPLEMENTATION / NO_GENERAL_ENTRY_ABILITY_RESOLUTION / MONO_ACTIVE.** Analyse statique ; aucune exécution de tests dans cette tranche.

### C. Pokémon Showdown Gen 9 — effets concrets et dépendance à l'état présent

Révision indépendante épinglée : `afbe26a9c78cc285ce394a07bd4b69607ef8b91b`, `data/abilities.ts` et ordonnanceur `sim/battle.ts`.

**Intimidate**
- Le handler `onStart` parcourt `pokemon.adjacentFoes()`. Il baisse l'Attaque de chaque adversaire adjacent, sauf si Substitute bloque l'effet ; la baisse passe par le pipeline `boost`, donc les immunités, protections et talents de riposte (Defiant, Competitive, Mirror Armor, Guard Dog, etc.) restent des interactions distinctes.
- Deux entrants Intimidate peuvent donc produire deux déclenchements distincts. Le deuxième déclenchement agit sur les adversaires adjacents qui sont effectivement présents au moment de son handler ; les baisses et éventuels boosts de riposte du premier déclenchement sont déjà dans l'état si son événement a été résolu avant le second.
- En événement groupé, l'ensemble des entrants est présent lors de la collecte/résolution commune ; l'ordre global des handlers et les positions de terrain déterminent les effets successifs. Il ne faut pas réduire cela à « Intimidate se déclenche une fois par camp ».

**Download**
- Le handler `onStart` additionne, sur tous les Pokémon de `pokemon.foes()`, les statistiques Défense et Défense Spéciale calculées sans boosts. Si la somme Défense est non nulle et supérieure ou égale à la somme Défense Spéciale, il augmente l'Attaque Spéciale ; sinon, si la somme Défense Spéciale est non nulle, il augmente l'Attaque.
- En doubles, le résultat dépend donc de l'ensemble des adversaires présents dans `foes()` au moment précis du handler. Si un slot adverse n'a pas encore été remplacé, le calcul n'est pas celui qu'il ferait après l'arrivée de ce remplaçant.
- Le boost obtenu devient un état persistant du Pokémon entrant ; cela ne signifie pas que les actions déjà choisies par les autres combattants sont automatiquement rescorrées.

**Trace**
- Le handler `onStart` déclenche une mise à jour ; `onUpdate` construit une liste des adversaires adjacents éligibles (sans No Ability et sans capacités marquées non copiables), puis sélectionne une cible par `sample` et copie son talent.
- Trace dépend donc de la présence et de l'éligibilité des adversaires adjacents au moment de l'Update. En cas de plusieurs entrants ou de cibles multiples, il ne faut pas remplacer cette sélection par « copier le meilleur talent » ou par un choix déterministe non prouvé.
- Les protections telles que Ability Shield et les restrictions propres aux talents sont des conditions du handler, pas des heuristiques de score.

**Météo et terrains**
- Drizzle, Drought, Sand Stream et Snow Warning appellent `field.setWeather` dans leur `onStart`. Electric Surge, Psychic Surge, Misty Surge et Grassy Surge appellent `field.setTerrain`.
- Le changement est une mutation du champ partagé, pas un simple bonus privé du Pokémon entrant. Un entrant résolu avant le suivant peut donc imposer la météo/le terrain que le second et les combattants déjà présents verront ensuite ; un changement ultérieur peut remplacer l'état précédent selon les règles de `setWeather`/`setTerrain`.
- Plusieurs capacités de météo/terrain qui se déclenchent dans un même événement doivent respecter l'ordre des handlers (priorité, sous-ordre, vitesse et départage moteur). Il n'est pas correct de choisir arbitrairement le dernier entrant, le plus rapide ou le plus lent sans reproduire l'ordonnanceur.
- Les conséquences sur les dégâts, soins, précision, vitesse ou priorité des mouvements sont des lectures ultérieures de l'état météo/terrain. Elles ne prouvent pas à elles seules un recalcul des choix tactiques.

**Ordonnanceur et point de visibilité**
- En Gen 9, `getCallback` permet aux capacités/objets sans `onSwitchIn` dédié d'utiliser leur `onStart` pendant l'événement `SwitchIn`.
- `findEventHandlers` collecte les handlers des Pokémon visés et de leurs alliés/foes concernés ; `fieldEvent('SwitchIn', switchersIn)` peut donc traiter un tableau de switchers.
- Les handlers sont triés selon priorité, ordre/sous-ordre, vitesse et métadonnées de départage. Les vitesses des Pokémon switchers sont préparées avant les handlers SwitchIn et ne sont pas recalculées entre chacun d'eux.
- La structure de la file décrite en §11.73 reste essentielle : si un switch ordinaire est suivi immédiatement de son `runSwitch` avant le switch ordinaire restant, le premier événement peut modifier l'état avant que le prochain entrant soit installé ; si plusieurs `runSwitch` sont contigus et regroupés, plusieurs entrants sont présents dans le même événement.
- Les effets sont donc sensibles au **lot exact de switchers** et à l'état du terrain au début de l'événement. Les exemples Intimidate/Download/Trace/météo doivent être testés dans les deux modes, et non déduits du seul ordre des choix de remplacement.

**Limite :** ces handlers et règles sont une référence d'implémentation Pokémon Showdown Gen 9. Ils ne prouvent pas que Run & Bun ou le runtime Sunset Arise emploie le même ordre, le même ciblage ou le même comportement aléatoire.

### D. Comparaison

| Interaction | Run & Bun 1.07 | Battle Planner secondaire | Showdown Gen 9 |
|---|---|---|---|
| Intimidate au switch-in et chaîne entre entrants | Scoring/contextes partiels ; runtime UNKNOWN | Pas de dispatcher | onStart, foes adjacents, pipeline boost |
| Download avec plusieurs adversaires | UNKNOWN | Pas de dispatcher | Somme Def/SpD de tous les foes présents |
| Trace et sélection de talent | UNKNOWN | Pas de dispatcher | Update, cible adjacente éligible échantillonnée |
| Météo/terrain posés à l'entrée | UNKNOWN dans ce cycle | Pas de dispatcher | Mutation du champ partagé |
| Entrants visibles ensemble | UNKNOWN | Non représentés | Selon lot SwitchIn collecté |
| Ordre des effets concurrents | UNKNOWN | Pas d'ordonnanceur général | Priorité/sous-ordre/vitesse/métadonnées |
| Rescoring IA après effets | UNKNOWN | Non démontré | Non impliqué par le moteur |

### E. Contrat de conception pour Sunset Arise

1. Les effets d'entrée doivent lire un snapshot d'état cohérent et explicitement défini : slots déjà installés, adversaires présents, partenaires, météo, terrain, hazards et boosts.
2. Pour un lot groupé, installer tous les entrants avant de collecter les handlers, puis exécuter un ordonnanceur global documenté ; pour un mode séquentiel, stabiliser le premier événement avant d'installer le suivant. Le choix entre les deux reste un arbitrage runtime, pas une hypothèse.
3. Intimidate doit cibler les adversaires adjacents présents au moment de son handler et passer par le pipeline commun des boosts et protections.
4. Download doit définir exactement quels adversaires contribuent aux sommes, quelles statistiques sont utilisées (base, modifiées ou effectives) et quand le snapshot est pris.
5. Trace doit appliquer les critères d'éligibilité et le mécanisme de sélection réellement observés ; ne pas remplacer un tirage par une préférence stratégique inventée.
6. Météo et terrains doivent muter un état de champ partagé, avec durée, remplacement, priorité et source tracés.
7. Les effets d'entrée qui changent les boosts, talents, météo ou terrain doivent être résolus avant toute nouvelle décision qui dépend de ces valeurs.
8. Séparer strictement : résolution des effets d'entrée, mise à jour de l'ordre mécanique des actions, validation/retarget des actions en attente et rescoring stratégique. Le dernier point nécessite une règle IA explicite.
9. Produire une trace événementielle : entrant/slot, lot, handler, cibles vues, snapshot, mutation, effets bloqués, RNG éventuel, état final et politique de décision appelée.

### F. Probes runtime à conserver

1. Deux Intimidate entrants dans un lot : mesurer les baisses cumulées et les réactions Defiant/Competitive/Guard Dog/Mirror Armor.
2. Intimidate séquentiels : vérifier si le second agit sur les boosts et protections déjà modifiés par le premier.
3. Substitute sur un adversaire, puis remplacement de cet adversaire entre les deux entrants : vérifier les cibles effectivement touchées.
4. Download avec deux adversaires de défenses différentes ; retirer/remplacer le second entre deux entrées et comparer les sommes.
5. Download avec égalité Défense/Défense Spéciale et avec une somme nulle : vérifier les branches.
6. Trace avec plusieurs capacités éligibles, No Ability, Ability Shield et capacités non copiables ; répéter pour déterminer le caractère aléatoire et le périmètre des cibles.
7. Drizzle puis Drought (et inversement), en entrées séquentielles puis groupées ; vérifier météo finale, durée et messages.
8. Combiner capacités de terrain concurrentes ; vérifier priorité, vitesse, départage et remplacement du terrain.
9. Combiner météo et terrain avec hazards et capacités d'entrée : vérifier quel état chaque handler lit.
10. Un entrant K.-O. par hazard avant son handler : vérifier si son onStart est exécuté ou annulé.
11. Vérifier les actions déjà soumises après Intimidate/Download/Trace/météo/terrain : conservation, réordonnancement mécanique ou rescoring.
12. Répéter avec plusieurs entrants alliés et adverses, vitesses égales, et permutations des slots pour identifier le vrai ordre moteur.

### G. Conclusion IA2 et limites

Showdown Gen 9 confirme que les effets étudiés sont des mutations dépendantes de l'état réellement présent : Intimidate parcourt les adversaires adjacents et passe par le pipeline de boosts ; Download agrège les Défense et Défense Spéciale de tous les adversaires présents ; Trace échantillonne une cible adjacente éligible ; météo et terrains modifient le champ partagé. Le lot SwitchIn et l'ordre des handlers déterminent donc les cibles et snapshots visibles. Le Battle Planner ne simule pas ces capacités dans son chemin de remplacement. Run & Bun 1.07 ne fournit pas les preuves runtime nécessaires pour affirmer qu'il suit ces règles ou qu'il rescrore après elles.

Pour Sunset Arise, il faut fixer le modèle d'entrée (séquentiel ou groupé), les snapshots lus par chaque handler et le point de reprise tactique. **P1.11 reste ouverte : cette tranche ajoute des références et des probes, pas une validation runtime ni une décision propriétaire.**

**Statuts :** Run & Bun = SOURCE_VERIFIED sur éléments de scoring antérieurs / UNKNOWN sur handlers runtime multi-entrant ; Battle Planner = SECONDARY_IMPLEMENTATION / NO_GENERAL_ENTRY_ABILITY_RESOLUTION / MONO_ACTIVE ; Showdown = GEN9_REFERENCE_IMPLEMENTATION, lecture statique ; runtime Sunset Arise = NON TESTÉ. Aucun test, build, benchmark ou runtime exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts.


## 11.75. Tranche 43 — talents de riposte et pipeline des baisses de statistiques

**Question :** lorsqu'un effet d'entrée comme Intimidate tente de baisser une statistique, dans quel ordre les protections, renvois, conversions et ripostes s'appliquent-ils ? Les boosts de riposte sont-ils eux-mêmes filtrés, et comment éviter les doubles déclenchements ou boucles ?

### A. Run & Bun 1.07 — scoring connu, runtime non établi

- Le guide 1.07 déjà transcrit en §11.57 documente les interactions d'Intimidate avec Substitute, Clear Body, White Smoke, Inner Focus, Own Tempo, Oblivious, Scrappy, Mirror Armor, Guard Dog, Defiant, Competitive et Rattled.
- Cette preuve concerne des règles/branches utilisées dans l'évaluation tactique des mouvements et des capacités. Les sources primaires contrôlées ne donnent pas le pipeline runtime complet, l'ordre d'appel des hooks, la gestion des boosts partiellement bloqués, ni les protections contre les boucles de renvoi.
- Il n'est donc pas permis d'inférer que le moteur Run & Bun exécute exactement l'ordre du moteur Showdown, ni que les bonus de riposte sont intégrés au score d'une action future.

**Statut Run & Bun : SOURCE_VERIFIED** pour les interactions tactiques répertoriées en §11.57 ; **SOURCE SILENT / UNKNOWN** pour le pipeline runtime ordonné et la reprise de décision après riposte.

### B. Battle Planner communautaire — absence de preuve d'exécution de la chaîne

Dépôt secondaire SynchEleven/rnb-calc-ultimate, commit épinglé 830b4c1f807299f25f7d8d88ed6f393e099e236e.

- Le chemin de remplacement performSwitch ne déclenche pas de dispatcher général de capacités d'entrée ; il n'est donc pas un oracle pour Intimidate et les talents de riposte.
- La présence de métadonnées de talents ou d'un score d'attaque ne prouve pas l'exécution de TryBoost, AfterEachBoost, AfterBoost, le renvoi Mirror Armor, ou une chaîne Defiant/Competitive/Rattled.
- Aucun test du planner n'a été exécuté pour cette tranche ; aucune preuve secondaire de l'ordre des hooks n'est retenue.

**Statut : SECONDARY_IMPLEMENTATION / NO_ENTRY_ABILITY_CHAIN / NOT_EXECUTED.**

### C. Pokémon Showdown Gen 9 — pipeline boost et réactions

Révision indépendante épinglée : afbe26a9c78cc285ce394a07bd4b69607ef8b91b, principalement sim/battle.ts (boost) et data/abilities.ts.

**Ordre général du pipeline boost**
1. ChangeBoost reçoit une copie des boosts proposés ; des effets comme Contrary/Simple peuvent transformer les valeurs.
2. getCappedBoost borne les changements selon les niveaux actuels.
3. TryBoost reçoit une copie des changements bornés : protections, annulations ou renvois peuvent supprimer/modifier certains champs avant application.
4. Chaque statistique restante est appliquée séparément via boostBy ; le niveau effectif et le plafonnement déterminent le changement réel.
5. Après chaque statistique effectivement modifiée, AfterEachBoost est déclenché avec un objet ne contenant que cette statistique.
6. Après traitement de l'ensemble, AfterBoost est déclenché avec l'objet de boosts préparé. L'état final et les événements doivent être distingués du simple changement initial demandé.

**Protections / annulations**
- Clear Body et White Smoke suppriment les changements négatifs venant d'une autre source ; ils ne bloquent pas les baisses auto-infligées selon leur garde source === target.
- Inner Focus, Own Tempo, Oblivious et Scrappy ont dans cette révision un filtre spécifique aux baisses d'Attaque dont l'effet est Intimidate. Ne pas généraliser ce filtre à toute baisse de statistique.
- Substitute est vérifié par le handler Intimidate lui-même : il empêche la baisse sur la cible protégée ; ce n'est pas une immunité universelle à tous les changements de statistiques.
- Les filtres peuvent ne supprimer qu'une partie d'un objet de boosts multi-statistiques. Le pipeline doit conserver les autres champs encore valides.

**Renvoi / conversion**
- Mirror Armor intervient dans TryBoost. Pour chaque baisse externe admissible, il retire cette statistique du changement destiné à la cible et renvoie une baisse correspondante à la source si celle-ci a encore des PV. Le contrôle de la cause Mirror Armor empêche le renvoi récursif de la baisse réfléchie ; les statistiques déjà au plancher sont ignorées.
- Guard Dog intercepte spécifiquement la baisse d'Attaque causée par Intimidate, supprime ce champ négatif et applique à la place +1 Attaque à la cible. Il ne transforme pas indistinctement toute baisse d'Attaque.
- Defiant et Competitive sont des réactions AfterEachBoost : si une statistique est effectivement abaissée par une source adverse, Defiant augmente l'Attaque de 2 ; Competitive augmente l'Attaque Spéciale de 2. Une baisse annulée avant application ne doit pas être comptée comme une baisse effective pour cette réaction.
- Rattled est un AfterBoost spécifique à Intimidate : si l'effet Intimidate a effectivement abaissé l'Attaque, il augmente la Vitesse de 1. Si l'Attaque est bloquée/convertie avant application, la condition du boost ne doit pas être supposée satisfaite.
- Les boosts de riposte passent eux-mêmes par boost ; leurs propres protections, plafonds et hooks restent donc applicables. La cause (effect) et la source doivent être conservées correctement afin de ne pas déclencher à tort une nouvelle réaction d'Intimidate.

**Conséquence d'une chaîne Intimidate**
- Si la baisse passe : l'Attaque diminue, puis Defiant/Competitive/Rattled réagissent selon leurs conditions propres.
- Si Clear Body/White Smoke ou une immunité Intimidate la bloque : aucune baisse effective ne doit être comptabilisée ; les réactions dépendant de cette baisse ne sont pas acquises.
- Si Mirror Armor renvoie la baisse : la cible initiale ne subit pas cette baisse ; la source devient la cible de la baisse réfléchie, avec Mirror Armor comme cause pour empêcher une boucle.
- Si Guard Dog la convertit : la cible gagne +1 Attaque au lieu de perdre de l'Attaque ; ce résultat n'est pas une baisse effective pour Defiant/Competitive/Rattled.
- Si Substitute bloque Intimidate : la baisse ne passe pas sur cette cible ; les autres adversaires non protégés peuvent toutefois rester affectés.
- Les résultats peuvent différer par cible dans un même double : l'une peut être protégée, l'autre baissée, une troisième déclencher Defiant ou Mirror Armor. Le handler doit être résolu cible par cible et pas comme un booléen global « Intimidate réussi ».

**Limite d'interprétation**
- AfterEachBoost et AfterBoost sont des événements mécaniques, pas une politique de rescoring. Les boosts résultants changent l'état moteur ; ils ne prouvent pas que les actions déjà choisies sont abandonnées, recalculées ou réordonnées par l'IA.
- Cette lecture Showdown Gen 9 reste une référence indépendante. Elle n'établit pas l'ordre exact Run & Bun ni le comportement déjà implémenté dans Sunset Arise.

### D. Comparaison

| Interaction | Run & Bun 1.07 | Battle Planner secondaire | Showdown Gen 9 |
|---|---|---|---|
| Intimidate et protections listées | Interactions de scoring documentées | Chaîne runtime non démontrée | Handlers détaillés |
| Clear Body / White Smoke | SOURCE_VERIFIED sur règle | Non démontré | TryBoost supprime baisses externes |
| Inner Focus / Own Tempo / Oblivious / Scrappy | SOURCE_VERIFIED sur Intimidate | Non démontré | TryBoost ciblé Intimidate |
| Mirror Armor | SOURCE_VERIFIED sur renvoi | Non démontré | TryBoost + renvoi anti-boucle |
| Guard Dog | SOURCE_VERIFIED sur conversion | Non démontré | TryBoost convertit en +1 Atk |
| Defiant / Competitive | SOURCE_VERIFIED sur riposte | Non démontré | AfterEachBoost +2 Atk / SpA |
| Rattled | SOURCE_VERIFIED sur riposte | Non démontré | AfterBoost +1 Spe sous condition |
| Ordre global des hooks | UNKNOWN | UNKNOWN | ChangeBoost → cap → TryBoost → application/AfterEachBoost → AfterBoost |
| Rescoring IA | UNKNOWN | Non démontré | Non implicite |

### E. Contrat de conception pour Sunset Arise

1. Implémenter un pipeline de boosts unique pour tous les effets : mouvements, capacités, hazards, switch-in, objets et effets de terrain.
2. Préserver la cause, la source, la cible et le contexte de chaque changement ; les règles spécifiques à Intimidate ne doivent pas s'appliquer à une baisse provenant d'une autre cause.
3. Appliquer transformations et plafonds avant les protections ; laisser les filtres modifier chaque statistique indépendamment.
4. Distinguer baisse proposée, baisse autorisée, baisse effectivement appliquée et riposte déclenchée.
5. Exécuter Defiant/Competitive uniquement après une baisse effective pertinente ; exécuter Rattled selon son test propre sur le résultat Intimidate.
6. Implémenter Mirror Armor avec garde anti-boucle et gestion des sources absentes/KO ; ne jamais renvoyer indéfiniment un changement.
7. Implémenter Guard Dog comme conversion ciblée de la baisse Intimidate en +1 Attaque, pas comme immunité universelle.
8. Résoudre chaque cible indépendamment en doubles ; tracer les cibles bloquées, baissées, renvoyées ou converties.
9. Après la chaîne mécanique, mettre à jour l'état des boosts et vitesses ; ne décider du rescoring ou de l'ordre des actions qu'au point explicitement prévu par la politique IA.
10. Ajouter des tests de propriété : aucun boost hors bornes, aucun double déclenchement injustifié, aucune boucle Mirror Armor, aucun Defiant/Competitive après baisse annulée, aucune réaction Rattled après baisse Intimidate bloquée.

### F. Probes runtime à conserver

1. Intimidate contre Clear Body et White Smoke : vérifier absence de baisse et de riposte.
2. Intimidate contre Inner Focus, Own Tempo, Oblivious et Scrappy : vérifier blocage spécifique et autres effets éventuels.
3. Intimidate contre Substitute : une cible protégée et une cible non protégée dans le même double.
4. Intimidate contre Defiant : vérifier -1 Atk puis +2 Atk, plafonds et ordre des messages.
5. Intimidate contre Competitive : vérifier +2 SpA uniquement après baisse effective.
6. Intimidate contre Rattled : vérifier +1 Spe conditionné à la baisse d'Atk effective.
7. Intimidate contre Mirror Armor : vérifier renvoi à la source, plancher -6 et absence de ping-pong.
8. Intimidate contre Guard Dog : vérifier +1 Atk et absence de baisse/riposte incompatible.
9. Intimidate sur plusieurs adversaires avec protections différentes : vérifier traitement indépendant par cible.
10. Baisse multi-statistique partiellement bloquée par Clear Body/Mirror Armor : vérifier que les autres champs continuent.
11. Defiant/Competitive au plafond +6 : vérifier que le plafonnement ne génère pas une fausse riposte ou un faux événement.
12. Deux Intimidate entrants successifs/groupés contre plusieurs ripostes : vérifier chaque chaîne et le snapshot d'état.
13. Vérifier les actions déjà soumises après modification d'Atk/Spe : conservation, réordonnancement mécanique et rescoring stratégique séparés.
14. Vérifier les logs : source, cause, proposition, filtre, delta appliqué, riposte et état final pour chaque cible.

### G. Conclusion IA2 et limites

Showdown Gen 9 expose une chaîne ordonnée et différenciée : transformation des boosts, plafonnement, filtres TryBoost, application statistique par statistique, réactions AfterEachBoost puis AfterBoost. Les talents n'agissent pas tous au même stade : Clear Body/White Smoke filtrent les baisses externes ; Inner Focus/Own Tempo/Oblivious/Scrappy ciblent la baisse Intimidate ; Mirror Armor renvoie ; Guard Dog convertit ; Defiant/Competitive réagissent après baisse effective ; Rattled réagit après l'effet Intimidate sous sa condition. Le traitement doit être individuel par cible et préserver la cause pour éviter les faux déclenchements et boucles.

Run & Bun 1.07 confirme les interactions tactiques, mais pas le pipeline runtime complet. Le Battle Planner n'apporte pas de preuve de cette chaîne. **P1.11 reste ouverte : cette tranche est documentaire et ne constitue ni une validation runtime ni un arbitrage propriétaire.**

**Statuts :** Run & Bun = SOURCE_VERIFIED sur interactions tactiques / UNKNOWN sur ordre runtime ; Battle Planner = NO_ENTRY_ABILITY_CHAIN / NOT_EXECUTED ; Showdown = GEN9_REFERENCE_IMPLEMENTATION, lecture statique ; runtime Sunset Arise = NON TESTÉ. Aucun test, build, benchmark ou runtime exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts.


## 11.76. Tranche 44 — boosts transformés, ignorés, copiés et volés

**Question :** comment distinguer les boosts réellement stockés, les changements transformés avant application, les boosts ignorés seulement pendant un calcul de statistique, et les boosts copiés/volés ?

### A. Run & Bun 1.07 — portée des preuves

- Les sections antérieures de la matrice (§11.58–§11.59) ont déjà transcrit des règles de transformation/inversion (Contrary, Simple), d'ignorance (Unaware, Mold Breaker et capacités associées) et de manipulation (Haze, Clear Smog, Topsy-Turvy, Psych Up, Spectral Thief).
- La présence d'un handler ou d'une branche de scoring n'établit pas à elle seule l'ordre du runtime Run & Bun, ni si le moteur stocke les boosts avant ou après transformation, ni le moment exact où les effets de copie/vol sont résolus.
- Les sources primaires contrôlées ne démontrent pas un pipeline complet commun pour tous ces mécanismes. La distinction conceptuelle ci-dessous est donc un contrat de conception comparatif, pas une affirmation sur l'implémentation Run & Bun.

**Statut Run & Bun : SOURCE_VERIFIED** pour les comportements tactiques déjà transcrits en §11.58–§11.59 ; **UNKNOWN** pour l'ordre runtime exhaustif, les snapshots et le rescoring associé.

### B. Battle Planner communautaire — couverture de scoring partielle

Dépôt secondaire SynchEleven/rnb-calc-ultimate, commit épinglé 830b4c1f807299f25f7d8d88ed6f393e099e236e, fichier calc/src/ai.ts.

- Le scorer contient une branche explicite isContrary pour quelques cas : Overheat/Leaf Storm sont traités comme setup offensif et Superpower comme un cas assimilé à Bulk Up.
- Le traitement de setup contient un filtre défavorable contre plusieurs mouvements de setup lorsque le défenseur possède Unaware, avec quelques exceptions nommées (Power-Up Punch, Swords Dance, Howl). Cette branche est une heuristique de score, pas une simulation générale des statistiques calculées.
- Dans le même fichier, une branche sur les mouvements qui réduisent la Vitesse pénalise/ajuste le score si la cible a Contrary, Clear Body ou White Smoke.
- Les recherches ciblées dans ce fichier n'ont pas trouvé de branches générales correspondantes pour Simple, Opportunist, Mirror Herb, Psych Up, Spectral Thief, Haze, Clear Smog ou Topsy-Turvy. Cette absence est limitée au fichier de scoring inspecté ; elle ne prouve pas l'absence dans tout le dépôt ni dans le moteur du jeu.
- Le planner reste une implémentation secondaire ; aucune exécution de test ou validation runtime n'a été faite pour cette tranche.

**Statut : SECONDARY_IMPLEMENTATION / PARTIAL_HEURISTICS / NOT_A_RUNTIME_ORACLE.**

### C. Pokémon Showdown Gen 9 — mécanismes distincts

Révision indépendante épinglée : afbe26a9c78cc285ce394a07bd4b69607ef8b91b, fichiers sim/battle.ts, sim/pokemon.ts, data/abilities.ts, data/items.ts et data/moves.ts.

**1. Transformation avant application : Contrary et Simple**
- Contrary intervient dans l'événement ChangeBoost et inverse le signe de chaque delta proposé (hors cas spécial Z-Power dans le handler).
- Simple intervient dans le même événement et multiplie chaque delta proposé par deux (hors cas spécial Z-Power).
- Le pipeline boost appelle ensuite getCappedBoost, puis TryBoost, avant l'application. Ainsi, l'inversion ou le doublement précède le plafonnement et les filtres.
- Exemple conceptuel : une baisse proposée de -1 devient +1 avec Contrary ; une hausse proposée de +1 devient +2 avec Simple. Les plafonds restent ceux du système de niveaux, et non une multiplication illimitée.
- Les réactions post-application doivent se fonder sur le delta qui a réellement passé les filtres et été appliqué, pas sur la proposition originale.

**2. Ignorance au calcul : Unaware**
- Unaware intervient via ModifyBoost pendant le calcul de statistique (Pokemon.getStat), pas en effaçant les valeurs stockées dans pokemon.boosts.
- Lorsque le porteur d'Unaware attaque la cible active, les boosts défensifs de cette cible (Défense, Défense Spéciale, Évasion) sont neutralisés pour ce calcul.
- Lorsque le porteur d'Unaware est la cible active de l'attaque, les boosts offensifs de l'attaquant (Attaque, Défense, Attaque Spéciale, Précision) sont neutralisés pour ce calcul.
- Ce n'est donc ni Haze, ni Clear Smog, ni une remise à zéro : les boosts persistent et peuvent redevenir pertinents lorsque la relation de combat change. La liste de statistiques affectées est celle du handler inspecté ; ne pas l'étendre automatiquement à Vitesse ou à toutes les utilisations possibles des boosts.

**3. Copie : Psych Up et Costar**
- Psych Up copie les niveaux de boosts de la cible vers l'utilisateur, statistique par statistique, puis copie aussi certains états de critique listés par le handler.
- Costar copie les boosts du partenaire au déclenchement de son effet d'entrée, ainsi que certains états de critique. C'est une copie d'état, non un échange et non une addition.
- Le modèle doit préciser le snapshot copié et le moment où la copie est exécutée.

**4. Vol : Spectral Thief**
- La définition du mouvement déclare stealsBoosts: true et délègue l'opération au moteur (scripts.js). Cela distingue le vol d'une simple copie : la résolution doit retirer les boosts concernés à la cible et les attribuer à l'utilisateur selon les règles moteur.
- La définition de données seule ne suffit pas à détailler tous les cas limites de résolution ; ne pas inventer ici les interactions exactes avec protections ou immunités.

**5. Réinitialisation / inversion explicite**
- Haze efface les boosts de tous les Pokémon actifs.
- Clear Smog efface les boosts de la cible touchée.
- Topsy-Turvy inverse le signe de chaque niveau de boost non nul sur la cible ; ce n'est pas une copie et ce n'est pas une inversion de la formule de dégâts.
- Ces opérations modifient l'état stocké, contrairement à Unaware qui ne fait que modifier la lecture des boosts pendant un calcul.

**6. Copie opportuniste différée : Opportunist et Mirror Herb**
- Opportunist observe les hausses de boosts adverses, les accumule par statistique et applique ensuite le total au porteur lors d'événements prévus (notamment après un mouvement, à l'entrée, ou certains événements de forme).
- Mirror Herb observe également les hausses adverses, accumule les deltas positifs, puis consomme l'objet et copie ces hausses à un point de déclenchement prévu (après un mouvement ou certains événements d'entrée/forme).
- Les handlers empêchent Opportunist et Mirror Herb de se copier mutuellement en excluant leurs propres effets comme source. Ce mécanisme est différé : ne pas le confondre avec une copie instantanée dans le même événement de boost.
- Les boosts copiés repassent par le pipeline de boosts ; ils peuvent donc être transformés, plafonnés ou filtrés selon le contexte.

### D. Taxonomie opérationnelle

| Famille | Exemple | Effet sur l'état stocké | Moment conceptuel |
|---|---|---|---|
| Transformation | Contrary, Simple | Change le delta avant application | Avant plafonnement / filtres |
| Filtrage | Clear Body, Mirror Armor | Peut supprimer/renvoyer le delta | Avant application |
| Ignorance de calcul | Unaware | Aucun effacement | Lecture d'une statistique |
| Copie | Psych Up, Costar | Remplace les boosts du copieur | Action / entrée |
| Vol | Spectral Thief | Transfert, avec retrait à la cible | Résolution du mouvement |
| Réinitialisation | Haze, Clear Smog | Remet les boosts à zéro | Résolution du mouvement |
| Inversion stockée | Topsy-Turvy | Change le signe des niveaux actuels | Résolution du mouvement |
| Copie différée | Opportunist, Mirror Herb | Reproduit des hausses observées | Événement différé |

### E. Contrat de conception pour Sunset Arise

1. Conserver séparément storedBoosts, proposedBoostDelta, transformedBoostDelta, acceptedBoostDelta et les boosts effectifs lus par le calcul de statistique.
2. Transformer Contrary/Simple avant plafonnement, puis appliquer filtres et limites ; ne pas mélanger delta demandé et delta appliqué.
3. Implémenter Unaware comme modificateur de lecture/contextuel au calcul de statistique, sans muter les boosts persistants.
4. Distinguer copie (Psych Up/Costar), vol (Spectral Thief), effacement (Haze/Clear Smog), inversion stockée (Topsy-Turvy) et copie différée (Opportunist/Mirror Herb).
5. Pour les copies, définir explicitement si l'opération remplace, additionne ou transfère ; ne pas déduire ces sémantiques du mot « copie ».
6. Définir les snapshots et le moment des effets d'entrée / fin de mouvement ; préciser si les actions déjà choisies sont conservées ou rescorrées.
7. Faire repasser les boosts ajoutés par un point d'entrée commun au pipeline, sauf exception moteur démontrée.
8. Tester les interactions croisées : Contrary + Defiant, Simple + plafonds, Unaware + boosts persistants, copie de boosts transformés, Spectral Thief avec cible à plusieurs niveaux positifs/négatifs, Haze/Clear Smog après ripostes, Topsy-Turvy sur niveaux mixtes, Opportunist/Mirror Herb sur plusieurs hausses au même tour.
9. Tracer l'état stocké avant/après, la vue de boosts utilisée pour chaque statistique, le delta transformé et le moment exact de chaque copie/transfert.

### F. Probes runtime à conserver

1. Contrary reçoit une baisse et une hausse : vérifier inversion avant cap et TryBoost.
2. Simple reçoit des deltas +1/-1 à différents niveaux, notamment près de +6/-6.
3. Contrary + Defiant/Competitive : vérifier que les réactions suivent le delta final effectivement appliqué, pas le signe d'origine.
4. Unaware attaque une cible boostée en Défense/SpD/Évasion : vérifier calcul neutralisé sans mutation des boosts.
5. Une cible Unaware reçoit une attaque d'un adversaire boosté : vérifier neutralisation des boosts offensifs listés sans effacer ceux de l'attaquant.
6. Psych Up : vérifier remplacement exact des boosts, y compris niveaux négatifs et états critiques concernés.
7. Costar à l'entrée en double : vérifier snapshot du partenaire et ordre avec les autres effets d'entrée.
8. Spectral Thief : vérifier transfert et retrait des boosts, y compris mélange de niveaux positifs/négatifs.
9. Haze en double : vérifier tous les actifs concernés et les effets secondaires de remise à zéro.
10. Clear Smog : vérifier seulement la cible touchée.
11. Topsy-Turvy : vérifier inversion des niveaux positifs et négatifs, et aucun changement pour les zéros.
12. Opportunist et Mirror Herb : vérifier agrégation de plusieurs hausses, point de déclenchement, prévention de copie mutuelle et consommation de l'objet.
13. Vérifier le recalcul tactique après les modifications, sans confondre calcul des statistiques et choix stratégique.

### G. Conclusion IA2 et limites

Le point architectural central est de ne jamais traiter tous les mécanismes comme une simple « modification de boosts ». Contrary/Simple transforment le delta avant application ; Unaware modifie uniquement la lecture contextuelle des boosts pendant un calcul de statistique ; Psych Up/Costar copient un état ; Spectral Thief transfère des boosts ; Haze/Clear Smog effacent ; Topsy-Turvy inverse les valeurs stockées ; Opportunist/Mirror Herb reproduisent des hausses à un moment différé.

Le Battle Planner secondaire montre quelques heuristiques Contrary et Unaware, mais ne constitue pas une simulation complète de ces familles. Run & Bun 1.07 confirme les règles déjà transcrites, mais le runtime exhaustif reste UNKNOWN. **P1.11 reste ouverte : cette tranche est documentaire, sans validation runtime ni arbitrage propriétaire.**

**Statuts :** Run & Bun = SOURCE_VERIFIED sur règles tactiques antérieures / UNKNOWN sur pipeline exhaustif ; Battle Planner = PARTIAL_HEURISTICS / NOT_A_RUNTIME_ORACLE ; Showdown = GEN9_REFERENCE_IMPLEMENTATION, lecture statique ; runtime Sunset Arise = NON TESTÉ. Aucun test, build, benchmark ou runtime exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts.


## 11.77. Tranche 45 — statistiques effectives, modificateurs et ordre de combat

**Question :** quelle valeur doit alimenter l'évaluation des dégâts, du K.-O. et de l'ordre d'action lorsque boosts, talents, objets, statut et effets de champ modifient les statistiques ?

### A. Run & Bun 1.07 — preuve et limite

- Les analyses précédentes du guide 1.07 documentent des branches tactiques qui tiennent compte des dégâts estimés, des probabilités de K.-O., de la vitesse relative et de plusieurs effets particuliers.
- Ces branches ne suffisent pas à établir un calcul universel de statistique effective ni l'ordre exact de cumul des boosts, talents, objets, statuts et champ dans le runtime Run & Bun.
- La formule de dégâts exacte, les arrondis, les priorités de modificateurs et les snapshots de vitesse restent à valider dans la source primaire/runtime.
- Il faut donc séparer les règles de scoring Run & Bun déjà vérifiées de l'implémentation technique indépendante ci-dessous.

**Statut Run & Bun : SOURCE_VERIFIED** pour les heuristiques de dégâts/KO/vitesse déjà transcrites ; **SOURCE SILENT / UNKNOWN** pour le pipeline exhaustif des statistiques effectives.

### B. Battle Planner communautaire — données de calcul et limites IA

Dépôt secondaire SynchEleven/rnb-calc-ultimate, commit épinglé 830b4c1f807299f25f7d8d88ed6f393e099e236e.

- Le scorer consomme les objets de dégâts/distributions produits en amont par le calculateur ; il ne reconstruit pas un pipeline complet de statistiques à partir des boosts bruts dans chaque branche de score.
- Dans calc/src/ai.ts, la comparaison de vitesse utilise notamment `attacker.stats.spe >= defender.stats.spe` (égalité traitée comme avantage IA dans cette branche). La variable `aiFaster` est aussi dérivée de `fastestSide`.
- Des heuristiques lisent directement les niveaux `boosts` pour des décisions spécifiques (ex. attaque déjà à +6, boosts offensifs présents, seuils défensifs) ; ces lectures directes ne sont pas équivalentes à une statistique effective incluant tous les modificateurs.
- Le fichier calc/src/ai.ts contient des cas ciblés pour Contrary/Unaware et des estimations de dégâts calculées via calculateSMSSSV ; il ne démontre pas que chaque score recalcule toutes les combinaisons d'objets, talents, statuts, boosts et effets de champ.
- La comparaison de vitesse au niveau du scorer ne démontre pas, à elle seule, la gestion universelle de Trick Room, priorités, égalités, capacités de priorité ou changements de vitesse au cours d'un tour.

**Statut : SECONDARY_IMPLEMENTATION / PRECOMPUTED_DAMAGE_AND_STATS / PARTIAL_AI_HEURISTICS.** Ce dépôt n'est pas l'oracle du runtime Run & Bun.

### C. Pokémon Showdown Gen 9 — calcul d'une statistique effective

Révision indépendante épinglée : afbe26a9c78cc285ce394a07bd4b69607ef8b91b, fichiers sim/pokemon.ts, sim/battle.ts, data/abilities.ts et data/items.ts.

**1. Séquence visible dans Pokemon.getStat**
1. Partir de la statistique stockée (storedStats), calculée depuis les données du Pokémon et sa configuration.
2. Si les boosts sont inclus, obtenir la table de boosts. Sauf mode unmodified, déclencher ModifyBoost sur une copie de cette table : Unaware et autres effets peuvent modifier la vue utilisée sans muter pokemon.boosts.
3. Appliquer le multiplicateur de niveau de boost, avec bornes -6 à +6 et table Gen 9 (1, 1,5, 2, 2,5, 3, 3,5, 4 ; valeurs négatives divisent).
4. Sauf mode unmodified, déclencher l'événement propre à la statistique (ModifyAtk, ModifyDef, ModifySpA, ModifySpD, ModifySpe) pour talents, objets et autres modificateurs.
5. Pour la Vitesse, appliquer ensuite la borne supérieure du moteur prévue par ce chemin.
- Les paramètres unboosted et unmodified changent le calcul demandé : ils ne doivent pas être confondus avec une statistique de combat ordinaire.
- getActionSpeed() et la résolution de priorité sont des chemins dédiés ; ne pas remplacer l'ordre d'action par une comparaison naïve de storedStats.spe.

**2. Exemples de modificateurs de statistiques**
- Huge Power : double l'Attaque via ModifyAtk.
- Guts : multiplie l'Attaque par 1,5 si le Pokémon a un statut.
- Hustle : augmente l'Attaque physique par un multiplicateur appliqué directement et modifie aussi la précision des attaques physiques via un événement distinct.
- Defeatist : divise Attaque et Attaque Spéciale par deux à 50 % PV ou moins.
- Fur Coat : double Défense ; Ice Scales réduit les dégâts spéciaux à un autre stade du pipeline de dégâts, ce n'est pas un simple doublement de SpD.
- Choice Band : multiplie Atk par 1,5 ; Choice Specs : SpA par 1,5 ; Choice Scarf : Spe par 1,5. Les effets Dynamax explicitement testés dans ces handlers suspendent le multiplicateur.
- Assault Vest multiplie SpD par 1,5 et désactive les mouvements de statut selon son handler ; Eviolite multiplie Def et SpD par 1,5 uniquement si l'espèce est admissible.
- Adaptability modifie le STAB via ModifySTAB, pas la statistique Atk/SpA.
- Tinted Lens intervient dans ModifyDamage selon l'efficacité de type ; ce n'est pas une modification de statistique.
- Protosynthesis et Quark Drive activent un volatile de boost lié à la condition de terrain/météo ; le choix de la statistique concernée et son application doivent rester séparés des boosts de niveau ordinaires. Booster Energy et les conditions de fin de volatile sont à considérer dans les tests.
- Cette liste illustre des étapes différentes : statistiques, précision, STAB, dégâts finaux et états conditionnels ne sont pas interchangeables.

**3. Vitesse effective et ordre d'action**
- La Vitesse effective peut intégrer boosts et événements ModifySpe (Choice Scarf, effets de statut, talents et effets de champ).
- L'ordre d'action ne se réduit pas à la Vitesse : priorité du mouvement, modificateurs de priorité, Trick Room, égalités et règles de tri du moteur interviennent aussi.
- Le moteur prépare une vitesse d'action pour la file ; certaines phases réordonnent les actions restantes selon leurs règles. Ce comportement mécanique ne signifie pas que l'IA rescrore ses choix.
- Les comparaisons de vitesse doivent être prises au moment prévu par le moteur ; après un changement d'état, une nouvelle lecture peut être nécessaire selon la phase.

### D. Taxonomie : ne pas mélanger les couches

| Couche | Exemples | Ce qui est modifié |
|---|---|---|
| Statistique de base/stockée | base stats, EV/IV, nature/niveau | Valeur source de calcul |
| Boost de niveau | +Atk, -Spe | Multiplicateur par rang |
| Vue de boosts | Unaware | Boosts considérés pendant un calcul |
| Modificateur de statistique | Huge Power, Guts, Choice Scarf | Atk/SpA/Def/Spe effectifs |
| Précision | Hustle | Chance de toucher, pas la statistique Atk |
| STAB | Adaptability | Bonus de dégâts |
| Modificateur de dégâts | Tinted Lens, Ice Scales | Dégâts calculés, sans mutation de stat |
| Ordre d'action | priorité, Trick Room, vitesse | Rang/ordre de résolution |

### E. Contrat de conception pour Sunset Arise

1. Créer un point d'accès unique getEffectiveStat(combatant, stat, context) qui expose les étapes et retourne une valeur traçable.
2. Garder base/stored stat, stored boosts, contextual boost view, stage multiplier, ability/item/status/field modifier et effective stat dans des champs/logs distincts.
3. Séparer calcul d'Attaque/Défense, précision, STAB, efficacité de type, réduction/augmentation de dégâts et immunité.
4. Faire calculer dégâts et probabilités de K.-O. avec les valeurs effectives pertinentes pour le mouvement, la cible, le tour et le contexte de champ.
5. Utiliser une fonction dédiée à la vitesse effective et une résolution d'ordre distincte : priorité → modificateurs de priorité → vitesse contextuelle → Trick Room/égalité → file moteur.
6. Ne pas lire directement boosts.atk comme substitut à Atk effective ; une heuristique peut examiner le niveau stocké, mais doit nommer cette intention.
7. Définir les snapshots : état pré-tour, avant chaque action, après switch-in, après boost/riposte, et après K.-O. ; expliciter quand les valeurs de vitesse sont recalculées.
8. Les objets Choice, statuts, talents conditionnels et effets de terrain doivent être évalués dans leur contexte réel ; ne pas cumuler un modificateur déjà intégré dans une valeur pré-calculée.
9. Ajouter des tests de comparaison entre statistique brute, boostée, effective et dégâts obtenus, avec logs de chaque facteur et des arrondis.

### F. Probes runtime à conserver

1. Huge Power + Choice Band + boosts d'Atk : vérifier ordre et arrondis.
2. Guts avec statut et Choice Band ; vérifier non-double comptage et dégâts finaux.
3. Defeatist exactement à 50 % PV et juste au-dessus.
4. Fur Coat contre attaque physique ; Ice Scales contre attaque spéciale ; vérifier couche distincte.
5. Unaware contre cible boostée, puis changement de cible : boosts stockés inchangés et vue contextuelle correcte.
6. Choice Scarf avec boosts de Vitesse, paralysie et Trick Room ; vérifier ordre effectif.
7. Hustle : Atk et précision traitées indépendamment.
8. Adaptability + STAB et Tinted Lens sur résistance : vérifier que les modificateurs ne sont pas rangés dans la statistique.
9. Protosynthesis/Quark Drive avec soleil/terrain électrique, Booster Energy, changement météo/terrain et switch.
10. Effets qui changent la vitesse après la première action : vérifier le réordonnancement mécanique des actions restantes et l'absence de rescoring implicite.
11. Vérifier l'égalité de vitesse, priorité et Trick Room.
12. Comparer valeur affichée, valeur utilisée par dégâts et valeur utilisée pour ordre d'action ; tracer tout écart.

### G. Conclusion IA2 et limites

Le calcul tactique doit partir des statistiques réellement effectives, pas des seuls boosts stockés ni d'une valeur de vitesse brute. Showdown Gen 9 distingue la lecture contextuelle des boosts (ModifyBoost), le multiplicateur de rang, les modificateurs propres à chaque statistique et les couches ultérieures de précision, STAB et dégâts. Les objets et talents cités montrent pourquoi une unique variable « attaque » ou « vitesse » non qualifiée est insuffisante.

Le Battle Planner consomme des dégâts et statistiques pré-calculés, tout en consultant parfois directement les boosts bruts ; sa comparaison de vitesse est une heuristique partielle. Run & Bun 1.07 documente des règles tactiques, mais son pipeline runtime exhaustif demeure UNKNOWN. **P1.11 reste ouverte : cette tranche est documentaire, sans validation runtime ni arbitrage propriétaire.**

**Statuts :** Run & Bun = SOURCE_VERIFIED sur heuristiques antérieures / UNKNOWN sur pipeline exhaustif ; Battle Planner = PRECOMPUTED_DAMAGE_AND_STATS / PARTIAL_AI_HEURISTICS ; Showdown = GEN9_REFERENCE_IMPLEMENTATION, lecture statique ; runtime Sunset Arise = NON TESTÉ. Aucun test, build, benchmark ou runtime exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts.

## 11.78. Tranche 46 — pipeline des dégâts, efficacité de type, STAB, arrondis et immunités

**Question :** comment passer d'une attaque candidate à une distribution de dégâts exploitable pour estimer un K.-O., sans confondre puissance, statistiques, immunité, multiplicateurs et arrondis ?

### A. Run & Bun 1.07 — preuves et inconnues

- Les sections antérieures de la matrice transcrivent des scores d'attaque basés sur des estimations de dégâts, des branches de meilleure attaque, des bonus de K.-O. et des cas probabilistes.
- Le guide 1.07 ne suffit pas à établir le pipeline runtime exact : formule complète, ordre de tous les modificateurs, précision des arrondis, jets aléatoires, effets de type et couches de dégâts finaux.
- Les règles de scoring (ex. bonus de meilleure attaque ou bonus K.-O.) sont une couche au-dessus des dégâts estimés ; elles ne doivent pas être utilisées comme substitut au calcul des dégâts.
- Les immunités et échecs conditionnels doivent être traités avant d'interpréter une distribution : une attaque qui ne peut pas toucher ne doit pas être considérée comme un faible jet de dégâts.

**Statut Run & Bun : SOURCE_VERIFIED** pour les heuristiques de score de dégâts/KO déjà transcrites ; **SOURCE SILENT / UNKNOWN** pour l'algorithme runtime exhaustif et ses arrondis.

### B. Battle Planner communautaire — pipeline effectivement observé

Dépôt secondaire SynchEleven/rnb-calc-ultimate, commit épinglé 830b4c1f807299f25f7d8d88ed6f393e099e236e, fichier calc/src/mechanics/gen789.ts.

1. Prépare les états météo, formes, objets, Wonder Room et capacités conditionnant le contexte.
2. Détermine le type effectif du mouvement pour les capacités de conversion de type et certains mouvements spéciaux.
3. Calcule l'efficacité contre les types de la cible, avec cas Tera, Ring Target, Iron Ball et Thousand Arrows.
4. Retourne sans dégâts dans plusieurs cas d'immunité ou d'échec conditionnel : Wonder Guard, absorptions, Levitate, Air Balloon, Bulletproof, Soundproof, protection de priorité par terrain Psychic, et autres cas dédiés.
5. Traite séparément les dégâts fixes et mouvements à formule spéciale (Final Gambit, Guardian of Alola, Super Fang/Nature's Madness) ; ils ne passent pas tous par le pipeline standard.
6. Calcule puissance de base, attaque et défense appropriées, puis dégâts de base.
7. Applique des couches intermédiaires : spread en multi-cibles, Parental Bond, météo, critique.
8. Prépare STAB et modificateurs finaux ; calcule une distribution de 16 valeurs par mouvement.
9. Traite certains mouvements multi-tours/baisses de statistiques avec une simulation spécifique.

**Limites constatées :**
- Le planner est un calculateur communautaire secondaire, pas une preuve du moteur Run & Bun.
- Son chemin comporte des simplifications et des cas dédiés ; le fait qu'un cas soit implémenté ne prouve pas une couverture universelle.
- La fonction retourne immédiatement pour certaines immunités et échecs, ce qui est correct pour ces branches, mais les exceptions doivent être auditées mouvement par mouvement.
- Le calculateur et le scorer IA sont distincts : le scorer reçoit des distributions et ajoute ensuite ses préférences/bonus. Un bonus de score ne représente pas un multiplicateur de dégâts.

**Statut : SECONDARY_IMPLEMENTATION / DAMAGE_PIPELINE_PARTIAL / 16_ROLL_DISTRIBUTION.** Non-oracle Run & Bun.

### C. Pokémon Showdown Gen 9 — ordre des opérations vérifié dans le code

Révision épinglée afbe26a9c78cc285ce394a07bd4b69607ef8b91b, fichier sim/battle-actions.ts (chemin getDamage et modifyDamage).

**1. Préparation et dégâts de base**
- Le moteur détermine le mouvement actif et sa puissance, puis déclenche l'événement BasePower.
- Il choisit l'attaquant/défenseur statistiques selon les overrides du mouvement et sa catégorie (physique/spéciale).
- Il détermine les boosts offensifs/défensifs applicables ; un coup critique peut ignorer les pénalités offensives et les boosts défensifs positifs selon les flags du mouvement.
- Il calcule les statistiques via calculateStat, puis applique les événements ModifyAtk/ModifySpA et ModifyDef/ModifySpD.
- La formule de base est calculée avec troncatures successives : tr(tr(tr(tr(2 * level / 5 + 2) * basePower * attack) / defense) / 50).
- Les dégâts de base sont ensuite transmis à modifyDamage. Les exceptions à dégâts fixes ou effets spéciaux ne doivent pas être forcées dans cette formule.

**2. Couches de modifyDamage observées**
1. Ajout de 2 aux dégâts de base.
2. Modificateur spread (0,75 en double ordinaire ; 0,5 en free-for-all) ou branche Parental Bond selon le cas.
3. Événement de modification météo.
4. Multiplicateur critique (Gen 6+ : 1,5 dans ce chemin).
5. Facteur aléatoire appliqué par le randomizer.
6. STAB, puis événement ModifySTAB (sauf type ???).
7. Efficacité de type : multiplicateur ×2 par palier super efficace ; division par 2 avec troncature par palier résisté ; le typeMod est borné dans ce chemin.
8. Brûlure : réduction des attaques physiques, sauf Guts et exceptions de génération/mouvement.
9. Événement final ModifyDamage (objets/talents et autres effets de dégâts finaux).
10. Cas de bypass Protect, plancher de dégâts minimal selon génération, puis troncature 16 bits finale.

L'ordre est celui du chemin de code Gen 9 étudié ; ne pas le présenter comme une formule universelle toutes générations ou tous moteurs.

**3. Immunités et résultats distincts**
- L'efficacité de type est évaluée par runEffectiveness ; les effets d'immunité et de blocage peuvent aussi intervenir dans les étapes de ciblage/hit et via les événements TryHit/Immunity.
- Le chemin de dégâts peut retourner un nombre, zéro, false, null ou undefined selon la couche et la signification moteur ; ces états ne sont pas équivalents.
- Une immunité n'est pas une résistance très forte : elle doit produire un résultat non-touché/aucun dégât, avec la cause enregistrée.
- Les absorptions, Wonder Guard, immunités de type, protections de priorité et conditions spéciales doivent conserver leur cause pour expliquer pourquoi l'attaque est invalidée.
- Le calcul de dégâts ne suffit pas à décider si le mouvement touche : précision, protection, redirection, état de cible et effets de mouvement restent des étapes connexes distinctes.

### D. Comparaison et enseignements

| Sujet | Battle Planner secondaire | Showdown Gen 9 |
|---|---|---|
| Type effectif du mouvement | conversion de type explicite | événement/type du mouvement dans le moteur |
| Immunités | nombreux retours anticipés | pipeline d'événements et validation de hit |
| Dégâts de base | helpers puissance/attaque/défense | getDamage + calculateStat + troncatures |
| Spread | 0,75 sur cibles spread admissibles | 0,75 double ordinaire, 0,5 FFA |
| Critique | facteur 1,5 Gen 9 | facteur 1,5 Gen 6+ dans chemin étudié |
| Randomisation | 16 jets dans la sortie | randomizer moteur |
| STAB | calcul dédié, Adaptability/Tera | ModifySTAB |
| Efficacité de type | multiplicateurs et exceptions | palier +2 / divisions successives par 2 |
| Modificateurs finaux | finalMods chainés | événement ModifyDamage |
| Résultat | distribution de dégâts | dégâts résolus par moteur |

Les ressemblances ne prouvent pas que Run & Bun utilise l'un ou l'autre. Les écarts d'arrondi et d'ordre sont précisément ce qui doit être validé sur source primaire/runtime.

### E. Contrat de conception Sunset Arise

1. Séparer canHitTarget / résolution immunité, getMoveTypeAndBasePower, getEffectiveAttackDefense, getBaseDamage, applyDamageModifiers, rollDamage et resolveDamage.
2. Faire retourner un résultat structuré : mouvement valide, cible légale, immunité/cause, type effectif, puissance effective, stats utilisées, dégâts de base, étapes de modificateurs, jet, dégâts finaux.
3. Distinguer les dégâts fixes, proportionnels, multi-coups, multi-cibles et mouvements spéciaux des attaques standard.
4. Conserver les arrondis à chaque étape du moteur de référence choisi ; ne pas remplacer par un seul flottant puis arrondir à la fin.
5. Appliquer le spread seulement si les conditions de cible et de nombre de cibles le justifient ; ne pas appliquer le facteur à un coup mono-cible.
6. Séparer critique, variance aléatoire, STAB, efficacité de type, brûlure, objets/talents finaux et protection.
7. Représenter explicitement immunité, blocage, échec, zéro dégât et dommage positif comme des résultats différents.
8. Calculer les probabilités de K.-O. à partir de la distribution finale réellement admissible : nombre de jets qui atteignent les PV restants / nombre de jets possibles, avec précision et éligibilité du mouvement traitées séparément.
9. Pour plusieurs tours, propager les PV et états après chaque attaque ; ne pas sommer des dégâts min/max indépendants.
10. Garder les bonus du scorer IA (meilleure attaque, K.-O., effets secondaires) hors du moteur de dégâts.
11. Journaliser l'ordre des modificateurs et chaque troncature afin de pouvoir comparer une attaque donnée avec les traces du moteur de référence.
12. Ne pas déclarer le pipeline Run & Bun fidèle avant fixtures de référence vérifiées, tests de distributions et validation runtime.

### F. Matrice de probes à prévoir

- STAB simple, double type, Adaptability, changement de type et Tera.
- Double résistance, double faiblesse, immunité simple et immunité par capacité/objet.
- Attaque physique et spéciale, brûlure, Guts, Facade.
- Critique activé/désactivé et boosts offensifs/défensifs ignorés.
- Météo favorable/défavorable, terrain, objets défensifs et modificateurs finaux.
- Attaque spread touchant une puis plusieurs cibles en double.
- Dégâts fixes, dégâts proportionnels, multi-coups et mouvements à puissance variable.
- PV restants exactement égaux à un jet, juste au-dessus et juste au-dessous.
- Valeurs frontières pour chaque troncature et facteur aléatoire.
- Probabilité de K.-O. combinant précision, critique, immunité et distribution.
- Comparaison des 16 jets avec la référence communautaire puis, si accessible, les résultats Run & Bun.
- Vérifier que le score tactique n'altère jamais les dégâts calculés.

### G. Conclusion IA2 et limites

Le pipeline doit être un moteur de calcul explicable, séparé du scorer. Showdown Gen 9 fournit une référence indépendante détaillée pour l'ordre des étapes et les troncatures ; le Battle Planner fournit un calculateur secondaire avec distributions et nombreuses branches explicites. Aucun des deux ne démontre le comportement runtime exact de Run & Bun.

La règle d'architecture la plus importante est de ne pas confondre immunité, échec, dégâts nuls, dégâts fixes et dégâts aléatoires ; et de ne pas confondre calcul de dégâts et bonus de score IA. La probabilité de K.-O. doit être calculée sur la distribution finale admissible, pas sur un maximum théorique isolé.

**Statuts :** Run & Bun = SOURCE_VERIFIED sur heuristiques de scoring déjà transcrites / UNKNOWN sur pipeline runtime ; Battle Planner = SECONDARY_IMPLEMENTATION / DAMAGE_PIPELINE_PARTIAL / 16_ROLL_DISTRIBUTION ; Showdown = GEN9_REFERENCE_IMPLEMENTATION, lecture statique ; runtime Sunset Arise = NON TESTÉ. Aucun test, build, benchmark ou runtime exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts.

## 11.79. Tranche 47 — coups critiques, multi-coups et probabilités de K.-O.

**Question :** comment évaluer les dégâts et la probabilité réelle de K.-O. lorsque le mouvement peut critiquer, toucher plusieurs fois ou s'arrêter avant le nombre maximal de coups ?

### A. Run & Bun 1.07 — preuve et limite

- Les sections antérieures documentent des estimations de dégâts, des cas probabilistes de K.-O. et des bonus de score lorsque l'attaque candidate peut mettre K.-O.
- Les éléments primaires actuellement transcrits ne suffisent pas à établir la distribution exacte des critiques, leur éventuel tirage par coup, les distributions du nombre de coups, ni la propagation des PV après chaque coup.
- Ne pas assimiler une branche de score « peut K.-O. » à une probabilité de K.-O. ; le score peut utiliser une condition binaire et des bonus heuristiques.
- Les sources Run & Bun consultées restent silencieuses sur le pipeline complet critique × précision × nombre de coups × dégâts par coup × K.-O. anticipé. **UNKNOWN** pour ce runtime.

### B. Battle Planner communautaire — comportements observés

Dépôt secondaire SynchEleven/rnb-calc-ultimate, commit épinglé 830b4c1f807299f25f7d8d88ed6f393e099e236e.

**1. Coups critiques**
- Dans calc/src/mechanics/gen789.ts, le calculateur utilise un booléen move.isCrit et applique le multiplicateur critique si la cible n'a pas Battle Armor, Shell Armor ou Magma Armor.
- Cette branche ne calcule pas une distribution de probabilité de critique par ratio ; elle calcule le scénario critique déterminé par le booléen du mouvement.
- Le fichier calc/src/ai.ts contient des heuristiques spécifiques pour certains mouvements à haut taux de critique, avec un bonus probabiliste de score distinct. Ce bonus n'est pas une distribution complète des dégâts critiques/non critiques.
- Un autre traitement retire un multiplicateur de 1,5 du maximum de dégâts dans certaines vérifications de K.-O., avec ajustement Sniper ; un commentaire précise que le traitement garanti critique reste à corriger. Cette approximation n'est pas un modèle général de probabilité de critique.

**2. Multi-coups**
- getMultiHitCount dans calc/src/ai.ts classe certains mouvements dans des groupes fixes de deux ou trois coups ; Skill Link force cinq coups pour un sous-ensemble codé.
- Le traitement IA multiplie une distribution de dégâts d'un coup par le nombre de coups déterminé, puis restaure ensuite les dégâts d'affichage. Il ne simule donc pas systématiquement chaque coup avec ses propres événements, précision, PV restants, K.-O. intermédiaire et effets déclenchés.
- Triple Axel reçoit une branche spécifique : calculs séparés avec puissances 20, 40 et 60, puis addition des tableaux de jets par index. Cette construction ne constitue pas une exploration générale de toutes les combinaisons possibles de jets par coup.
- Le calculateur mécanique peut produire des distributions de dégâts d'un coup ; la couche IA simplifie ensuite certains multi-coups. Il faut conserver cette distinction.

**3. Distribution et score de K.-O.**
- Le scorer construit des distributions à partir des jets de dégâts, combine les choix de mouvements et calcule des probabilités de préférences/score.
- Pour le bonus K.-O., plusieurs branches comparent le maximum des jets (highestRoll) aux PV restants : c'est une condition « au moins un jet peut tuer », pas la probabilité exacte de K.-O.
- Des TODO explicites signalent des limites pour Explosion, Final Gambit et Rollout ; d'autres cas spéciaux ne sont pas couverts par une distribution générale.
- Le dépôt secondaire n'est ni l'oracle Run & Bun ni une simulation complète du combat.

**Statut : SECONDARY_IMPLEMENTATION / BOOLEAN_CRIT_INPUT / SIMPLIFIED_MULTI_HIT_AI / MAX_ROLL_KO_HEURISTIC.**

### C. Pokémon Showdown Gen 9 — résolution moteur indépendante

Révision épinglée afbe26a9c78cc285ce394a07bd4b69607ef8b91b, fichier sim/battle-actions.ts.

**1. Critiques**
- getDamage lit ModifyCritRatio, borne le ratio de critique, puis utilise un tirage aléatoire selon la table Gen 9 du chemin étudié : ratio 0 sans chance additionnelle ; ratio 1 = 1/24 ; ratio 2 = 1/8 ; ratio 3 = 1/2 ; ratio 4 = garanti, sous réserve de CriticalHit et des effets qui bloquent/modifient le critique.
- Les critiques affectent aussi le calcul des boosts offensifs/défensifs pris en compte : le chemin ignore les pénalités offensives et les boosts défensifs positifs, sauf règles/flags spécifiques.
- Le multiplicateur Gen 6+ est 1,5 dans le chemin standard étudié ; les capacités/objets et mouvements peuvent modifier ou empêcher le résultat.
- Il faut séparer probabilité de critique, état critique obtenu, modificateur des statistiques, multiplicateur de dégâts et dégâts finaux.

**2. Multi-coups**
- hitStepMoveHitLoop détermine le nombre de coups ; pour certains mouvements 2–5 coups, Gen 5+ utilise la distribution 35 % / 35 % / 15 % / 15 % pour 2 / 3 / 4 / 5 coups, avec branche Loaded Dice.
- La boucle appelle le traitement de touche/dégâts à chaque coup et met à jour le total, les dégâts de chaque coup et les événements.
- La boucle peut s'arrêter si la cible n'a plus de PV, si l'attaquant est mis K.-O., si le coup échoue, ou si une règle de mouvement interrompt la séquence. Certains mouvements appliquent une précision distincte aux coups successifs.
- Les dégâts par coup sont comptabilisés séparément pour Counter, Metal Burst et Mirror Coat ; le total est accumulé pour les effets comme le recul. Les K.-O. sont résolus après la boucle selon les règles de génération.
- Une simple multiplication du dégât maximal d'un coup par le nombre maximal de coups n'est donc pas une estimation universelle.

**3. Probabilité de K.-O.**
- Pour un coup unique, si la distribution finale contient N jets équiprobables et k jets atteignant les PV restants, la probabilité conditionnelle au toucher est k/N. Il faut ensuite intégrer précision, critique et autres branches probabilistes sans compter deux fois les événements.
- Pour multi-coups, il faut construire la distribution du total et des trajectoires de PV, en tenant compte du nombre de coups, des jets par coup, des éventuels tirages de précision, des effets déclenchés et des arrêts précoces. Ne pas supposer l'indépendance si le moteur réutilise un état ou un tirage.
- Distinguer « peut tuer dans le meilleur jet », « K.-O. garanti si le mouvement touche », « probabilité conditionnelle au toucher » et « probabilité globale après précision et critique ».

### D. Taxonomie de résultats à exposer

| Résultat | Signification |
|---|---|
| maxRollCanKO | Au moins un scénario admissible tue |
| minRollGuaranteesKO | Tous les scénarios admissibles tuent |
| koChanceOnHit | Probabilité K.-O. conditionnelle au toucher |
| koChanceOverall | Probabilité après précision, critique et autres événements |
| hitCountDistribution | Probabilité de chaque nombre de coups |
| multiHitDamageDistribution | Distribution du total réellement résolu |
| earlyStopBranches | Arrêt par K.-O., échec ou effet intermédiaire |

### E. Contrat de conception Sunset Arise

1. Représenter les critiques comme des branches probabilistes explicites : ratio, modificateurs, blocages, état critique et effets sur les statistiques/dégâts.
2. Distinguer calcul de dégâts critique et non critique ; agréger les distributions pondérées seulement après calcul de chaque branche.
3. Représenter le nombre de coups comme une distribution, pas comme un simple entier maximal, lorsque le mouvement/runtime le requiert.
4. Simuler chaque coup dans une boucle d'état : précision si requise, dégâts, PV restants, effets par coup, K.-O. et conditions d'arrêt.
5. Pour chaque coup, utiliser les valeurs d'état pertinentes ; ne pas supposer que tous les coups partagent les mêmes stats, boosts, cibles ou effets secondaires.
6. Pour les multi-coups, calculer la distribution du total par convolution/énumération des branches admissibles, avec dépendances et arrêts précoces explicites.
7. Calculer maxRollCanKO, minRollGuaranteesKO, koChanceOnHit et koChanceOverall séparément.
8. Intégrer précision, critique et nombre de coups sans double comptage ; indiquer clairement les probabilités conditionnelles.
9. Garder le bonus de score IA séparé de la probabilité réelle de K.-O. ; le meilleur jet peut alimenter une heuristique si elle est explicitement nommée.
10. Ajouter des fixtures pour coups fixes, 2–5 coups, Skill Link, Loaded Dice, Triple Axel, précision multi-coups, critique garanti/probabiliste/bloqué, Focus Sash/Sturdy et K.-O. au milieu de séquence.
11. Ne pas déclarer le modèle Run & Bun fidèle sans observation primaire/runtime des distributions et des séquences.

### F. Probes prioritaires

- Coup unique : 16 jets, PV seuil exactement au jet, au-dessus et au-dessous.
- Critique ratio 0–4, effets augmentant le ratio, blocage par talent, Sniper et effets qui modifient le critique.
- Mélange critique/non critique : vérifier pondération et probabilité globale.
- Multi-coups fixes 2 et 3 ; variables 2–5 ; Loaded Dice et Skill Link.
- Triple Axel : puissance et précision par coup, arrêt si un coup manque.
- K.-O. au premier coup : vérifier arrêt et nombre de coups réellement résolus.
- Effets par coup : baisses/hausses, contact, capacités de riposte, objets consommés.
- Sturdy, Focus Sash, Endure, Substitute et effets de survie.
- Vérifier les distributions jointes, leurs probabilités totales (=1) et les résultats conditionnels/globaux.
- Comparer les trajectoires Showdown et calculateur secondaire ; ne pas les assimiler à Run & Bun.

### G. Conclusion IA2 et limites

La principale faiblesse identifiée dans le Battle Planner n'est pas son calculateur de dégâts unitaires mais la simplification de la couche IA : booléen critique, multi-coups souvent ramenés à un multiplicateur fixe, et bonus K.-O. fondé sur le maximum des jets. Showdown résout au contraire les coups successifs dans une boucle d'état et expose des règles probabilistes distinctes. Cette référence ne prouve toujours pas le comportement de Run & Bun.

Pour Sunset Arise, la probabilité de K.-O. doit venir de branches probabilistes résolues et d'une distribution finale, tandis que le score IA peut conserver séparément des heuristiques « potentiel de K.-O. » si elles sont documentées.

**Statuts :** Run & Bun = SOURCE_VERIFIED sur heuristiques de scoring antérieures / UNKNOWN sur pipeline critique et multi-coups ; Battle Planner = SECONDARY_IMPLEMENTATION / BOOLEAN_CRIT_INPUT / SIMPLIFIED_MULTI_HIT_AI / MAX_ROLL_KO_HEURISTIC ; Showdown = GEN9_REFERENCE_IMPLEMENTATION, lecture statique ; runtime Sunset Arise = NON TESTÉ. Aucun test, build, benchmark ou runtime exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts.


## 11.80. Tranche 48 — précision, esquive, effets de toucher et articulation avec les multi-coups

**Question :** comment évaluer la chance qu'une attaque touche réellement, puis intégrer les coups réussis à la probabilité de K.-O. sans double compter les jets ?

### A. Run & Bun 1.07 — preuve et inconnues

- Les éléments Run & Bun 1.07 déjà transcrits décrivent des choix d'attaques, des estimations de dégâts et des bonus de score K.-O. ; ils ne suffisent pas à reconstituer un pipeline complet de précision/esquive.
- Aucune preuve primaire contrôlée dans le corpus actuellement transcrit n'établit l'ordre exact des modificateurs de précision, le traitement des stages accuracy/evasion, les effets météo/talents/objets, ou la granularité du jet de précision pour chaque multi-coup.
- Ne pas présenter le pipeline Showdown comme celui de Run & Bun. **SOURCE SILENT / UNKNOWN** pour l'intégration runtime exacte Run & Bun.

### B. Battle Planner communautaire — limites du chemin IA inspecté

Dépôt secondaire SynchEleven/rnb-calc-ultimate, commit épinglé 830b4c1f807299f25f7d8d88ed6f393e099e236e, fichier calc/src/ai.ts.
- Le chemin de scoring inspecté expose des listes de mouvements multi-coups et une fonction de calcul de dégâts, mais calculateHighestDamage comporte un TODO explicite indiquant que les mouvements multi-coups doivent encore être corrigés.
- Les recherches ciblées dans le chemin calc/src/ai.ts n'ont pas mis en évidence de pipeline complet de probabilité de toucher intégrant stages accuracy/evasion, modificateurs de talent/objet, météo et précision répétée par coup. Cette observation est limitée au chemin inspecté, pas une preuve d'absence dans tout le dépôt.
- La couche de scoring ne doit donc pas être utilisée comme oracle pour la chance réelle de toucher. Statut : **SECONDARY_IMPLEMENTATION / ACCURACY_PIPELINE_NOT_ESTABLISHED / MULTI_HIT_ACCURACY_LIMITED**.

### C. Pokémon Showdown Gen 9 — pipeline observé

Révision épinglée afbe26a9c78cc285ce394a07bd4b69607ef8b91b, sim/battle-actions.ts, data/abilities.ts, data/items.ts.

**1. Ordre général d'une attaque**
- Le pipeline de hit construit des étapes ordonnées : validation de cible/type, immunités propres au mouvement, précision, protection, vol éventuel de boosts, puis boucle des coups.
- Dans le chemin Gen 9 étudié, la précision générale est vérifiée avant la boucle multi-coups. Une fois manquée, la séquence ne passe pas aux dégâts.
- La vérification de précision est distincte des contrôles de cible légale, immunité de type, immunité propre au mouvement, protection et résolution des dégâts. « Ne touche pas » peut donc avoir plusieurs causes, à ne pas réduire à une simple probabilité d'échec.

**2. Calcul de précision et stages**
- Le moteur commence avec move.accuracy, puis appelle l'événement ModifyAccuracy.
- Il combine les boosts accuracy de l'attaquant et evasion de la cible ; les stages sont lus via ModifyBoost, chacun borné à [-6, +6], puis la différence est bornée à [-6, +6].
- Pour le chemin Gen 9 étudié, stage combiné positif : précision × (3 + stage) / 3 ; stage négatif : précision × 3 / (3 - stage), avec troncature du résultat.
- move.ignoreAccuracy et move.ignoreEvasion permettent de neutraliser séparément les deux côtés de cette combinaison. Les flags spécifiques du mouvement et les exceptions moteur restent prioritaires.
- Le résultat passe ensuite par l'événement Accuracy; sauf résultat spécial true, le moteur tire randomChance(accuracy, 100).
- alwaysHit et certains cas spéciaux bypassent le tirage normal ; les attaques OHKO suivent une branche dédiée et ne doivent pas être traitées comme des mouvements à précision ordinaire.

**3. Modificateurs externes vérifiés dans les données Gen 9**
- Compound Eyes : augmente la précision via ModifyAccuracy (×5325/4096).
- Hustle : augmente l'Attaque physique (×1,5) mais réduit séparément la précision des mouvements physiques (×3277/4096). Ne pas confondre son effet statistique et son effet de précision.
- Sand Veil : réduit la précision adverse sous Sandstorm (×3277/4096) ; Snow Cloak : même famille sous Hail/Snowscape.
- Illuminate : empêche certaines baisses d'accuracy et marque les mouvements pour ignorer l'esquive.
- No Guard : force le résultat de précision à true pour les attaques concernées par son porteur et neutralise certaines invulnérabilités ; ce n'est pas simplement un bonus numérique de précision.
- Wide Lens : modifie la précision à la source (×4505/4096).
- Zoom Lens : bonus à la source (×4915/4096) si la cible n'a pas encore agi selon la file moteur.
- Bright Powder et Lax Incense : réduisent la précision de l'attaque reçue (×3686/4096).
- Micle Berry : effet temporaire consommable qui augmente la précision d'une attaque admissible (×4915/4096).
- Les modificateurs s'appliquent par événements ordonnés ; ne pas additionner naïvement leurs pourcentages. Les chaînes de modificateurs et troncatures du moteur doivent être conservées.

**4. Multi-coups et précision par coup**
- La précision générale est vérifiée avant la boucle des coups.
- Pour les mouvements marqués multiaccuracy (ex. familles à précision distincte par coup comme Triple Kick), le moteur recalcule accuracy/evasion et refait un jet avant les coups suivants ; un échec interrompt la boucle.
- Les mouvements multi-coups ordinaires ne doivent pas recevoir automatiquement un jet indépendant par coup si le moteur ne le fait pas.
- Le nombre de coups, les jets de précision par coup, les dégâts et les arrêts précoces forment des branches liées. La probabilité d'obtenir n coups ne peut être calculée en multipliant mécaniquement la précision par n sans connaître la règle du mouvement.

### D. Contrat de conception Sunset Arise

1. Créer un résultat hitCheck distinct de damageResult : cible légale, immunité, blocage, précision effective, stage combiné, modificateurs et cause d'échec.
2. Calculer séparément accuracy et evasion ; respecter les flags ignoreAccuracy/ignoreEvasion et les règles propres au mouvement.
3. Centraliser les modificateurs dans un pipeline ordonné (talents, objets, météo, états de champ, événements), avec chaînes multiplicatives et arrondis documentés.
4. Distinguer précision garantie (alwaysHit/No Guard et exceptions), probabilité numérique et échec déterministe (immunité/protection/cible illégale).
5. Pour un mouvement multi-coups, porter une propriété de politique de précision : un jet pour toute la séquence ou un jet par coup, selon les règles validées du mouvement.
6. Si précision par coup, construire les trajectoires : coup 1 touche, coup 2 touche/manque, etc., et arrêter à la première défaillance selon la règle.
7. Calculer hitChance séparément de koChanceOnHit; puis koChanceOverall en agrégeant les branches jointes de précision, critique, nombre de coups et dégâts.
8. Ne pas multiplier deux fois la précision lorsque le moteur a déjà inclus le jet dans la distribution multi-coups.
9. Journaliser les valeurs avant/après ModifyAccuracy, stages, événements Accuracy, jet et coup concerné.
10. Valider les cas d'ordre de tour (Zoom Lens), objets consommables (Micle Berry), météo, Hustle, No Guard, attaques OHKO, protections et multiaccuracy.
11. Run & Bun runtime exact demeure UNKNOWN tant que la précision et la résolution des multi-coups ne sont pas observées directement.

### E. Taxonomie de résultats

| Résultat | Sens |
|---|---|
| targetLegal | La cible est autorisée par les règles de ciblage |
| hitEligible | Pas d'immunité ou de blocage déterministe |
| effectiveAccuracy | Précision après événements et stages |
| hitChance | Probabilité de passer le contrôle de précision |
| hitCountDistribution | Distribution des coups résolus |
| koChanceOnHit | Probabilité de K.-O. conditionnelle aux branches de toucher |
| koChanceOverall | Probabilité globale, sans double comptage |
| missCause | Stage, talent, objet, météo, règle spéciale ou jet raté |

### F. Probes prioritaires

- Précision de base 100, 90, 70, 50 et valeurs frontières.
- Stages accuracy/evasion de -6 à +6, combinaison opposée, clamp et arrondis.
- ignoreAccuracy, ignoreEvasion, alwaysHit, No Guard et Illuminate.
- Compound Eyes, Hustle, Sand Veil, Snow Cloak, Wide Lens, Zoom Lens, Bright Powder, Lax Incense et Micle Berry.
- Zoom Lens avant/après action de la cible ; Micle Berry consommée et attaque OHKO exclue.
- Précision normale d'un multi-coup et précision répétée pour Triple Kick / multiaccuracy.
- Multi-coups avec miss intermédiaire, K.-O. au milieu, effets par coup et nombre de coups variable.
- Immunité, protection, cible semi-invulnérable et échec déterministe : vérifier qu'ils ne sont pas modélisés comme un simple miss.
- Vérifier que la somme des probabilités jointes (touches, critiques, coups, dégâts, KO) vaut 1 et qu'aucune précision n'est comptée deux fois.

### G. Conclusion IA2 et limites

Le pipeline Gen 9 sépare clairement ciblage, immunités, précision, protection et boucle multi-coups. Il combine les stages accuracy/evasion avec les événements de précision et distingue les mouvements à jet unique des mouvements à précision par coup. Les talents et objets modifient la précision par événements dédiés ; certains effets sont déterministes plutôt que probabilistes.

Le Battle Planner secondaire ne fournit pas, dans le chemin IA inspecté, un oracle fiable de précision et porte un TODO explicite sur les dégâts multi-coups. Run & Bun reste à confirmer. Pour Sunset Arise, l'architecture doit représenter l'éligibilité, la précision et les dégâts dans des couches distinctes, puis agréger les branches jointes pour obtenir la chance réelle de K.-O.

**Statuts :** Run & Bun = UNKNOWN sur pipeline runtime précision/esquive ; Battle Planner = SECONDARY_IMPLEMENTATION / ACCURACY_PIPELINE_NOT_ESTABLISHED / MULTI_HIT_ACCURACY_LIMITED ; Showdown = GEN9_REFERENCE_IMPLEMENTATION, lecture statique ; runtime Sunset Arise = NON TESTÉ. Aucun test, build, benchmark ou runtime exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts.


## 11.81. Tranche 49 — Protect, priorité, contournement des protections et anticipation adverse

**Périmètre :** distinguer (1) la légalité et la résolution mécanique d'une protection, (2) le score Run & Bun attribué au choix Protect, (3) la prévision éventuelle de l'action adverse. Une règle mécanique du moteur ne constitue pas une politique de décision IA.

### A. Run & Bun 1.07 — scoring Protect documenté, menace directe non établie

- La transcription primaire déjà référencée en §11.8.1 et §11.12.4 donne Protect / King's Shield à +6 ; -2 si l'IA subit poison, brûlure, malédiction, attraction, Perish Song, Vampigraine ou Yawn ; +1 si le joueur subit un de ces états ; -1 au premier tour de présence hors double.
- Le filtre refuse Protect si les dégâts secondaires attendus après l'action mettent l'IA K.-O. Après une utilisation au tour précédent, un tirage de 50 % peut attribuer -20 ; après deux tours consécutifs, la protection est refusée (-20). La copie consultée indique que King's Shield suit le même scoring, sans démontrer l'équivalence mécanique des effets propres à chaque move.
- Ces conditions attestent une estimation de l'utilité et du risque résiduel. Elles ne prouvent pas que l'IA simule une distribution des attaques que le joueur pourrait choisir, qu'elle prédit un move précis, ni qu'elle choisit Protect spécifiquement contre une attaque prioritaire.
- La matrice §11.12.4 identifie déjà explicitement comme inconnues la réponse de Protect face à la priorité adverse, la protection du partenaire et les interactions spread en double. Les informations de moveset et le dernier move connu sont des informations observables distinctes d'une commande future non résolue.
- **Statut : SOURCE_VERIFIED** pour les modificateurs de score Protect déjà transcrits ; **UNKNOWN** pour une anticipation complète des attaques adverses et pour la réponse tactique dédiée à la priorité.

### B. Battle Planner communautaire — heuristique Protect et limites de prévision

Révision secondaire épinglée : `SynchEleven/rnb-calc-ultimate` `830b4c1f807299f25f7d8d88ed6f393e099e236e`.

- Dans `calc/src/ai.ts`, la branche Protect / King's Shield / Spiky Shield / Baneful Bunker / Detect commence à la ligne 1271 : elle refuse avec -20 si le filtre `aiProtectLastTwoTurns` ou `getAiDeadToSecondaryDamage(...)` est vrai ; sinon score de base 6, -2 selon `protectDisincentive` ou statut de l'IA, +1 selon `protectIncentive` ou statut du joueur, -1 au premier tour de présence ; une utilisation au tour précédent ajoute une branche -20 à 50 %. Un TODO doubles est placé immédiatement avant le modificateur de premier tour.
- Cette branche consomme des options d'incitation/désincitation et l'état des statuts/historique. Elle ne lit pas, dans ce bloc, une distribution des moves adverses entrants, leur priorité ou une cible de K.-O. adverse calculée pour décider de Protect. Ne pas extrapoler à l'ensemble du dépôt à partir de ce seul bloc.
- Le README du même snapshot présente une prédiction des moves IA en général, mais répertorie explicitement « Protect usage in doubles context » parmi les TODO doubles. Le README n'établit donc pas une politique de protection anticipant les actions dans les doubles.
- `calc/src/mechanics/gen789.ts` traite la protection dans le calcul de dégâts : `breaksProtect`, les mouvements Z, Dynamax et Unseen Fist avec contact sont des exceptions de traversée dans ce calculateur. C'est une règle de simulation des dégâts, pas une preuve que le scorer IA prévoit l'action adverse.
- **Statut : SECONDARY_IMPLEMENTATION / HEURISTIC_PROTECT_SCORE / INCOMING_THREAT_FORECAST_NOT_ESTABLISHED / DOUBLES_TODO.** Le calculateur communautaire n'est pas une preuve du runtime Run & Bun.

### C. Pokémon Showdown Gen 9 — résolution mécanique indépendante

Révision de référence épinglée : `smogon/pokemon-showdown` `afbe26a9c78cc285ce394a07bd4b69607ef8b91b`.

- Protect est un mouvement de statut à priorité +4, marqué `stallingMove`. Sa préparation demande que la file ait encore une action à exécuter et passe par l'événement `StallMove`. La volatile `stall` initialise son compteur à 3 ; chaque protection réussie augmente le dénominateur par facteur 3, produisant une probabilité mécanique de réussite décroissante (1/3, puis 1/9, puis 1/27, etc. dans cette implémentation). Ce mécanisme moteur n'est pas le tirage de scoring 50 % décrit par Run & Bun.
- Les protections personnelles sont des volatiles distinctes (Protect, King's Shield, Spiky Shield, Baneful Bunker, Obstruct, Silk Trap, Burning Bulwark). Le moteur vérifie les exceptions de contournement au point de résolution du coup ; la protection n'est donc pas une simple réduction uniforme de dégâts.
- Les mouvements marqués `breaksProtect` peuvent retirer les volatiles de protection et certaines protections de côté. Feint déclenche son message dédié ; après rupture, le compteur `stall` est supprimé à partir de la génération 6. Les propriétés `breaksProtect`, `isZ` et `isMax` restent des propriétés de mouvement/traitement moteur, à ne pas confondre avec le score IA.
- Des capacités de priorité comme Armor Tail, Dazzling et Queenly Majesty peuvent empêcher certaines attaques prioritaires selon leurs conditions et leur portée ; Unseen Fist peut faire traverser certaines protections aux attaques de contact. Ces contrôles interviennent dans la légalité/résolution de l'attaque, indépendamment du choix prédictif de l'adversaire.
- L'ordre de priorité du mouvement Protect (+4), l'ordre vitesse/Trick Room et les restrictions de priorité adverse doivent être calculés par le moteur. Une attaque prioritaire n'est pas nécessairement une menace légale, et une attaque qui contourne Protect peut rendre la protection inefficace.
- **Statut : GEN9_REFERENCE_IMPLEMENTATION, lecture statique seulement.** Cette référence explique la résolution mécanique ; elle ne dit pas comment l'IA Run & Bun prédit les commandes du joueur.

### D. Contrat fonctionnel proposé pour Sunset Arise — non adopté

1. **ActionEligibility** : valider move, PP, statut, conditions de tour, cible/format et capacité réelle à activer Protect.
2. **ProtectionResolution** : appliquer la priorité, la volatile appropriée, le compteur de répétition, les exceptions de bypass/break, les effets de contact et les interactions de capacité selon les règles moteur retenues.
3. **IncomingThreatForecast** : si le profil IA est autorisé à anticiper, produire une distribution explicite des actions adverses possibles à partir des seules informations autorisées (moves connus, historique, état, cibles légales). Ne jamais remplacer cette distribution par une commande future certaine.
4. **ProtectUtility** : comparer le gain attendu de protection (attaques évitées, protection personnelle/alliée selon le format, effets déclenchés) au coût d'opportunité, aux risques résiduels et aux probabilités de contournement. Conserver séparément le score Run & Bun documenté et toute extension propre à Sunset Arise.
5. **ActionSelection** : comparer Protect, attaques et switch uniquement après les filtres d'éligibilité ; enregistrer la distribution, les raisons et le résultat RNG sans confondre échec mécanique et décision tactique.

### E. Questions ouvertes / probes non exécutées

- Une attaque prioritaire adverse est-elle prise en compte dans le score Protect ou seulement dans le score offensif générique ?
- Le filtre Protect lit-il le moveset adverse complet, les seuls moves révélés, ou une estimation des actions possibles ?
- Comment le guide traite-t-il une attaque qui brise/contourne Protect, un move qui échoue sur la cible ou une priorité bloquée par terrain/capacité ?
- En double, Protect protège-t-il uniquement son utilisateur dans la branche étudiée, et comment l'IA compare-t-elle Protect à une action de soutien ou à une attaque de zone ?
- Probes futures : (a) menace prioritaire létale / non létale ; (b) attaque de contact face à Unseen Fist ; (c) Feint et move `breaksProtect` ; (d) Protect répété ; (e) capacité bloquant la priorité ; (f) résiduels létaux après Protect ; (g) protection d'un actif en double et attaque spread. Aucune probe runtime exécutée dans cette tranche.

**Statuts :** Run & Bun = SOURCE_VERIFIED sur score Protect et filtre résiduel / UNKNOWN sur prévision des attaques entrantes ; Battle Planner = SECONDARY_IMPLEMENTATION / HEURISTIC_PROTECT_SCORE / DOUBLES_TODO ; Showdown = GEN9_REFERENCE_IMPLEMENTATION, lecture statique ; runtime Sunset Arise = NON TESTÉ. Aucun test, build, benchmark ou runtime exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01..09 restent ouverts.


## 11.81 — Protections, priorité, bypass et anticipation d'une menace adverse (tranche 49)

**Question étudiée :** la décision IA « attaquer / protéger / switcher » repose-t-elle sur une anticipation probabiliste des actions adverses, ou sur des indicateurs statiques de menace ? Il faut séparer le score d'une action défensive de sa légalité et de la résolution moteur.

### A. Run & Bun 1.07 — preuves primaires disponibles

- Le guide documenté donne à Protect une base de **+6**. La transcription détaillée contrôlée indique : **-2** si l'IA subit Poison, Burn, Curse, Infatuation, Perish Song, Leech Seed ou Yawn ; **+1** si le Pokémon joueur subit l'un de ces effets ; **-1** au premier tour de présence de l'IA en combat simple.
- Protect est dissuadé à **-20** si les dégâts secondaires attendus après sa résolution (météo, statut, etc.) mettent l'IA K.-O. Si Protect a été utilisé au tour précédent, une branche de refus de **50 %** applique -20 ; s'il a été utilisé pendant les deux tours précédents, la branche documentée refuse Protect à -20.
- King's Shield est présenté comme équivalent à Protect pour le scoring IA, sans score distinct dans la transcription vérifiée. Ne pas étendre cette équivalence mécanique à toutes les générations/effets propres de King's Shield.
- Une observation de combat double Clifford/Macey attribue apparemment +8 supplémentaire à Protect de Passimian selon Receiver/Huge Power du partenaire. La source formule cela comme une observation incertaine ; ce n'est pas une règle générale.
- **Limite décisive :** ces éléments documentent une branche de scoring et des filtres d'utilité. Ils ne prouvent pas une distribution des choix adverses, une anticipation de leur action future, une probabilité de toucher entrante, ni une politique complète de choix entre Protect, attaque et switch. Le runtime exact de cette décision reste **UNKNOWN**.

### B. Battle Planner communautaire — implémentation secondaire épinglée

Source : `SynchEleven/rnb-calc-ultimate`, commit `830b4c1f807299f25f7d8d88ed6f393e099e236e`, fichier `calc/src/ai.ts`.

- Le chemin calcule `playerHighestRoll` en parcourant les dégâts pré-calculés des mouvements du joueur et retient le maximum. Il en déduit `aiDeadToPlayer` en comparant ce maximum aux PV actuels, avec exceptions Sturdy/Focus Sash au maximum de PV. Il calcule aussi des seuils deux/trois coups.
- Cette menace est un **maximum de dégâts statique** fondé sur les mouvements fournis au calculateur ; ce n'est pas une distribution de sélection adverse, un choix d'action anticipé ou une simulation de tour adversaire.
- Le scorer Protect/King's Shield/Spiky Shield/Baneful Bunker/Detect commence à +6 ; -20 si l'IA est K.-O. par dégâts secondaires ou a protégé pendant les deux tours précédents ; -2 pour le désincitatif ou Burn/Poison/Toxic de l'IA ; +1 pour l'incitatif ou Burn/Poison/Toxic du joueur ; -1 au premier tour de présence. Si Protect a été utilisé au tour précédent, il ajoute une branche -20 à 50 %.
- Le code contient explicitement `TODO: doubles update` pour la pénalité de premier tour. Ce fichier ne démontre donc pas une politique doubles complète. Il ne suffit pas non plus à établir que le planner communautaire entier est exhaustif.
- Le même fichier donne +11 à certaines attaques prioritaires de l'IA quand elle est plus lente et considérée K.-O. par le joueur. C'est un ajustement du score de **l'attaque de l'IA**, pas une prévision complète de la sélection adverse.
- **Conclusion secondaire :** heuristique de menace entrante fondée sur un maximum de dégâts connu + scoring défensif statique ; pas de preuve d'un moteur de prédiction des actions adverses.

### C. Pokémon Showdown Gen 9 — référence mécanique indépendante

Source épinglée : `smogon/pokemon-showdown`, commit `afbe26a9c78cc285ce394a07bd4b69607ef8b91b`.

- Protect et King's Shield sont des mouvements de priorité **+4** et des mouvements de stall. Leur préparation appelle `StallMove`; la volatile `stall` commence avec un compteur 3 et les succès répétés multiplient ce compteur par 3. Le contrôle moteur devient donc probabiliste selon l'historique : première tentative garantie dans ce chemin, puis probabilités successives 1/3, 1/9, etc. Cette mécanique n'est pas le même objet que les branches de score Run & Bun.
- La volatile Protect dure un tour et intercepte les attaques dans son handler `onTryHit`, avec un contrôle explicite `checkMoveBypassesProtect`. King's Shield possède son propre handler et son propre ensemble d'effets.
- Le pipeline Gen 9 de résolution de coup inspecté passe par l'événement TryHit (qui inclut Protect), puis immunités de type, immunités propres au mouvement, précision, rupture des protections et boucle des coups. La protection est donc un contrôle moteur, distinct du calcul de dégâts et du scoring IA.
- Feint est priorité **+2** et porte `breaksProtect`. Hyperspace Fury, Hyperspace Hole, Shadow Force et Phantom Force ont également `breaksProtect` dans les données examinées. Le handler de rupture retire les volatiles Protect/King's Shield/Spiky Shield/Baneful Bunker/Obstruct/Silk Trap/Burning Bulwark ; Feint a une annonce dédiée. Ne pas réduire le bypass à une seule capacité ou à un seul move.
- Les mouvements Z/Max et les talents de bypass suivent des branches spécifiques dans le moteur ; les dommages partiels de bypass ne doivent pas être assimilés à une protection totale ni à une attaque ordinaire. Les flags et exceptions doivent être validés par génération et format.
- Les priorités de mouvement, l'ordre d'action effectif et la prédiction IA sont trois choses distinctes. Le moteur résout les choix soumis ; cette lecture statique ne prouve pas qu'il prédit le choix adverse.

### D. Contrat de conception Sunset Arise

1. Maintenir trois composants séparés : `incomingThreatAssessment` (menaces possibles et estimation), `defensiveMoveEligibility` (protection réellement légale/activable), et `defensiveMoveScore` (utilité tactique).
2. Le profil fidèle ne doit pas recevoir une anticipation adverse non démontrée par une source Run & Bun. Toute information disponible (moves révélés, dégâts max estimés, historique, statut, vitesse, priorité) doit être explicitement identifiée.
3. Si Sunset Arise adopte une prévision, représenter une distribution `incomingMoveDistribution` avec ses sources et pondérations ; ne pas la remplacer par un simple `playerHighestRoll`. Séparer menace maximale, dégâts attendus, probabilité de K.-O. et probabilité globale de sélection adverse.
4. Vérifier avant score : état/historique de stall, restrictions de move, possibilité réelle de bloquer la cible, attaques bypass, capacités/objets, terrain, format, dégâts résiduels après protection et K.-O. éventuel.
5. Le moteur doit appliquer priorité, ordre d'action, interception Protect, bypass/rupture et effets propres au move. Le scorer ne doit pas réimplémenter ni contredire ces règles.
6. Garder Protect, King's Shield et les autres protections comme profils d'effets distincts, même si Run & Bun les regroupe dans son score.
7. Le switch est une troisième décision, pas un synonyme de protection : comparer son filtre légal, le risque d'entrée (hazards/effets d'entrée), le remplaçant et le coût d'abandon de l'actif.
8. Ajouter des probes : Protect première utilisation/répétitions ; dégâts résiduels létaux ; attaque priorité + bypass ; Feint ; attaque Z/Max ; Unseen Fist et autres bypass applicables ; King's Shield et contact ; cible simple/double ; choix adverses inconnus vs révélés ; K.-O. de l'actif et switch sûr.
9. Toute décision d'architecture entre les deux profils de difficulté reste soumise aux arbitrages propriétaires B5-DEC ; aucune règle nouvelle n'est adoptée par cette tranche.

### E. Statuts et conclusion IA2

| Couche | Résultat |
|---|---|
| Run & Bun 1.07 — score Protect | SOURCE_VERIFIED pour les branches transcrites |
| Run & Bun — anticipation complète de l'action adverse | UNKNOWN |
| Battle Planner — menace entrante | Maximum de dégâts statique ; SECONDARY_IMPLEMENTATION |
| Battle Planner — doubles | Limite explicitement signalée ; non validé |
| Showdown Gen 9 — protection/priorité/bypass | Référence mécanique statique, pas un oracle IA |
| Sunset Arise — runtime/tests | NON TESTÉ |

**Conclusion :** la preuve la plus solide disponible décrit un score Protect conditionné par l'état et l'historique, ainsi qu'un filtre contre le K.-O. résiduel. Le calculateur communautaire ajoute une estimation de menace par dégâts maximaux, mais ne démontre pas une prédiction de l'action adverse. Showdown apporte la référence de légalité et de résolution des protections, priorités et bypass ; il ne tranche pas la politique IA Run & Bun. La décision « attaquer / protéger / switcher » complète demeure donc à spécifier sans inventer un oracle adverse.

**Limites de tranche :** analyse statique des sources épinglées ; aucun test, build, benchmark ou runtime exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01 à B5-DEC-09 restent ouverts.


## 11.82 — Protections collectives en doubles : Quick Guard, Wide Guard, Crafty Shield et Mat Block (tranche 50)

**Question étudiée :** quelles protections de côté existent, quelles classes d'attaques elles interceptent, quelles conditions les rendent utilisables et quelles preuves existent d'une sélection tactique Run & Bun en doubles ?

### A. Run & Bun 1.07 — état de la preuve primaire

- Les éléments primaires déjà transcrits documentent Protect/King's Shield et un cas particulier de Protect en double, mais ne donnent pas de règle suffisamment détaillée pour établir le scoring IA de **Quick Guard, Wide Guard, Crafty Shield ou Mat Block**.
- La trace du guide identifie explicitement des TODO doubles (Protect, Tailwind, Helping Hand, spread, Trick Room, Coaching et sélection générale) dans le calculateur communautaire. Cela ne constitue pas en soi une preuve que le runtime Run & Bun ne sait pas utiliser ces protections ; cela limite seulement la portée de l'implémentation secondaire examinée.
- En conséquence, pour Run & Bun 1.07, l'éligibilité, les conditions de sélection, les scores, la pondération des attaques adverses et les interactions doubles propres à ces quatre mouvements restent **UNKNOWN** tant qu'une page primaire ou un test runtime ciblé ne les établit pas. Aucun score ne doit être extrapolé du +6 de Protect individuel.

### B. Battle Planner communautaire — implémentation secondaire épinglée

Source : `SynchEleven/rnb-calc-ultimate`, commit `830b4c1f807299f25f7d8d88ed6f393e099e236e`.

- Dans `calc/src/ai.ts`, le scoring Protect examiné nomme Protect, King's Shield, Spiky Shield, Baneful Bunker et Detect. Il ne nomme pas Quick Guard, Wide Guard, Crafty Shield ou Mat Block dans cette branche de scoring.
- Le README/trace du dépôt identifie des TODO doubles explicites, notamment Protect, spread, Tailwind, Helping Hand, Trick Room et Coaching. Ce calculateur ne peut donc pas servir de preuve d'une politique complète de choix des protections de côté.
- Dans `calc/src/mechanics/gen789.ts`, la résolution de dégâts connaît un booléen de protection du côté défenseur : `field.defenderSide.isProtected`. Les mouvements marqués `breaksProtect`, les mouvements Z, un attaquant Dynamax et le contact d'un attaquant Unseen Fist peuvent contourner cette protection dans ce chemin de calcul. Ce champ générique n'implémente pas à lui seul les règles de ciblage spécifiques à Quick Guard/Wide Guard/Crafty Shield/Mat Block.
- Le même calculateur filtre certaines attaques prioritaires via Queenly Majesty, Dazzling, Armor Tail et Psychic Terrain dans le calcul de dégâts. Cela prouve un traitement mécanique secondaire de ces conditions, pas que son IA choisit Quick Guard ni qu'elle anticipe correctement une action adverse en doubles.

### C. Pokémon Showdown Gen 9 — référence mécanique indépendante

Source épinglée : `smogon/pokemon-showdown`, commit `afbe26a9c78cc285ce394a07bd4b69607ef8b91b`.

- **Quick Guard** : mouvement de côté, priorité +3, durée d'un tour. Son handler bloque les mouvements dont la priorité effective est supérieure à 0.1, y compris les mouvements dont la priorité a été augmentée par Prankster ou Gale Wings ; il vérifie aussi le bypass Protect. Les augmentations d'ordre par Quick Claw/Custap Berry ne sont pas assimilées à une priorité de mouvement dans le commentaire moteur.
- **Wide Guard** : mouvement de côté, priorité +3, durée d'un tour. Il bloque les mouvements dont la cible est `allAdjacent` ou `allAdjacentFoes` (spread), sous réserve du contrôle de bypass. Il ne bloque donc pas indistinctement toute attaque visant un allié.
- **Crafty Shield** : mouvement de côté, priorité +3, durée d'un tour. Il bloque les mouvements de catégorie Status dirigés vers une cible autre que `self` ou `all`. La règle est fondée sur catégorie et cible, pas seulement sur le fait qu'un effet soit « non dommageable » dans le langage courant.
- **Mat Block** : mouvement de côté, priorité 0 et stalling move ; sa tentative échoue si le lanceur a déjà effectué plus d'une action de mouvement (`activeMoveActions > 1`), ce qui encode la restriction de premier tour de présence dans ce handler. Il bloque les mouvements visant autre chose que `self`, avec un contrôle de bypass Protect ; les exceptions exactes doivent être testées par type de mouvement et format.
- Ces protections de côté posent une volatile `stall` à leur activation, ce qui les relie au mécanisme de répétition Protect/stall dans cette référence moteur. Leurs priorités différentes (+3 pour Quick/Wide/Crafty ; 0 pour Mat Block) restent distinctes de Protect individuel (+4).
- **Anti-priorité** : Armor Tail, Dazzling et Queenly Majesty empêchent certains mouvements de priorité positive visant le côté protégé (avec exceptions de ciblage dans leurs handlers). Psychic Terrain bloque les attaques prioritaires contre une cible au sol. Ces règles ne sont pas des protections de côté activées par un mouvement et doivent rester dans une couche de légalité distincte.
- **Ordre de traitement** : les handlers Quick/Wide/Crafty/Mat Block sont des règles de résolution moteur des side conditions. Leur existence dans Showdown n'est pas une preuve que l'IA Run & Bun sélectionne ces mouvements, ni qu'elle prédit le choix adverse.

### D. Contrat de conception Sunset Arise

1. Modéliser chaque protection collective avec une règle de ciblage indépendante : `priorityOnly` (Quick Guard), `spreadOnly` (Wide Guard), `statusTargeted` (Crafty Shield), `firstTurnAttackBlock` (Mat Block). Ne pas les réduire à un booléen `protected` unique sans métadonnées.
2. Séparer `sideProtectionEligibility` (mouvement utilisable maintenant), `sideProtectionResolution` (attaques réellement interceptées) et `sideProtectionUtility` (score de choix IA).
3. Pour Quick Guard, calculer la priorité effective après modifications de capacités/effets, sans confondre priorité de mouvement et ordre d'action modifié par un objet.
4. Pour Wide Guard, classifier les cibles spread selon la définition du moteur ; une attaque individuelle ou un mouvement ciblant le terrain entier ne doit pas être supposé bloqué sans règle explicite.
5. Pour Crafty Shield, contrôler catégorie Status et ciblage, avec tests pour self/all/ally/foeSide et effets de côté.
6. Pour Mat Block, vérifier l'état du tour de sortie, la priorité réelle, l'historique stall et les règles de bypass ; ne pas appliquer sa restriction à tous les autres guards.
7. Maintenir les filtres Armor Tail/Dazzling/Queenly Majesty/Psychic Terrain distincts des mouvements de protection. Tester les exceptions de cible et les priorités effectives.
8. Le score IA en doubles doit utiliser une estimation explicite des menaces pertinentes : probabilité de move adverse, priorité effective, catégorie, cible, spread, dégâts/effets attendus et alliés exposés. En l'absence de preuve Run & Bun, ne pas inventer de distribution ni copier un score Showdown.
9. Probes minimales : attaques priorité +1 et priorité modifiée ; attaques spread et single-target ; status dirigé contre allié/self/side ; Mat Block premier tour puis tour suivant ; répétitions de chaque guard ; bypass/Feint/Unseen Fist/Z/Max selon les règles applicables ; partenaire allié et adversaires multiples ; anti-priorité via talents et terrain.
10. Les deux profils de difficulté restent soumis aux arbitrages propriétaires B5-DEC ; cette tranche ne décide pas si le profil fidèle doit reproduire une heuristique non prouvée.

### E. Statuts et conclusion IA2

| Couche | Résultat |
|---|---|
| Run & Bun 1.07 — scoring des quatre guards collectifs | UNKNOWN |
| Battle Planner — scoring IA des quatre guards | Non observé dans la branche examinée ; TODO doubles explicites |
| Battle Planner — mécanique générique protection | SECONDARY_IMPLEMENTATION, portée limitée |
| Showdown Gen 9 — Quick/Wide/Crafty/Mat Block | Référence mécanique épinglée, non preuve IA |
| Anti-priorité talents/terrain | Règles mécaniques distinctes des guards |
| Sunset Arise — runtime/tests | NON TESTÉ |

**Conclusion :** les quatre protections collectives ne sont pas interchangeables. Quick Guard filtre la priorité, Wide Guard les attaques spread, Crafty Shield les mouvements Status ciblant autrui, et Mat Block bloque des attaques sous condition de premier tour. La référence moteur fixe leurs conditions de résolution, mais les preuves Run & Bun disponibles ne permettent pas d'affirmer comment son IA les choisit en doubles. La sélection IA et son anticipation des actions adverses restent donc ouvertes.

**Limites de tranche :** analyse statique des sources épinglées ; aucun test, build, benchmark ou runtime exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01 à B5-DEC-09 restent ouverts.


## 11.83 — Soutien allié, réduction des dégâts et Intimidate multi-cible (tranche 51)

**Question étudiée :** comment les effets de soutien et les capacités qui modifient les dégâts/statistiques s'appliquent-ils aux partenaires et à plusieurs adversaires en combat double, et que sait-on du scoring IA Run & Bun ?

### A. Run & Bun 1.07 — règles de décision documentées

- **Helping Hand / Follow Me :** le guide Croven 1.07 attribue +6 à chacun. Il indique que l'IA n'utilise pas l'un de ces mouvements lorsque son partenaire utilise également ce mouvement, ou lorsque le partenaire utilise un mouvement de catégorie Status. Ce filtre dépend donc de l'action du partenaire, pas seulement de l'état des adversaires. Le guide ne fournit pas de formule générale de valeur du soutien selon les dégâts attendus, le nombre de menaces ou la cible probable.
- **Coaching :** base +6. En double, si le partenaire n'a pas Contrary, le score reçoit séparément 1 − stage d'Attaque lorsque son stage est inférieur à +2 et 1 − stage de Défense lorsque son stage est inférieur à +2 ; un +1 supplémentaire intervient environ 80 % du temps. Hors double ou avec Contrary sur le partenaire, le mouvement est refusé (-20). À stages neutres, cela donne +8 environ 20 % du temps et +9 environ 80 %. Cette branche consulte explicitement l'état du partenaire ; elle ne prouve pas une optimisation conjointe des deux actions.
- **Friend Guard :** aucune branche de scoring ou de pondération IA dédiée n'a été trouvée dans la transcription primaire 1.07 contrôlée. Son utilisation par l'IA, sa valeur tactique estimée et une éventuelle anticipation de dégâts réduits restent **UNKNOWN**.
- **Intimidate :** les interactions tactiques avec les protections et talents de riposte sont documentées dans la trace déjà analysée en §11.57 et §11.75 (Substitute, Clear Body, White Smoke, Inner Focus, Own Tempo, Oblivious, Scrappy, Mirror Armor, Guard Dog, Defiant, Competitive, Rattled). Cela ne fixe pas le séquencement runtime d'Intimidate contre plusieurs adversaires présents, ni un éventuel rescoring après les ripostes.
- **Limite générale :** une capacité citée dans un moveset de Boss ou dans une règle d'interaction n'est pas une preuve que l'IA choisit cette capacité, ni qu'elle calcule sa valeur à partir de tous les effets alliés/adverses.

**Statut Run & Bun :** SOURCE_DOCUMENTED pour les scores Helping Hand, Follow Me et Coaching et pour les interactions tactiques Intimidate déjà référencées ; SOURCE SILENT / UNKNOWN pour Friend Guard, le score d'Intimidate, la valorisation quantitative générique du soutien et le rescoring runtime multi-cible.

### B. Battle Planner communautaire — calcul de dégâts distinct du scoring IA

Source secondaire : `SynchEleven/rnb-calc-ultimate`, commit `830b4c1f807299f25f7d8d88ed6f393e099e236e`.

- Dans `calc/src/ai.ts`, Helping Hand et Follow Me sont forcés à -6 avec le commentaire « just make it -6 since no doubles » et un TODO doubles. Coaching est forcé à -20 avec un TODO doubles. Ces valeurs sont une limitation explicite de cette reconstruction, pas des scores Run & Bun.
- Dans `calc/src/mechanics/gen789.ts`, la couche de dégâts accepte toutefois un indicateur `attackerSide.isHelpingHand` (modificateur de puissance correspondant) et `defenderSide.isFriendGuard` (modificateur final de dégâts correspondant). Elle appelle également `checkIntimidate` dans les deux sens sur le matchup attaquant/défenseur.
- Cette présence dans le calculateur de dégâts ne signifie pas que son IA sélectionne Helping Hand, estime Friend Guard ou modélise Intimidate sur les deux adversaires d'un terrain double. Le chemin examiné reste un calcul de matchup et le scoring IA a des TODO doubles explicites.
- Aucune branche de scoring Friend Guard ou Intimidate multi-cible n'a été établie dans `calc/src/ai.ts`.

**Statut :** SECONDARY_IMPLEMENTATION pour les modificateurs de dégâts Helping Hand/Friend Guard et le check Intimidate pairwise ; RECONSTRUCTION_LIMITATION pour le scoring IA de Helping Hand/Follow Me/Coaching et la coordination double ; aucune validation runtime.

### C. Pokémon Showdown Gen 9 — référence mécanique épinglée

Source : `smogon/pokemon-showdown`, commit `afbe26a9c78cc285ce394a07bd4b69607ef8b91b`, fichiers `data/moves.ts` et `data/abilities.ts`.

- **Helping Hand :** mouvement Status, cible `adjacentAlly`, priorité +5. Il pose sur l'allié un effet d'un tour qui multiplie la puissance de ses attaques par 1,5. Le `onTryHit` échoue si la cible n'a pas nouvellement switché et que la file ne prévoit plus qu'elle joue ce tour. Il s'agit d'un multiplicateur de puissance appliqué à l'attaque du partenaire, pas d'un bonus permanent aux statistiques ni d'un multiplicateur générique de dégâts de tous les alliés.
- **Friend Guard :** `onAnyModifyDamage` applique un modificateur final de 0,75 lorsque la cible est un allié du porteur et n'est pas le porteur lui-même. Le talent réduit donc les dégâts subis par un partenaire ; il ne réduit pas les dégâts reçus par son propre porteur. La vérification est effectuée au niveau de chaque cible touchée.
- **Intimidate :** `onStart` parcourt `pokemon.adjacentFoes()` et tente une baisse de -1 Attaque sur chaque adversaire adjacent. Substitute bloque l'effet pour la cible concernée ; chaque tentative passe par le pipeline commun des boosts et ses protections/ripostes. En double, les deux adversaires peuvent donc être affectés, mais chacun conserve ses propres immunités, protections et réactions.
- **Conséquence multi-cible :** une baisse bloquée ou renvoyée sur un adversaire ne doit pas annuler automatiquement la baisse sur l'autre. De même, Friend Guard doit être évalué pour chaque Pokémon qui reçoit effectivement des dégâts ; Helping Hand doit être rattaché au partenaire bénéficiaire et à son attaque, et non au côté entier sans distinction.
- Les handlers Showdown définissent la résolution mécanique de référence. Ils ne prouvent ni le scoring Run & Bun, ni que l'IA connaît la future action du partenaire ou des adversaires, ni qu'elle recalcule une décision après un effet.

### D. Contrat fonctionnel à préserver pour Sunset Arise

1. Représenter les effets de soutien avec un acteur source, un bénéficiaire explicite, une durée, une portée et une couche d'application. Helping Hand modifie la puissance de l'action offensive du bénéficiaire ; Friend Guard réduit les dégâts reçus par un allié du porteur.
2. Séparer `supportMoveEligibility`, `supportMoveUtility`, `partnerActionCompatibility` et `damageModification`. Le filtre Run & Bun du partenaire ne doit pas être remplacé par une règle générale inventée.
3. Conserver les scores Run & Bun +6 de Helping Hand/Follow Me et la branche détaillée de Coaching comme **source-documented**, mais ne pas les déclarer approuvés pour Sunset Arise tant que les arbitrages B5-DEC correspondants ne sont pas rendus.
4. Modéliser Intimidate comme une résolution par cible adjacente, suivie du pipeline de baisse de statistique déjà décrit en §11.75. Tracer la source, la cause, la cible et les réactions pour éviter les ripostes indues ou les doubles déclenchements.
5. Ne pas confondre l'impact mécanique d'Intimidate sur les attaques physiques futures avec un bonus de score IA automatique. Le calcul des dégâts doit lire les statistiques effectives après application des boosts acceptés.
6. Ne pas supposer que Friend Guard est pris en compte par l'IA Run & Bun, ni qu'il est absent de son moteur : la preuve primaire de sélection est silencieuse.
7. En doubles, maintenir les états des deux adversaires et des deux alliés séparés. Une action de soutien, une protection d'allié, une baisse de statistique et une réaction de talent ont des cibles et des effets différents.
8. Probes futures, uniquement après autorisation de test : Helping Hand avant/après l'action du partenaire et sur un partenaire nouvellement entré ; cumul/éligibilité ; Friend Guard sur porteur vs partenaire et sur attaques spread ; Intimidate avec deux adversaires, Substitute sur un seul, immunités partielles, Mirror Armor, Defiant/Competitive/Guard Dog ; ordre de résolution et éventuel rescoring.

### E. Statuts et conclusion IA2

| Couche | Résultat |
|---|---|
| Run & Bun — Helping Hand / Follow Me | SOURCE_DOCUMENTED : +6 et filtre partenaire décrit |
| Run & Bun — Coaching | SOURCE_DOCUMENTED : formule dépendante des stages et de Contrary |
| Run & Bun — Friend Guard / score dédié Intimidate | UNKNOWN |
| Run & Bun — Intimidate, interactions tactiques | SOURCE_DOCUMENTED, détails en §§11.57 et 11.75 |
| Battle Planner — scoring IA double | RECONSTRUCTION_LIMITATION / TODO |
| Battle Planner — calcul de dégâts Helping Hand / Friend Guard | SECONDARY_IMPLEMENTATION |
| Showdown Gen 9 — résolution mécanique | Référence épinglée, non preuve IA |
| Sunset Arise — coefficients et runtime | NON APPROUVÉ / NON TESTÉ |

**Conclusion :** les effets alliés ne forment pas un bonus unique. Helping Hand amplifie l'attaque du partenaire, Friend Guard protège le partenaire contre les dégâts, Coaching modifie les stages du partenaire et Intimidate applique des baisses séparées à chaque adversaire adjacent. Run & Bun documente les scores de plusieurs mouvements de soutien, mais ne fournit pas de scoring vérifiable pour Friend Guard ni une politique quantitative générale d'anticipation des effets alliés. Les inconnues restent explicitement ouvertes.

**Limites de tranche :** analyse statique de sources documentaires et de code épinglé ; aucun build, test, benchmark ou runtime exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01 à B5-DEC-09 restent ouverts.


## 11.84 — Redirections élémentaires, absorptions et protection des alliés (tranche 52)

**Question étudiée :** distinguer les capacités qui redirigent une attaque mono-cible, celles qui absorbent un type d'attaque et celles qui protègent un partenaire contre une attaque alliée ; déterminer les preuves disponibles sur leur évaluation par Run & Bun 1.07.

### A. Run & Bun 1.07 — preuve de sélection IA

- La transcription primaire 1.07 contrôlée ne fournit pas de formule de score, de seuil d'éligibilité, de pondération de cible ou de règle de prédiction adverse dédiée à **Storm Drain, Lightning Rod, Flash Fire, Sap Sipper, Water Absorb, Volt Absorb ou Telepathy**.
- Les fiches de rencontres et movesets qui mentionnent une capacité (notamment Storm Drain dans des variantes de Rival Swampert) établissent la présence de la capacité dans une équipe documentée, pas son activation dans un combat donné ni la façon dont l'IA évalue les attaques dirigées vers elle.
- Le guide ne permet pas d'affirmer que l'IA prévoit une redirection élémentaire, cherche volontairement à frapper un allié absorbant, ou valorise les soins/boosts qui résulteraient d'une attaque. Il ne permet pas non plus de conclure que ces considérations sont absentes du runtime.
- **Statut Run & Bun : SOURCE SILENT / UNKNOWN** pour les sept politiques de sélection, leur scoring, l'anticipation des actions alliées/adverses et le rescoring après redirection/absorption.

### B. Battle Planner communautaire — mécanique de dégâts versus politique IA

Source : `SynchEleven/rnb-calc-ultimate`, commit `830b4c1f807299f25f7d8d88ed6f393e099e236e`.

- Dans `calc/src/ai.ts`, aucune branche dédiée aux sept capacités n'a été trouvée dans la recherche statique effectuée. Cela ne prouve pas leur absence du runtime Run & Bun.
- Dans `calc/src/mechanics/gen789.ts`, le calcul de dégâts filtre les immunités suivantes : Sap Sipper contre Grass ; Flash Fire/Well-Baked Body contre Fire ; Dry Skin/Storm Drain/Water Absorb contre Water ; Lightning Rod/Motor Drive/Volt Absorb contre Electric. Une attaque immunisée quitte le chemin ordinaire des dégâts.
- Le même calculateur applique un modificateur offensif ×1,5 lorsque l'attaquant possède Flash Fire actif et utilise une attaque Fire.
- Aucune logique de redirection Lightning Rod/Storm Drain ni de protection alliée Telepathy n'a été établie dans les chemins examinés. Le test d'immunité du défenseur n'est pas un remplacement de la sélection de cible : il ne prouve pas que le moteur secondaire réoriente une attaque vers le détenteur d'une capacité.
- Le calculateur ne démontre pas une évaluation de la valeur d'un soin de 25 %, d'un boost +1, d'une attaque alliée absorbée, ni de la préservation du partenaire par Telepathy dans le scoring IA.

**Statut :** SECONDARY_IMPLEMENTATION pour les immunités élémentaires et le modificateur offensif Flash Fire dans la couche de dégâts ; RECONSTRUCTION_LIMITATION / NOT ESTABLISHED pour redirection, Telepathy et scoring IA ; aucune exécution de tests.

### C. Pokémon Showdown Gen 9 — référence mécanique épinglée

Source : `smogon/pokemon-showdown`, snapshot projet épinglé `fffbaec21d70695badea6bdf6b6c2d2747c56954`, principalement `data/abilities.ts`, complété par `GEN9_ACCURACY_IMMUNITIES_PROTECT_REDIRECTION.md`.

**Redirection élémentaire**
- **Lightning Rod :** intercepte les attaques Électrik mono-cible compatibles par `onAnyRedirectTarget`, si le porteur est une cible valide. Si l'attaque atteint le porteur, `onTryHit` l'annule et tente +1 SpA. Les attaques de zone ne sont pas converties en attaques mono-cible ; les mouvements combinés Pledge sont explicitement exclus du handler de redirection.
- **Storm Drain :** même architecture pour les attaques Eau ; redirection mono-cible si cible valide, puis immunité et tentative de +1 SpA si le porteur est touché. Les attaques Pledge combinées sont également exclues du handler de redirection.
- Le répartiteur de redirection intervient avant la finalisation de la cible. Les handlers sont ordonnés par priorité, vitesse et ordre de création en cas d'égalité pertinente. La redirection n'est pas une seconde vérification de dégâts et ne doit pas être simulée comme une simple immunité.
- Les deux capacités peuvent rediriger des attaques provenant d'un partenaire. L'éligibilité réelle dépend du type, du ciblage, de la validité de la cible et des exceptions du mouvement.

**Immunités/absorptions sans redirection**
- **Flash Fire :** annule une attaque Fire qui atteint le porteur et active un état persistant jusqu'au retrait/fin de capacité ; les attaques Fire ultérieures du porteur voient son Atk ou SpA effectif multiplié par 1,5 selon la catégorie. Ce n'est pas une redirection et ce n'est pas une hausse de stage.
- **Sap Sipper :** annule une attaque Grass qui atteint le porteur et tente +1 Atk. Le handler d'immunité s'applique aussi si l'attaque vient d'un allié ; ce talent n'attire pas l'attaque vers le porteur.
- **Water Absorb :** annule une attaque Water et tente de soigner 1/4 des PV max du porteur. Aucun détournement de cible n'est déclaré par le handler.
- **Volt Absorb :** même mécanisme pour Electric : immunité et soin tenté de 1/4 des PV max.
- Les soins/boosts sont des effets conditionnels de réception ; si la capacité est neutralisée, contournée ou ne s'applique pas dans l'état courant, il ne faut pas présumer le résultat bénéfique. Le chemin d'immunité doit rester distinct du calcul de dégâts résistés.

**Protection d'un partenaire**
- **Telepathy :** si la cible est un allié du lanceur et que le mouvement n'est pas de catégorie Status, le mouvement n'atteint pas cette cible. Le handler ne redirige pas l'attaque ; il empêche les dégâts alliés sur le porteur. Il ne protège pas contre les attaques adverses et ne constitue pas une immunité générale aux attaques de zone.
- La vérification se fait à la réception de l'attaque par le porteur de Telepathy. Dans une attaque de zone, la résolution doit donc rester par cible : le partenaire Telepathy peut être protégé tandis que les autres cibles touchées résolvent normalement leur propre impact.

### D. Contrat fonctionnel proposé pour Sunset Arise

1. Séparer les couches `TargetSelection`, `TargetRedirection`, `HitEligibility/Immunity`, `DamageCalculation` et `PostHitAbilityEffect`. Un score IA ne doit jamais simuler une redirection en mettant simplement les dégâts d'une cible à zéro.
2. Représenter une redirection avec capacité source, type requis, classe de cible, cible d'origine, cible effective, priorité du handler, vitesse de départage et motif d'inéligibilité.
3. Évaluer Lightning Rod et Storm Drain sur les attaques mono-cible admissibles uniquement ; conserver les attaques de zone et exceptions Pledge dans leur chemin de ciblage propre.
4. Résoudre séparément les effets de l'attaque sur chaque cible effective. Un partenaire qui attire une attaque ne protège pas automatiquement tous les autres alliés ; l'immunité/boost/soin du porteur est une seconde étape.
5. Modéliser Flash Fire comme immunité à la réception + état de boost offensif ×1,5 pour les attaques Fire, sans le convertir en +1 stage ni en bonus de puissance de base.
6. Modéliser Sap Sipper comme immunité Grass + tentative de +1 Atk ; Water Absorb et Volt Absorb comme immunité de type + soin tenté de 25 % des PV max ; ne pas attribuer ces bénéfices à une attaque qui n'a pas atteint le porteur.
7. Modéliser Telepathy comme protection de cible contre une attaque non-Status provenant d'un allié, appliquée individuellement à la cible protégée ; ne pas en faire un redirector ou un Protect universel.
8. Côté IA, séparer `candidateTarget`, `effectiveTargetAfterRedirection`, `allyDamageRisk`, `expectedAbsorptionBenefit` et `moveScore`. Les bénéfices de soin/boost et les risques pour un partenaire ne peuvent entrer dans le score qu'avec une politique autorisée et des informations accessibles.
9. Ne pas supposer que l'IA connaît une capacité adverse cachée, l'action future du partenaire ou la cible finale avant résolution. Utiliser uniquement capacités visibles/révélées et règles d'information approuvées ; P1-11-A/B restent en attente.
10. Les tests futurs devront couvrir : cible mono vs spread ; move ciblant un allié vs un adversaire ; redirection concurrente Lightning Rod/Storm Drain/Follow Me ; partenaire utilisateur d'une attaque élémentaire ; Pledge ; capacité neutralisée/contournée ; PV max/full PV pour les absorptions ; Flash Fire déjà actif ; Telepathy contre attaque alliée physique/spéciale, Status et spread.

### E. Statuts et conclusion IA2

| Couche | Résultat |
|---|---|
| Run & Bun — scoring des sept capacités | UNKNOWN / SOURCE SILENT |
| Battle Planner — immunités élémentaires | SECONDARY_IMPLEMENTATION |
| Battle Planner — Flash Fire offensif | SECONDARY_IMPLEMENTATION |
| Battle Planner — redirection Lightning Rod/Storm Drain | NOT ESTABLISHED |
| Battle Planner — Telepathy | NOT ESTABLISHED |
| Showdown Gen 9 — mécanique des sept capacités | SOURCE-VERIFIED au snapshot épinglé |
| Sunset Arise — coefficients et politique IA | NON APPROUVÉ / NON TESTÉ |

**Conclusion :** Lightning Rod et Storm Drain redirigent des attaques élémentaires mono-cible compatibles ; Flash Fire, Sap Sipper, Water Absorb et Volt Absorb absorbent une attaque sans redirection et produisent des bénéfices distincts ; Telepathy protège le porteur contre les attaques dommageables de ses alliés. Le Battle Planner reproduit plusieurs immunités dans le calcul de dégâts, mais ne démontre pas la redirection ni la politique IA correspondante. Les sources Run & Bun contrôlées ne donnent pas de scores dédiés : UNKNOWN reste le statut correct.

**Limites de tranche :** analyse statique du snapshot Showdown épinglé, de la reconstruction communautaire et des documents projet ; aucun build, test, benchmark ou runtime exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01 à B5-DEC-09 restent ouverts.


## 11.85 — Arbitrage des redirections en double, priorité, suivi de cible et K.-O. (tranche 53)

**Question étudiée :** dans quelles conditions une cible mono-cible est-elle redirigée, comment plusieurs effets concurrents sont-ils résolus, et quels mouvements/capacités échappent au suivi ordinaire de cible ? Séparer la résolution mécanique Gen 9 de la politique de choix Run & Bun.

### A. Run & Bun 1.07 — scoring et anticipation non établis

- La transcription primaire contrôlée ne donne pas de formule de score dédiée, de tie-break entre capacités de redirection, ni de prédiction documentée des actions adverses pour **Lightning Rod, Storm Drain, Follow Me ou Rage Powder**.
- Les bonus de score déjà publiés pour Follow Me ne prouvent pas que l'IA simule une redirection concurrente, compare les capacités présentes ou anticipe un mouvement adverse particulier.
- **Statut Run & Bun : UNKNOWN / SOURCE SILENT** pour la sélection et la résolution tactique de redirections concurrentes. Ne pas convertir l'ordre des handlers Showdown en politique IA Run & Bun.

### B. Showdown Gen 9 — chaîne de résolution vérifiée au snapshot épinglé

Source : third_party/pokemon-showdown/SOURCE_MANIFEST.md, commit amont fffbaec21d70695badea6bdf6b6c2d2747c56954. Fichiers contrôlés : sim/pokemon.ts, sim/battle.ts, sim/battle-actions.ts, data/abilities.ts, data/moves.ts.

1. **Périmètre mono-cible.** Dans Pokemon.getMoveTargets, le moteur appelle l'événement RedirectTarget uniquement pour la branche de cible ordinaire, lorsque le combat comporte plusieurs actifs par côté et que le mouvement ne possède pas tracksTarget. Les mouvements allAdjacent, allAdjacentFoes, all et autres cibles de groupe construisent leur liste de cibles sans passer par ce détour mono-cible. La résolution spread reste ensuite individuelle par cible.
2. **Lightning Rod / Storm Drain.** Les handlers onAnyRedirectTarget filtrent respectivement les mouvements de type Électrik et Eau, avec une exclusion explicite des combinaisons Pledge. Ils vérifient que le porteur est une cible valide pour la catégorie de cible du mouvement. Ils peuvent donc détourner un mouvement allié ou adverse si la relation de cible le permet. Leur immunité et tentative de +1 SpA sont une étape distincte après réception : la redirection choisit la cible, l'effet onTryHit neutralise ensuite le mouvement.
3. **Follow Me / Rage Powder.** Les deux mouvements ont priorité +2 et installent un effet d'un tour dont le handler onFoeRedirectTarget utilise la priorité d'événement 1. Follow Me vérifie que son porteur est une cible valide et n'est pas en Sky Drop. Rage Powder ajoute le contrôle d'immunité aux poudres de l'attaquant ; si cette immunité s'applique, il ne redirige pas. Il ne faut donc pas traiter Rage Powder comme un clone inconditionnel de Follow Me.
4. **Concurrence des redirections.** Les redirections élémentaires et les redirections par effet de côté sont des handlers distincts du même pipeline d'événement ; le moteur les ordonne par son système d'événements/priorités. Le snapshot consulté n'autorise pas à résumer tous les cas par une règle universelle « Follow Me gagne », « le plus rapide gagne » ou « la capacité gagne ». La priorité des handlers, l'ordre des effets actifs et la validité effective de chaque cible doivent être conservés ; les cas de concurrence exacts exigent des probes dédiées si une fidélité bit-à-bit est recherchée.
5. **Stalwart / Propeller Tail.** Ces capacités font suivre la cible choisie : Battle.getTarget force tracksTarget pour ces capacités, et leurs handlers onModifyMove marquent aussi le mouvement. Elles contournent ainsi le passage normal par RedirectTarget. Ce comportement ne constitue pas une immunité à tous les changements de cible d'autres systèmes.
6. **Snipe Shot.** Le mouvement porte directement tracksTarget: true. Il ignore donc la redirection standard de getMoveTargets, indépendamment de Stalwart/Propeller Tail. Ne pas généraliser à tous les mouvements ayant un nom ou une animation de tir.
7. **Cible mise K.-O. / retargeting.** Avant la redirection, une cible adverse déjà K.-O. peut être remplacée par une cible aléatoire valide via getRandomTarget (hors cas particuliers, dont Free-for-All). Une cible alliée K.-O. n'est pas automatiquement traitée comme un adversaire remplaçable. Après résolution, si la cible finale est K.-O. et que le mouvement n'est pas un mouvement futur, la liste de cibles peut être vide et le coup échoue. Les capacités de suivi ne doivent pas être confondues avec cette règle de retargeting de base.
8. **Priorité et vitesse.** La priorité du mouvement et la vitesse servent à l'ordre d'action ; les handlers de redirection ont leurs propres priorités d'événement. La priorité +2 de Follow Me/Rage Powder ne donne pas à elle seule un tie-break entre deux redirections concurrentes actives. Il faut distinguer ordre d'exécution des actions, ordre des handlers de redirection et validité de cible.
9. **Lightning Rod vs Storm Drain.** Un même mouvement n'est pas simultanément de type Eau et Électrik dans cette étape ; ces deux filtres élémentaires ne constituent donc pas une compétition directe pour une attaque standard. Une transformation de type éventuelle doit être résolue avant d'entrer dans l'événement de redirection. La compétition pertinente est plutôt entre plusieurs porteurs admissibles du même type ou entre une redirection élémentaire et un effet de redirection adverse.
10. **Périmètre de vérification restant.** L'ordre exact entre plusieurs porteurs du même type, les égalités d'ordre événementiel, la neutralisation/suppression des capacités, les effets de priorité et les séquences où la cible disparaît pendant le pipeline restent des cas à tester dans le moteur si le propriétaire autorise ultérieurement des probes. Aucun résultat de test n'est revendiqué ici.

### C. Battle Planner communautaire — preuve secondaire

Le code du Battle Planner déjà épinglé 830b4c1f807299f25f7d8d88ed6f393e099e236e ne constitue pas une preuve de fidélité sur l'arbitrage Showdown décrit ci-dessus. La couverture précédente établit des heuristiques partielles d'immunité et de dégâts, mais pas un pipeline complet de redirection concurrente, de Follow Me/Rage Powder, de suivi Stalwart/Propeller Tail ou de retargeting après K.-O. Classer ces points NOT ESTABLISHED plutôt que d'inférer une règle depuis les dégâts pré-calculés.

### D. Contrat fonctionnel proposé pour Sunset Arise — non adopté

- Séparer ActionOrder, TargetSelection, RedirectEventResolution, TargetValidity, HitResolution et AIScoring.
- Définir explicitement les cibles admissibles par mouvement, le statut mono-cible/spread, les capacités actives/supprimées, l'ordre des handlers et la règle de retargeting après K.-O.
- Représenter le suivi de cible comme une propriété/exception explicite du mouvement ou du porteur ; ne pas le confondre avec une immunité, une protection ou une priorité d'action.
- Le scorer ne doit anticiper une attaque ou un choix adverse que si une règle d'information et une méthode de prévision sont explicitement approuvées. Aucun score ni forecast ne peut être déduit des seuls handlers Showdown.
- Prévoir des cas de test futurs : Follow Me contre Rage Powder ; redirection élémentaire contre redirection de côté ; deux porteurs Lightning Rod ou Storm Drain ; attaque alliée mono-cible ; attaque spread ; poudre contre immunité poudre ; Snipe Shot ; Stalwart/Propeller Tail ; cible initiale K.-O. avant l'action ; suppression de capacité et égalité des handlers.

### E. Statuts et conclusion IA2

| Couche | Résultat |
|---|---|
| Run & Bun — score/tie-break/forecast des redirections | UNKNOWN / SOURCE SILENT |
| Battle Planner — pipeline complet de redirection | NOT ESTABLISHED |
| Showdown Gen 9 — règles de cible/redirection | SOURCE-VERIFIED au snapshot épinglé |
| Arbitrage exact de toutes les redirections concurrentes | PARTIAL ; probes non exécutées |
| Sunset Arise — coefficients et politique IA | NON APPROUVÉ / NON TESTÉ |

**Conclusion :** le moteur ne redirige pas indistinctement toutes les attaques : le passage standard concerne les cibles mono-cibles sans suivi explicite ; Follow Me et Rage Powder partagent une priorité de mouvement mais Rage Powder possède une condition supplémentaire d'immunité poudre ; Stalwart, Propeller Tail et Snipe Shot suivent la cible au lieu d'utiliser la redirection standard. Le retargeting après K.-O. est une étape distincte. Run & Bun ne fournit pas de règle vérifiable de scoring ou de départage tactique : UNKNOWN reste le statut correct.

**Limites de tranche :** lecture statique des sources du dépôt et des documents projet ; aucun test, build, benchmark ou runtime exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01 à B5-DEC-09 restent ouverts.


## 11.86 — Neutralisation, suppression ponctuelle et contournement des capacités (tranche 54)

**Objet :** préciser ce que recouvrent les capacités/effets qui neutralisent une capacité, l'ignorent pour une attaque, ou protègent contre cette neutralisation. Cette tranche complète §11.85 sans transformer ces règles moteur en scoring IA.

### A. Run & Bun 1.07 — politique de choix non démontrée

- Les éléments primaires contrôlés ne fournissent pas de barème vérifiable de sélection pour Neutralizing Gas, Gastro Acid, Mold Breaker, Teravolt, Turboblaze, Mycelium Might ou Ability Shield, ni de règle générale de prévision de leur activation.
- Le traitement des boosts ignorés/neutralisés déjà documenté en §11.59 ne suffit pas à établir que l'IA compare globalement ces capacités, simule leur durée ou choisit une action pour les contrer.
- **Statut Run & Bun : UNKNOWN / SOURCE SILENT** pour les scores et la stratégie de suppression/contournement. Ne pas attribuer de bonus tactique sur la seule base du rating compétitif d'une capacité dans Showdown.

### B. Showdown Gen 9 — distinctions fonctionnelles au snapshot épinglé

Sources : snapshot upstream `fffbaec21d70695badea6bdf6b6c2d2747c56954`, fichiers `sim/pokemon.ts`, `sim/battle.ts`, `data/abilities.ts`, `data/items.ts`, `data/moves.ts`.

1. **Neutralizing Gas — suppression globale d'aptitudes actives.** Quand l'effet est actif, `Pokemon.ignoringAbility()` fait considérer comme ignorées les capacités des Pokémon actifs, à l'exception du porteur de Neutralizing Gas et des cas protégés/particuliers. Ce n'est pas une modification permanente du champ `ability` de chaque Pokémon. À la fin de la suppression, les capacités concernées sont relancées selon le traitement du moteur.
2. **Exceptions Neutralizing Gas.** Ability Shield protège son porteur ; les capacités marquées `cantsuppress` ne sont pas neutralisées par ce mécanisme ; l'état `commanding` de Tatsugiri/Dondozo et certains états de transformation/fin d'effet ont un traitement spécifique. Gastro Acid sur le porteur de Neutralizing Gas empêche celui-ci d'être retenu comme source de suppression dans le test `ignoringAbility()`.
3. **Gastro Acid — suppression ciblée.** Le mouvement applique le volatile `gastroacid` à une cible unique. Il échoue contre une capacité `cantsuppress` et ne s'applique pas si la cible porte Ability Shield. Il ne supprime pas globalement les autres capacités du terrain. La réactivation est gérée lorsque le volatile cesse.
4. **Mold Breaker, Teravolt et Turboblaze — ignorance liée au mouvement.** Ces capacités marquent le mouvement avec `ignoreAbility`. La fonction `Battle.suppressingAbility(target)` et le pipeline d'événements déterminent ensuite quelles réponses de capacité sont ignorées pour ce mouvement. Le flag `breakable` de la capacité ciblée compte : il ne s'agit pas d'un effacement général de la capacité, ni d'une suppression durable. Ability Shield protège le porteur contre ce contournement.
5. **Mycelium Might — cas spécialisé.** Pour les mouvements de catégorie Status uniquement, l'effet réduit la priorité fractionnaire de 0,1 et marque le mouvement `ignoreAbility`. Les mouvements offensifs ne reçoivent pas cette propriété de la part de Mycelium Might. Ce n'est donc ni un Mold Breaker universel, ni une règle de priorité entière.
6. **Ability Shield — protection contextuelle.** L'objet protège son porteur de Neutralizing Gas et du contournement de capacité lié à `ignoreAbility`; il bloque également l'application de Gastro Acid dans le handler du mouvement. Il ne faut pas le modéliser comme une immunité générale aux effets de statut, ni comme une protection accordée aux alliés.
7. **Ordre et priorité.** L'ignorance de capacité est évaluée dans le pipeline d'événements de l'attaque ; elle ne doit pas être confondue avec la priorité d'action du mouvement ou avec l'ordre des redirections. Un mouvement peut ignorer certaines capacités de la cible sans changer sa cible ni sa priorité.
8. **Correction de précision à §11.85.** La relecture de `Battle.compareRedirectOrder` et de la collecte des handlers `RedirectTarget` précise le tri : priorité d'événement décroissante, vitesse décroissante, puis `effectOrder` croissant (ordre d'enregistrement des effets, notamment utile pour les égalités de vitesse entre capacités de redirection). En cas d'égalité parfaite sur les champs comparés, le comparateur ne fournit pas de critère supplémentaire explicite. La phrase de §11.85 indiquant que l'ordre exact des handlers restait entièrement indéterminé était donc trop prudente : le critère principal est maintenant source-vérifié, mais l'égalité parfaite et les cas de concurrence combinés restent à sonder.

### C. Conséquences pour redirection et protections

- La suppression globale Neutralizing Gas peut rendre inactif un handler de redirection fondé sur une capacité, sauf exception de suppression/protection applicable.
- Mold Breaker/Teravolt/Turboblaze/Mycelium Might interviennent dans le contexte du mouvement utilisé ; ils ne doivent pas être traités comme une suppression permanente du porteur de capacité.
- Ability Shield doit être évalué sur le Pokémon qui le porte, pas propagé à son partenaire.
- Une redirection, une immunité, une suppression globale, un contournement ponctuel et une protection contre ce contournement sont cinq opérations distinctes. Le pipeline doit conserver leur portée et leur ordre.

### D. Contrat fonctionnel proposé pour Sunset Arise — non adopté

- Représenter séparément `AbilityState`, `GlobalAbilitySuppression`, `MoveIgnoresTargetAbility` et `AbilitySuppressionProtection`.
- Pour chaque handler, exposer au minimum la capacité source, le porteur, la portée (globale ou cible du coup), les conditions `cantsuppress`/`breakable`, les protections d'objet et le début/fin de l'effet.
- Appliquer l'ignorance de capacité dans le calcul de l'effet ciblé, sans muter durablement la capacité ni modifier artificiellement la cible.
- Garder les priorités fractionnaires séparées des priorités entières et du tri des handlers.
- Cas de vérification future : Neutralizing Gas avec deux porteurs ; Ability Shield ; Gastro Acid sur Neutralizing Gas ; capacité `cantsuppress` ; Mold Breaker contre capacité breakable/non-breakable ; Ability Shield contre Mold Breaker ; Mycelium Might avec move Status puis attaque ; fin de Neutralizing Gas et réactivation ; redirection pendant la suppression.

### E. Statuts et conclusion IA2

| Couche | Résultat |
|---|---|
| Run & Bun — scoring / stratégie de suppression | UNKNOWN / SOURCE SILENT |
| Showdown Gen 9 — portée et exceptions de suppression | SOURCE-VERIFIED au snapshot épinglé |
| Tri RedirectTarget | priorité événementielle, vitesse, effectOrder SOURCE-VERIFIED ; égalité parfaite non spécifiée par le comparateur |
| Battle Planner — politique IA équivalente | NOT ESTABLISHED dans cette tranche |
| Sunset Arise — adoption / coefficients | NON APPROUVÉ / NON TESTÉ |

**Limites :** analyse statique documentaire ; aucun test, build, benchmark ou runtime. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01 à B5-DEC-09 restent ouverts.


## 11.87 — Hazards d'entrée : couches, immunités et effets sur le remplaçant (tranche 55)

**Objet :** préciser la résolution mécanique de Stealth Rock, Spikes, Toxic Spikes et Sticky Web, en séparant cette résolution après sélection du remplaçant de l'évaluation IA du switch. Complète §11.63–11.64 sans réécrire les scores Post-KO.

### A. Run & Bun 1.07 — prise en compte dans le score de switch

- Le guide/Post-KO décrit vitesse, OHKO/2HKO, ratio de dégâts, seuils et tie-break d'équipe ; il ne spécifie pas de calcul préalable des dégâts ou statuts causés par les hazards sur le candidat.
- Le filtre de viabilité du switch volontaire ne prouve pas que les PV du candidat sont recalculés après Stealth Rock/Spikes, ni que Sticky Web modifie la vitesse utilisée pour son classement.
- **Statut : UNKNOWN / SOURCE SILENT.** Ne pas ajouter de pénalité de hazard au score Post-KO ni réordonner les candidats sur des statistiques post-hazard sans source primaire.

### B. Battle Planner communautaire — sélection avant hazards

- Dans la branche déjà auditée, `predictAISwitchIn` / `scoreAISwitchIn` classent les candidats à partir de leur état courant, de leur vitesse et des ratios de dégâts ; l'application des hazards intervient ensuite dans `performSwitch`.
- Le traitement secondaire des hazards et ses approximations ne démontrent pas que la sélection Run & Bun anticipe les PV perdus, le statut Toxic ou la baisse de vitesse. Le traitement de Focus Sash/Sturdy dans d'autres fonctions n'est pas une preuve qu'ils sont inclus dans le score Post-KO.
- **Statut : SECONDARY IMPLEMENTATION ; scoring pré-hazard observé dans cette branche, mais runtime Run & Bun UNKNOWN.**

### C. Showdown Gen 9 — règles de résolution au snapshot épinglé

Source : `third_party/pokemon-showdown/SOURCE_MANIFEST.md`, commit `fffbaec21d70695badea6bdf6b6c2d2747c56954`, principalement `data/moves.ts`, `data/items.ts`, `data/abilities.ts`, `sim/pokemon.ts`, `sim/battle.ts`.

1. **Stealth Rock.** À l'entrée, si le Pokémon ne porte pas Heavy-Duty Boots, les dégâts valent `maxHP × 2^typeMod / 8`, avec `typeMod` borné à [-6,+6]. L'efficacité Roche modifie donc les dégâts ; ce n'est pas un montant fixe par couche.
2. **Spikes.** S'applique uniquement si `isGrounded()` et sans Heavy-Duty Boots. Les couches 1/2/3 infligent respectivement 1/8, 1/6 et 1/4 des PV max. Le calcul est distinct de Stealth Rock et ne dépend pas de l'efficacité de type.
3. **Toxic Spikes.** S'applique aux Pokémon au sol. Un type Poison entrant absorbe et retire les Toxic Spikes du côté avant le contrôle Heavy-Duty Boots ; un type Acier ou un porteur de Boots n'est pas empoisonné. Sinon, une couche applique poison et deux couches appliquent poison grave. Le statut reste soumis aux règles ordinaires d'immunité/éligibilité.
4. **Sticky Web.** S'applique aux Pokémon au sol sans Heavy-Duty Boots et tente -1 Vitesse via le pipeline commun des boosts. La baisse peut être bloquée ou modifiée par les capacités et états habituels ; ce n'est pas une réduction directe de la statistique de base.
5. **Heavy-Duty Boots.** Les quatre handlers vérifiés les consultent pour neutraliser leurs effets d'entrée : dégâts SR, dégâts Spikes, statut Toxic Spikes (sauf absorption Poison traitée avant) et baisse Sticky Web. L'objet ne rend pas le Pokémon « non au sol » ; il neutralise ces handlers de hazards.
6. **Détermination du statut au sol.** `Pokemon.isGrounded()` tient compte notamment de Gravity, Ingrain, Smack Down et Iron Ball (forçant le sol), des types Vol, Levitate, Magnet Rise, Telekinesis et Air Balloon (selon les conditions de suppression et de champ). Les Spikes/Toxic Spikes/Sticky Web ne doivent donc pas utiliser un simple test de type Sol.
7. **Air Balloon et Levitate.** Ils interviennent via la détermination `isGrounded`, donc empêchent les effets conditionnés au sol ; ils ne bloquent pas Stealth Rock, qui vérifie les Boots et l'efficacité de type séparément. Un Pokémon Vol/Levitate peut ainsi subir Stealth Rock tout en évitant les hazards au sol.
8. **Magic Guard.** Son handler de dégâts refuse les dommages indirects dont l'effet n'est pas un mouvement. Les dégâts de hazards proviennent des effets de side condition : le contrôle doit être conservé dans la résolution, sans assimiler Magic Guard à une immunité générale à tous les hazards (notamment aux baisses de stats ou aux statuts).
9. **Ordre d'entrée et interactions.** Les handlers `onSwitchIn` des effets de côté sont collectés par `fieldEvent('SwitchIn')` puis ordonnés par `speedSort`; plusieurs entrées en attente sont regroupées dans le même événement. Ne pas imposer un ordre fixe SR → Spikes → Toxic Spikes → Sticky Web sans préserver le tri effectif des handlers et leurs interactions (ex. absorption Toxic Spikes).
10. **Effets distincts.** Les hazards produisent trois familles de résultats : dégâts PV (SR/Spikes), statut (Toxic Spikes) et baisse de stage (Sticky Web). Leur éligibilité, leurs immunités, leurs arrondis et leurs conséquences sur la viabilité doivent rester séparés.

### D. Contrat fonctionnel proposé pour Sunset Arise — non adopté

- Conserver un `SwitchCandidateSnapshot` avant entrée et un `PostEntrySnapshot` après application des hazards ; ne pas muter rétroactivement les données du score initial.
- Implémenter chaque hazard avec sa règle d'éligibilité : type effectiveness pour SR ; couches + grounded pour Spikes ; grounded/type Poison/Steel/Boots pour Toxic Spikes ; grounded pour Sticky Web.
- Centraliser `isGrounded` et exposer sa cause (Flying, Levitate, Air Balloon, Gravity, Ingrain, Smack Down, Iron Ball, Magnet Rise, Telekinesis).
- Évaluer Heavy-Duty Boots par handler ; Magic Guard dans la couche de dégâts indirects ; ne pas faire d'un seul booléen `hazardImmune` une explication complète.
- Après entrée, recalculer PV, statut, stages et vitesse effective pour les décisions futures ; ne pas attribuer ces effets à l'IA avant qu'ils soient effectivement résolus.
- Cas de validation futurs : SR sur faiblesses/résistances ; Spikes 1/2/3 couches ; Toxic Spikes 1/2 couches avec Poison/Steel/Boots ; Sticky Web avec Clear Body/Contrary ; Magic Guard ; Air Balloon/Levitate/Flying ; Gravity/Iron Ball/Smack Down ; double switch et absorption Toxic Spikes.

### E. Statuts et conclusion IA2

| Couche | Résultat |
|---|---|
| Run & Bun — projection des hazards dans le score Post-KO | UNKNOWN / SOURCE SILENT |
| Battle Planner — score avant application des hazards | SECONDARY IMPLEMENTATION observée |
| Showdown Gen 9 — règles des quatre hazards | SOURCE-VERIFIED au snapshot épinglé |
| Ordre exact et interactions combinées pour tous scénarios | PARTIAL ; probes non exécutées |
| Sunset Arise — adoption / scoring post-hazard | NON APPROUVÉ / NON TESTÉ |

**Conclusion :** Heavy-Duty Boots neutralise les effets des quatre hazards vérifiés ; Air Balloon et Levitate ne protègent que des effets conditionnés au sol, pas de Stealth Rock ; Magic Guard relève des dégâts indirects, pas des statuts ou baisses de stage. Toxic Spikes comporte une exception importante : un entrant Poison au sol absorbe les couches avant le contrôle Boots. La sélection du remplaçant et la résolution de ses hazards restent séparées tant que le guide Run & Bun ne prouve pas le contraire.

**Limites de tranche :** analyse statique documentaire et du snapshot épinglé ; aucun test, build, benchmark ou runtime exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01 à B5-DEC-09 restent ouverts.


## 11.88 — Statuts primaires, immunités et protections collectives (tranche 56)

**Objet :** compléter §11.50 sur le scoring des mouvements de statut en séparant l'éligibilité mécanique, les protections individuelles/collectives, les volatiles et les effets secondaires. La présente tranche ne redéfinit aucun score Run & Bun.

### A. Run & Bun 1.07 — scores connus, couverture des immunités non exhaustive

- §11.50 conserve les scores de guide documentés pour paralysie (+7 de base, synergies conditionnelles), brûlure (+6), sommeil (+6 avec tirages de bonus conditionnels) et poison (+6 avec bonus conditionnels). Ces valeurs décrivent le scoring tactique transcrit, pas une preuve de l'ordre runtime des contrôles.
- Le guide distingue implicitement la cible « endormissable » et les filtres de légalité/utilité, mais ne livre pas une matrice exhaustive et ordonnée des immunités par capacité, terrain, protection de côté, statut primaire et effet secondaire.
- Les refus détaillés visibles dans le calculateur communautaire (Limber/types Ground-Electric, type Fire, Insomnia/Vital Spirit/Sweet Veil, Electric/Misty Terrain, Poison/Steel/Corrosion, Grass/Overcoat/Safety Goggles) restent **SECONDARY_IMPLEMENTATION**. Le README de cet outil signale que `statusApplyingMoves` est incomplet et que son filtre final ne couvre pas uniformément tous les mouvements.
- **Conclusion Run & Bun :** scores des familles de statuts documentés en §11.50 ; scoring propre à Safeguard, Misty Terrain, Electric Terrain, Purifying Salt, Pastel Veil, Good as Gold, Ability Shield et aux interactions de bypass = **UNKNOWN / SOURCE SILENT**. Ne pas recopier les filtres du calculateur comme des règles du runtime.

### B. Showdown Gen 9 — pipeline d'application et immunités naturelles

Source : snapshot local référencé par `third_party/pokemon-showdown/SOURCE_MANIFEST.md`, commit `fffbaec21d70695badea6bdf6b6c2d2747c56954`. Lecture statique de `sim/pokemon.ts`, `sim/battle.ts`, `data/typechart.ts`, `data/abilities.ts`, `data/moves.ts` et `data/items.ts`.

1. **Ordre de contrôle d'un statut primaire.** `Pokemon.setStatus` appelle d'abord `runStatusImmunity`, puis l'événement `SetStatus`, avant d'enregistrer le statut et d'exécuter ses événements de démarrage/AprèsSetStatus. `runStatusImmunity` vérifie d'abord l'immunité naturelle de type via le type chart, puis l'événement `Immunity`. Une capacité ne doit donc pas être confondue avec une immunité de type.
2. **Immunités naturelles Gen 9 vérifiées dans le type chart :** Électrik est immunisé à la paralysie ; Feu à la brûlure ; Glace au gel ; Poison et Acier au poison et au poison grave. Corrosion constitue une exception explicite côté source : `setStatus` saute ce contrôle naturel lorsque la source possède Corrosion et tente poison/toxic. Cette exception ne transforme pas Corrosion en immunité universelle ignorée.
3. **Immunités par capacité, porteur individuel :** Limber bloque la paralysie ; Water Veil la brûlure ; Immunity le poison/toxic ; Insomnia et Vital Spirit le sommeil et Yawn ; Purifying Salt bloque les statuts primaires appliqués par mouvement et Yawn ; Leaf Guard bloque les statuts primaires et Yawn sous soleil effectif (Sunny Day/Desolate Land). Ces capacités ont des portées et flags différents ; la cure d'un statut déjà présent via `onUpdate` est distincte du refus d'une nouvelle application.
4. **Cas particuliers :** Comatose refuse les statuts appliqués par mouvement et porte `cantsuppress` (sans flag `breakable`) ; il ne doit pas être traité comme une immunité ordinaire contournable par Mold Breaker. Good as Gold bloque les mouvements de catégorie Status dirigés vers un autre Pokémon ; il ne constitue pas un filtre général des effets secondaires de mouvements offensifs.
5. **Protection d'équipe :** Pastel Veil bloque poison/toxic sur son porteur et ses alliés, et soigne aussi ces statuts à l'entrée/à la mise à jour. Sweet Veil bloque sommeil et Yawn sur les alliés. Flower Veil bloque les statuts venant d'une autre source sur les alliés de type Plante. Ce sont des handlers d'équipe distincts des capacités d'immunité individuelle.
6. **Statut primaire et volatile :** Yawn et confusion passent par l'ajout d'un volatile, avec `runStatusImmunity` puis `TryAddVolatile`; ils ne sont pas équivalents à l'enregistrement direct de `slp`. Insomnia/Vital Spirit, Purifying Salt, Leaf Guard, terrains et Safeguard ont des hooks spécifiques pour Yawn. Les protections doivent être évaluées sur l'effet réellement appliqué, pas uniquement sur le nom « sommeil ».

### C. Terrain et protection de côté — portée différente

- **Misty Terrain :** pour une cible au sol et non semi-invulnérable, le handler `onSetStatus` refuse l'application d'un statut ; il bloque aussi confusion et Yawn via `onTryAddVolatile`. L'éligibilité dépend de `isGrounded()`, pas du seul type Sol. Le handler ne contient pas de filtre explicite « adversaire seulement ».
- **Electric Terrain :** pour une cible au sol et non semi-invulnérable, il bloque spécifiquement sommeil et Yawn ; il ne faut pas l'étendre à la paralysie, brûlure ou poison.
- **Safeguard :** side condition d'équipe qui interrompt les applications de statut provenant d'une autre source que la cible ; son handler traite aussi confusion/Yawn. Infiltrator peut contourner cette protection pour les mouvements adverses concernés. Ce n'est ni une capacité portée par un Pokémon, ni une immunité naturelle.
- Les trois protections ne sont donc pas interchangeables : Misty Terrain couvre les statuts sur cibles au sol, Electric Terrain cible sommeil/Yawn, Safeguard est une protection de côté avec une exception Infiltrator.

### D. Effets secondaires, capacités ignorées et Ability Shield

1. **Shield Dust / Covert Cloak.** Les deux filtrent les effets secondaires via `ModifySecondaries`; Covert Cloak n'est pas une immunité générale aux statuts primaires. Des effets d'aptitude comme Poison Touch/Toxic Chain comportent des vérifications dédiées de Shield Dust/Covert Cloak : ne pas extrapoler une protection universelle à tout effet déclenché.
2. **Mold Breaker, Teravolt, Turboblaze et Mycelium Might.** Le mouvement peut porter `ignoreAbility`; Mycelium Might ne le fait que pour les mouvements Status et ajoute une priorité fractionnaire négative. Les handlers d'aptitudes `breakable` peuvent alors être ignorés dans les événements concernés, notamment `SetStatus` et `TryAddVolatile`.
3. **Limite du bypass.** L'immunité naturelle du type chart est contrôlée avant l'événement `Immunity` : Mold Breaker/Mycelium Might ne la suppriment donc pas. Les side conditions Safeguard et les terrains ne sont pas des capacités du Pokémon ciblé et ne sont pas neutralisés par `ignoreAbility`. Les capacités `cantsuppress`, dont Comatose, ne sont pas assimilables aux capacités `breakable`.
4. **Ability Shield.** L'objet protège son porteur contre la suppression contextuelle des capacités par `ignoreAbility`. Il ne protège ni les partenaires ni les immunités naturelles, terrains ou side conditions ; il ne rend pas Covert Cloak universel.
5. **Conséquence d'architecture.** Conserver séparément `NaturalTypeStatusImmunity`, `AbilityStatusImmunity`, `TeamStatusProtection`, `TerrainStatusProtection`, `VolatileEligibility`, `SecondaryEffectSuppression` et `MoveIgnoresTargetAbility`. L'ordre et la cause de chaque refus doivent rester traçables.

### E. Comparaison des couches et contrat fonctionnel proposé

| Couche | Établi | Non établi |
|---|---|---|
| Run & Bun 1.07 | Scores de base et synergies de statut déjà consignés en §11.50 | Matrice exhaustive des immunités, ordre runtime et scoring dédié des protections |
| Calculateur communautaire | Plusieurs filtres de statut explicitement codés | Fidélité runtime ; couverture complète ; ordre canonique |
| Showdown Gen 9 | Type chart, hooks d'immunité, terrains, Safeguard, effets secondaires et bypass dans le snapshot | Politique de sélection IA Run & Bun |
| Sunset Arise | Besoin de séparer éligibilité, protection et score | Coefficients, règles propriétaires et adoption : NON APPROUVÉS / NON TESTÉS |

**Contrat proposé, non adopté :**
- Résoudre l'éligibilité mécanique par cible et par effet avant d'évaluer l'utilité IA.
- Distinguer statut primaire, volatile (Yawn/confusion), effet secondaire et effet de capacité/objet.
- Conserver la provenance (move, capacité, objet, terrain, side condition), la cible protégée et la cause du refus.
- Appliquer le bypass seulement aux handlers de capacités effectivement contournables ; ne jamais l'étendre aux immunités de type ou aux protections de terrain/équipe.
- Ne pas transformer les scores de la section §11.50 ni les filtres du calculateur en règle propriétaire sans source ou décision explicite.

**Limites :** analyse statique documentaire du snapshot épinglé ; aucun test, build, benchmark ou runtime exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01 à B5-DEC-09 restent ouverts.


## 11.89 — Effets secondaires des coups : filtrage, chances, Sheer Force et effets déclenchés à l'impact (tranche 57)

### A. Périmètre et sources

Cette tranche approfondit le sous-système des effets secondaires des mouvements offensifs et le distingue des effets d'aptitude déclenchés lors d'un coup dommageable. Elle complète §11.88 sans réécrire les immunités de statut primaire, les terrains ou Safeguard.

- **Run & Bun 1.07 :** transcriptions de la matrice B5, notamment §11.13 et §11.50, et registre des rencontres. Ces sources attestent des prédicats ciblés (Fake Out et Shield Dust) ainsi que de sets portant Serene Grace, Sheer Force, Poison Touch ou King's Rock ; elles ne constituent pas un scoring complet de ces effets.
- **Référence mécanique :** snapshot Pokémon Showdown Gen 9 épinglé fffbaec21d70695badea6bdf6b6c2d2747c56954, fichiers sim/battle-actions.ts, sim/battle.ts, data/abilities.ts, data/items.ts et data/moves.ts.

### B. Pipeline des effets secondaires déclarés par le mouvement

1. Les données de mouvement peuvent déclarer des effets secondaires ciblés (statut, volatile, baisse de stage, etc.) et/ou des effets secondaires personnels. Dans BattleActions.moveHit, le moteur exécute les effets de coup, puis les self-drops, puis le traitement des effets secondaires déclarés ; ces étapes ne sont pas interchangeables.
2. Pour chaque cible encore valide, secondaries appelle d'abord runEvent('ModifySecondaries', ...) sur une copie de la liste. Les filtres d'aptitude/objet modifient donc la liste avant le tirage aléatoire.
3. Le moteur effectue ensuite un tirage par effet secondaire restant et par cible. Un effet sans champ chance est appliqué sans ce tirage conditionnel ; sinon le résultat du tirage est comparé à la chance déclarée. Les effets ne doivent pas être réduits à une probabilité globale unique lorsque plusieurs secondaires coexistent.
4. **Shield Dust** et **Covert Cloak** filtrent les secondaires en conservant les entrées marquées self. Ils empêchent donc les effets secondaires dirigés contre le porteur, mais ne neutralisent pas automatiquement les boosts/effets personnels de l'attaquant. Shield Dust porte le flag breakable ; Covert Cloak est un objet, pas une capacité contournable par Mold Breaker.
5. **Serene Grace** double les chances non nulles des secondaires du mouvement et la chance de move.self au stade onModifyMove. C'est une modification des chances, pas une garantie d'application ni une suppression des filtres de la cible. Les capacités de statut primaire et les protections de côté restent des contrôles distincts.

### C. Sheer Force : trois conséquences distinctes

- Si le mouvement comporte des secondaires et n'est pas déjà marqué hasSheerForceBoost, Sheer Force retire move.secondaries, retire aussi move.self et marque le mouvement hasSheerForce.
- Le mouvement marqué reçoit le multiplicateur de puissance codé 5325/4096 (environ +30 %).
- Le moteur expose suppressingSecondaries() et saute alors les hooks AfterMoveSecondary / AfterMoveSecondarySelf dans les chemins concernés. Il ne faut donc pas assimiler Sheer Force à une suppression générale de tous les événements déclenchés par dégâts : les handlers d'aptitude situés sur d'autres événements, tels que onSourceDamagingHit, doivent être analysés séparément.

### D. Effets ressemblants, mais hors du tableau standard des secondaires

1. **King's Rock et Razor Fang** ajoutent chacun un secondaire de flinch à 10 % aux mouvements non-Status, sauf si un flinch est déjà présent. Une fois ajouté à move.secondaries, cet effet passe par le pipeline ModifySecondaries et peut être filtré par Shield Dust / Covert Cloak. Il ne s'agit pas d'un bonus de score IA établi.
2. **Poison Touch** n'est explicitement pas un secondaire de mouvement : son handler onSourceDamagingHit vérifie d'abord Shield Dust et Covert Cloak, exige le contact, puis tente un poison avec une chance de 30 %.
3. **Toxic Chain** est également un effet onSourceDamagingHit, pas une entrée move.secondaries. Il vérifie explicitement Shield Dust / Covert Cloak puis tente le poison grave avec une chance de 30 % ; le handler consulté ne pose pas le test de contact de Poison Touch.
4. Il serait donc incorrect de modéliser ces deux aptitudes comme de simples secondaires ajoutés au mouvement, ou de supposer que Serene Grace double leurs chances : leurs handlers utilisent un tirage propre et ne passent pas par le tableau ModifySecondaries.

### E. Ce que les sources IA Run & Bun établissent — et n'établissent pas

- Le guide transcrit donne un cas de filtrage explicite : **Fake Out +9** au premier tour de présence de l'IA si la cible n'a ni Shield Dust ni Inner Focus (§11.13). C'est un prédicat de sélection propre à Fake Out, pas une règle universelle pour tous les effets secondaires.
- Le registre de rencontres atteste des sets avec Serene Grace (notamment Meloetta et Shaymin-Sky), Sheer Force (notamment Camerupt-Mega, Landorus et Nidoking), Poison Touch et des objets King's Rock. La présence dans un set ne prouve pas le scoring, le choix de l'attaque ni une simulation de chance secondaire.
- Aucun barème Run & Bun vérifiable n'est établi ici pour Serene Grace, Sheer Force, Shield Dust hors cas Fake Out, Covert Cloak, King's Rock, Razor Fang, Poison Touch ou Toxic Chain : **UNKNOWN / SOURCE SILENT** pour leur valorisation tactique générale. Ne pas dériver un score du rating d'aptitude Showdown ni du fonctionnement moteur.

### F. Contrat fonctionnel proposé, non adopté

- Représenter séparément MoveSecondaryDefinition, SecondaryTargetFilter, SecondaryChanceModifier, SecondaryRollAndApplication, AfterMoveSecondaryHook et OnDamagingHitAbilityEffect.
- Conserver, pour chaque effet, sa provenance (mouvement, aptitude ou objet), sa cible (adversaire, allié, utilisateur), sa chance avant/après modificateur et la raison d'un filtrage.
- Évaluer la valeur tactique à partir de la probabilité d'application réellement admissible, sans confondre probabilité de toucher, probabilité du secondaire et utilité de l'effet.
- Ne pas appliquer Serene Grace à Poison Touch/Toxic Chain sans règle source ; ne pas faire de Shield Dust/Covert Cloak une immunité à tous les événements post-dégâts ; ne pas transformer Sheer Force en annulation globale de tous les effets d'aptitude.

**Limites :** analyse statique du snapshot épinglé et confrontation documentaire Run & Bun ; aucun test, build, benchmark ou runtime exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01 à B5-DEC-09 restent ouverts.


## 11.90 — Contact, capacités réactives et objets déclenchés à l'impact (tranche 58)

### A. Périmètre et distinction avec les représailles déjà couvertes

Cette tranche complète §11.70 et §11.89 sans recopier le traitement d'Aftermath/Innards Out, Rough Skin, Iron Barbs et Rocky Helmet déjà établi. Elle approfondit la définition opérationnelle du contact, les capacités réactives qui modifient le lanceur ou le terrain, ainsi que les objets qui réagissent à un coup même sans contact.

- **Guide Run & Bun 1.07 / B5 :** GEN9_ADVENTURE_OPPONENT_AI.md §3.2–3.5 et matrice §11.70. Le guide demande de prendre en compte les dégâts de contact et les contreparties, mais ne donne pas de barème vérifiable pour anticiper individuellement les capacités réactives ou objets déclenchés par l'impact.
- **Référence mécanique :** snapshot Pokémon Showdown Gen 9 épinglé `fffbaec21d70695badea6bdf6b6c2d2747c56954`, principalement `sim/battle.ts`, `sim/battle-actions.ts`, `data/abilities.ts` et `data/items.ts`.

### B. Ce qui constitue le contact — et ce qui peut le neutraliser

1. Le test mécanique central est `checkMoveMakesContact(move, attacker, defender)` : il consulte le flag `move.flags.contact`. Le contact n'est donc pas synonyme de catégorie Physique ; c'est une propriété propre au mouvement. Une attaque spéciale peut être de contact si ses données le déclarent, et une attaque physique peut ne pas l'être.
2. **Protective Pads** fait échouer ce test lorsque le lanceur porte l'objet. Il neutralise ainsi les réactions qui passent effectivement par `checkMoveMakesContact`, notamment les dégâts de Rocky Helmet/Rough Skin/Iron Barbs et plusieurs réactions de statut ou de capacité.
3. Cette protection ne doit pas être propagée par simple intuition à chaque code qui lit le flag brut `move.flags.contact`. Par exemple, le handler de **Pickpocket** consulte directement ce flag dans `onAfterMoveSecondary`, tandis que Sticky Barb appelle le helper commun. Chaque interaction doit donc être vérifiée sur son chemin de code propre ; « Protective Pads bloque tout ce qui mentionne contact » serait une règle trop large.
4. Le contact et le déclenchement sur coup sont deux axes distincts. Plusieurs capacités et objets réagissent à `DamagingHit` sans exiger le contact ; Protective Pads ne transforme pas ces effets en effets bloqués.

### C. Réactions de capacité après un coup

Le snapshot montre plusieurs familles, à ne pas réduire à une seule pénalité « contact » :

- **Statuts infligés au lanceur sous condition de contact :** Static (paralysie, 30 %), Flame Body (brûlure, 30 %), Poison Point (poison, 30 %), Effect Spore (tirage parmi sommeil/paralysie/poison avec immunité poudre préalable) et Cute Charm (attraction, 30 %). Les statuts restent soumis à leurs propres immunités et conditions ; un contact n'assure donc pas leur application.
- **Dégâts et changements de statistiques au contact :** Rough Skin et Iron Barbs infligent chacun 1/8 des PV max de base du lanceur ; Rocky Helmet inflige 1/6. Gooey et Tangling Hair tentent -1 Vitesse ; les handlers emploient le test de contact commun.
- **Changement ou échange de capacité :** Mummy et Lingering Aroma remplacent la capacité du lanceur par celle du porteur sous leurs conditions respectives ; Wandering Spirit échange les capacités des deux Pokémon au contact. Les protections de capacité non remplaçable (`cantsuppress`) et l'état de la cible sont vérifiés dans les handlers.
- **Effet conditionné par le K.-O. :** Perish Body ajoute Chant Funèbre aux deux Pokémon au contact, sauf si le lanceur porte déjà ce volatile. Le déclenchement ne se confond pas avec une simple baisse de statistiques ou un statut immédiat.
- **Effets réactifs sans exigence de contact :** Cursed Body peut désactiver l'attaque source (tirage 30 %) ; Weak Armor réagit aux coups Physiques ; Justified au type Ténèbres ; Thermal Exchange au type Feu ; Water Compaction au type Eau ; Electromorphosis ajoute Charge ; Steam Engine réagit aux types Eau/Feu ; Sand Spit pose la météo Sable ; Seed Sower pose le Champ Herbu ; Toxic Debris pose des Pics Toxik après un coup Physique. Ces exemples confirment que « touché » ne signifie pas « contact ».

### D. Objets déclenchés par l'impact

- **Rocky Helmet** est bien conditionné par le contact et utilise `onDamagingHitOrder: 2`. Il ne doit pas être confondu avec les capacités Rough Skin/Iron Barbs, qui sont des handlers de capacité et déclarent un ordre différent.
- **Jaboca Berry / Rowap Berry** réagissent respectivement à un coup Physique / Spécial et renvoient des dégâts au lanceur actif ; le handler vérifie explicitement Magic Guard et consomme la baie si les conditions sont remplies. Ce ne sont pas des effets de contact.
- **Absorb Bulb, Cell Battery, Luminous Moss et Snowball** consomment l'objet après un coup du type correspondant et appliquent le boost défini par l'objet. Le déclencheur est le type du mouvement, pas le contact.
- **Weakness Policy** se déclenche sur un coup super efficace admissible et applique ses boosts ; il ne requiert pas le contact.
- **Air Balloon** est retiré sur `DamagingHit` et aussi via `AfterSubDamage` pour certains dommages secondaires. Il s'agit d'une perte d'objet à l'impact, pas d'une réaction de contact.
- **Sticky Barb** transfère l'objet via `onHit` si le lanceur n'en porte pas et si le contact est reconnu. Ce chemin diffère des objets `onDamagingHit` : il faut conserver la distinction entre hit et damaging hit.

### E. Pipeline et ordre — limites d'interprétation

Dans `BattleActions.moveHit`, les effets de coup et les effets secondaires sont traités avant l'émission de l'événement `DamagingHit` pour les cibles dont le résultat de dégâts est numérique. Le code précise qu'une valeur numérique de zéro compte encore comme un coup dommageable pour certains handlers, par exemple Static. Les cibles dont le coup a été interrompu/invalidé ne sont pas ajoutées à cette liste de résultats numériques.

Les handlers peuvent déclarer un ordre explicite (`onDamagingHitOrder`) et le moteur calcule également des priorités/sous-ordres selon le type d'effet. Le snapshot place notamment les capacités et les objets dans des sous-ordres distincts, avec des exceptions explicites pour Poison Touch et Perish Body. Il ne faut donc pas inventer un ordre global unique « tous les talents puis tous les objets » sans tenir compte des priorités et ordres individuels.

### F. Ce que Run & Bun permet d'affirmer

- Le guide B5 demande d'intégrer les dégâts de contact et les contreparties dans l'évaluation tactique (§3.2–3.5), et §11.70 avait déjà identifié le silence des sources sur l'anticipation des dégâts de contact et des représailles.
- Les sources Run & Bun contrôlées ne donnent pas de formule dédiée et vérifiable pour Protective Pads, Static, Flame Body, Effect Spore, Cute Charm, Gooey, Tangling Hair, Mummy, Lingering Aroma, Wandering Spirit, Perish Body, ni pour les objets réactifs listés ci-dessus.
- La présence de capacités/objets dans un set ou une rencontre ne démontre pas que le scorer anticipe leur déclenchement, leur chance, leur impact sur l'action suivante ou leur coût attendu : **UNKNOWN / SOURCE SILENT** pour le scoring spécifique.
- Ne pas inventer une pénalité universelle pour chaque attaque de contact. Toute anticipation doit dépendre de l'effet réellement identifié, de sa condition, de son applicabilité, de l'information connue par le profil et de son impact probabiliste.

### G. Contrat fonctionnel proposé, non adopté

- Séparer `MoveContactClassification`, `ContactSuppressionByAttackerItem`, `DamagingHitReaction`, `ContactReaction`, `ReactiveHeldItem` et `OnHitItemTransfer`.
- Pour chaque réaction, tracer : porteur, lanceur affecté, condition de contact ou de type/puissance, ordre/priorité, chance, immunités, protection applicable, consommation d'objet et conséquences sur les actions restantes.
- Distinguer probabilité de toucher, réalisation du contact, déclenchement du handler, succès de l'effet secondaire et valeur tactique.
- Ne pas déduire du snapshot Showdown une politique de score Run & Bun, ni adopter ces détails comme règle propriétaire Sunset Arise sans validation.

**Limites :** analyse statique documentaire du snapshot épinglé et confrontation du guide Run & Bun ; aucun test, build, benchmark ou runtime exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01 à B5-DEC-09 restent ouverts.


## 11.91 — Chaînes de K.-O., sorties forcées et actions restantes (tranche 59)

### A. Périmètre

Complément de §11.70 (représailles et K.-O. indirects), §11.87 (hazards d'entrée) et §11.89–11.90 (effets secondaires et réactions à l'impact), sans recopier leurs inventaires. Sources : guide Run & Bun B5 §3.2–3.5 ; snapshot Pokémon Showdown Gen 9 épinglé `fffbaec21d70695badea6bdf6b6c2d2747c56954`, fichiers `sim/battle-actions.ts`, `sim/battle.ts`, `sim/battle-queue.ts`, `data/abilities.ts`, `data/items.ts`, `data/moves.ts`.

### B. Multi-coups et résolution des K.-O.

1. `hitStepMoveHitLoop` détermine le nombre de coups puis traite chaque impact dans une boucle. Les réactions d'impact peuvent donc intervenir par coup ; le total des dégâts est accumulé séparément.
2. En Gen 5+, le chemin standard appelle `resolveFaints` après la boucle multi-coups, et non comme si chaque impact était un mouvement complet indépendant. Les chemins spéciaux d'évanouissement immédiat (`instafaint`) et les exceptions de génération restent distincts.
3. Après la boucle, le moteur traite le recul, met à jour les données d'attaque, exécute les hooks `AfterMoveSecondary`, puis évalue notamment `EmergencyExit` sur les cibles encore vivantes. Il faut distinguer événement par impact, événement post-mouvement et événement de K.-O.
4. `resolveFaints` parcourt une file de K.-O. Les hooks `Faint` interviennent pendant le traitement de chaque Pokémon ; `AfterFaint` est émis après ce traitement. Un hook peut provoquer un autre K.-O. qui rejoint la chaîne. L'ordre dépend de la file, des priorités d'événements et des règles de génération, pas d'une règle générale « tout à la fin du tour ».
5. Une action choisie par un Pokémon K.-O. n'est pas transférée à son remplaçant. Le remplacement est une demande distincte. Un allié encore actif conserve sa propre action, sous réserve de sa légalité lorsque le moteur l'exécute.

### C. Réactions au K.-O. : conditions distinctes

- **Aftermath / Innards Out :** handlers `onDamagingHit` conditionnés par le K.-O. du porteur. Aftermath exige aussi un contact reconnu et inflige au lanceur un quart de ses PV max de base. Innards Out renvoie des dégâts fondés sur les dégâts reçus, avec ajustement du total pour certains mouvements non spread. Le dommage renvoyé peut provoquer un K.-O. secondaire.
- **Moxie / Beast Boost :** hooks `onSourceAfterFaint` ; ils boostent la source uniquement si la cause du K.-O. est un effet de type mouvement (`effectType === 'Move'`). Moxie augmente l'Attaque ; Beast Boost choisit la meilleure statistique admissible. Ne pas les déclencher indistinctement sur poison, représaille de capacité, recul ou dégâts résiduels.
- **Soul-Heart :** hook `onAnyFaint`, différent d'un boost attribué à la source du K.-O. par mouvement. Il réagit à l'événement de K.-O. d'un Pokémon du champ, selon le pipeline d'événements.
- **Destiny Bond / Grudge :** volatiles traités lors de `onFaint`. Dans le snapshot, les deux vérifient une cause de type mouvement non `futuremove` et un lanceur encore présent. Destiny Bond peut alors mettre le lanceur K.-O. ; Grudge vide les PP de l'attaque source. Ce ne sont pas des réactions génériques à tout dommage indirect ou résiduel.
- **Fell Stinger :** hook personnel `onAfterMoveSecondarySelf` qui vérifie que la cible est K.-O. après le mouvement et accorde +3 Attaque au lanceur. C'est un effet post-mouvement, pas un hook générique `Faint`.

### D. Sorties forcées et objets de switch

1. **Emergency Exit / Wimp Out :** le Pokémon doit survivre, terminer à 50 % de ses PV max ou moins et avoir commencé au-dessus de 50 %. Le déclencheur est le franchissement du seuil, non le K.-O. ; le changement doit aussi être possible et aucun autre indicateur de switch incompatible ne doit prévaloir.
2. **Eject Button :** `onAfterMoveSecondary`, après un mouvement dommageable non Status, si le porteur touché survit et que les conditions de changement sont satisfaites. Il ne s'active pas sur le K.-O. du porteur.
3. **Eject Pack :** le déclencheur est une baisse de statistique subie, pas le coup ni le K.-O. isolé. Le handler prépare une sortie après le mouvement (avec chemins dédiés) et exclut notamment Parting Shot.
4. **Red Card :** après un mouvement dommageable, si porteur et attaquant sont encore vivants et que l'attaquant peut être sorti, l'objet est consommé puis le moteur tente `DragOut`. Il peut être consommé même si le phazing est ensuite empêché.
5. **Roar / Whirlwind / Dragon Tail / Circle Throw :** les données portent `forceSwitch`. Le moteur n'établit `forceSwitchFlag` que si cible et source sont vivantes, que le camp peut changer et que `DragOut` l'autorise. Dragon Tail et Circle Throw sont dommageables, à priorité -6 ; Roar et Whirlwind sont Status, également à -6. Les immunités au phazing et les restrictions de remplacement doivent être appliquées avant de compter une sortie.
6. Lorsqu'un switch se réalise, le moteur annule l'action encore en file de l'ancien actif remplacé (`queue.cancelAction(oldActive)`). Une demande de sortie, son acceptation et le switch effectif sont trois états distincts. Le remplaçant ne reprend pas l'action de l'ancien actif.

### E. Conséquences tactiques à séparer

- Distinguer probabilité de K.-O. direct, représailles conditionnées au K.-O., réactions à l'impact, boost/statut, sortie forcée et valeur du remplaçant après hazards.
- Une chaîne doit conserver la cause, la source et la cible à chaque étape. Le premier K.-O. ne suffit pas à conclure que l'attaquant ou un allié tombera ensuite.
- Un seuil Emergency Exit, un objet d'éjection, Red Card et un phazing ne sont ni un K.-O. ni un changement volontaire.
- Une sortie bloquée n'annule pas l'action ; l'action de l'ancien actif est annulée seulement si le switch se réalise. Ne jamais transférer cette action au remplaçant.
- En doubles, conserver l'identité du porteur, de la source, de la cible et du côté affecté pour `AnyFaint`, les boosts post-K.-O. et les sorties forcées. Ne pas supposer un rescoring intégral automatique des actions alliées.

### F. Preuve Run & Bun et inconnues

Le guide B5 demande de comparer dégâts, K.-O. probables, ordre d'action, conséquences immédiates des tours suivants et remplacements. Les sources contrôlées ne donnent toutefois pas de formule vérifiable pour les boosts Moxie/Beast Boost/Soul-Heart/Fell Stinger, la menace Destiny Bond/Grudge, le seuil Emergency Exit/Wimp Out, Eject Button/Pack, Red Card ou les chances de réussite du phazing : **UNKNOWN / SOURCE SILENT** pour ces branches spécifiques. Les scores de K.-O. déjà transcrits ailleurs dans la matrice restent inchangés. La présence d'un talent, objet ou mouvement dans un set ne prouve pas que le scorer anticipe sa chaîne d'événements. Showdown décrit une référence mécanique Gen 9, pas le scoring Run & Bun ni une règle propriétaire Sunset Arise.

### G. Contrat proposé, non adopté

- Décrire chaque événement avec `cause`, `source`, `target`, `effectType`, `triggerStage` (per-hit / post-move / faint / after-faint / switch), `resultingDamage`, `faintOutcome` et `switchOutcome`.
- Séparer boucle multi-coups, file de K.-O., hooks de faint, événements post-mouvement et pipeline de switch.
- Calculer les conséquences pré-action uniquement à partir des effets présents et des informations autorisées au profil ; ne pas utiliser commandes futures, tirages RNG cachés ou données privées non autorisées.
- Revalider la légalité des actions encore possibles ; annuler l'action de l'ancien actif uniquement après un switch effectif ; ne jamais la transférer au remplaçant.
- Probes runtime ultérieures : multi-coups avec K.-O. au premier impact ; Aftermath/Innards Out en chaîne ; Destiny Bond/Grudge face à une cause non-mouvement ; Soul-Heart en double K.-O. ; Fell Stinger ; franchissement ou non du seuil 50 % ; Eject Button/Pack/Red Card ; phazing bloqué/accepté ; action restante de l'ancien actif.

**Limites :** analyse statique documentaire ; aucun test, build, benchmark ou runtime exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01 à B5-DEC-09 restent ouverts.


## 11.92 — Frontière de fin de tour, demandes de remplacement et reprise de la file (tranche 60)

### A. Articulation avec §11.71 et §11.91

Cette tranche ne répète pas les formules et l'ordre interne des effets résiduels documentés en §11.71, ni les réactions au K.-O. et les sorties forcées de §11.91. Elle précise la frontière entre la file des actions du tour, l'action `residual`, les remplacements demandés au milieu d'un tour, la reprise de la file et le passage effectif au tour suivant.

Référence mécanique : snapshot Pokémon Showdown Gen 9 épinglé `fffbaec21d70695badea6bdf6b6c2d2747c56954`, principalement `sim/battle.ts` et `sim/battle-queue.ts`. Il s'agit d'une lecture statique de code de simulation, pas d'une preuve du runtime Sunset Arise.

### B. Ordre de la file et position du résiduel

- Le moteur attribue un ordre structurel aux actions : `beforeTurn` = 4 ; switch/instaswitch = 103/3 selon la catégorie ; actions de mouvement = 200 par défaut ; `residual` = 300. Le tri compare d'abord `order` croissant, puis priorité décroissante, vitesse décroissante, sous-ordre croissant et effectOrder croissant.
- Au démarrage d'une séquence de tour, `turnLoop` insère `beforeTurn`, puis ajoute `residual` à la file. Les choix des Pokémon sont ensuite exécutés avant le résiduel, qui sert de frontière de fin de tour, pas d'action intercalée entre deux attaques ordinaires.
- Après une action, en Gen 8+, si la prochaine action de la file est un mouvement ou une activation Dynamax, le moteur actualise les vitesses, recalcule les vitesses d'action des éléments encore en file et retrie cette file. Il ne faut donc pas figer une fois pour toutes la vitesse des actions restantes lorsqu'un événement précédent l'a modifiée.
- La séquence `Residual` elle-même reste un ordonnanceur distinct : §11.71 décrit ses handlers, leur tri et la résolution des K.-O. après chaque handler. Le rang `residual=300` ne donne pas l'ordre entre poison, météo, terrain, soins ou autres effets internes.

### C. K.-O. et demandes de remplacement avant le résiduel

- Après une action de mouvement, le moteur résout les K.-O. et contrôle les demandes de switch. Si un actif tombe K.-O. et que son côté peut encore changer, le moteur demande un choix de remplacement avant de reprendre la file.
- Pour une demande en cours de tour, `commitChoices` conserve la file restante (`oldQueue`), trie les nouveaux choix de remplacement, puis les place avant les actions qui restaient déjà en attente. Le tour est suspendu pendant la demande et reprend ensuite ; les actions des autres acteurs ne sont pas automatiquement supprimées ni entièrement rechoisies.
- Le remplacement est une action de switch, pas une action de mouvement. Le nouveau Pokémon n'hérite donc pas de l'attaque que l'ancien actif avait sélectionnée. Les mouvements encore en attente des autres actifs restent soumis à leurs propres conditions de validité au moment de leur exécution.
- En doubles, la demande identifie les slots qui nécessitent un remplacement. Il faut traiter les slots K.-O. et les remplaçants légaux séparément ; un K.-O. ne signifie pas que tout le côté reçoit un nouveau choix d'attaque.

### D. K.-O. résiduel et remplacement à la frontière de tour

Le chemin Gen 9 du snapshot précise la séquence suivante :

1. L'action `residual` capture les actifs et leurs PV initiaux, puis lance `fieldEvent('Residual')`. Chaque handler résiduel exécuté est suivi d'un `resolveFaints()` ; un porteur K.-O. n'exécute plus ses handlers ultérieurs, sauf exception de condition de slot.
2. À la fin de l'événement résiduel, le moteur traite les indicateurs de phazing éventuels, puis stabilise encore la file des K.-O. avec `resolveFaints`.
3. `checkFainted()` marque les actifs K.-O. comme nécessitant un remplacement lorsque leur côté peut changer. En Gen 9, le moteur émet ensuite `Update` puis réévalue `EmergencyExit` pour les Pokémon présents au début du résiduel, à partir de leurs PV initiaux capturés avant les effets résiduels.
4. Si un remplacement est nécessaire, le moteur émet une demande `switch` et suspend `turnLoop`. La décision de remplacement intervient donc après la résolution résiduelle, mais avant la fin effective du tour.
5. Quand les choix de remplacement sont validés, le tour reprend. Comme le résiduel est déjà passé et qu'il n'est pas réinséré dans la file conservée, les entrants ne subissent pas une deuxième séquence résiduelle pour le même tour. Lorsque la file est vide, `endTurn()` incrémente le compteur du tour et réinitialise plusieurs états locaux au tour (mouvement utilisé, résultats, marqueurs d'objet/statistiques, données de dégâts de tour, etc.).

### E. Conséquences pour la modélisation de l'IA

- Distinguer trois moments de décision : (1) choix initial des actions ; (2) choix de remplacement déclenché en cours de tour après un K.-O. ou une sortie forcée ; (3) choix du tour suivant après la fin de la file et la transition `endTurn`.
- Un K.-O. provoqué par un mouvement peut donc ouvrir une demande de remplacement avant que les actions alliées restantes soient exécutées. Un K.-O. résiduel ouvre une demande après la séquence résiduelle, mais avant le passage au tour suivant.
- La décision de remplacement doit utiliser l'état réellement stabilisé : actifs encore présents, slots à remplacer, PV, statuts, hazards, effets de terrain/météo et options légales. Ne pas évaluer le remplaçant comme s'il pouvait encore agir pendant le tour déjà en cours.
- Ne pas supposer qu'une action alliée déjà choisie est recalculée automatiquement après le remplacement. Le moteur conserve la file restante ; une politique IA peut toutefois vérifier la légalité de chaque action à son exécution. Le snapshot ne prouve pas une réévaluation stratégique générale par le décideur Run & Bun.
- Le seuil Emergency Exit/Wimp Out peut être franchi pendant les dégâts résiduels : le moteur mémorise les PV avant le résiduel et réévalue le hook après l'événement. Ce cas est distinct d'un K.-O. résiduel et de l'activation des objets Eject Button/Red Card traités en §11.91.
- En doubles, ne pas confondre le remplacement d'un slot avec une nouvelle phase de décision pour tous les Pokémon actifs ; les actions alliées conservées dans la file peuvent encore être exécutées.

### F. Ce que Run & Bun permet d'affirmer

Le guide B5 §3.2–3.5 demande d'évaluer l'ordre d'action, le risque de K.-O., les conséquences des tours suivants et les remplacements. §11.71 établit que le scoring Run & Bun tient compte du risque résiduel dans certaines branches Protect, mais aucune source primaire contrôlée ne prouve :
- si Run & Bun réévalue les mouvements alliés déjà sélectionnés après un remplacement en milieu de tour ;
- si le choix du remplaçant après un K.-O. résiduel est fondé sur un rescoring complet ou sur une sélection plus limitée ;
- si l'IA simule l'effet d'un résiduel sur tous les slots et tous les K.-O. possibles avant son choix initial ;
- si elle réordonne ou annule stratégiquement une action alliée restante après le changement d'état du terrain.

**Statut : UNKNOWN / SOURCE SILENT** pour le rescoring et la politique de reprise Run & Bun. La mécanique de file Showdown n'est pas transposée comme règle propriétaire.

### G. Contrat proposé, non adopté

- Modéliser séparément `ActionQueue`, `ResidualResolution`, `FaintResolution`, `ReplacementRequest`, `QueueResume` et `TurnAdvance`.
- Pour une demande intermédiaire, conserver explicitement les actions en attente et leur acteur d'origine ; revalider leur légalité sans les transférer au remplaçant.
- Après le résiduel, calculer les slots à remplacer sur l'état stabilisé, appliquer les règles de remplacement, puis clôturer le tour une seule fois la file épuisée.
- Garder un champ de cause et d'étape (`move`, `residual-handler`, `post-residual-threshold`) pour distinguer K.-O., seuil Emergency Exit et phazing.
- Probes runtime ultérieures : K.-O. direct avec deux actions alliées restantes ; K.-O. résiduel simple et double ; plusieurs slots K.-O. ; seuil Emergency Exit franchi par résiduel ; switch request bloqué/faute de remplaçant ; ordre des entrants ; conservation des actions restantes ; reprise et incrément du tour ; changement de vitesse pendant une action antérieure.

**Limites :** analyse statique du guide B5 et du snapshot Showdown épinglé ; aucun test, build, benchmark ou runtime exécuté. Aucun code du jeu, asset, fixture ou fichier P2 modifié. P1.11, P1-11-B et B5-DEC-01 à B5-DEC-09 restent ouverts.
