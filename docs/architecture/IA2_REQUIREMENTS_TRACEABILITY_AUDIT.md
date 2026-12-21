# IA2 — Audit indépendant de traçabilité des exigences

Date : 21 décembre 2026  
Statut : audit documentaire autorisé par le propriétaire (« Go »).  
Branche examinée : `main`.  
Périmètre : spécifications B1–B8, exploration/hors combat, architecture logique, contrats client-service, contrat interservices de combat, matrice technique, modèle compte/profil/sauvegarde et cycle de vie des données.  
Limites : aucun code, POC, test pratique, intégration, modification des sources B1–B8 ou de `docs/battle/`, ni ajout de contenu scénaristique/Pokédex.

## 1. Résumé exécutif

**Avis IA2 : couverture conceptuelle générale solide, mais traçabilité insuffisamment précise pour servir de preuve de conformité.** L'architecture logique possède des modules pertinents (MOD-01 à MOD-17), les contrats client-service couvrent les principales opérations réseau et la matrice rassemble les exigences WORLD, BATTLE, GAME, SAVE et NET.

Deux écarts de matrice sont prioritaires :
1. **BATTLE-08 / Primas l'Arena :** la matrice indique que trois Pokémon du joueur sont sélectionnés aléatoirement. B1 §6.1 dit que le joueur choisit exactement trois Pokémon parmi ses six ; c'est le champion qui sélectionne aléatoirement trois Pokémon parmi les siens.
2. **BATTLE-10 / capture directe :** la matrice indique que la formule et les coefficients numériques restent à définir, alors que B6 §3.2.1 contient une « Formule numérique approuvée — capture directe hors combat ». La matrice est obsolète sur ce point ; les valeurs de difficulté par espèce et certains multiplicateurs de Balls restent toutefois à compléter.

Aucune contradiction fondamentale n'a été trouvée entre B1–B8 et l'architecture logique. D'autres omissions de traçabilité concernent notamment les niveaux des boss/gardiens, l'action consommée par les objets, les paramètres des apparitions massives et la déduplication des récompenses.

## 2. Méthode et statuts

Pour chaque besoin : source fonctionnelle → module responsable → contrat/modèle/événement → dépendances → statut.

- **Couverte** : règle et responsabilité représentées dans l'architecture ou un contrat.
- **Partielle** : principe représenté, mais contrat, cas limites ou propriété de données incomplets.
- **Non couverte** : rattachement explicite absent.
- **Contradictoire/erronée** : matrice ou reformulation en désaccord avec la source.
- **Dépend du scénario/Pokédex** : architecture prévue, contenu concret indisponible.
- **POC requis** : la documentation ne prouve pas la faisabilité pratique.

Une exigence documentée n'est pas pour autant implémentée ou validée en pratique.

## 3. Traçabilité B1 à B8

| Source | Règles à préserver | Modules | Contrats/données attendus | Statut |
|---|---|---|---|---|
| **B1 — Formats et rencontres** | Simple par défaut, double sur déclaration, équipes jusqu'à six, niveaux réels, adaptation Primas/Dominants, renfort, restrictions, exception 3v3 | MOD-04, MOD-05, MOD-06 | Format, équipes ordonnées, niveaux, rang Dominant, allié, règles spéciales, sélection | Partielle |
| **B2 — Déroulement/sauvegarde** | Déclencheurs, priorité événement, fuite, capture, capture directe, massifs, issues, persistance, points sûrs | MOD-02/03/04/06/07/10 | Événements de rencontre, état du monde/combat, points sûrs, révisions | Partielle |
| **B3 — Sac et objets** | Objet remplace l'action du Pokémon actif ; effet avant attaques ; objet sans effet non consommé et action non perdue ; restrictions Dominants | MOD-06/08 | Commande objet, cible, quantité, effet applicable, consommation, séquence | Partielle |
| **B4 — Récompenses/progression** | EXP par K.-O., Multi Exp personnalisé, EV, niveaux, apprentissage/évolution, récompenses et progression protagoniste | MOD-05/07/08/10 | Événement K.-O., calcul déterministe, commande idempotente et état profil | Partielle |
| **B5 — IA adverse** | Actions légales, aucune triche, évaluation tactique, observation permise, objets déclarés, changements, synergies doubles | MOD-05/06/08 | État observable, actions légales, données rencontre et décision | Partielle |
| **B6 — Capture** | Deux flux séparés, capture Gen V sans critique, facteurs, Ball consommée, équipe/PC, capture directe sans PV/statuts, massifs | MOD-03/05/06/08 | Commandes distinctes, RNG, données espèce/Ball/Parfum, stockage | Partielle |
| **B7 — Méga-Évolution** | Dispositif Dresseur, gemme, une activation/Dresseur, action non consommée, ordre, forme/stats/talent, persistance et exceptions | MOD-05/06/08/11/12 | État transformation, gemme, limite, forme et journal | Partielle |
| **B8 — Primo-Résurgence** | Orbe, déclenchement automatique, indépendance de la limite Méga, coexistence, forme/stats/talent/météo | MOD-05/06/08/12 | Orbe, événement d'entrée, état forme et effets météo | Partielle |

### 3.1 B1 — formats, niveaux, Primas l'Arena

MOD-06 couvre formats et état de combat ; MOD-04 déclenchement ; MOD-05 données Pokémon. Le schéma complet des données de rencontre reste à formaliser.

Points à préserver :
- format déclaré, jamais déduit implicitement ;
- équipes ordonnées et Pokémon actifs ;
- niveau réel ou référence explicite à une formule ;
- Primas : six Pokémon adverses, cinq à `min(100, N + 2)`, sixième à `min(100, N + 3)` ;
- 3 contre 3 : le joueur choisit trois de ses six Pokémon ; le champion en choisit trois aléatoirement parmi les siens ; les autres ne sont pas remplaçables ;
- Dominant : `min(100, N + 10 + rang)`, allié éventuel, renforcement unique lorsque ses PV atteignent 50 % ou moins.

**Écart M-01 — BATTLE-08.** La matrice ne distingue pas les deux côtés et laisse entendre que la sélection du joueur est aléatoire. Correction recommandée : expliciter le choix du joueur (3/6) et le tirage aléatoire du champion (3/6).

**Omission :** B2 §10 fixe aussi le niveau des boss/gardiens à `min(100, niveau maximal de l'équipe du protagoniste + 20)`. BATTLE-09 détaille les Dominants sans tracer distinctement les boss/gardiens. Ajouter une exigence dédiée ou distinguer explicitement les catégories.

### 3.2 B2 — cycle, rencontres, sauvegarde

L'architecture prévoit que monde/événement demande le combat, MOD-06 le résout et l'orchestrateur applique les conséquences. Formaliser les événements et données pour :
- type/identifiant de rencontre ;
- annulation du combat préparé lorsqu'un événement prioritaire survient ;
- fuite autorisée/interdite ;
- capture réussie terminant le combat ;
- retour au point de départ ;
- défaite et retour au soigneur, paiement conditionnel ou gratuité ;
- dresseur marqué battu, disparition du Pokémon sauvage vaincu/capturé ;
- conservation PV/PP/statuts persistants, fin des effets temporaires.

**Apparitions massives :** MOD-03 et WORLD-06 les référencent, mais le contrat doit contenir une espèce unique par groupe, emplacement, durée de sept minutes, maximum de douze individus, réapparition après quinze secondes si le groupe est sous le maximum, renouvellement aléatoire sans intervalle fixe et éligibilité dépendante du Pokédex/scénario. La spécification exploration indique que ces apparitions sont déjà le système d'événements environnementaux retenu : ne pas créer une nouvelle catégorie générique.

**Sauvegarde :** manuelle et automatique uniquement aux points sûrs hors combat/hors événement important ; pas de rencontre partiellement initialisée ; un emplacement principal par partie/profil ; restauration de la dernière révision valide. Le quota de profils relève du modèle de compte, pas de B2 seul.

### 3.3 B3 — objets consommant une action

B3 précise que l'objet remplace l'action du Pokémon actif, est résolu avant les attaques, et qu'un objet sans effet applicable n'est ni consommé ni pénalisant pour l'action. En double, chaque Pokémon actif a sa propre action.

MOD-06 porte tours/actions ; MOD-08 objets/quantités. Le contrat doit exposer acteur/emplacement, objet/quantité, cible, contexte, effet applicable, consommation et ordre de résolution. La règle est détaillée dans B3 mais insuffisamment visible comme exigence distincte dans la matrice.

Les objets de soin et Poké Balls sont interdits contre les Dominants. Cette restriction doit être vérifiée côté domaine, pas seulement masquée par l'interface. Les objets de fuite ne contournent jamais les interdictions de B2.

### 3.4 B4 — EXP, Multi Exp, EV

MOD-05 porte les individus ; MOD-07 progression/récompenses ; MOD-08 monnaie/objets ; MOD-10 persistance. À préserver :
- EXP attribuée par K.-O. adverse ;
- Pokémon K.-O. exclus du gain concerné ;
- participants recevant 100 % de leur expérience individuelle normale avec Multi Exp personnalisé ;
- enveloppe de réserve de 60 % répartie entre Pokémon n'ayant jamais participé ;
- réservistes sans EV ; participants recevant les EV même après remplacement ;
- niveau nouvellement atteint pris en compte pour le K.-O. suivant ;
- expérience/niveau du protagoniste séparés de l'EXP Pokémon ; les quêtes donnent de l'EXP au protagoniste, pas directement aux Pokémon.

MOD-07 mentionne l'idempotence, mais la clé de déduplication combat/K.-O./participant n'est pas explicitée dans le contrat métier. Le flux combat → gains → application profil → confirmation doit éviter les doubles récompenses après reprise.

### 3.5 B5 — IA adverse

MOD-06 nomme B5, MOD-05 fournit l'état Pokémon, MOD-08 les objets, et les rencontres doivent déclarer équipes, stocks et profil IA. À tracer : actions légales, informations accessibles, absence de PP/objets/bonus cachés, notation/départage reproductible, changements, objets finis et déclarés, synergies doubles et restrictions des rencontres spéciales. Seuils de changement, profils et équipes dépendent du contenu propriétaire.

### 3.6 B6 — capture

MOD-06 porte les deux flux ; MOD-05/MOD-08 les données Pokémon et objets.

Capture en combat : Pokémon sauvages ordinaires ; interdite contre dresseurs, Dominants, boss et gardiens ; calcul Gen V sans capture critique ; PV/taux espèce/Ball/statut/modificateurs ; trois contrôles de secousse ; Ball consommée en cas d'échec ; réussite terminant le combat et ajout équipe/PC.

Capture directe : cible visible sur carte, sans combat ; difficulté espèce/niveau/Ball/bonus Parfum ; PV/statuts exclus ; durée du Parfum en pas ; échec consommant la Ball et laissant le Pokémon sur carte ; réussite vers équipe/PC.

**Écart M-02 — BATTLE-10 obsolète.** B6 §3.2.1 contient une formule numérique approuvée. Mettre à jour le statut de la matrice ; conserver comme dépendances les difficultés par espèce, certains multiplicateurs de Balls et les vecteurs numériques exhaustifs. WORLD-06 doit aussi pointer vers B6 pour la capture des individus d'un massif.

### 3.7 B7 — Méga-Évolution

MOD-05 détient les formes ; MOD-06 résolution ; MOD-08 objets ; MOD-11/12 interface et présentation. Contrats/données : dispositif Dresseur, gemme ou exception Rayquaza, disponibilité selon rencontre/Pokédex, une utilisation par Dresseur/combat, transformation ne remplaçant pas l'attaque, ordre de résolution/Vitesse Méga, instance conservée, attributs individuels préservés, forme/stats/type/talent, persistance après rappel et fin après K.-O./réanimation selon B7, journal/animation non autoritaire.

Dépendances : formes réellement présentes, distribution des gemmes, obtention Méga-Anneau, équipes adverses et rencontres interdisant la mécanique. Le catalogue officiel ne prouve pas l'inclusion de chaque forme dans le Pokédex du jeu.

### 3.8 B8 — Primo-Résurgence

MOD-05/06/08/12 concernés. Contrats/données : orbe compatible tenue, déclenchement automatique à l'entrée, indépendance de la limite Méga, coexistence Méga/Primo, forme/stats/type/talent/météo, sérialisation sans réapplication erronée, présentation distincte de la logique.

Dépendances : inclusion de Kyogre/Groudon, disponibilité joueur/adversaire, obtention/transfert des orbes, rencontres autorisées, interactions météo/capacités et ressources.

**Téracristallisation :** explicitement exclue dans son document ; BATTLE-12 reflète correctement la décision. Le simulateur ne doit pas la réactiver par défaut.

## 4. Exploration et systèmes hors combat

| Exigence | Module logique | Contrat/données nécessaires | Statut |
|---|---|---|---|
| WORLD-01 — déplacement/collisions/interactions/transitions | MOD-02 | Cartes, couches, collisions, connexions, entrées, points d'arrivée | Couverte fonctionnellement ; format moteur ouvert |
| WORLD-02 — zones connectées | MOD-02 | Identifiants et graphe de transitions | Dépend du scénario/cartographie |
| WORLD-03 — temps de jeu | MOD-03/MOD-10 | Temps accumulé, pause, reprise, persistance | Partielle |
| WORLD-04 — six météos | MOD-03/MOD-12 | Météo par zone, transitions et effets | Couverte ; mapping/fréquences ouverts |
| WORLD-05 — comportements visibles | MOD-03/MOD-05 | Profil par espèce/zone et état de présence | Partielle ; profils/performances à valider |
| WORLD-06 — apparitions massives | MOD-03/MOD-06 | Espèce, emplacement, durée, plafond, respawn, éligibilité | Partielle ; schéma de données absent |
| WORLD-07 — vélo/vol/nage | MOD-02/MOD-07 | Déblocages, restrictions, destinations visitées | Partielle ; conditions ouvertes |
| WORLD-08 — ne pas inventer lieux/cartes | MOD-02/MOD-04 | Source scénario/Pokédex et provenance | Contrainte couverte ; source en attente |
| GAME-01 — quêtes/validation | MOD-04/MOD-07 | Objectifs, conditions, mode validation, récompense | Partielle ; scénario requis |
| GAME-02 — progression protagoniste | MOD-07/MOD-10 | EXP/niveau, déblocages, seuils, événements idempotents | Partielle |
| GAME-03 — Poképièces/boutiques | MOD-08/MOD-10 | Catalogue, prix, inventaire, transactions | Partielle ; contenu requis |
| GAME-04 — contenu propriétaire | MOD-02/04/05/07/08 | Import scénario/Pokédex | Dépend du scénario/Pokédex |

Autres règles de l'exploration à relier : PNJ/dialogues/services/priorités (MOD-04) ; objets interactifs/obstacles/capacités de terrain (MOD-02/08) ; marché central, bazar distinct et Mew Caf (MOD-08) ; Poképièces monnaie unique (MOD-08) ; journal de quêtes et validation adaptée (MOD-07) ; vélo extérieur, vol vers villes déjà visitées et nage débloquée (MOD-02/07).

Les modules existent, mais les schémas de cartes, déclencheurs, météos, comportements, quêtes, boutiques et transports restent à définir. Il s'agit de dépendances de contenu/format, pas de contradictions.

## 5. Sauvegardes et profils

| Exigence | Module/modèle | Statut | Reste à faire |
|---|---|---|---|
| SAVE-01 — parties/profils indépendants | MOD-01/MOD-10 ; modèle compte/profil | Partielle | Lier quota de trois profils au modèle de compte, pas à B2 seul |
| SAVE-02 — sauvegardes aux points sûrs | MOD-01/MOD-10 | Couverte fonctionnellement | Contrat de point sûr et blocage combat/événement |
| SAVE-03 — dernière sauvegarde valide | MOD-10 ; révisions/intégrité | Partielle | Format, checksum, écriture atomique, récupération |
| SAVE-04 — stockage navigateur mobile/export | MOD-10/MOD-13 | À concevoir / POC requis | Limites de stockage et persistance après fermeture |
| SAVE-05 — versionnement/migration | MOD-10 | Partielle | Schéma de migration et politique de versions |

B2 fixe un emplacement principal par partie mais laisse le nombre de profils à définir. Le modèle compte/profil ultérieur fixe trois profils indépendants par compte. SAVE-01 doit tracer séparément : un emplacement principal par profil/partie et jusqu'à trois profils par compte.

Le modèle de persistance couvre révisions, versions parentes, conflits, récupération, bail d'écriture éventuel, suppression/export/rétention. Les contrats ajoutent idempotence, reprise et lecture de statut. Cohérence documentaire bonne ; stockage et transactions restent à valider.

## 6. Réseau NET-01 à NET-16

| ID | Module/contrat | Couverture documentaire | Preuve/dépendance restante |
|---|---|---|---|
| NET-01 — compte Web/Android | MOD-14 ; contrats identité | Partielle | Fournisseur, liaison, récupération, parcours multiplateforme |
| NET-02 — trois profils | MOD-14/15 ; modèle compte | Couverte en modèle | Création concurrente atomique à tester |
| NET-03 — progression multi-appareil | MOD-15 | Partielle | Révisions, conflits, synchronisation réelle |
| NET-04 — intégrité sauvegarde | MOD-10/15 | Partielle | Interruption, corruption, récupération |
| NET-05 — échanges atomiques | MOD-09/16 | Partielle | Réservation, confirmations, transaction et reprise |
| NET-06 — combats en ligne | MOD-06/16 ; contrats combat | Partielle | Autorité unique, conformité B1–B8, latence/reprise |
| NET-07 — session locale Android | MOD-17 | Partielle | Découverte, admission, sécurité réseau local |
| NET-08 — Bluetooth optionnel | MOD-17 | Partielle/optionnelle | Preuve Android séparée ; pas exigence Web |
| NET-09 — présence | MOD-17 | Couverte conceptuellement | Liste blanche, fréquence, expiration |
| NET-10 — isolation campagne | MOD-17/MOD-01/MOD-10 | Couverte comme invariant | Tests négatifs inter-profils/sessions |
| NET-11 — interactions privées | MOD-17/MOD-04 | Couverte comme invariant | Autorisation de chaque commande |
| NET-12 — actions partagées | MOD-16/17 | Partielle | Catalogue, consentement, états de session |
| NET-13 — sécurité | MOD-14/16 | Partielle | Modèle de menace, contrôle d'accès, anti-rejeu |
| NET-14 — déconnexion/reprise | MOD-15/16/17 | Partielle | Machine d'état et interruptions par opération |
| NET-15 — confidentialité | MOD-14/15/17 | Partielle | Visibilité, blocage, export, suppression, rétention |
| NET-16 — interfaces communes | MOD-13/14/16 | Couverte conceptuellement | Versions SDK/contrats et preuve multi-client |

Le contrat client-service couvre les opérations compte, profils, sauvegardes, invitations, présence, échanges et combats ; il définit identifiants d'opération, erreurs, versionnement, délais, reprise et idempotence. Le contrat interservices combat complète la frontière orchestrateur/service Node.js candidat/domaine profil.

**Présence parallèle :** la présence ne partage pas une campagne. Position/animation sont éphémères ; dialogues, PNJ, quêtes, rencontres, inventaires, équipes, Pokémon et sauvegardes restent privés. Les opérations communes sont explicitement autorisées.

## 7. Écarts et corrections prioritaires

| Priorité | Écart | Source | Correction recommandée |
|---|---|---|---|
| **P1** | BATTLE-08 attribue une sélection aléatoire au côté joueur | Matrice BATTLE-08 ; B1 §6.1 | Distinguer choix joueur 3/6 et tirage champion 3/6 |
| **P1** | BATTLE-10 dit formule capture directe à définir | Matrice BATTLE-10 ; B6 §3.2.1 | Actualiser statut ; conserver difficulté par espèce et Balls non fixées comme dépendances |
| **P1** | Formule boss/gardiens absente de la matrice | B2 §10 ; matrice BATTLE-09 | Ajouter ligne ou distinguer catégories |
| **P2** | B3 objet = action peu visible | B3 §2 ; matrice BATTLE | Ajouter exigence sur action, ordre, non-consommation sans effet |
| **P2** | Massifs résumés sans décomposer les contraintes | WORLD-06 ; B2 §6 ; B6 §4 | Relier durée, plafond, respawn et espèce unique |
| **P2** | B2 laisse le nombre de profils ouvert ; modèle compte fixe trois | SAVE-01 ; modèle compte/profil | Tracer emplacement par profil et quota par compte séparément |
| **P2** | Récompenses idempotentes sans clé de déduplication explicite | MOD-06/07 ; contrats | Définir identifiants combat/K.-O./participant |
| **P2** | États Méga/Primo pas reliés à une matrice de contrat commune | B7/B8 ; MOD-05/06/08 | Relier forme, déclencheur, orbe/gemme, limite, journal |
| **P3** | Paramètres monde/quêtes/boutiques encore ouverts | Exploration ; MOD-02/03/04/07/08 | Conserver dépendances scénario/moteur |
| **P3** | NET-07/08/13/14/15 et SAVE-04/05 sans preuve pratique | Matrice, contrats, POC | Garder « à valider », ne pas déclarer réalisés |

## 8. Contradictions recherchées

Écarts réels :
- BATTLE-08 vs B1 §6.1 : formulation incorrecte de la sélection du côté joueur.
- BATTLE-10 vs B6 §3.2.1 : statut de formule obsolète.
- B2 §10 vs matrice : omission de traçabilité des niveaux boss/gardiens, pas contradiction de règles.

Pas de contradiction fondamentale détectée :
- B1/B2 Dominants : déclenchement, formule, restrictions et renforcement compatibles.
- B2/B6 capture : deux flux distincts ; PV/statuts exclus de la capture directe.
- B3/B5 objets IA : l'IA respecte l'action consommée et les stocks déclarés.
- B4/architecture : gains rattachés aux domaines Pokémon, progression et sauvegarde.
- B7/B8 : Méga et Primo indépendantes/coexistantes selon règles ; Primo automatique à l'entrée.
- Téracristallisation : exclusion explicite correctement représentée.
- Exploration/architecture : météo monde séparée de météo combat ; événement prioritaire peut annuler un combat préparé.
- Présence/compte/profil : campagne privée, présence sociale/éphémère.

## 9. Dépendances à ne pas inventer

Scénario, Pokédex régional, lieux/cartes, connexions, PNJ, dialogues, quêtes et événements ; espèces/emplacements des massifs ; nombre/identité des Dominants, stats renforcées et équipes ; équipes/formats des Primas ; disponibilité Kyogre/Groudon, orbes et formes Primo ; formes Méga et gemmes réellement incluses ; inventaire, prix, stocks, multiplicateurs Balls et difficultés par espèce ; seuils/profils IA ; seuils EXP protagoniste et récompenses ; formats cartes/collisions/cadence monde/durée jour-nuit/fréquences météo ; stockage, transport, réseau local, Bluetooth et autorité combat.

Les statuts « dépend du scénario/Pokédex » et « à concevoir » sont légitimes tant que les sources et décisions ne sont pas disponibles.

## 10. Portes de validation proposées — non exécutées

Après GO distinct du propriétaire uniquement :
1. TR-01 formats, sélection 3v3 et niveaux adaptatifs ;
2. TR-02 Dominants/boss, restrictions, immunités, renfort, seuil 50 % ;
3. TR-03 objets, action, ordre, cible invalide, objet sans effet ;
4. TR-04 capture combat/directe, RNG, Parfum par pas, stockage ;
5. TR-05 massifs : espèce unique, 12 max, 7 minutes, respawn 15 secondes ;
6. TR-06 EXP/EV : participants, réservistes 60 %, K.-O., arrondis ;
7. TR-07 IA : actions légales, stocks, synergies doubles, reproductibilité ;
8. TR-08 transformations Méga/Primo, formes, objets, talents, météo ;
9. TR-09 monde : jour/nuit, météo, comportements, transports ;
10. TR-10 sauvegardes, profils, transactions, déconnexion, présence, isolation.

Aucun essai n'a été lancé dans cette mission.

## 11. Conclusion IA2

- Les exigences principales possèdent des modules responsables ; les contrats réseau couvrent les grandes opérations.
- La traçabilité doit être affinée pour objets consommant une action, boss/gardiens, massifs, récompenses idempotentes et transformations.
- Deux lignes de matrice sont prioritaires : BATTLE-08 et BATTLE-10.
- Les dépendances scénario/Pokédex sont légitimes ; aucune donnée de contenu n'a été inventée.
- La documentation ne prouve ni intégration ni compatibilité pratique.
- Aucun choix de conception ou règle de jeu n'a été modifié/créé.
- Aucun code, POC, test, intégration ou asset n'a été créé/modifié.

**Mission B remise.** Les écarts sont rapportés à ChatGPT et au propriétaire pour arbitrage. IA2 s'arrête après ce livrable et attend une nouvelle instruction distincte.

## 12. Références internes consultées sur `main`

### Spécifications fonctionnelles
- [B1 — Formats et règles des rencontres](../battle/GEN9_ADVENTURE_BATTLE_FORMATS_AND_ENCOUNTER_RULES_PROPOSAL.md)
- [B2 — Déroulement et sauvegarde](../battle/GEN9_ADVENTURE_BATTLE_FLOW_AND_SAVE_STATE.md)
- [B3 — Sac et objets](../battle/GEN9_ADVENTURE_BAG_AND_BATTLE_ITEM_USE.md)
- [B4 — Récompenses et progression](../battle/GEN9_ADVENTURE_REWARDS_AND_PROGRESSION.md)
- [B5 — IA adverse](../battle/GEN9_ADVENTURE_OPPONENT_AI.md)
- [B6 — Capture](../battle/GEN9_ADVENTURE_POKEMON_CAPTURE_SYSTEM.md)
- [B7 — Méga-Évolution](../battle/GEN9_MEGA_EVOLUTION_FUNCTIONAL_SPECIFICATION.md)
- [B8 — Primo-Résurgence](../battle/PRIMAL_REVERSION_FUNCTIONAL_SPECIFICATION.md)
- [Téracristallisation — exclue](../battle/GEN9_TERASTALLIZATION_FUNCTIONAL_SPECIFICATION.md)
- [Exploration/hors combat](../EXPLORATION_AND_OVERWORLD_SYSTEMS_SPECIFICATION.md)

### Architecture et contrats
- [Architecture logique](LOGICAL_GAME_ARCHITECTURE.md)
- [Contrats client-service](CLIENT_SERVICE_CONTRACTS.md)
- [Contrat interservices combat](BATTLE_SERVICE_INTERSERVICE_CONTRACT.md)
- [Matrice technique](TECHNICAL_REQUIREMENTS_MATRIX.md)
- [Modèle compte/profil/sauvegarde](ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md)
- [Cycle de vie des données](PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md)
- [Registre des décisions](ARCHITECTURE_DECISION_REGISTER.md)
- [Protocole POC](POC_VALIDATION_PROTOCOL.md)
- [Audit de validation pratique](PRACTICAL_VALIDATION_STATUS_AUDIT.md)
- [Risques non fonctionnels](NON_FUNCTIONAL_REQUIREMENTS_AND_RISK_REGISTER.md)

---

**Fin de mission B — audit documentaire indépendant uniquement.**