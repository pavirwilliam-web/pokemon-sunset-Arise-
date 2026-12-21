# B5 — Crosswalk des fixtures tactiques avec Run & Bun 1.07

**Responsable :** P2 / ChatGPT  
**Date :** 21 décembre 2026  
**Statut :** revue de couverture documentaire ; aucune fixture exécutée et aucun coefficient Sunset Arise approuvé.

## Objet

Relier les mécanismes Run & Bun 1.07 extraits dans `B5_RUN_AND_BUN_COMPARATIVE_CALIBRATION.md` aux fixtures B5 déjà présentes dans `BATTLE_AUTHORITY_FIXTURE_PACK_V1.md`. L'objectif est d'identifier les garanties déjà représentées, les assertions encore trop génériques et les cas à ajouter seulement après arbitrage P1.

## Étape 1 — Inventaire des fixtures B5 existantes

La version V1.16 du pack contient les fixtures tactiques suivantes :

| Fixture existante | Couverture documentaire |
|---|---|
| `BA-FX-B5-LEGAL-ACTION-FILTER-01` | Filtrage avant scoring des actions illégales/indisponibles. |
| `BA-FX-B5-KO-VS-DAMAGE-01` | Arbitrage qualitatif K.-O. contre dégâts et ordre. |
| `BA-FX-B5-ACCURACY-RISK-01` | Risque de précision comparé à la puissance. |
| `BA-FX-B5-STATUS-IMMUNITY-01` | Immunité et effet de statut impossible. |
| `BA-FX-B5-SETUP-SURVIVAL-01` | Setup contre risque de K.-O. avant bénéfice. |
| `BA-FX-B5-HEAL-VS-ATTACK-01` | Soin/objet contre attaque et coût d'action. |
| `BA-FX-B5-VOLUNTARY-SWITCH-COST-01` | Valeur du switch contre tour cédé et hazards d'entrée. |
| `BA-FX-B5-SWITCH-LOOP-GUARD-01` | Prévention de cycles de switch stériles. |
| `BA-FX-B5-ITEM-STOCK-AND-ACTION-01` | Stock fini et consommation de l'action par objet. |
| `BA-FX-B5-DOUBLE-JOINT-OPTIMIZATION-01` | Évaluation conjointe des actions/cibles en double. |
| `BA-FX-B5-MEGA-OPTION-COMPARE-01` | Comparaison Méga + attaque contre alternatives, sous règles B7. |
| `BA-FX-B5-WILD-PROFILE-SCOPE-01` | Profondeur tactique selon profil de rencontre déclaré. |
| `BA-FX-B5-TIEBREAK-RNG-ISOLATION-01` | Départage RNG reproductible et isolé. |
| `BA-FX-B5-SCORE-NO-CHEAT-01` | Absence de bonus cachés aux règles de combat. |

Les 12 fixtures de frontière d'information de V1.15 restent complémentaires ; elles ne prouvent pas le scoring tactique.

## Étape 2 — Correspondance avec les mécanismes Run & Bun

| Mécanisme Run & Bun | Fixture B5 existante | Couverture | Limite précise |
|---|---|---|---|
| Meilleur dégât vs K.-O. lent/rapide | `KO-VS-DAMAGE` | Partielle | Aucun calcul numérique, ordre de vitesse, priorité ou probabilité chiffrée n'est asserté. |
| Bonus de K.-O. selon vitesse | `KO-VS-DAMAGE` | Partielle | Les catégories fast/slow kill Run & Bun ne sont pas reproduites comme règles Sunset Arise. |
| Précision/risque d'échec | `ACCURACY-RISK` | Générique | Aucun barème de précision ni calcul d'espérance validé. |
| Immunités/statuts déjà présents | `STATUS-IMMUNITY` | Partielle | Pas de couverture item/move par move ni des probabilités propres à Run & Bun. |
| Pièges, boosts et setup | `SETUP-SURVIVAL` | Partielle | Pas de fixtures dédiées à chaque règle spécifique (Stealth Rock, Sticky Web, Belly Drum, Agility…). |
| Soins / Rest | `HEAL-VS-ATTACK` | Générique | Pas de test du sous-algorithme « Should AI Recover », ni des seuils 85 %/PV max documentés. |
| Protect / King's Shield / répétition | Aucune fixture spécifique | Non couvert explicitement | La fixture setup/survie ne prouve pas la pénalité de répétition ou les conditions de protection. |
| Tailwind / Trick Room / Fake Out | `DOUBLE-JOINT-OPTIMIZATION` | Partielle | Pas de comparaison explicite des vitesses ni de score par effet de terrain. |
| Attaques de contrôle (Taunt, Counter/Mirror Coat, statuts) | `STATUS-IMMUNITY` | Partielle | Les conditions de cible, dégâts attendus et risques de contre ne sont pas détaillés. |
| Remplacement Post-KO -1 à +5 | Aucune fixture dédiée | Non couvert explicitement | B5 mentionne les critères, mais aucun cas n'assert les sept catégories ni le départage par ordre de party. |
| Bonus Ditto / Wynaut / Wobbuffet | Aucune fixture dédiée | Non couvert explicitement | Espèces et pertinence pour le roster Sunset Arise non confirmées. |
| Filtre de switch volontaire (≤ -5, actif ≥50 %, 50 %) | `VOLUNTARY-SWITCH-COST`, `SWITCH-LOOP-GUARD` | Partielle | Les seuils Run & Bun ne sont pas approuvés et ne doivent pas être codés comme attentes B5. |
| Égalités d'action | `TIEBREAK-RNG-ISOLATION` | Générique | Run & Bun rapporte un tirage parmi les scores égaux ; B5 n'a pas encore choisi ce comportement. |
| Évaluation double action-cible | `DOUBLE-JOINT-OPTIMIZATION` | Structurelle | Le scoring exact Run & Bun en double n'est pas reproduit ni benchmarké. |
| Connaissance préalable équipe complète | Fixtures d'observation V1.15 | Couverture de la frontière | Run & Bun connaît l'équipe complète selon son guide ; Sunset Arise garde le scouting bloqué sans P1-11-A/B. |

## Étape 3 — Assertions que P2 peut préparer sans arbitrage fonctionnel

Les assertions suivantes sont des invariants d'architecture et de test, non des choix de poids :

1. **Légalité avant score :** une action à 0 PP, bloquée, sans cible ou interdite n'entre jamais dans la compétition de scores.
2. **Séparation des sous-systèmes :** le score d'action et le score Post-KO ne sont pas comparés sur une même échelle.
3. **Séparation switch volontaire :** le filtre d'éligibilité au switch, le classement du remplaçant et la revalidation par le moteur sont trois étapes distinctes.
4. **Entrées d'observation autorisées :** un profil tactique n'obtient pas les statistiques, moves, talents ou objets cachés par simple niveau de difficulté.
5. **RNG :** les tirages tactiques, s'ils sont retenus par P1, doivent être identifiables et reproductibles en test ; la graine et les résultats futurs ne sont pas visibles dans l'observation.
6. **Pas de triche :** aucun score ne modifie les dégâts, la précision, les PP, les stats, l'ordre réel ou la légalité du moteur.
7. **Traçabilité :** une décision de test doit pouvoir exposer critères, versions de paramètres, candidats légaux, scores et motif de départage, sans divulguer de données privées au joueur.

## Étape 4 — Cas tactiques à préparer après décision P1

| Cas candidat | Dépendance P1 | Précondition pour devenir une fixture normative |
|---|---|---|
| Fast kill vs slow kill avec valeurs Run & Bun | P1.11 profil(s) et échelle | P1 décide si les catégories et valeurs sont reprises ou adaptées. |
| Score +6/+8 probabiliste du meilleur dégât | P1.11 scoring offensif | Probabilités, tirage et sens exact du score confirmés. |
| Pièges/Protect/boosts/soins avec scores spécifiques | P1.11 catalogue de tactiques | Périmètre de moves et effets réellement présents dans Sunset Arise confirmé. |
| Barème Post-KO -1 à +5 | P1.11 sélection des remplaçants | Définition de dégâts projetés, vitesse, priorité, hazards et égalité arbitrée. |
| Bonus espèces | P1.11 + roster P1.12/P1.16 | Espèces présentes et pertinence de design confirmées. |
| Switch volontaire et seuils | P1.11 fréquence et filtre | Conditions et politique simple/double arbitrées. |
| Deux profils de fidélité | P1.11 profils | Capacité exacte de chaque profil, connaissance autorisée et critères d'acceptation définis. |

Aucun de ces cas ne doit être ajouté comme résultat attendu exact tant que les valeurs restent non approuvées.

## Étape 5 — Recommandation de clôture documentaire

Le corpus actuel couvre les invariants structurels (légalité, observation, équité, action double, switch sans boucle et départage isolé), mais pas la reproduction chiffrée de Run & Bun. Le manque n'est pas un défaut de traçabilité : il dépend principalement de décisions P1 et de la disponibilité des données de rencontre/roster.

**Recommandation P2 :** garder les fixtures V1.15/V1.16 comme socle d'invariants ; ne pas dupliquer leurs cas génériques. Une fois P1-11 arbitrée, créer un addendum de fixtures chiffrées versionné, séparant profil « référence inspirée » et profil « reproduction Run & Bun », avec paramètres attendus explicitement approuvés.

**État :** audit documentaire seulement. Aucune fixture exécutée ; aucun score Sunset Arise, seuil, probabilité ou profil adopté. P1 conserve l'autorité fonctionnelle.
