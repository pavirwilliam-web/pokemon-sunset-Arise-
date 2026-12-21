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
| NET-03 | Progression multi-appareil | CLIENT_SERVICE_CONTRACTS §5.2, §15.3 | PERSISTENCE §4, §5 | Révisions et conflits couverts conceptuellement ; format, stockage local Web/Android et stratégie de fusion non décidés. |
| NET-04 | Intégrité de sauvegarde | CLIENT_SERVICE_CONTRACTS §5.2, §8, §15.3-15.4 | PERSISTENCE §4, §6-7, §9 | Conservation de la dernière révision valide et reprise idempotente couvertes ; mécanismes concrets et restauration à éprouver plus tard. |
| NET-05 | Échanges en ligne | CLIENT_SERVICE_CONTRACTS §5.4, §15.5 | PERSISTENCE §2, §6-7 | Transaction tout-ou-rien et idempotence décrites ; réservation, verrouillage, reprise et stockage à spécifier pour le fournisseur retenu. |
| NET-06 | Combats en ligne | CLIENT_SERVICE_CONTRACTS §5.5, §15.6, §20, §24 | PERSISTENCE §2, §6-7 ; BATTLE_SERVICE_INTERSERVICE_CONTRACT §2-7, §12 ; BATTLE_AUTHORITY_MODEL_AND_RESULT_COMMIT §1-10 | Recommandation serveur autoritaire documentée : Battle Authority unique, clients à intentions, profil seul propriétaire du commit. Arbitrage propriétaire, simulateur, topologie, persistance/reprise, délais et politique de résultat restent ouverts. |
| NET-07 | Session locale Android | CLIENT_SERVICE_CONTRACTS §5.3, §15.8 | PERSISTENCE §2, §5.3, §10 | Session temporaire et limites d'hôte couvertes ; protocole Wi-Fi, découverte, sécurité locale et comportement hors Internet à décider/valider. |
| NET-08 | Bluetooth local | CLIENT_SERVICE_CONTRACTS §13, §15.8 | PERSISTENCE §2, §5.3 | Option explicitement facultative ; aucun engagement d'interopérabilité navigateur, étude pratique non autorisée. |
| NET-09 | Présence dans le monde | CLIENT_SERVICE_CONTRACTS §5.3, §6, §15.7 | PERSISTENCE §2, §8 | Données sociales éphémères et liste blanche couvertes ; attributs exacts, fréquence, expiration et capacité restent à définir. |
| NET-10 | Isolation des campagnes | CLIENT_SERVICE_CONTRACTS §9, §15.7 | PERSISTENCE §2, §5-6, §9 | Invariant fort couvert ; contrôle d'accès effectif et absence de fuite à vérifier dans une phase de validation autorisée. |
| NET-11 | Interactions privées | CLIENT_SERVICE_CONTRACTS §9, §15.7 | PERSISTENCE §2, §5, §9 | Séparation logique documentée ; catalogue exhaustif des événements/commandes privés attend le contenu/scénario. |
| NET-12 | Interactions partagées | CLIENT_SERVICE_CONTRACTS §5.3, §6, §9, §15.7 | PERSISTENCE §2, §8 | Liste blanche et consentement conceptuels ; politique de visibilité, blocage et règles sociales à arbitrer. |
| NET-13 | Sécurité | CLIENT_SERVICE_CONTRACTS §3-4, §9-11, §15.1, §15.9 | PERSISTENCE §9 | Contrôles requis identifiés ; modèle de menace, clés, secrets, limites et procédures concrètes non finalisés. |
| NET-14 | Déconnexion et reprise | CLIENT_SERVICE_CONTRACTS §4, §7-8, §15.4, §15.10 | PERSISTENCE §4-7 | États d'opérations et reprise idempotente décrits ; délais, rétention des statuts et politiques par service ouverts. |
| NET-15 | Confidentialité | CLIENT_SERVICE_CONTRACTS §9, §11, §15.7, §15.9 | PERSISTENCE §2, §8-9 | Minimisation, séparation et cycle de vie documentés ; durées, export/suppression et réglages par défaut à décider. |
| NET-16 | Interfaces communes Web/Android | CLIENT_SERVICE_CONTRACTS §10, §17-18 | PERSISTENCE §3-5, §9 | Contrats communs indépendants de la plateforme décrits ; compatibilité effective des stockages, runtimes et versions non démontrée. |

## 3. Matrice SAVE-01 à SAVE-05

| ID | Sujet | Contrat client/service | Persistance / cohérence | État documentaire et manque restant |
|---|---|---|---|---|
| SAVE-01 | Profils indépendants | CLIENT_SERVICE_CONTRACTS §5.2, §15.2 | PERSISTENCE §2, §3.2, §6 | Couvert conceptuellement ; quota atomique et isolation à implémenter/valider ultérieurement. |
| SAVE-02 | Sauvegarde manuelle et automatique selon contexte | CLIENT_SERVICE_CONTRACTS §5.2, §15.3 | PERSISTENCE §4.1-4.2 | Le cycle de sauvegarde existe, mais les états de jeu autorisant/interdisant la sauvegarde doivent être définis par les règles du jeu et le scénario. |
| SAVE-03 | Récupération de la dernière sauvegarde valide | CLIENT_SERVICE_CONTRACTS §8, §15.3-15.4 | PERSISTENCE §4.3, §6-7, §9 | Garantie conceptuelle couverte ; snapshots, stockage redondant et restauration réelle restent à concevoir et tester. |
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
