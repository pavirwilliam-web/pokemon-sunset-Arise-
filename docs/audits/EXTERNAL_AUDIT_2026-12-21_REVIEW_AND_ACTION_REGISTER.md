# Revue de l'audit externe — registre des constats et actions

**Date de réception :** 21 décembre 2026  
**Source :** rapport PDF « Audit indépendant — Pokémon Sunset Arise », 4 pages, daté du 21 décembre 2026.  
**Statut :** intégré au suivi documentaire ; les constats ne sont pas tous confirmés.  
**Périmètre :** analyse du rapport et comparaison ciblée avec les fichiers GitHub actuellement accessibles. Aucun code, POC, test d'exécution ou changement de moteur n'a été réalisé.

## 1. Pourquoi ce document existe

Ce registre conserve les informations importantes de l'audit externe, distingue les observations prouvées des hypothèses, documente les solutions proposées et donne une liste de vérifications ultérieures. Il sert de point de reprise pour P1/P2/P4/P5.

Le PDF original reste la source de l'avis de l'auditeur. Le présent document ne prétend pas remplacer le PDF ni transformer ses recommandations en décisions du propriétaire.

## 2. Limites déclarées par l'auditeur

Pages 1 et 4 : l'auditeur indique avoir lu seulement le README, le brief IA n°1 et les instructions IA n°2 sur `main`. Il n'a pas pu lire `docs`, `data`, `scripts`, `assets`, `third_party`, l'historique ni les autres branches. Il indique aussi que le prompt reçu était tronqué au milieu du point 5.

Conséquence : son verdict sur les contradictions du dépôt et sur DreamMist est utile comme signal de revue, mais il ne constitue pas une revue complète des contrats P1/P2, de la sécurité, de la synchronisation ou des ressources. Les constats ci-dessous sont donc classés par niveau de vérification.

## 3. Constats importants et état de vérification

| ID | Constat de l'audit | Vérification dans le dépôt / état | Priorité et suite |
|---|---|---|---|
| EXT-01 | Le README et les instructions historiques décrivent IA n°1 (direction) et IA n°2 (développement), contrairement à l'organisation annoncée dans la mission. | **Confirmé.** Le README.md et AI_1_DIRECTOR_BRIEF.md présentent encore une IA n°1 ; AI_2_DEVELOPER_INSTRUCTIONS.md attribue le développement à IA2. Les documents de coordination récents définissent ChatGPT=P2 et Lia numéro deux=P1, exactement deux contributeurs internes. | **Critique documentaire.** Établir une source de vérité, marquer les fichiers historiques comme obsolètes et corriger le README. Ne pas réintroduire une IA n°1. |
| EXT-02 | Le README indique « inventaire et audit préalable », alors que la feuille de route P0–P12 indique P1/P2 en cours. | **Confirmé.** README et PROJECT_MASTER_ROADMAP_AND_STATUS.md ne décrivent pas le même état. | **Critique documentaire.** README doit pointer vers la feuille de route maîtresse et ne plus définir un état parallèle. |
| EXT-03 | Le scénario serait déjà existant et ne devrait pas être réécrit, contrairement à la mission qui le dit encore à fournir. | **Clarifié par les sources du dépôt.** CHARTER.md et GLOBAL_INVENTORY_AND_ROADMAP.md indiquent que le scénario principal est déjà préparé par le propriétaire, mais pas encore intégré/répertorié dans le dépôt. P1.16 confirme qu'aucun fichier source du scénario n'a été retrouvé dans l'arborescence contrôlée. Il n'y a donc pas de contradiction de fond : le scénario existe côté propriétaire, tandis que sa copie de référence reste à recevoir dans le dépôt. Le Pokédex régional reste une entrée distincte attendue. | **Bloquant pour l'extraction P1.16/P3, pas pour P2.** Ne jamais réécrire ni inventer le scénario. À réception, enregistrer les sources et versions, puis extraire sans altérer l'original. Le Pokédex régional doit être fourni/confirmé séparément. |
| EXT-04 | Les technologies ne seraient pas adoptées ; DreamMist serait le candidat prioritaire. | **Partiellement confirmé / formulation à préciser.** Le registre d'architecture indique une référence provisoire GDevelop + Nakama + Showdown, approuvée comme orientation provisoire, non testée et non finale. Le README dit qu'aucune technologie n'est adoptée. Ces formulations confondent adoption définitive et référence provisoire. | **Majeur.** Harmoniser les libellés : aucune pile finale adoptée ; GDevelop/Nakama/Showdown restent référence provisoire ; DreamMist est candidat externe à évaluer. Arbitrage final en P4 après preuves P5. |
| EXT-05 | Les chiffres P1 9/17 et P2 4/19 ne seraient pas vérifiables. | **Vérifiables dans les documents récents, mais pas dans les seuls fichiers lus par l'auditeur.** PROJECT_P1_P2_SUBPHASES.md annonce explicitement 9/17 et 4/19 avec détail par ID ; la feuille de route maîtresse reprend ces chiffres. Leur validité dépend de la qualité des critères de clôture et des livrables liés, pas de leur simple présence. | **Majeur.** Maintenir ces chiffres comme état documentaire déclaré, puis poursuivre la revue des preuves et critères de sortie. Ne pas présenter ces chiffres comme validation pratique. |
| EXT-06 | DreamMist ne couvre pas à lui seul les besoins complets de Sunset Arise. | **Cohérent avec l'écart documenté, à vérifier techniquement.** Le rapport indique notamment règles 3e génération, Méga/Primo non documentées, échanges/PvP et monde partagé non démontrés, comptes Google/Supabase, pas d'APK documenté et commandes tactiles du jeu non vérifiées. | **Majeur.** Ne pas adopter DreamMist comme socle complet sans preuve. Évaluer une réutilisation limitée (éditeur/cartes/récit) et les composants à remplacer/ajouter. |
| EXT-07 | DreamMist a une licence AGPL-3.0 et les ressources sont soumises à des droits distincts. | **Déclaré par l'auditeur, non vérifié indépendamment ici.** | **Majeur avant fork/hébergement modifié.** Vérifier dépôt source, fichier LICENSE, obligations réseau AGPL, provenance et licences de chaque pack de ressources avant toute réutilisation ou redistribution. |
| EXT-08 | DreamMist est jeune/peu diffusé et présente un risque de dépendance à un seul auteur. | **Signal de risque, métriques datées non revalidées.** Le PDF mentionne 65 commits, 3 étoiles, 1 fork et n'a pas relevé le dernier commit. | **Majeur.** Relever les métriques actuelles, activité, issues, contributeurs, releases, bus factor et possibilité de maintenance/fork. |
| EXT-09 | La limite DreamMist est de 40 cartes intérieures/extérieures au total, en plus de la carte principale ; tailles 6–128 tuiles. | **Affirmation rapportée comme documentée par l'auditeur, pas encore vérifiée dans la source technique.** | **Moyen.** Confirmer dans le code et la documentation courante, puis comparer au volume de région requis lorsque les données du propriétaire seront disponibles. |
| EXT-10 | Un premier POC DreamMist sur téléphone serait la voie la moins coûteuse. | **Recommandation, pas fait ni autorisation.** Les commandes tactiles en jeu n'ont pas été vérifiées. | **P5 proposé uniquement.** Préparer critères et protocole ; aucun POC ou essai sur appareil sans GO explicite du propriétaire. |
| EXT-11 | Le paquet Node de Showdown ne serait pas directement utilisable dans un navigateur. | **Déjà signalé dans les audits techniques internes ; intégration finale non prouvée.** | **Majeur.** Comparer service Node côté serveur, adaptateur, éventuelle compilation/portage navigateur et exigences offline. Aucun choix sans P4/P5. |
| EXT-12 | Le périmètre complet (solo, PvP, échanges, monde partagé, réseau local, Web/Android/Windows) est très vaste. | **Risque cohérent avec les exigences du projet.** | **Majeur.** Préserver un premier jalon solo jouable, puis ajouter les fonctions en ligne selon dépendances. Le propriétaire conserve l'arbitrage de périmètre. |

## 4. Solutions proposées par l'auditeur — à conserver pour vérification

Ces propositions ne sont pas des décisions approuvées et ne donnent aucune autorisation d'exécution.

### SOL-01 — Un document maître d'état unique
- Proposition : désigner un seul document à jour pour gouvernance, phase, avancement et décisions ; marquer les anciens documents comme remplacés.
- Base actuelle : `docs/PROJECT_MASTER_ROADMAP_AND_STATUS.md` est déjà désigné comme source unique de l'état global ; `docs/PROJECT_P1_P2_SUBPHASES.md` détaille P1/P2 ; `docs/architecture/ARCHITECTURE_DECISION_REGISTER.md` est le registre technique.
- Vérification requise : corriger le README et les briefs historiques pour qu'ils pointent vers ces sources et portent un avertissement d'obsolescence lorsque nécessaire.
- Statut : **à traiter maintenant sur le plan documentaire**.

### SOL-02 — Clarifier le statut du scénario
- Proposition : trancher si le scénario existe dans le dépôt et quel fichier est la source officielle.
- Vérification requise : inventorier le contenu du dépôt, comparer avec les fichiers du propriétaire et confirmer l'état de réception.
- Statut : **bloqué jusqu'à vérification de l'inventaire et confirmation du propriétaire**.

### SOL-03 — POC de contenu DreamMist hébergé sur téléphone
- Proposition : une ville, une route, une quête, une arène, sauvegarde puis reprise ; noter confort tactile, fluidité, reprise, export et remplacement des visuels.
- Limite : l'auditeur propose d'accepter les règles de 3e génération pendant cet essai, ce qui ne valide pas les règles de Sunset Arise.
- Statut : **proposition P5 seulement ; aucun GO pratique reçu dans le cadre de ce registre**.

### SOL-04 — Fork DreamMist avec Showdown et service en ligne adapté
- Proposition : conserver l'éditeur DreamMist, remplacer le moteur de combat et ajouter les fonctions réseau manquantes.
- Risques : adaptation lourde non chiffrée, dette de fork, licence AGPL, compatibilité des sauvegardes, comptes et données, sécurité, maintenance.
- Statut : **option théorique à instruire, non approuvée**.

### SOL-05 — GDevelop + Nakama + Showdown
- Proposition : garder une pile plus flexible, mais construire cartes, événements et interface de jeu.
- Risques : plus de construction interne, compatibilité réelle des SDK, workflow iPhone, intégration Showdown et coûts d'exploitation.
- Statut : **référence provisoire documentaire, non validée en pratique**.

### SOL-06 — Ne pas empiler DreamMist et GDevelop
- Proposition : ces outils couvrent largement le même rôle de client/éditeur ; éviter de cumuler deux moteurs sans frontière justifiée.
- Statut : **principe de comparaison à conserver**. Une combinaison n'est acceptable que si les responsabilités sont distinctes et que le coût de l'intégration est démontré.

### SOL-07 — Décider le moteur de combat avant d'approfondir les contrats réseau
- Analyse : le choix du simulateur influence l'autorité, les événements, RNG, reprise, versionnement et synchronisation. Cependant, les contrats génériques d'identité, sauvegarde et sécurité restent utiles avant ce choix.
- Statut : **à intégrer comme dépendance P2/P4**, sans suspendre toute l'architecture réseau.

## 5. Trois voies de solution à comparer

| Voie | Ce qu'elle pourrait apporter | Principales limites / preuves manquantes | Porte de décision |
|---|---|---|---|
| 1. DreamMist hébergé, usage limité à la création de contenu/aventure | Démarrage rapide possible pour cartes, récit, PNJ et quêtes. | Règles de combat de 3e génération, tactile en jeu, sauvegardes, limites de cartes, export, visuels, droits. | P5 POC autorisé puis décision P4/P5. |
| 2. Fork DreamMist + simulateur moderne + services réseau | Réutiliser l'éditeur tout en ajoutant des systèmes spécifiques. | AGPL, fork maintenable, remplacement combat, migration sauvegardes, Nakama/Supabase, PvP/échanges/présence, coût élevé non mesuré. | Étude de faisabilité, puis POC ciblé et décision propriétaire. |
| 3. GDevelop + Nakama + Showdown | Architecture plus contrôlable et composants séparés. | Éditeur/cartes/événements à produire, workflow iPhone, Showdown Node, adaptateurs, sécurité, coûts. | P4 comparaison puis P5 preuves. |

## 6. Plan de vérification ordonné

| Ordre | Action | Responsable logique | Phase | Sortie attendue |
|---|---|---|---|---|
| V-01 | Corriger le README pour pointer vers l'organisation et la feuille de route actuelles. | ChatGPT / coordination P2 | Documentation | README non contradictoire. |
| V-02 | Marquer AI_1_DIRECTOR_BRIEF.md et AI_2_DEVELOPER_INSTRUCTIONS.md comme documents historiques remplacés, sans effacer leur historique. | ChatGPT / coordination P2 | Documentation | Avertissement en tête + liens vers accord actuel. |
| V-03 | Inventorier les fichiers de scénario et Pokédex présents et leur statut exact. | ChatGPT, puis confirmation propriétaire | P1.16/P3 | Matrice de sources, aucun contenu réécrit. |
| V-04 | Vérifier les affirmations DreamMist dans le dépôt, le code et la licence upstream. | ChatGPT | P4 préparation | Matrice preuve / version / limite / conséquence. |
| V-05 | Mettre à jour la comparaison DreamMist/GDevelop/Nakama/Showdown et les frontières possibles. | ChatGPT | P2.16/P4 | Options et coûts/risques non chiffrés clairement identifiés. |
| V-06 | Définir le protocole POC minimal et les critères d'acceptation sans l'exécuter. | ChatGPT | P5 préparation | Fiche POC prête, attente du GO. |
| V-07 | Reprendre les contrats réseau à la lumière du simulateur et de l'adaptateur retenus. | ChatGPT | P2/P4 | Delta contractuel traçable, sans verrouiller un fournisseur prématurément. |

## 7. Garde-fous

- L'audit externe n'autorise pas à lancer un POC, importer un fork, exécuter un jeu, déployer un service ou acheter une offre.
- DreamMist n'est pas adopté comme socle définitif.
- GDevelop, Nakama et Showdown ne sont pas validés en pratique.
- Les chiffres P1/P2 restent des statuts documentaires, pas des taux d'avancement du jeu.
- Le scénario ne doit être ni inventé ni réécrit. L'existence d'un scénario dans un ancien document ne prouve pas que les fichiers sources attendus pour P1.16 sont présents et complets.
- Les deux contributeurs internes restent ChatGPT (P2) et Lia numéro deux (P1). Les anciens documents mentionnant IA n°1 sont historiques jusqu'à correction.
- Le propriétaire garde le dernier mot sur le scénario, les choix de moteur, le périmètre, les POC et les autorisations.

## 8. Sources internes à utiliser pour les prochaines vérifications

- `README.md` — état et gouvernance actuellement contradictoires.
- `AI_1_DIRECTOR_BRIEF.md` — ancien rôle IA n°1 ; source de la contradiction.
- `AI_2_DEVELOPER_INSTRUCTIONS.md` — ancien mandat IA2 et mention du scénario existant.
- `docs/coordination/DUAL_AI_WORKING_AGREEMENT.md` — organisation interne actuelle.
- `docs/PROJECT_MASTER_ROADMAP_AND_STATUS.md` — source unique de l'état global.
- `docs/PROJECT_P1_P2_SUBPHASES.md` — statuts et preuves P1/P2.
- `docs/coordination/EXTERNAL_AI_TECHNICAL_AUDIT_BRIEF.md` — contexte de l'audit indépendant initial.
- `docs/architecture/ARCHITECTURE_DECISION_REGISTER.md` — décisions et orientations techniques.
- `docs/architecture/BATTLE_AUTHORITY_DETAILED_CONTRACT.md` et `BATTLE_AUTHORITY_CONFORMANCE_CASE_CATALOGUE.md` — contrats de combat à garder cohérents avec le simulateur final.

## 9. Historique des mises à jour

- 2026-12-21 — Première intégration du PDF externe ; contradictions et recommandations classées ; aucune proposition de POC considérée comme autorisation.


## 10. Exécution documentaire — 21 décembre 2026

| Action | Résultat vérifié dans GitHub | Commit |
|---|---|---|
| V-01 — Réaligner le README | **Terminé.** Le README renvoie désormais vers les sources de vérité P0–P12, P1/P2 et la gouvernance actuelle ; il distingue référence provisoire et choix final. | `a2d5f2d5ea9a99b88758943882cd9e808d953ada` |
| V-02 — Marquer les anciens briefs IA comme remplacés | **Terminé.** Un avertissement explicite a été ajouté en tête de AI_1_DIRECTOR_BRIEF.md et AI_2_DEVELOPER_INSTRUCTIONS.md ; leur contenu historique est conservé. | `4d1b2d9afc551d5431acb0034428011440c9d29e`, `59127701b6a9cabb0af3e1dc3132fe37cdbe226c` |
| Enregistrer l'audit dans la feuille de route | **Terminé.** La feuille de route maîtresse contient un renvoi et les implications de pilotage. | `cea9874cff0ddc9536fe0836a8b16cfc8d464ebe` |
| Enregistrer les options DreamMist dans le registre d'architecture | **Terminé.** DEC-42 conserve les trois voies, les contrôles de licence/maintenance/compatibilité et la porte P4/P5. | `dcd6df29eb9ec00b1e5c22f7244fe77dd215310c` |

### Travail restant

- V-03 : inventorier les fichiers réellement présents qui pourraient correspondre au scénario et au Pokédex régional, puis distinguer les documents de conception des fichiers sources du propriétaire. Ne rien réécrire.
- V-04/V-05 : vérifier DreamMist à partir du dépôt upstream, du code et de la licence courante ; compléter la comparaison des trois voies avec des preuves datées.
- V-06 : préparer les critères POC sans exécuter le POC.
- V-07 : continuer la revue P2 des contrats et frontières en gardant le choix du simulateur comme dépendance explicite.
- La recommandation de POC DreamMist sur téléphone reste non autorisée jusqu'à un GO distinct.


### Mise à jour V-03 — inventaire du scénario et du Pokédex

L'arborescence GitHub a été contrôlée le 21 décembre 2026 :
- la racine contient README, AI_1/AI_2 historiques et les répertoires assets/data/docs/scripts/third_party ;
- docs contient CHARTER.md, GLOBAL_INVENTORY_AND_ROADMAP.md et P1_16_SCENARIO_POKEDEX_EXTRACTION_CHECKLIST.md, mais aucun fichier source narratif ou Pokédex régional ;
- data contient des données de combat Gen 9 et un snapshot PokéAPI générique, qui ne constitue pas le Pokédex régional Sunset Arise.

Conclusion corrigée : le scénario existe déjà côté propriétaire et ne doit pas être réécrit ; il n'est simplement pas encore intégré au dépôt. Le Pokédex régional reste à fournir. V-03 est donc **partiellement vérifié et correctement qualifié**, avec extraction toujours en attente de réception des sources.
