# Traçabilité croisée — exigences, contrats et persistance

**Statut :** audit documentaire de cohérence ; aucune validation technique ni preuve d'exécution.  
**But :** vérifier qu'une exigence NET/SAVE renvoie à un contrat de service et, lorsque des données durables sont concernées, à une règle de persistance identifiable.

## 1. Règle de lecture

- « Couvert conceptuellement » signifie qu'un comportement ou invariant existe dans les documents ; cela ne signifie pas qu'il est implémenté.
- « Partiel / décision ouverte » signifie qu'une frontière existe, mais que le transport, le fournisseur, le format, les délais ou la politique restent à arbitrer.
- « Hors persistance » signifie que l'exigence porte principalement sur une session ou un état éphémère.
- Les sections référencées sont des références documentaires, pas des critères de test déjà exécutés.

## 2. Matrice NET-01 à NET-16

| ID | Sujet | Contrat client/service | Persistance / cohérence | État documentaire et manque restant |
|---|---|---|---|---|
| NET-01 | Compte multiplateforme | CLIENT_SERVICE_CONTRACTS §5.1, §15.1 | PERSISTENCE §2, §3.1, §3.3 | Concept couvert ; fournisseur d'identité, liaison/récupération et révocation des sessions restent à décider. |
| NET-02 | Trois profils indépendants | CLIENT_SERVICE_CONTRACTS §5.2, §15.2 | PERSISTENCE §2, §3.2, §6 | Règle des trois profils et quota atomique couverts ; technologie transactionnelle et politique de suppression/récupération ouvertes. |
| NET-03 | Progression multi-appareil | CLIENT_SERVICE_CONTRACTS §5.2, §15.3-15.4 ; CLOUD_SYNC_CONFLICT_RESOLUTION_PROTOCOL §§3-8 | PERSISTENCE §4-5 ; CLOUD_SYNC_CONFLICT_RESOLUTION_PROTOCOL §§4-8 | Parent/révision, promotion conditionnelle, concurrence, reprise et conflit explicités ; stockage, bail/fencing physique, format et fusion spécialisée restent ouverts. |
| NET-04 | Intégrité de sauvegarde | CLIENT_SERVICE_CONTRACTS §5.2, §8, §15.3-15.4 ; CLOUD_SYNC_CONFLICT_RESOLUTION_PROTOCOL §§5, 9-10 | PERSISTENCE §4, §6-7, §9 ; CLOUD_SYNC_CONFLICT_RESOLUTION_PROTOCOL §9 | Candidate distincte, promotion après validation, réponse observable et reprise par identifiant stable explicitées ; stockage et preuves restent à concevoir/tester. |
| NET-05 | Échanges en ligne | CLIENT_SERVICE_CONTRACTS §5.4, §15.5 | PERSISTENCE §2, §6-7 | Transaction tout-ou-rien et idempotence décrites ; réservation, verrouillage, reprise et stockage à spécifier pour le fournisseur retenu. |
| NET-06 | Combats en ligne | CLIENT_SERVICE_CONTRACTS §5.5, §15.6, §20, §24 | PERSISTENCE §2, §6-7 ; BATTLE_SERVICE_INTERSERVICE_CONTRACT §2-7, §12 ; BATTLE_AUTHORITY_MODEL_AND_RESULT_COMMIT §1-10 | Recommandation serveur autoritaire documentée : Battle Authority unique, clients à intentions, profil seul propriétaire du commit. Arbitrage propriétaire, simulateur, topologie, persistance/reprise, délais et politique de résultat restent ouverts. |
| NET-07 | Session locale Android | CLIENT_SERVICE_CONTRACTS §5.3, §15.8 | PERSISTENCE §2, §5.3, §10 | Session temporaire et limites d'hôte couvertes ; protocole Wi-Fi, découverte, sécurité locale et comportement hors Internet à décider/valider. |
| NET-08 | Bluetooth local | CLIENT_SERVICE_CONTRACTS §13, §15.8 | PERSISTENCE §2, §5.3 | Option explicitement facultative ; aucun engagement d'interopérabilité navigateur, étude pratique non autorisée. |
| NET-09 | Présence dans le monde | CLIENT_SERVICE_CONTRACTS §5.3, §6, §15.7 | PERSISTENCE §2, §8 | Données sociales éphémères et liste blanche couvertes ; attributs exacts, fréquence, expiration et capacité restent à définir. |
| NET-10 | Isolation des campagnes | CLIENT_SERVICE_CONTRACTS §9, §15.7 | PERSISTENCE §2, §5-6, §9 | Invariant fort couvert ; contrôle d'accès effectif et absence de fuite à vérifier dans une phase de validation autorisée. |
| NET-11 | Interactions privées | CLIENT_SERVICE_CONTRACTS §9, §15.7 | PERSISTENCE §2, §5, §9 | Séparation logique documentée ; catalogue exhaustif des événements/commandes privés attend le contenu/scénario. |
| NET-12 | Interactions partagées | CLIENT_SERVICE_CONTRACTS §5.3, §6, §9, §15.7 | PERSISTENCE §2, §8 | Liste blanche et consentement conceptuels ; politique de visibilité, blocage et règles sociales à arbitrer. |
| NET-13 | Sécurité | CLIENT_SERVICE_CONTRACTS §3-4, §9-11, §15.1, §15.9 | PERSISTENCE §9 | Contrôles requis identifiés ; modèle de menace, clés, secrets, limites et procédures concrètes non finalisés. |
| NET-14 | Déconnexion et reprise | CLIENT_SERVICE_CONTRACTS §4, §7-8, §15.4, §15.10 ; CLOUD_SYNC_CONFLICT_RESOLUTION_PROTOCOL §§8-10 | PERSISTENCE §4-7 ; CLOUD_SYNC_CONFLICT_RESOLUTION_PROTOCOL §§8-9 | Reprise des opérations de sync et traitement des événements incomplets explicités ; délais, rétention et mécanismes physiques restent ouverts. |
| NET-15 | Confidentialité | CLIENT_SERVICE_CONTRACTS §9, §11, §15.7, §15.9 | PERSISTENCE §2, §8-9 | Minimisation, séparation et cycle de vie documentés ; durées, export/suppression et réglages par défaut à décider. |
| NET-16 | Interfaces communes Web/Android | CLIENT_SERVICE_CONTRACTS §10, §17-18 | PERSISTENCE §3-5, §9 | Contrats communs indépendants de la plateforme décrits ; compatibilité effective des stockages, runtimes et versions non démontrée. |

## 3. Matrice SAVE-01 à SAVE-05

| ID | Sujet | Contrat client/service | Persistance / cohérence | État documentaire et manque restant |
|---|---|---|---|---|
| SAVE-01 | Profils indépendants | CLIENT_SERVICE_CONTRACTS §5.2, §15.2 | PERSISTENCE §2, §3.2, §6 | Couvert conceptuellement ; quota atomique et isolation à implémenter/valider ultérieurement. |
| SAVE-02 | Sauvegarde manuelle et automatique selon contexte | CLIENT_SERVICE_CONTRACTS §5.2, §15.3 | PERSISTENCE §4.1-4.2 | Le cycle de sauvegarde existe, mais les états de jeu autorisant/interdisant la sauvegarde doivent être définis par les règles du jeu et le scénario. |
| SAVE-03 | Récupération de la dernière sauvegarde valide | CLIENT_SERVICE_CONTRACTS §8, §15.3-15.4 ; CLOUD_SYNC_CONFLICT_RESOLUTION_PROTOCOL §§7-9 | PERSISTENCE §4.3, §6-7, §9 ; CLOUD_SYNC_CONFLICT_RESOLUTION_PROTOCOL §§7-9 | Branches et restauration explicitement préservées ; snapshots, stockage redondant et restauration réelle restent à concevoir et tester. |
| SAVE-04 | Limites de stockage navigateur mobile et export/import | CLIENT_SERVICE_CONTRACTS §13, §15.8 | PERSISTENCE §3.3, §5.3, §10, §14 | Parcours conceptuel export/import et récupération maintenant spécifié (§14) ; quotas exacts, API, format, chiffrement et rétention restent à arbitrer et valider sur les cibles. |
| SAVE-05 | Versionnement et migration | CLIENT_SERVICE_CONTRACTS §10, §15.3 | PERSISTENCE §4.4, §9-10 | Versionnement conceptuel couvert ; schéma, politique de compatibilité, migrations et rollback restent à concevoir. |

## 4. Écarts documentaires relevés

1. **SAVE-02 dépend du contenu de jeu.** Les moments sûrs de sauvegarde ne peuvent pas être fixés exhaustivement avant la définition des états de jeu et des transitions de scénario. La règle générique doit rester conditionnelle.
2. **SAVE-04 — procédure conceptuelle précisée.** Le déclenchement, le manifeste, l'intégrité, la confidentialité, l'aperçu, le profil cible, la restauration en branche, les conflits et les échecs sont décrits dans PERSISTENCE §14. Le format concret, les API, les quotas, le chiffrement et la rétention restent ouverts.
3. **NET-06 — recommandation d'autorité formulée.** Le document BATTLE_AUTHORITY_MODEL_AND_RESULT_COMMIT compare les modèles et recommande une autorité serveur unique pour les matchs en ligne officiels/récompensés, distincte du domaine qui commit les résultats. L'approbation propriétaire, le moteur, la persistance/reprise et les politiques de match restent ouverts.
4. **NET-09/12 nécessitent une politique sociale.** La liste blanche est un invariant, mais le détail des attributs, invitations, blocages, visibilité et expiration doit être décidé.
5. **NET-13/15 nécessitent un modèle de menace et une politique de données.** Les contrôles sont listés sans spécification concrète des secrets, clés, journaux, durées et demandes de suppression/export.

## 5. Corrections de cohérence à appliquer

- Les matrices doivent continuer à distinguer exigences documentées, décisions ouvertes, mesures à réaliser et validations non effectuées.
- Les contrats de service ne doivent pas prétendre fournir une atomicité physique tant que le backend n'est pas choisi ; ils spécifient le résultat métier exigé.
- La sauvegarde locale est une copie/révision du profil, pas une autorité indépendante autorisée à écraser le cloud.
- L'état de présence et l'état de session locale restent éphémères ; ils ne deviennent pas des écritures de campagne par défaut.
- Les opérations d'échange et de récompense de combat restent atomiques du point de vue métier, même si leur implémentation physique utilise plusieurs étapes avec journal et reprise.

## 6. État

**Audit documentaire effectué :** chaque exigence NET-01 à NET-16 et SAVE-01 à SAVE-05 est reliée aux contrats et aux sections de persistance pertinentes.  
**Écarts connus :** SAVE-02, NET-06, NET-09/12 et NET-13/15 demandent encore des décisions ou spécifications ciblées ; SAVE-04 est couvert conceptuellement mais reste à valider techniquement.  
**Non réalisé :** code, schéma de données, API définitive, choix de fournisseur, POC, benchmark, test de sécurité, test de sauvegarde, test réseau ou déploiement.

Après cette précision, SAVE-04 est couvert au niveau du parcours conceptuel ; sa faisabilité dépend encore du moteur, des navigateurs et des arbitrages techniques. Les écarts qui dépendent du scénario/Pokédex restent en attente des fichiers du propriétaire. La mission IA2 B reste en attente d'un GO distinct. Ce document n'autorise aucune activité pratique.


## 7. Complément de traçabilité NET-06 — Battle Authority

La ligne NET-06 doit maintenant être lue avec `BATTLE_AUTHORITY_DETAILED_CONTRACT.md` §§1–14, en complément de `BATTLE_SERVICE_INTERSERVICE_CONTRACT.md` et de `BATTLE_AUTHORITY_MODEL_AND_RESULT_COMMIT.md`.

**Couverture documentaire désormais explicitée :** CR-01 à CR-10 sont chacun reliés à des clauses et à une preuve future dans la table de fermeture du contrat détaillé. La persistance des résultats reste raccordée à `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` §15 et à son §16.

**Manques qui restent ouverts :**
- approbation du modèle serveur autoritaire par le propriétaire ;
- choix du simulateur, de l'emplacement physique du Battle Authority, du transport et du stockage ;
- preuve que le simulateur retenu permet la sérialisation/restauration exacte de son état et de son RNG ;
- définition des politiques de délai, égalité, abandon, reconnexion, récompense et rétention ;
- réconciliation de la formule des niveaux des champions des Primas l'Arena ;
- fixtures B7 dépendantes du scénario et du Pokédex régional ;
- preuve par tests autorisés de l'idempotence, du fencing, de la non-divulgation et du commit.

Le statut NET-06 devient donc : **contrat documentaire détaillé, en attente de revue et d'arbitrage ; aucune validation technique ou pratique**. Il ne doit plus être décrit comme dépourvu de contrat de reprise ou de spécification d'autorité, mais les garanties de fonctionnement restent à démontrer.


## 8. Traçabilité sécurité — Battle Authority

Le modèle de menaces `BATTLE_AUTHORITY_SECURITY_THREAT_MODEL.md` identifie TH-BAT-01 à TH-BAT-22 et SEC-01 à SEC-12. La matrice ci-dessous relie ces menaces aux contrats existants et au domaine responsable. « Responsable » désigne le propriétaire logique de la garantie, pas une équipe ou un service physique déjà sélectionné.

| Menaces | Garantie / contrat principal | Domaine responsable de la garantie | État documentaire et preuve restante |
|---|---|---|---|
| TH-BAT-01, 04, 21 | `BATTLE_AUTHORITY_DETAILED_CONTRACT.md` §§5, 8, 14 ; `BATTLE_SERVICE_INTERSERVICE_CONTRACT.md` §§6, 8 | Battle Authority | Validation serveur et contexte de match décrits ; corpus d'actions falsifiées et règles B1–B8 à exécuter après GO |
| TH-BAT-02, 22 | `CLIENT_SERVICE_CONTRACTS.md` §§5, 15 ; contrat détaillé §§3, 5, 12 | Identité/Compte pour l'identité ; Battle Authority pour l'association participant-session | Liaison logique documentée ; révocation, reconnexion et tests inter-comptes restent à spécifier/prouver |
| TH-BAT-03, 16 | Contrat détaillé §§5, 12.1, 13 ; interservices §§5–7 | Battle Authority pour commandes ; domaine Profil pour commit | Idempotence métier définie ; unicité durable et concurrence du stockage à prouver |
| TH-BAT-05, 06 | Contrat détaillé §9 ; modèle de menaces §6.5 | Battle Authority pour projections participant ; composant IA pour sa vue restreinte | Listes d'autorisation requises ; inspection de tous les canaux secondaires non effectuée |
| TH-BAT-07 | Contrat détaillé §§1, 6.3, 17 | Battle Authority et couche de persistance qui vérifie le fencing | Invariant de fencing écrit ; mécanisme physique et test de bascule non définis |
| TH-BAT-08, 17 | Interservices §§6, 8 ; contrat détaillé §§12–13 | Identité des services / domaine Profil selon l'opération | Authentification et validation de contexte exigées ; mécanisme, clés et preuve anti-rejeu restent ouverts |
| TH-BAT-09, 18, 20 | Modèle de menaces §§6.1–6.2 ; exigences sécurité des contrats client/service | Sécurité/Exploitation et chaîne de livraison | Règles de moindre privilège et absence de secrets client documentées ; inventaire, rotation et provenance non audités |
| TH-BAT-10, 11 | Contrat détaillé §6 ; `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` §§15–16 | Battle Authority pour état/journal de combat ; persistance pour durabilité | Reprise et intégrité spécifiées conceptuellement ; stockage, anti-rollback et tests de coupure non prouvés |
| TH-BAT-12 | Contrat détaillé §7 | Battle Authority / adaptateur du simulateur | RNG serveur et restauration exigés ; capacité réelle du candidat simulateur inconnue |
| TH-BAT-13 | Contrat détaillé §10 ; interservices §9 | Publication de contenu/versionnement et Battle Authority | Versions épinglées ; politique de support et conservation des runtimes à décider |
| TH-BAT-14, 15 | Interservices §§8–10 ; contrat détaillé §§11, 13 | Point d'entrée/orchestration et Battle Authority | Limites et backpressure exigés ; seuils et tests de charge non définis |
| TH-BAT-19 | Modèle de menaces §6.6 ; contrats interservices §8 | Observabilité/Sécurité, avec responsabilité de chaque service émetteur | Minimisation requise ; classification, accès, rétention et revue des traces à définir |

### 8.1 Correspondance des vérifications futures

| Vérifications | Menaces principalement couvertes | Porte préalable |
|---|---|---|
| SEC-01 à SEC-03 | Falsification, autorisation, rejeu et idempotence | Contrats et fixtures approuvés ; environnement isolé |
| SEC-04 | Fuites de projections, erreurs, journaux et traces | Classification des données et profils d'accès définis |
| SEC-05 à SEC-08 | Fencing, messages interservices, intégrité/reprise et commit | Topologie et stockage candidats sélectionnés |
| SEC-09 | RNG et versions | Simulateur/adaptateur candidat et versions épinglées |
| SEC-10 | Limites, fuzzing et surcharge | Limites de service et budget de test approuvés |
| SEC-11 | Secrets et chaîne de build | Dépôt, artefacts et procédure de livraison disponibles |
| SEC-12 | Révocation et reconnexion | Politique de session/transfert décidée |

### 8.2 Écarts et dépendances non fermés

1. Les contrats spécifient les garanties métier, mais aucun mécanisme concret d'identité interservices, de gestion des clés, de stockage inviolable ou de fencing n'est choisi.
2. La politique de conservation, accès, export et suppression des journaux n'est pas arbitrée.
3. La sécurité de l'adaptateur et du simulateur dépend de la sélection et de l'audit de versions précises.
4. La confidentialité doit être contrôlée sur les réponses, événements, notifications, rejeux, erreurs, métriques et traces ; la seule séparation des DTO ne constitue pas une preuve.
5. Les protections contre déni de service dépendent des seuils de capacité, quotas et budget qui restent à définir.
6. La sécurité des sessions locales Android Wi-Fi/Bluetooth n'est pas couverte par ce modèle de menaces en ligne et nécessite un dossier séparé avant leur validation.

**Statut NET-13 mis à jour :** modèle de menaces et traçabilité des contrôles Battle Authority documentés ; conception opérationnelle détaillée, arbitrages de données et preuves techniques restent ouverts. Aucun contrôle n'est déclaré implémenté ou testé.


## 9. Traçabilité sécurité — identité, profils et sauvegardes

Le modèle `IDENTITY_PROFILE_SAVE_SECURITY_THREAT_MODEL.md` complète l'analyse Battle Authority sur les actifs hors combat : identité de compte, sessions, installations, profils, campagnes et révisions de sauvegarde.

| Menaces | Contrats / invariants principaux | Domaine propriétaire | Preuve future |
|---|---|---|---|
| TH-IDP-01 à 02 | `CLIENT_SERVICE_CONTRACTS.md` §§5.1, 9 ; `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` §§3.1, 3.3, 6 | Compte/Identité | Révocation effective, renouvellement et refus des preuves révoquées |
| TH-IDP-03 à 06 | Contrat client/service §§3–5, 9–10 ; matrice de domaines §2 | Compte/Identité et Profils selon l'opération | Tests d'autorisation, liaison d'identité, récupération et compatibilité |
| TH-PRO-01, 03 | Contrat client/service §§5.2, 9 ; persistance §§2–3, 6 | Profils | Tests croisés de comptes, profils et suppression ciblée |
| TH-PRO-02 | Persistance §§3.2, 6 ; contrat client/service §5.2 | Profils | Test de concurrence prouvant le plafond atomique de trois profils |
| TH-PRO-04 | Contrat client/service §§5.3, 6, 9 ; persistance §§2, 8 | Présence / Session, avec données fournies par les domaines propriétaires | Inspection des réponses, événements, notifications et diagnostics |
| TH-SAV-01 à 07 | Contrat client/service §§5.2, 7–10 ; persistance §§4–7, 9, 14 | Profil et Synchronisation/Sauvegarde | Tests de mauvaise cible, rejeu, rollback, corruption, concurrence et import |
| TH-OPS-01 à 03 | Contrat client/service §11 ; persistance §§8–9 ; modèle de menaces §5 | Sécurité/Exploitation et chaque domaine émetteur | Revue des privilèges, journaux, artefacts et provenance de livraison |

### 9.1 Vérifications futures proposées

| Vérifications | Menaces principalement couvertes | Porte préalable |
|---|---|---|
| SEC-ID-01 à SEC-ID-02 | Autorisation objet, sessions, révocation et renouvellement | Politique d'identité et contrats approuvés |
| SEC-ID-03 à SEC-ID-04 | Quota atomique et isolation des profils | Stockage candidat, règles d'accès et fixtures approuvés |
| SEC-ID-05 à SEC-ID-07 | Rejeu, rollback, corruption, import/export et mauvaise cible | Format et pipeline de sauvegarde candidats |
| SEC-ID-08 | Fuites par présence, erreurs et journaux | Classification des données et politique de journalisation définies |
| SEC-ID-09 à SEC-ID-10 | Compatibilité, validation métier, privilèges et chaîne de livraison | Versions et processus opérationnels définis |

**Statut NET-01 à NET-04, NET-10, NET-13 à NET-16 :** les risques d'identité, d'isolation et de sauvegarde disposent désormais d'un modèle de menaces dédié et de correspondances documentaires. Les mécanismes concrets et preuves restent ouverts. Ce complément ne déclare aucun contrôle implémenté ou testé. La sécurité du réseau local Android reste exclue.


## 10. Raccordement contractuel — identité, profils et sauvegardes

Le modèle `IDENTITY_PROFILE_SAVE_SECURITY_THREAT_MODEL.md` est maintenant décliné dans trois contrats complémentaires :

- `CLIENT_SERVICE_CONTRACTS.md` §26 : contexte d'autorisation vérifié, contrôles par famille d'opérations, révocation, réponses confidentielles et observabilité minimale ;
- `ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md` §15 : invariants de sécurité compte/session, isolation et quota des profils, sauvegardes et présence ;
- `DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md` §8 : attribution des décisions d'autorisation aux domaines propriétaires.

### Lecture des garanties
- L'identité authentifiée provient du contexte de session vérifié, pas d'un compte choisi par le client.
- Chaque accès à un profil vérifie son appartenance au compte ; le quota de trois profils est atomique.
- La révocation d'une installation coupe ses droits futurs sans supprimer les profils.
- Une sauvegarde candidate ne devient pas la tête cloud avant validation complète.
- Les flux sociaux et diagnostics ne deviennent pas des canaux de fuite de campagne.

### Limites
Cette couverture est contractuelle et logique. Les mécanismes d'identité, durées de session, propagation de révocation, transactions, cryptographie, stockage, journaux et seuils de limitation restent ouverts. SEC-ID-01 à SEC-ID-10 ne sont ni exécutés ni approuvés comme tests ; tout essai pratique requiert un GO distinct.

## 11. Traçabilité des cas d'autorisation — contrat Identité/Profils

Le contrat `IDENTITY_PROFILE_AUTHORIZATION_CONTRACT.md` §8 définit les cas de contrôle ID-AUTH-01 à ID-CONC-01. La présente table relie chaque cas à ses exigences, menaces et vérifications futures. Elle complète les regroupements de menaces de §9 sans les remplacer.

| Cas du contrat | Exigence(s) / frontière(s) | Menace(s) liée(s) | Vérification future correspondante | Résultat attendu à préserver |
|---|---|---|---|---|
| ID-AUTH-01 — requête sans session valide | NET-01, NET-13 ; CLIENT_SERVICE_CONTRACTS §§4, 5.1, 9, 26 | TH-IDP-01, TH-IDP-02 | SEC-ID-01, SEC-ID-02 | Refus de toute lecture/écriture protégée ; aucune donnée de profil divulguée. |
| ID-AUTH-02 — compte A cible le profil B | NET-02, NET-10, SAVE-01 ; CLIENT_SERVICE_CONTRACTS §§5.2, 9, 26 | TH-IDP-03, TH-PRO-01 | SEC-ID-01, SEC-ID-04 | Refus fondé sur la relation propriétaire-profil, même si l'identifiant est connu. |
| ID-AUTH-03 — compte/propriétaire falsifié par le client | NET-01, NET-13 ; CLIENT_SERVICE_CONTRACTS §§3–4, 26 | TH-IDP-03, TH-IDP-06 | SEC-ID-01, SEC-ID-09 | Le compte authentifié provient de la session vérifiée ; les champs de propriétaire client ne donnent aucun droit. |
| ID-PROF-01 — quatrième profil | NET-02, SAVE-01 ; PERSISTENCE §§3.2, 6 | TH-PRO-02 | SEC-ID-03 | Refus lorsque trois profils actifs sont déjà comptabilisés. |
| ID-PROF-02 — deux créations pour une place | NET-02, NET-14 ; CLIENT_SERVICE_CONTRACTS §§5.2, 8, 15.2 | TH-PRO-02 | SEC-ID-03 | Au plus une création acceptée ; aucune fenêtre de dépassement du quota. |
| ID-PROF-03 — répétition de la même création | NET-02, NET-14 ; CLIENT_SERVICE_CONTRACTS §§3–4, 8 | Aucun scénario de menace dédié à la répétition d'une création de profil ; proximité avec TH-PRO-02 sans équivalence | SEC-ID-03 (quota) et vérification d'idempotence à ajouter au corpus de profils | Une seule mutation durable ; la répétition retrouve le résultat de l'opération initiale. |
| ID-PROF-04 — suppression ciblée | NET-02, NET-10, SAVE-01 ; PERSISTENCE §§3.2, 6 | TH-PRO-03 | SEC-ID-04 | Seul le profil explicitement ciblé change d'état ; les autres profils restent intacts. |
| ID-SESS-01 — session révoquée réutilisée | NET-01, NET-13, NET-14 ; CLIENT_SERVICE_CONTRACTS §§5.1, 15.1, 26 | TH-IDP-01, TH-IDP-02 | SEC-ID-02 | Refus selon le délai maximal de propagation qui devra être arbitré et mesuré. |
| ID-SESS-02 — installation révoquée | NET-01, NET-13 ; CLIENT_SERVICE_CONTRACTS §§5.1, 15.1, 26 | TH-IDP-02, TH-IDP-05 | SEC-ID-02 | L'installation ne peut ouvrir une nouvelle session protégée ; compte et profils sont conservés. |
| ID-PRIV-01 — présence demandant une donnée de campagne | NET-09, NET-10, NET-11, NET-12, NET-15 ; PERSISTENCE §§2, 8 | TH-PRO-04, TH-IDP-03 | SEC-ID-08 | Aucune campagne, équipe, PC, inventaire ou monnaie ne traverse la frontière de présence. |
| ID-CONC-01 — modifications concurrentes | NET-02, NET-03, NET-04, NET-14 ; PERSISTENCE §§4–7 | TH-SAV-02, TH-SAV-03, TH-SAV-06 | SEC-ID-05 | Conflit explicite ou sérialisation cohérente ; jamais d'écrasement silencieux. |

### 11.1 Vérification de couverture et écarts restants

- Les trois cas ID-AUTH couvrent l'absence de session, l'accès inter-compte et la falsification de contexte ; ils ne remplacent pas les parcours de récupération et de liaison d'identité, qui restent associés à TH-IDP-04 et TH-IDP-05.
- Les quatre cas ID-PROF couvrent le quota, la concurrence, l'idempotence et la suppression ciblée. **Écart identifié :** le modèle de menaces ne contient pas de scénario distinct sur le rejeu/répétition d'une création de profil ; il faudra l'ajouter avant de constituer le corpus de sécurité. La politique de comptabilisation des profils archivés, supprimés ou en récupération reste ouverte au contrat §9.
- Les deux cas ID-SESS ne suffisent pas à définir une garantie chiffrée de révocation. Le délai maximal, la rotation, la détection de réutilisation et les sessions déjà émises doivent être arbitrés avant les essais SEC-ID-02.
- ID-PRIV-01 couvre une fuite via présence, mais la revue devra aussi examiner erreurs, notifications, journaux et diagnostics, conformément à SEC-ID-08.
- ID-CONC-01 doit être décliné séparément pour le quota de profils et pour les révisions de sauvegarde : les invariants métier sont communs, mais les autorités et transactions ne sont pas nécessairement les mêmes.
- Les cas ID-AUTH/PROF/SESS/PRIV/CONC sont des critères documentaires futurs ; aucun n'a été exécuté. La sécurité Wi-Fi/Bluetooth Android reste hors de cette matrice.

**Statut :** raccordement documentaire des onze cas du contrat Identité/Profils aux exigences NET/SAVE, aux menaces TH-IDP/TH-PRO/TH-SAV et aux vérifications SEC-ID. Les choix techniques, politiques ouvertes et validations pratiques restent non résolus.


## 12. Complément P2.08 — protocole de synchronisation et conflits

Le protocole `CLOUD_SYNC_CONFLICT_RESOLUTION_PROTOCOL.md` complète le modèle de sauvegarde et les contrats client/service.

### 12.1 Correspondance des garanties

| Garantie | Référence | Exigences | État |
|---|---|---|---|
| Enveloppe d'opération stable et autorisée | Protocole §§2-3 ; contrat identité/profils | NET-01, NET-02, NET-13 | Documentée ; mécanismes d'identité et d'API non sélectionnés. |
| Machine d'état de synchronisation | Protocole §4 | NET-03, NET-04, NET-14, SAVE-03 | Documentée conceptuellement ; non implémentée. |
| Promotion conditionnelle au moment du commit | Protocole §5 | NET-03, NET-04, SAVE-03 | Garantie métier explicitée ; atomicité physique à concevoir. |
| Concurrence, bail éventuel et fencing | Protocole §6 ; registre DEC-06 | NET-03, NET-04, NET-13 | Contrôles requis explicités ; stratégie physique non choisie. |
| Résolution et préservation des branches | Protocole §7 | NET-03, NET-04, SAVE-03 | Parcours sûr documenté ; UX et éventuelle fusion spécialisée ouvertes. |
| Reconnexion, curseurs et événements | Protocole §8 ; CLIENT_SERVICE_CONTRACTS §6 | NET-03, NET-14 | Sémantique de reprise explicitée ; transport et rétention ouverts. |
| Défaillances et réponses observables | Protocole §§9-10 | NET-04, NET-14, SAVE-03 | Résultats sûrs documentés ; preuves d'exécution futures. |

### 12.2 Cas de conformité à reporter

Les cas SYNC-01 à SYNC-12 du protocole doivent être repris dans la future campagne de validation P5/P9 après choix de la pile et GO distinct. Ils couvrent notamment deux écritures concurrentes, une base obsolète, la répétition d'opération, la coupure après commit, la révocation avant promotion, l'import ciblé et la progression hors ligne divergente.

**Statut P2.08 après ce complément :** le protocole logique et les cas de conformité sont désormais documentés. La sous-étape reste ouverte à la revue croisée des contrats et à l'arbitrage des mécanismes techniques (stockage, bail/fencing, format, rétention et UX). Aucun test, POC ou mécanisme réel n'a été exécuté.


### 12.3 Réconciliation croisée — point de contrôle de promotion

La revue croisée P2.08 a relevé une différence de précision entre le protocole cloud et le modèle général de persistance : le protocole imposait explicitement une comparaison de la base au moment de la promotion, tandis que le modèle décrivait une comparaison avant stockage de la candidate sans répéter aussi clairement cette précondition au point de commit.

**Correction documentaire appliquée :** `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` §4.2 exige maintenant une nouvelle comparaison atomique de `base_revision_id` avec la tête cloud courante au point de promotion. Une comparaison antérieure au transfert ne suffit pas. Si la tête a changé, la candidate reste récupérable comme branche et la tête courante n'est pas déplacée.

| Élément | Règle harmonisée |
|---|---|
| Précontrôle avant transfert | Peut détecter tôt une base déjà obsolète et éviter un transfert inutile ; il ne garantit pas la promotion. |
| Vérification au point de promotion | Obligatoire, atomique avec le déplacement de tête ; c'est le contrôle décisif. |
| Deux candidates concurrentes sur la même tête | Une seule au plus peut être promue ; l'autre devient une branche conflictuelle récupérable. |
| Répétition après réponse perdue | Consultation du même `operation_id` et de son empreinte ; aucune nouvelle mutation indépendante. |
| Candidate invalide/incomplète | Jamais promue ; tête précédente conservée. |

**Références normatives à lire ensemble :**
- `CLOUD_SYNC_CONFLICT_RESOLUTION_PROTOCOL.md` §§5–6 ;
- `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` §§4.2, 5.2, 6–7 ;
- `CLIENT_SERVICE_CONTRACTS.md` §§4, 5.2, 8 ;
- `IDENTITY_PROFILE_AUTHORIZATION_CONTRACT.md` §§5.1–5.2 pour révocation, idempotence et préconditions.

**Limite restante :** cette harmonisation fixe la garantie métier, pas le mécanisme de transaction physique. La base de données, le contrôle de concurrence, le fencing éventuel, le stockage des candidates et la rétention restent à sélectionner et à démontrer en P4/P5. Aucun test n'a été exécuté.

**Statut P2.08 :** écart documentaire identifié et corrigé ; revue croisée globale des contrats et décisions techniques toujours ouverte. Aucun changement du décompte de clôture P2.


## 13. Complément P2.09 — transactions d'échange Pokémon

Le contrat détaillé `POKEMON_TRADE_TRANSACTION_CONTRACT.md` approfondit NET-05 et les garanties de cohérence des collections. Il complète sans les remplacer `CLIENT_SERVICE_CONTRACTS.md` §5.4, `ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md` §7.1 et `DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md`.

### 13.1 Correspondance exigences / garanties

| Garantie | Référence | Exigences / menaces | État documentaire |
|---|---|---|---|
| Identité, propriété et autorisation des deux profils | Contrat échange §§2, 7 ; contrat identité/profils §§2–5 | NET-01, NET-02, NET-13 ; TH-IDP-01/03, TH-PRO-01 | Règles définies ; fournisseur et preuves techniques ouverts. |
| Propriété et disponibilité des deux Pokémon au commit | Contrat échange §§5, 7 | NET-05, NET-13 ; menaces de fraude/propriété à maintenir dans le modèle transactionnel | Revalidation au point d'effet exigée ; aucun contrôle exécuté. |
| Double confirmation de termes versionnés | Contrat échange §§3, 6 | NET-05, NET-14 | Consentement lié à `terms_version` ; UX et transport ouverts. |
| Réservation et concurrence | Contrat échange §§4–5, 10 | NET-05, NET-14 | Réservation exclusive et course expiration/commit spécifiées ; durée et stockage ouverts. |
| Commit tout-ou-rien | Contrat échange §8 ; persistance §6 | NET-05, NET-14 | Garantie métier explicite ; transaction physique/coordination non choisie. |
| Idempotence et reprise | Contrat échange §9 ; client/service §§4, 8 | NET-05, NET-14 | Identifiants stables et empreinte de charge exigés ; rétention à arbitrer. |
| Confidentialité et audit | Contrat échange §11 ; client/service §§9, 11 | NET-13, NET-15 | Liste blanche et journaux minimaux documentés ; rétention et contrôles pratiques ouverts. |

### 13.2 Cas de conformité futurs

Les cas TRADE-01 à TRADE-14 du contrat détaillé doivent être repris dans une future campagne P5/P9, après choix de la pile et GO pratique distinct. Ils couvrent notamment la propriété inter-comptes, la réservation concurrente, la confirmation de termes, les modifications après confirmation, la déconnexion avant/après commit, la course expiration/commit, la révocation, l'idempotence, l'échec partiel et la confidentialité.

Les règles d'éligibilité métier et les effets éventuels d'un échange restent dépendants de P1 ; les cas correspondants ne doivent pas inventer une règle Pokémon non validée.

**Statut P2.09 :** contrat transactionnel détaillé et traçabilité documentaire publiés ; revue croisée finale avec les contrats et le modèle de menaces à poursuivre. Aucun code, test, POC ou mécanisme transactionnel réel n'a été réalisé.


### 13.3 Raccordement au modèle de menaces

Le complément P2.09 du modèle `IDENTITY_PROFILE_SAVE_SECURITY_THREAT_MODEL.md` §9 introduit TH-TRA-01 à TH-TRA-10 et les vérifications SEC-TRA-01 à SEC-TRA-10. Les menaces sont reliées aux garanties du contrat d'échange comme suit :

| Menaces | Garantie / contrat | Domaine principalement responsable | Vérifications futures |
|---|---|---|---|
| TH-TRA-01 | Propriété et autorisation des profils/Pokémon ; contrat échange §§2, 7 | Identité/Compte, Profils, Campagne/Profil | SEC-TRA-01 |
| TH-TRA-02, TH-TRA-05 | Réservation exclusive et sérialisation expiration/commit ; §§4–5, 10 | Transaction d'échange + Campagne/Profil | SEC-TRA-02, SEC-TRA-05 |
| TH-TRA-03, TH-TRA-04 | Consentement lié à la version des termes ; §§3, 6 | Transaction d'échange | SEC-TRA-03, SEC-TRA-04 |
| TH-TRA-06 | Commit tout-ou-rien et reprise ; §§8–9 | Transaction d'échange + Campagne/Profil | SEC-TRA-06 |
| TH-TRA-07 | Idempotence et statut consultable ; §9 | Transaction d'échange | SEC-TRA-07 |
| TH-TRA-08 | Révocation au point d'effet durable ; §7 | Identité/Compte + domaine propriétaire de la mutation | SEC-TRA-08 |
| TH-TRA-09 | Confidentialité des transactions et notifications minimales ; §11 | Transaction d'échange + Sécurité/Présence | SEC-TRA-09 |
| TH-TRA-10 | Anti-abus, invitations et contention ; §11 | Transaction d'échange + Sécurité/Exploitation | SEC-TRA-10 |

**Statut :** NET-05 dispose désormais d'un contrat transactionnel, d'une frontière de domaine et d'un raccordement aux menaces. Les contrôles et vérifications sont des propositions documentaires ; aucune preuve pratique n'existe. Les règles P1 d'éligibilité et les choix techniques restent ouverts.


## 14. Traçabilité P2.05 — suppression, rétention et anti-résurrection

Références :
- exigences SAVE-06 à SAVE-12 dans `TECHNICAL_REQUIREMENTS_MATRIX.md` §12 ;
- cycle logique dans `PERSISTENCE_DELETION_RETENTION_AND_ORPHAN_RECOVERY.md` ;
- propriétaires et frontières dans `DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md` §10 ;
- menaces et vérifications candidates dans `IDENTITY_PROFILE_SAVE_SECURITY_THREAT_MODEL.md` §10 ;
- décisions propriétaires connexes DEC-06, DEC-38 et DEC-39.

| Exigence | Clause / garantie principale | Menace(s) | Domaine propriétaire de la garantie | Vérification future | État et dépendance |
|---|---|---|---|---|---|
| SAVE-06 — Portée compte/profil/installation | Suppression §§2–4 ; frontières domaines §10 | TH-PRO-03 ; TH-IDP-03 | Compte/Identité pour l'acteur ; Profils pour portée/propriété | SEC-ID-11 | Portée, récupération et comptabilisation du quota à arbitrer. |
| SAVE-07 — Fencing et opérations en vol | Suppression §§3, 5 ; protocole sync §11 | TH-PRO-05 ; TH-SAV-08 | Profils pour cycle de vie ; chaque domaine pour son effet durable | SEC-ID-12 | Point de fencing physique et coordination interservices à concevoir. |
| SAVE-08 — Inventaire et collecte sûre | Suppression §6 ; matrice domaines §10 | TH-SAV-09 ; TH-OPS-06 | Synchronisation/Sauvegarde ; Sécurité/Exploitation pour politique de collecte | SEC-ID-14 | Graphe de dépendances, références et mécanisme de collecte non définis. |
| SAVE-09 — Rétention par catégorie | Suppression §7 ; DEC-39 ; OWNER-TGT-09 | TH-OPS-02 ; TH-OPS-05 | Sécurité/Exploitation et chaque domaine émetteur | SEC-ID-16 | Finalités, exceptions, accès et durées à approuver avant mise en production. |
| SAVE-10 — Copies hors ligne et exports | Suppression §§4.2, 7–8 | TH-SAV-07 ; TH-IDP-02 | Client pour information locale ; Profils/Identité pour accès et révocation | SEC-ID-11 et revue UX/plateforme | Copies distantes non contrôlables ; limites client à concevoir. |
| SAVE-11 — Statut idempotent de suppression | Suppression §9 ; contrat d'opération durable à compléter | TH-PRO-05 ; TH-OPS-06 | Profils pour demande/résultat ; chaque domaine pour son statut local | SEC-ID-17 | Identifiant, statut durable et reprise physique à concevoir. |
| SAVE-12 — Anti-résurrection | Suppression §5 ; protocole sync §11 | TH-PRO-05 ; TH-SAV-08 ; TH-OPS-04 | Profils pour état/fencing ; Synchronisation/Sauvegarde pour promotion ; Exploitation pour restauration | SEC-ID-13 et SEC-ID-15 | Réconciliation post-restore, génération/fencing et mécanisme de promotion à concevoir. |

### 14.1 Règles de lecture des preuves futures

- SEC-ID-11 à SEC-ID-17 sont des vérifications candidates documentaires. Elles ne sont ni exécutées, ni planifiées dans un environnement, ni autorisées par ce raccordement.
- Chaque vérification devra couvrir au moins le résultat nominal, la répétition idempotente, l'interruption/reprise et les courses pertinentes, selon la portée exacte de son exigence.
- Une preuve de suppression logique ne prouve pas la purge physique ; une preuve de révocation d'accès ne prouve pas l'effacement d'une copie hors ligne.
- Les restaurations d'infrastructure doivent faire l'objet d'une preuve distincte : un snapshot restauré ne peut pas être réouvert au jeu avant réconciliation avec les suppressions déjà validées.
- Les durées, finalités, exceptions et responsabilités juridiques doivent être approuvées avant de définir des attentes de rétention mesurables.
- Les tests SEC-ID-11 à SEC-ID-17 nécessitent le choix d'une pile candidate, un environnement isolé, des contrats approuvés et un GO pratique distinct du propriétaire.

**Statut P2.05 :** exigences, menaces, propriétaires et preuves futures raccordés au niveau documentaire. Le cycle de suppression demeure ouvert tant que les décisions DEL-01 à DEL-12, DEC-38/39 et les mécanismes P4 ne sont pas arbitrés. Aucun code, test, POC, benchmark ou effacement réel n'a été effectué.


### 14.2 Contrats d'opération, d'autorisation et de statut consultable

Les exigences SAVE-06 à SAVE-12 sont maintenant déclinées dans les contrats suivants :

| Contrat | Référence | Responsabilité vérifiable |
|---|---|---|
| Client ↔ services | `CLIENT_SERVICE_CONTRACTS.md` §27 | Portées distinctes, enveloppe conceptuelle, confirmation liée à la cible, états consultables, présentation honnête, erreurs et reprise. |
| Identité ↔ profils | `IDENTITY_PROFILE_AUTHORIZATION_CONTRACT.md` §12 | Préconditions, états d'autorisation, contrôle au point d'effet, idempotence, quota et refus des mutations après fencing. |
| Modèle compte/profil/sauvegarde | `ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md` §16 | Propriété du profil, séparation des objets persistants, limite des copies hors ligne et règle de libération du quota. |
| Cycle de suppression | `PERSISTENCE_DELETION_RETENTION_AND_ORPHAN_RECOVERY.md` §§3–9 | États internes candidats, opérations en vol, dépendances, rétention, reprise et anti-résurrection. |
| Propriétaires de domaines | `DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md` §10 | Chaque service reste propriétaire de ses mutations et résultats durables. |

| Vérification de contrat | Couverture | Contrats associés | Preuve future |
|---|---|---|---|
| DEL-API-01 à DEL-API-08 | Portée, confirmation, idempotence, statut, reprise, appareil hors ligne, confidentialité et rétention | CLIENT_SERVICE_CONTRACTS §27 | Tests de contrat client/service après approbation et GO distinct. |
| ID-DEL-01 à ID-DEL-09 | Propriété, fencing, rejeu, quota, statut, reprise et restauration | IDENTITY_PROFILE_AUTHORIZATION_CONTRACT §12 | Tests d'autorisation/concurrence et de reprise après choix P4. |
| SAVE-06 à SAVE-12 | Garanties de persistance et anti-résurrection | Matrice technique §12 | Matrice de conformité complète, puis preuves pratiques autorisées. |

**Règle de cohérence :** les statuts publics DEL-API et les états internes du profil ne sont pas interchangeables. Un état client tel que `LOGICALLY_DELETED` n'autorise pas à conclure que toutes les copies physiques sont purgées ; un état `ACCESS_BLOCKED` interdit les mutations ordinaires même si le nettoyage est différé. Les états finaux et leurs transitions restent candidats jusqu'à arbitrage.

**Statut :** contrats documentaires raccordés ; aucun endpoint, schéma réseau, statut définitif, test ou mécanisme physique n'est choisi.


### 14.3 Traçabilité — courses suppression/synchronisation/restauration/migration

| Garantie | Contrat / section | Cas futurs | Propriétaire logique | Décision encore ouverte |
|---|---|---|---|---|
| Promotion avant/après fencing ordonnée | `CLOUD_SYNC_CONFLICT_RESOLUTION_PROTOCOL.md` §15.1–15.2 | DEL-SYNC-01 à 04 | Profils pour fencing ; Synchronisation/Sauvegarde pour promotion | Point de linéarisation et atomicité physique P4 |
| Restauration historique sans réactivation | Protocole sync §15.3 ; autorisation profil §12 | DEL-SYNC-05 | Profils + Synchronisation/Sauvegarde | Politique de récupération DEL-03 |
| Migration préservant source et refusée après fencing | Protocole sync §15.4 ; modèle persistance §§4.4, 19 | DEL-SYNC-06 | Synchronisation/Sauvegarde ; Campagne/Profil pour validation métier | Coordination de migration et versions |
| Reconnexion hors ligne après suppression | Protocole sync §15.5 ; client/services §28 | DEL-SYNC-07 ; DEL-CLIENT-01/04 | Client pour copie locale ; Identité/Profils pour autorisation | Politique locale et réauthentification |
| Restauration d'infrastructure anti-résurrection | Protocole sync §15.6 ; suppression §§5–8 ; matrice domaines §10 | DEL-SYNC-08 | Sécurité/Exploitation + propriétaires de données | Registre de suppression, preuve et rétention DEC-39 |
| Événements/outbox retardés | Protocole sync §15.6 ; matrice domaines §10.2 | DEL-SYNC-09 | Domaine émetteur et domaine consommateur | Livraison, déduplication et preuve durable P4 |
| Suppression d'un profil frère sans effet croisé | Protocole sync §15.2 ; autorisation profil §12 | DEL-SYNC-10 ; DEL-CLIENT-04 | Profils | Portée compte/profil DEL-01/02 |

Le contrat client/services §28 définit l'ordre de reprise réseau et les présentations client DEL-CLIENT-01 à 05. Le modèle de persistance général §19 reprend les mêmes invariants. Les statuts sync, suppression et nettoyage restent trois dimensions séparées.

**Statut :** traçabilité documentaire ajoutée ; DEL-SYNC et DEL-CLIENT sont des scénarios candidats, non exécutés. Aucun mécanisme physique ni délai de rétention n'est décidé.


### 14.4 Traçabilité — export externe, import, provenance et anti-rejeu

| Garantie | Contrat / section | Exigences / menaces | Cas documentaires | Propriétaire logique | Réserve |
|---|---|---|---|---|---|
| Export identifiable et état synchronisé/non synchronisé explicite | `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` §§14.3–14.4, 14.9 ; `CLIENT_SERVICE_CONTRACTS.md` §29.1 | SAVE-04 ; SAVE-10 ; TH-SAV-10 | SAVE-IMPORT-01, 09 | Profil pour la source ; Synchronisation/Sauvegarde pour la révision ; Client pour l'avertissement | Format, algorithme, chiffrement et politique de rétention non choisis |
| Limites de révocation d'un export téléchargé | Persistance §14.9 ; client/services §29.1 ; suppression §§4.2, 7–8 | SAVE-10 ; TH-SAV-10 ; SEC-ID-18 | SAVE-IMPORT-02, 09 | Client pour l'information ; Profils/Identité pour les droits distants | Une copie externe ne peut être effacée/infirmée à distance de manière garantie |
| Autorisation de la cible et interdiction de réactiver une source supprimée | Persistance §§14.5, 14.9–14.10, 19 ; client/services §§28–29 | SAVE-12 ; TH-SAV-11 ; TH-SAV-08 ; SEC-ID-13/18 | SAVE-IMPORT-02, 03, 06, 10 | Profils pour appartenance/état ; Synchronisation/Sauvegarde pour promotion | Récupération post-suppression distincte et non approuvée |
| Anti-rejeu et empreinte de la charge importée | Persistance §14.10 ; client/services §29.2 | TH-SAV-12 ; SEC-ID-19 | SAVE-IMPORT-04 | Synchronisation/Sauvegarde | Durée de conservation des statuts idempotents à arbitrer en P4 |
| Validation sémantique des données importées | Persistance §14.10 ; client/services §29.3 ; matrice domaines §10 | TH-SAV-05/12 ; SEC-ID-09/19 | SAVE-IMPORT-05 | Chaque domaine propriétaire de ses données | Règles de validation et versions épinglées à finaliser |
| Préservation de la source, migration et conflit de tête | Persistance §§4.3–4.4, 14.5, 14.10, 19 | SAVE-04 ; SAVE-12 ; TH-SAV-04/06/11 | SAVE-IMPORT-07, 08 | Synchronisation/Sauvegarde ; Campagne/Profil pour validation métier | Coordination transactionnelle et versions P4 |

Les dix cas SAVE-IMPORT-01 à 10 et les sept cas SAVE-CLIENT-IMPORT-01 à 07 sont documentaires et complètent SYNC-01 à 12, DEL-SYNC-01 à 10 et DEL-CLIENT-01 à 05. Ils ne sont pas exécutés. Les vérifications SEC-ID-18/19 nécessitent un environnement, une pile candidate, des contrats approuvés et un GO pratique distinct.

**Statut :** traçabilité import/export enrichie ; aucune règle d'expiration de fichier, aucun chiffrement, aucune révocation externe et aucune politique de duplication n'est décidée.


### 14.5 Traçabilité — confidentialité et périmètre des exports

| Garantie | Contrat / section | Exigences / menaces | Cas documentaires | Propriétaire logique | Réserve |
|---|---|---|---|---|---|
| Export limité aux données nécessaires du profil ciblé ; exclusion des secrets, profils frères et journaux internes non nécessaires | Persistance §14.12 ; client/services §29.6 ; matrice des domaines §§8–10 | SAVE-04 ; SAVE-10 ; TH-SAV-13 | SAVE-IMPORT-11 ; SAVE-CLIENT-IMPORT-08 | Chaque domaine pour ses données ; Client pour l'aperçu ; Profils pour la portée | Liste blanche de champs et contrôle automatisé à définir |
| Aucun droit, identité ou autorisation n'est restauré depuis un fichier | Persistance §14.12 ; client/services §§29.2 et 29.6 ; identité/autorisation §§3–4 et 12 | SAVE-12 ; TH-SAV-14 ; SEC-ID-20 | SAVE-IMPORT-12 ; SAVE-CLIENT-IMPORT-08 | Identité/Compte pour la session ; Profils pour la cible ; domaines pour les droits métier | Aucune preuve d'autorisation contenue dans le fichier n'est acceptée |


### 14.6 Traçabilité des arbitrages persistance/synchronisation

| Arbitrage | Contrats et exigences concernés | Propriétaires logiques | Dépendances / preuves futures |
|---|---|---|---|
| DEC-43 — résolution des conflits | Cloud sync §§4–8, 11–12 ; persistance §§14.5, 14.10 ; SAVE-04, SAVE-12 | Synchronisation/Sauvegarde ; Client pour l'expérience | SYNC-02/03/04/07 ; parcours produit et décision sur les branches conservées |
| DEC-44 — hors ligne et reprise | Cloud sync §§8, 15 ; persistance §§14.9, 19 ; SAVE-04/10/12 | Client ; Synchronisation/Sauvegarde ; Profils | SYNC-08/09/11 ; DEL-SYNC-07/09 ; politique d'activités hors ligne |
| DEC-45 — rétention des révisions | Persistance §§14.6–14.8, 18–19 ; suppression/rétention §§6–8 ; SAVE-06/10 | Campagne ; Synchronisation/Sauvegarde ; Sécurité | DEL-04/07/12 ; DEC-39 ; coût et volume à mesurer après GO |
| DEC-46 — rétention idempotence | Client/services §§27–29 ; cloud sync §§5–6, 15 ; persistance §§14.10, 19 ; SAVE-07/12 | Domaine propriétaire de l'opération ; Identité/Profils pour cycle de vie | DEL-04/07/12 ; SEC-ID-19/20 ; rejeu tardif et suppression |
| DEC-47 — restauration d'infrastructure | Cloud sync §15.6 ; persistance §19 ; suppression §§4–6 ; SAVE-06/12 | Exploitation ; Identité/Profils ; Synchronisation/Sauvegarde | DEL-SYNC-08 ; DEL-06/07/12 ; preuve de réconciliation avant réouverture |
| DEC-48 — compatibilité migration | Persistance §§14.5, 14.10 ; cloud sync §15.4 ; SAVE-04/12 | Synchronisation/Sauvegarde ; domaines propriétaires des données | SAVE-IMPORT-08 ; DEL-SYNC-06 ; matrice de versions supportées |

Le brief `PERSISTENCE_SYNC_OWNER_DECISION_BRIEF.md` expose les options et leurs compromis. DEC-43 à DEC-48 restent des arbitrages propriétaires non approuvés ; les scénarios cités sont des preuves futures documentaires/pratiques à programmer après choix technique et GO distinct.

**Statut :** traçabilité ajoutée, aucune politique produit, durée, technologie ou preuve pratique décidée.


### 14.7 Cohérence du périmètre d'export et des références contractuelles

Le contrat client/services §29 couvre le modèle de persistance §§14.1–14.12, dont le principe de liste blanche et les exclusions de confidentialité en §14.12. Cette règle contractuelle ne signifie pas que l'inventaire exhaustif des champs est déjà figé : chaque domaine doit encore définir et valider les champs nécessaires à sa portion de données de campagne.

| Garantie | Référence | État |
|---|---|---|
| Principe de liste blanche, exclusion des secrets et données hors profil | Persistance §14.12 ; client/services §29.6 | Règle documentaire établie |
| Définition exhaustive des champs exportables par domaine | Propriétaires des données ; à raccorder au manifeste et au format | Ouverte, non approuvée |
| Référence complète entre contrat client et modèle de persistance | Client/services §29 → persistance §§14.1–14.12 | Référence corrigée |


### 14.8 Traçabilité — reprise d'une opération au résultat inconnu

| Garantie | Référence | Critère documentaire | État |
|---|---|---|---|
| Absence de statut ≠ preuve d'absence d'effet | Protocole cloud sync §16 ; client/services §30 | SYNC-13 | Règle définie, non testée |
| Indisponibilité de consultation distincte d'une opération inconnue | Protocole §16 ; client/services §30 | SYNC-14 | Règle définie, non testée |
| Expiration/inconnue de la fenêtre idempotente : pas de rejeu aveugle | Protocole §16 ; persistance §7.1 | SYNC-15 | Règle définie ; durée ouverte (DEC-46) |
| Preuve positive de non-acceptation | Protocole §16 ; client/services §30 | SYNC-16 | Sémantique définie ; capacité technique à démontrer |
| Clé immuable liée à cible, parent et empreinte | Protocole §§3, 5, 16 ; client/services §30 | SYNC-17 | Règle définie, non testée |

Ces garanties complètent SAVE-07/11/12 et SYNC-01 à SYNC-12. Le statut des preuves idempotentes après incident reste dépendant de DEC-46/47 ; aucun mécanisme de persistance ou délai n'est choisi.


### 14.9 Traçabilité — événements, checkpoints et curseurs

| Garantie | Référence | Critère documentaire | État |
|---|---|---|---|
| Curseur borné au flux/contexte/époque et séquence contiguë | Protocole §17 ; client/services §31.1 | SYNC-18/19/22 | Règle définie, non testée |
| État local récupérable avant avancement du curseur | Protocole §17.1 ; persistance §7.2 | SYNC-20 | Règle définie, non testée |
| Instantané lié à un checkpoint cohérent | Protocole §17.2 ; client/services §31.3 | SYNC-21/23 | Règle définie, non testée |
| Événement non autoritaire pour mutation métier | Protocole §17.1 ; client/services §31.2 | SYNC-24 | Règle définie, non testée |

Ces critères complètent SYNC-01 à SYNC-17 ; le transport, la rétention et la persistance physique du checkpoint restent à arbitrer en P4.


SAVE-14 formalise ces garanties au niveau des exigences de persistance et complète SAVE-03, SAVE-04 et SAVE-13. Les vérifications SYNC-18 à SYNC-24 restent futures et non exécutées.


### 14.10 Traçabilité — résolution de branche et restauration sans recul

| Garantie | Référence | Critères | État |
|---|---|---|---|
| Source conflictuelle immuable ; restauration comme nouvelle révision enfant de la tête courante | Protocole §18 ; persistance §4.5 ; client/services §32 | SYNC-25 | Règle documentaire définie, non testée |
| Revalidation atomique de la tête au commit ; aucune résolution silencieuse si elle a changé | Protocole §18.1 ; persistance §4.5 | SYNC-26 | Règle documentaire définie, non testée |
| Résolution idempotente après réponse perdue et empreinte immuable | Protocole §18.1 ; client/services §32 | SYNC-27/28 | Règle documentaire définie, non testée |
| Fencing de suppression prioritaire sur la résolution | Protocole §18.1 et §15 ; persistance §4.5 | SYNC-29 | Règle documentaire définie, non testée |

Ces critères complètent SAVE-03/04/12/13/14 et SYNC-01 à SYNC-24. La politique de rétention des branches et l'atomicité physique restent à arbitrer.

SAVE-15 formalise les garanties de restauration de branche sans recul de tête et complète SAVE-03, SAVE-04, SAVE-12, SAVE-13 et SAVE-14. Les vérifications SYNC-25 à SYNC-29 restent futures et non exécutées.

### 14.11 Traçabilité — compatibilité interversions et migration non destructive

| Garantie | Référence | Critère documentaire | État |
|---|---|---|---|
| Dimensions de version séparées (schéma/format, contenu/dépendances, règles, build/capacités client) | Protocole cloud sync §19.1 ; client/services §33.1 ; persistance §20 | SYNC-30/32 ; SAVE-CLIENT-VERSION-01/03 | Règle définie, non testée |
| Compatibilité évaluée par relation de support explicite, pas par ordre numérique des versions | Protocole §19.2 ; client/services §33.2 | SYNC-30/33 | Règle définie, matrice exacte ouverte (DEC-48) |
| Données/champs/références inconnus préservés sans interprétation destructive, ou écriture bloquée | Protocole §19.3 ; persistance §20 ; client/services §33.3 | SYNC-31/32/37 ; SAVE-CLIENT-VERSION-02/03 | Règle définie ; capacité de conservation opaque à démontrer |
| Migration isolée, source et tête préservées, validation métier et reprise idempotente | Protocole §19.4 ; client/services §33.4 ; persistance §§4.4 et 20 | SYNC-33/34 ; SAVE-CLIENT-VERSION-04 | Règle définie, non testée |
| Ancien appareil et migrations concurrentes contrôlés avant écriture/promotion | Protocole §19.5 ; client/services §33.4 | SYNC-35/36 ; SAVE-CLIENT-VERSION-01/05 | Règle définie, non testée |
| Downgrade/correction sans recul de tête | Protocole §19.4–19.5 ; persistance §20 ; client/services §33.4 | SYNC-38 ; SAVE-CLIENT-VERSION-06 | Règle définie, non testée |

Cette traçabilité complète SAVE-04, SAVE-12 et SAVE-15. DEC-48 reste ouverte pour la matrice supportée, les politiques de compatibilité, les chaînes/outils de migration et la rétention des sources. Aucun format, calendrier, technologie, test ou POC n'est choisi.

### 14.12 Traçabilité — opérations durables inter-domaines

| Garantie | Référence | Critère documentaire | État |
|---|---|---|---|
| Identifiant/empreinte stables, coordinateur et propriétaire de chaque effet déclarés | Persistance §21.1 ; client/services §34.1 ; matrice de frontières §§8–9 | SYNC-39/40 ; TRADE-10 ; BA-CR-04 | Contrat défini, non testé |
| Étapes préparées distinctes des effets engagés ; statut global après preuve de tous les effets | Persistance §21.2–21.3 ; client/services §34.2–34.4 | SYNC-39/40/43 ; TRADE-11 ; BA-CR-06 | Garantie logique définie ; coordination physique ouverte |
| Reprise après effet partiel et réponse perdue sans double application | Persistance §21.2 ; client/services §34.2–34.3 | SYNC-39/42 ; TRADE-07/11 ; BA-CR-04/06 | Règle définie, non testée |
| Événements publiés après durabilité et dédupliqués durablement | Persistance §21.2 ; client/services §34.3 ; Battle Authority §6.3/§11 | SYNC-41/42 ; BA-CR-04 | Règle définie, outbox/inbox physique ouverte |
| Compensation uniquement si sûre, autorisée et idempotente | Persistance §21.3 ; client/services §34.3 | SYNC-43 ; TRADE-11 | Règle définie ; compensations métier à spécifier par domaine |
| Mutation locale non synchronisée clairement distincte de la tête cloud | Persistance §21.4 ; client/services §34.4 | SYNC-44 ; SAVE-03/04 | Règle définie, non testée |
| Fencing/revocation contrôlés entre les étapes | Persistance §21.4 ; client/services §34.4 ; protocole cloud §15 | SYNC-45 ; DEL-SYNC-01 à 09 | Règle définie, mécanisme physique ouvert |

Cette traçabilité complète SAVE-03/04/07/11/12, NET-05/06/14 et les contrats spécialisés. Aucun mécanisme physique, format, délai, broker ou politique de compensation n'est choisi.
SAVE-17 formalise la cohérence des opérations durables inter-domaines et complète SAVE-03/04/07/11/12 ainsi que NET-05/06/14. Les vérifications SYNC-39 à SYNC-45 restent documentaires et non exécutées.


## 14.13 Traçabilité — restauration d'infrastructure et réconciliation post-restore

| Garantie / exigence | Contrats et sections | Cas | État |
|---|---|---|---|
| Une restauration de snapshot n'annule pas les effets métier déjà commis | Cloud sync §21 ; persistance §22 ; client/services §35 | SYNC-46/47 | Garantie documentaire ; preuves physiques ouvertes |
| Réconciliation du statut global à partir des preuves des domaines propriétaires | Cloud sync §21.2–21.3 ; persistance §22 ; client/services §35 | SYNC-46/47/55 | Règle définie ; autorité DEC-47 ouverte |
| Outbox/inbox, événements redélivrés, séquences, checkpoints et curseurs ne causent pas de double effet | Cloud sync §21.3–21.4 ; persistance §22 ; client/services §35 | SYNC-48/49/52 | Règle définie ; mécanismes physiques ouverts |
| Snapshots incohérents et restaurations partielles restent isolés | Cloud sync §21.4 ; persistance §22 ; client/services §35 | SYNC-50/51 | Règle définie ; capacité de preuve non démontrée |
| Suppression/révocation postérieure au snapshot reste fenced | Cloud sync §21.5 ; persistance §22 ; contrat suppression §8 ; client/services §35 | SYNC-53 | Invariant défini ; autorité DEC-47 ouverte |
| Tête de campagne non reculée après restauration | Cloud sync §§18/21.5 ; persistance §§4.5/22 | SYNC-54 | Règle définie |
| État indéterminé ou preuves contradictoires : isolement sans mutation | Cloud sync §21.3 ; persistance §22 ; client/services §35 | SYNC-47/55 | Règle définie ; validation future |
| Trade et Battle Authority conservent leurs contrats propriétaires | Cloud sync §21.5 ; contrats Trade §8–12 et Battle Authority §§6/11/26 | SYNC-56 ; TRADE-01 à 14 ; BA-CR-04/06 | Frontières référencées, non substituées |

SAVE-18 formalise les garanties transversales de reprise après restauration. Les vérifications SYNC-46 à SYNC-56 restent documentaires et non exécutées.

## 14.14 Traçabilité — autorité et recevabilité des preuves post-restore

| Garantie / exigence | Contrats et sections | Cas | État |
|---|---|---|---|
| Preuve liée à l'opération, empreinte et effet précis | Cloud sync §22.1–22.2 ; persistance §23 ; client/services §36 | SYNC-58 | Contrat documentaire |
| Seul le domaine propriétaire atteste l'effet métier | Cloud sync §22.2–22.4 ; persistance §23 ; revue P2.08 §19 | SYNC-57/61/62 | Responsabilités définies ; implémentation ouverte |
| Livraison, consommation et effet métier sont distincts | Cloud sync §22.1/22.3 ; persistance §23 ; client/services §36 | SYNC-57/62 | Contrat documentaire |
| Opération composée : tous les effets requis prouvés avant statut global | Cloud sync §22.2/22.4 ; persistance §23 ; client/services §36 | SYNC-59/61/62 | Contrat documentaire |
| Preuve valide au point de décision, ordre et contexte explicites | Cloud sync §22.2 ; persistance §23 | SYNC-60/64 | Mécanisme physique ouvert |
| Preuves absentes, périmées ou contradictoires : pas de mutation automatique | Cloud sync §22.4 ; persistance §23 ; client/services §36 | SYNC-60/63/64 | Règle documentaire |
| Trade et Battle conservent leurs autorités spécialisées | Cloud sync §22.3 ; contrats Trade et Battle Authority ; revue P2.08 §19 | SYNC-61/62 | Frontières documentées ; preuves physiques non démontrées |

SAVE-19 formalise la qualité et l'autorité des preuves de reprise. SYNC-57 à SYNC-64 restent documentaires et non exécutés.
