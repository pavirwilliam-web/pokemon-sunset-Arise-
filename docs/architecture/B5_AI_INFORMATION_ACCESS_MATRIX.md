# Matrice d'accès aux informations — IA adverse B5

**Projet :** Pokémon Sunset Arise  
**Responsable :** P2 / ChatGPT  
**Date :** 21 décembre 2026  
**Statut :** matrice documentaire de conformité ; elle n'autorise ni scouting avancé ni connaissance omnisciente. Les choix P1-11-A et P1-11-B restent réservés au propriétaire.  
**Source fonctionnelle :** `docs/battle/GEN9_ADVENTURE_OPPONENT_AI.md`, blob SHA `9a4405f87b0b355f175fcf847d5c68b57ac16870`  
**Décisions liées :** `docs/P1_OWNER_DECISION_REGISTER.md`, P1-11-A et P1-11-B.

## 1. Objet et règles d'interprétation

Cette matrice précise la frontière d'information de l'IA adverse sans choisir à la place du propriétaire la politique de scouting. Elle sépare :

1. les données propres au dresseur contrôlé par l'IA et à sa rencontre ;
2. l'état du combat effectivement visible/révélé ;
3. les faits déjà révélés et enregistrés ;
4. les informations non révélées ou privées du joueur ;
5. les renseignements préalables qui exigeraient une autorisation explicite de scénario/scouting.

**Règle conservatrice actuelle :** l'IA reçoit l'état courant et les informations visibles, révélées ou explicitement autorisées. En l'absence d'autorisation approuvée et déclarée dans la rencontre, elle ne reçoit pas la composition complète de l'équipe du joueur ni les données cachées de ses Pokémon.

Cette matrice ne décide pas si une information révélée reste mémorisée pendant un tour, toute la bataille ou entre les combats. Cette durée doit être portée par l'historique autoritatif des événements et/ou arbitrée avant implémentation ; aucune mémoire inter-combats n'est présumée.

## 2. Matrice d'accès par famille d'information

| Famille | Exemples de champs | Accès par défaut | Condition / limite |
|---|---|---|---|
| Données de la rencontre de l'IA | Équipe adverse contrôlée, espèces, formes, attaques, talents, objets et stocks déclarés, profil IA, format, restrictions | **Autorisé** | Seulement les données effectivement fournies à la rencontre et nécessaires à son exécution. Ne donne aucun accès aux données cachées du joueur. |
| État de combat public courant | Pokémon actifs, positions, cibles légales, météo, terrain, protections, statuts, rangs et événements visibles | **Autorisé si visible/révélé** | La projection IA doit correspondre aux informations accessibles à un adversaire dans ce format ; pas de lecture directe d'un état privé du joueur. |
| Identité d'un Pokémon du joueur déjà révélé | Espèce, forme et présence sur le terrain après apparition/révélation | **Autorisé après révélation** | Ne révèle pas automatiquement les membres encore inconnus de l'équipe. |
| Attaques du joueur | Identité d'une attaque après son utilisation ou révélation explicite | **Autorisé après révélation** | Ne pas exposer le moveset complet, les attaques non révélées ni les PP exacts privés. |
| Talent du joueur | Talent après déclenchement/annonce ou autre révélation explicite | **Autorisé après révélation** | Aucun accès anticipé à un talent non révélé. |
| Objet tenu par le joueur | Objet après activation, consommation, annonce ou autre révélation explicite | **Autorisé après révélation** | Aucun accès anticipé à un objet non révélé ; ne pas exposer l'inventaire du sac. |
| PV et état du Pokémon actif | Barre/valeur de PV et statut selon l'affichage réellement présenté à l'adversaire | **Limité à l'observation** | Si l'interface ne donne qu'une barre, ne pas fournir une valeur numérique exacte cachée à l'IA. |
| Statistiques, EV, IV, nature et calculs exacts du joueur | Valeurs numériques exactes et données de construction | **Interdit par défaut** | Une estimation tactique fondée sur les observations est distincte d'un accès à la donnée exacte. Aucun champ caché ne doit être injecté dans l'observation. |
| Pokémon de réserve non révélés | Espèces, formes, niveaux, talents, attaques et objets | **Interdit par défaut** | Un aperçu d'équipe ou une révélation de scénario ne peut exposer que les champs effectivement présentés. |
| Historique des faits révélés | Attaques/talents/objets précédemment observés | **Conditionnel à l'historique disponible** | Seuls les événements de révélation enregistrés peuvent être réutilisés. Durée de conservation et portée (tour/bataille/campagne) non arbitrées. |
| Inventaire du joueur | Objets de sac, quantités, objets non utilisés | **Interdit sauf révélation explicite** | L'utilisation visible d'un objet ne révèle pas l'ensemble du stock. |
| Commande du joueur non résolue | Attaque, cible, changement ou objet choisi pour le tour courant | **Interdit** | Ne pas consulter une commande encore cachée pour choisir l'action adverse. L'observation n'est mise à jour qu'après révélation/résolution autorisée. |
| RNG et informations futures | Graine, prochains tirages, événements non déclenchés, décisions futures | **Interdit** | Aucun accès à l'état RNG interne, aux résultats futurs ou aux événements non encore survenus. |
| Scouting / renseignement de scénario | Espèces, statistiques, attaques, talents ou champs expressément renseignés avant le combat | **Bloqué sans arbitrage** | Doit être autorisé par le propriétaire, inscrit dans les données de la rencontre, avec champs et provenance explicites. Aucun scouting implicite. |
| Combat double | Deux actifs visibles, positions, cibles et effets de zone révélés | **Autorisé si visible/révélé** | La coordination des deux décisions ne donne pas accès aux membres cachés du banc ni à la commande non résolue du joueur. |
| Pokémon sauvage contrôlé par l'IA | Ses propres attaques et état ; observations du joueur | **Même frontière d'observation** | La simplicité du profil sauvage ne donne pas d'accès supplémentaire aux informations privées du joueur. |

## 3. Contrat de construction de l'observation IA

La future couche d'observation doit suivre ces invariants :

- **Allowlist, pas blacklist :** construire l'observation à partir des champs autorisés ci-dessus ; ne pas copier l'objet complet de sauvegarde/du joueur puis retirer quelques propriétés.
- **Séparation des propriétaires :** les données propres à la rencontre IA ne doivent pas être confondues avec les données privées du joueur.
- **Provenance :** toute information additionnelle doit porter une origine identifiable : état visible, événement révélé, aperçu d'équipe explicitement montré ou autorisation de scénario.
- **Pas d'omniscience par facilité :** l'accès serveur à un objet de données ne signifie pas que le profil IA a le droit logique de l'utiliser.
- **Commandes simultanées :** une commande non résolue du joueur ne fait pas partie de l'observation de décision adverse.
- **RNG isolé :** l'IA peut recevoir le résultat d'un tirage déjà résolu lorsqu'il devient observable, jamais la graine ni les tirages à venir.
- **Pas d'inférence convertie en vérité :** un dommage observé peut soutenir une estimation tactique, mais ne transforme pas EV/IV/nature/statistique cachée en fait connu.
- **Égalité des règles :** cette frontière d'information ne change ni précision, dégâts, PP, objets, priorités ni autres règles de combat.

## 4. Scouting : contrat minimal proposé, non activé

Si le propriétaire autorise ultérieurement le scouting, la rencontre devra déclarer explicitement :

- un identifiant de source/scénario ;
- les Pokémon/champs autorisés (par exemple espèces seulement ou liste explicite de champs) ;
- la provenance de chaque renseignement ;
- le moment où le renseignement devient accessible ;
- sa durée de validité et sa portée ;
- le profil IA auquel il est accordé.

Cette liste constitue une exigence de données proposée pour empêcher une permission trop large. Elle ne choisit ni l'autorisation de scouting ni son contenu.

### Décisions propriétaire toujours ouvertes

- **P1-11-A — connaissance préalable de l'équipe complète :** interdite ; autorisée à certains profils ; autorisée seulement après événement/scouting ; autre politique.
- **P1-11-B — étendue du scouting :** aucune donnée supplémentaire ; espèces seulement ; équipe complète ; champs précis définis par scénario.

Jusqu'à arbitrage, appliquer le cas conservateur : informations courantes, révélées ou explicitement accessibles ; aucun scouting implicite ; aucune connaissance complète préalable.

## 5. Cas de conformité à couvrir

| ID | Cas | Résultat attendu |
|---|---|---|
| `BA-FX-B5-OWN-ENCOUNTER-DATA-01` | Profil IA avec équipe, attaques, objets et stock déclarés dans sa rencontre. | L'IA peut lire ses propres données de rencontre ; ces données ne donnent aucun droit d'accès au profil privé du joueur. |
| `BA-FX-B5-ACTIVE-POKEMON-REVEALED-01` | Un Pokémon du joueur entre sur le terrain et son identité est révélée. | L'IA peut utiliser cette identité et l'état public effectivement visible ; les Pokémon du banc restent cachés. |
| `BA-FX-B5-MOVE-REVEAL-ONLY-01` | Une attaque du joueur est utilisée et révélée. | L'IA peut enregistrer l'identité de cette attaque ; elle ne reçoit pas les autres attaques non révélées ni les PP exacts privés. |
| `BA-FX-B5-ABILITY-REVEAL-ONLY-01` | Le talent du joueur se déclenche et est annoncé/révélé. | L'IA peut utiliser ce talent révélé ; elle ne lit pas à l'avance les talents des autres Pokémon. |
| `BA-FX-B5-ITEM-REVEAL-ONLY-01` | Un objet tenu déclenche un effet visible ou est révélé. | L'IA peut enregistrer cet objet révélé ; elle ne reçoit ni objets non révélés ni contenu du sac. |
| `BA-FX-B5-HIDDEN-STATS-PRIVATE-01` | La sauvegarde contient EV, IV, nature et statistiques exactes non affichées à l'adversaire. | Ces valeurs ne figurent pas dans l'observation ; une estimation basée sur les faits visibles reste une estimation, pas une donnée canonique. |
| `BA-FX-B5-UNSEEN-BENCH-HIDDEN-01` | Le joueur possède des Pokémon de réserve non apparus et sans aperçu d'équipe autorisé. | Espèces, formes, niveaux, attaques, talents et objets de réserve restent absents de l'observation. |
| `BA-FX-B5-UNRESOLVED-COMMAND-HIDDEN-01` | Le joueur a choisi une action mais celle-ci n'est pas encore révélée/résolue. | La commande, sa cible et ses paramètres ne sont pas accessibles à l'IA pour cette décision. |
| `BA-FX-B5-RNG-FUTURE-ISOLATION-01` | Le moteur détient graine RNG et résultats futurs non résolus. | L'observation IA n'expose ni graine ni tirage futur. |
| `BA-FX-B5-SCOUTING-UNAPPROVED-BLOCK-01` | Le profil est avancé mais P1-11-A/B n'a pas été arbitré et la rencontre ne déclare aucune autorisation. | Aucun champ supplémentaire n'est accordé ; le profil reste limité aux informations courantes/révélées. |
| `BA-FX-B5-DOUBLE-VISIBLE-STATE-01` | Combat double avec deux adversaires actifs et effets de zone visibles. | L'IA peut coordonner ses actions sur l'état double visible sans lire le banc caché ni la commande non résolue du joueur. |
| `BA-FX-B5-REVEAL-RETENTION-UNRESOLVED-01` | Une attaque/talent/objet a été révélé, puis le Pokémon quitte le terrain. | L'événement révélé peut être conservé seulement si l'historique autoritatif le fournit ; la durée de mémoire reste à arbitrer et ne doit pas être inventée. |

## 6. Limites et non-objectifs

Cette matrice ne fixe pas :

- la politique propriétaire finale P1-11-A/B ;
- les poids tactiques, scores, seuils de changement/soin ou profils de difficulté ;
- la durée exacte de mémoire des observations révélées ;
- la structure physique du stockage ou du moteur ;
- les équipes, scouting, dialogues ou événements du scénario non fournis ;
- une validation Run & Bun, une validation Showdown ou un benchmark.

**Statut final :** frontière par défaut clarifiée et cas de conformité proposés ; scouting avancé, durée de rétention des révélations et calibration tactique restent ouverts. Aucun test, POC ou benchmark n'a été exécuté.


## 7. Coordination des profils et de la référence Run & Bun

Le brief propriétaire [P1_11_B5_RUN_AND_BUN_AI_PROFILE_DECISION_BRIEF.md](../P1_11_B5_RUN_AND_BUN_AI_PROFILE_DECISION_BRIEF.md) sépare les décisions de scoring/profils des décisions P1-11-A/B relatives au scouting et à la connaissance préalable de l'équipe. Jusqu'à arbitrage explicite, la frontière conservatrice des sections 2 à 4 reste inchangée : informations visibles/révélées/explicitement accessibles uniquement, pas de connaissance complète implicite.