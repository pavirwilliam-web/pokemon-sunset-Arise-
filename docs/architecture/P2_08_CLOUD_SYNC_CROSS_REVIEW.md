# Revue croisée P2.08 — synchronisation cloud et conflits

**Date :** 21 décembre 2026  
**Responsable :** ChatGPT (P2)  
**Statut :** revue documentaire croisée réalisée ; P2.08 reste ouverte.  
**Périmètre relu :** protocole de synchronisation, contrats client/services, modèle compte/profil/sauvegarde, cycle de vie de persistance et matrice de traçabilité.  
**Limite :** aucune API, base, transaction physique, implémentation, POC ou test pratique n'a été réalisé.

## 1. Verdict

Les cinq documents sont cohérents sur les invariants essentiels :
- une sauvegarde entrante est une candidate, pas une tête cloud ;
- chaque candidate déclare son parent ;
- l'autorisation est vérifiée à partir de la session et du profil ciblé ;
- une tête cloud modifiée entre la lecture et la promotion provoque un conflit ;
- la promotion est conditionnelle au point de commit, pas seulement au début du transfert ;
- les branches concurrentes/hors ligne sont préservées ;
- l'idempotence permet de reprendre une opération après perte de réponse ;
- aucune fusion générique des ressources de campagne n'est présumée sûre ;
- une restauration crée une nouvelle révision et ne réécrit pas l'historique.

**Conclusion :** pas de contradiction bloquante détectée entre les contrats actuellement relus. Le protocole est suffisamment cohérent pour rester la base documentaire indépendante du fournisseur. La clôture P2.08 est néanmoins prématurée : les décisions de mécanisme physique, les politiques d'exploitation et la revue croisée avec les contrats dépendants restent à terminer.

## 2. Matrice de cohérence

| Sujet | Protocole cloud sync | Contrats client/services | Modèle compte/profil | Persistance | Verdict |
|---|---|---|---|---|---|
| Propriété et autorisation | Session vérifiée + profil/ligne | Session et profil autorisés | Compte/profil isolés | Autorisation avant import/promotion | Cohérent |
| Révision parente | `base_revision_id` obligatoire | Parent comparé à la tête | Parent et tête cloud | Candidate issue d'une base connue | Cohérent |
| Candidate non promue | `STAGED` distinct de `PROMOTED` | Transfert/vérification/acceptation séparés | Upload non valide par simple réception | Candidate avant restauration | Cohérent |
| Concurrence | Comparaison atomique à la promotion | Conflit si tête modifiée | Pas de dernière écriture gagnante | Branches préservées | Cohérent |
| Idempotence | `operation_id` + empreinte canonique | Même ID pour reprise | Révision et opération traçables | Reprise sans double mutation | Cohérent |
| Bail/fencing | Optionnel, ne remplace pas CAS/parent | Bail éventuel, politique à définir | Bail ou coordination comme candidat | Aucun choix physique | Cohérent |
| Hors ligne | Branche locale comparée à la reconnexion | Reconnexion et conflit | Progression locale possible | Export local explicitement non synchronisé | Cohérent |
| Restauration/import | Flux nouveau et traçable | Nouvelle tête issue de restauration | Profil cible vérifié | Candidate, confirmation, nouvelle révision | Cohérent |
| Fusion | Aucune fusion générique | Stratégie explicite, non aveugle | Pas de fusion des ressources couplées | Fusion spécialisée seulement après conception | Cohérent |
| Réponse perdue | Statut consulté par le même ID | Même ID pour reprise | État cloud autoritaire | Opération durable consultable | Cohérent |

## 3. Précisions à conserver dans les futurs contrats

### 3.1 La promotion conditionnelle doit être une opération atomique métier

Le document de protocole exige que la comparaison de la tête, la promotion de la candidate et l'enregistrement du résultat idempotent appartiennent à la même unité logique durable. Cette exigence ne signifie pas qu'une technologie transactionnelle est déjà choisie.

Si le fournisseur ne peut pas garantir cette unité en une transaction, une conception alternative (par exemple un protocole durable de coordination) devra démontrer qu'aucun état intermédiaire ne peut être pris pour une promotion réussie.

### 3.2 Bail et comparaison optimiste sont deux stratégies d'expérience, pas deux autorités concurrentes

La comparaison parent/tête et la promotion conditionnelle restent obligatoires avec ou sans bail. Un bail ne donne jamais le droit d'écraser une tête plus récente. Si un fencing token est utilisé, il doit être contrôlé au point de chaque effet durable protégé, pas uniquement à l'acquisition du bail.

### 3.3 Horodatages clients non autoritaires

Les dates du téléphone peuvent être affichées comme indices et servir au diagnostic, mais elles ne prouvent ni l'ordre des révisions ni l'expiration d'un droit. Les choix d'autorité utilisent les révisions et les décisions du service.

### 3.4 Réponse perdue et opération durable

Le statut d'une opération doit rester consultable assez longtemps pour qu'une reprise après interruption puisse distinguer « non reçue », « candidate reçue », « promue », « conflit » et « rejetée ». La durée de conservation de ces statuts est encore ouverte et doit être coordonnée avec la rétention des candidates et révisions.

## 4. Écarts et questions ouvertes — non bloquants pour la cohérence logique, bloquants pour la clôture

| ID | Question | Pourquoi elle compte | À résoudre quand |
|---|---|---|---|
| SYNC-OPEN-01 | Quelle durée de conservation pour les opérations idempotentes et leurs statuts ? | Une reprise tardive ne doit pas recréer une mutation parce que son statut a été purgé trop tôt. | P2.05/P4 |
| SYNC-OPEN-02 | Quelle politique de nettoyage des candidates orphelines, uploads partiels et branches abandonnées ? | Éviter stockage infini sans supprimer une branche encore récupérable. | P2.05/P4 |
| SYNC-OPEN-03 | Comment garantir l'atomicité tête cloud + statut d'opération si le stockage choisi ne fournit pas une transaction commune ? | Éviter une tête promue mais non consultable, ou une réponse « promue » sans tête durable. | P4/P5 |
| SYNC-OPEN-04 | Quelle granularité d'intégrité pour transfert segmenté (empreinte globale, blocs, manifeste) ? | Détecter corruption/reprise partielle sans accepter un assemblage incohérent. | P2.15/P4 |
| SYNC-OPEN-05 | Comment une migration de schéma s'intègre-t-elle à la branche et à l'idempotence ? | La migration ne doit pas changer le sens d'une même opération rejouée. | P2.04/P2.05/P4 |
| SYNC-OPEN-06 | Quelle UX permet au joueur de choisir entre tête cloud et branche locale sans confondre date et autorité ? | Les règles de récupération doivent être compréhensibles et éviter la perte volontaire involontaire. | P1.15/P2.11, après données de scénario si nécessaires |
| SYNC-OPEN-07 | Quelle durée de rétention et quel quota pour les révisions récupérables ? | Impact coût, récupération et obligations de suppression. | Arbitrage propriétaire/P4 |
| SYNC-OPEN-08 | Quel niveau de disponibilité hors ligne et quel message avant changement d'appareil ? | Une progression locale non synchronisée ne sera pas automatiquement disponible sur l'autre appareil. | P1/P2, puis P4 |
| SYNC-OPEN-09 | Quelles opérations doivent être bloquées pendant restauration, migration ou transaction sensible ? | Éviter un état de campagne partiellement muté. | P2.05/P2.09/P2.10 |

Ces points ne justifient pas d'inventer maintenant un fournisseur, un délai, un quota ou une interface. Ils doivent rester visibles dans les registres.

## 5. Vérifications futures à rattacher à P5

Les cas SYNC-01 à SYNC-12 de `CLOUD_SYNC_CONFLICT_RESOLUTION_PROTOCOL.md` restent la base minimale. Lorsqu'une pile est choisie et qu'un GO pratique est donné, les preuves devront couvrir au minimum :
- deux appareils écrivant depuis la même révision parente ;
- coupure avant transfert complet, après staging et après commit ;
- répétition du même `operation_id` avec empreinte identique puis différente ;
- révocation avant et pendant la promotion ;
- candidate corrompue, migration échouée et format incompatible ;
- reprise hors ligne sur une tête cloud plus récente ;
- récupération d'une branche locale et d'une révision cloud sans fusion silencieuse ;
- absence de fuite ou d'accès inter-profil.

Aucun de ces scénarios n'a été exécuté dans le cadre de cette revue.

## 6. Actions documentaires effectuées et suite

- Les références et cas SYNC-01 à SYNC-12 sont déjà raccordés à NET/SAVE dans `REQUIREMENTS_CONTRACTS_PERSISTENCE_TRACEABILITY.md` §12.
- La présente revue formalise la cohérence inter-documents et les questions restantes.
- La prochaine action P2 est de vérifier que le modèle de domaines attribue sans ambiguïté la propriété de la tête de sauvegarde, du stockage des candidates et du statut idempotent, puis de raccorder ces responsabilités au modèle de menaces.
- P2.08 ne doit pas être clôturée tant que cette revue des frontières, les politiques de rétention et les décisions de stockage/transaction ne sont pas suffisamment documentées.

## 7. Sources examinées

- `CLOUD_SYNC_CONFLICT_RESOLUTION_PROTOCOL.md` §§1–14
- `CLIENT_SERVICE_CONTRACTS.md` §§5.2, 6, 15.3–15.4, 26
- `ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md` §§5–6, 14–16
- `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` §§4–9, 14–16
- `REQUIREMENTS_CONTRACTS_PERSISTENCE_TRACEABILITY.md` §§9–12


## 8. Vérification complémentaire des propriétaires de données

Après la première revue, la matrice `DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md` §§8–9 a été relue pour vérifier l'attribution des responsabilités signalée comme prochaine action.

La séparation est explicite et cohérente :
- **Identité/Compte** fournit le contexte authentifié et gère sessions, installations et révocation ; il ne décide pas seul de l'appartenance métier à un profil.
- **Profils** vérifie la relation compte-profil, le statut, le quota et les droits de cycle de vie.
- **Campagne/Profil** est propriétaire du sens métier et de la cohérence des mutations de campagne.
- **Synchronisation/Sauvegarde** vérifie la lignée, le parent, les versions, l'intégrité et l'idempotence, puis orchestre la promotion de la révision ; il ne devient pas propriétaire du contenu narratif ou des ressources métier.

Le flux « envoyer une sauvegarde candidate » et le flux « restaurer/importer » distinguent bien la vérification de propriété par Profils, la validation métier par Campagne/Profil et la promotion de révision par Synchronisation.

**Point restant :** si la validation métier et la promotion technique sont hébergées dans des domaines/services distincts, il faudra définir leur coordination durable. Il ne faut pas annoncer une promotion réussie si la validation métier n'a pas été acceptée, ni créer un état où la campagne est validée mais la tête de sauvegarde n'est pas cohérente. La transaction commune, saga idempotente ou autre protocole dépendra du choix de stockage et de topologie ; aucune solution physique n'est sélectionnée.

Cette vérification confirme l'attribution logique des responsabilités, mais ne clôt ni P2.03 ni P2.08.


## 9. Addendum — précision de promotion harmonisée

Une relecture ciblée effectuée après la publication de cette revue a détecté que la garantie de comparaison atomique au point de promotion était explicite dans le protocole cloud et dans le verdict de cette revue, mais pas formulée avec la même précision dans les étapes du modèle général de persistance `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` §4.2. Le modèle pouvait donc être lu comme ne faisant qu'une comparaison avant le stockage de la candidate.

Cette ambiguïté documentaire a été corrigée dans §4.2 : une comparaison atomique de `base_revision_id` avec la tête cloud courante est désormais obligatoire au point de promotion, même si un précontrôle a déjà eu lieu. En cas de différence, la tête ne bouge pas et la candidate reste récupérable comme branche conflictuelle.

La matrice `REQUIREMENTS_CONTRACTS_PERSISTENCE_TRACEABILITY.md` §12.3 consigne l'écart, la règle harmonisée et les preuves futures. Le verdict de cohérence logique reste valable **après cette correction**, mais l'historique est conservé : la première formulation du modèle de persistance était insuffisamment explicite et a été renforcée.

Cette correction ne résout pas les questions physiques déjà ouvertes (atomicité stockage + statut idempotent, rétention, nettoyage des candidates, intégrité segmentée, migrations et UX). P2.08 reste ouverte ; aucun test pratique n'a été exécuté.


## 10. Revue complémentaire — course suppression, sync, restauration et migration

La revue précédente vérifiait principalement les courses entre uploads, parenté, concurrence, reprise et conflits. La lecture croisée des contrats de suppression publiés depuis a permis d'identifier un besoin de précision supplémentaire : les documents attribuaient déjà les responsabilités et interdisaient les promotions après fencing, mais le protocole sync ne déroulait pas complètement les parcours de restauration, migration et retour hors ligne lorsqu'une suppression intervient en cours d'opération.

### 10.1 Résultat de l'analyse

| Cas | Couverture antérieure | Complément nécessaire | Verdict |
|---|---|---|---|
| Upload reçu, pas encore promu au fencing | Matrice suppression §5.1 et barrière sync §11 | Définir explicitement la course avec `STAGED` et le statut client | Précisé dans protocole §15 |
| Promotion commise avant fencing, accusé perdu | Idempotence sync et matrice suppression | Relier la révision commitée à l'inventaire de suppression et imposer la consultation du même ID | Précisé §15.1–15.2 |
| Restauration historique pendant/après fencing | Restauration nouvelle révision déjà établie ; fencing déjà requis | Distinguer restauration normale d'une éventuelle récupération post-suppression | Précisé §15.3 |
| Migration préparée puis fencing | Source préservée et candidate distincte | Lier explicitement candidate, versions, cible et état de suppression au commit | Précisé §15.4 |
| Appareil hors ligne revient après suppression | Limite de copie locale déjà connue | Ordonner réauthentification, statut d'opération, état profil, puis reprise éventuelle | Précisé §15.5 et client/services §28 |
| Restauration d'infrastructure | Responsabilité Exploitation identifiée | Interdire la réouverture des écritures avant réconciliation des suppressions | Précisé §15.6 |
| Événement/outbox retardé | Anti-résurrection et propriétaire de domaine déjà identifiés | Cas explicite de rejet après fencing | Précisé §15.6 et DEL-SYNC-09 |

### 10.2 Règle d'ordre à préserver

Le fencing et la promotion doivent avoir un ordre durable non ambigu, sans choisir ici le mécanisme :
- commit de promotion avant fencing : résultat historique conservé et inclus dans la suppression ;
- fencing avant commit : promotion refusée, même pour une candidate déjà reçue ou staged ;
- résultat inconnu après coupure : consultation du même identifiant, jamais une nouvelle mutation de substitution.

Une sauvegarde restaurée, une migration ou une copie locale ne peut pas faire reculer le cycle de vie du profil. Une éventuelle récupération post-suppression est une opération distincte qui nécessite une politique approuvée.

### 10.3 Vérifications futures ajoutées

Le protocole §15.8 ajoute DEL-SYNC-01 à DEL-SYNC-10 ; le contrat client/services §28 ajoute DEL-CLIENT-01 à DEL-CLIENT-05. Ces cas complètent SYNC-01 à SYNC-12 et DEL-API/ID-DEL. Aucun cas n'a été exécuté.

### 10.4 Conclusion mise à jour

Aucune contradiction de règle approuvée n'a été découverte. En revanche, le parcours de coordination suppression ↔ synchronisation/restauration/migration était insuffisamment explicite pour être considéré comme complet ; cette lacune documentaire est maintenant raccordée dans le protocole sync, le modèle général de persistance et le contrat client/services.

P2.08 reste ouverte : l'ordre physique fencing/commit, l'atomicité tête/statut, les durées des preuves idempotentes, la rétention des candidates, la restauration d'infrastructure, les migrations et les choix P4 doivent encore être arbitrés et conçus. Aucun test, POC ou validation pratique n'a été réalisé.


## 11. Revue complémentaire — export externe, import et récupération post-suppression

La revue des sections 14.3–14.11 du modèle de persistance confirme que le parcours SAVE-04 existait déjà. Le besoin n'était donc pas de créer un second système d'import/export, mais de renforcer les garanties qui n'étaient pas assez explicites autour de la provenance, des fichiers externes et des réimportations après suppression.

### 11.1 Constats

| Sujet | Couverture existante | Précision ajoutée | Verdict |
|---|---|---|---|
| Manifeste et provenance | Format/version, IDs opaques, révision, date, versions et empreintes en §14.3 | Identifiant d'export unique et état cloud confirmé/non synchronisé explicitement distingués ; provenance non assimilée à une preuve | Renforcé §14.9–14.10 |
| Révocation d'un export téléchargé | Limite des copies hors ligne dans les sections suppression | Impossibilité de garantir effacement/révocation distante ; aucune expiration automatique présumée | Renforcé §14.9 |
| Import après suppression/fencing | Interverrouillage déjà décrit en §19 et protocole sync §15 | Source supprimée jamais réactivée par un fichier ; cible active et autorisation revérifiées au point de promotion | Renforcé §14.9–14.10 |
| Import hors ligne | Export local non synchronisé déjà signalé | Import hors ligne limité à une candidate locale non confirmée, sans promotion cloud avant réauthentification et contrôle de l'état | Renforcé §14.9 |
| Rejeu et contenu modifié | Idempotence générale et validation métier déjà présentes | Empreinte canonique liée à la cible, même clé/charge différente refusée, validation sémantique détaillée | Renforcé §14.10 |
| Mauvaise cible et duplication | Import inter-profil refusé par défaut, duplication laissée ouverte | Duplication maintenue comme flux séparé et non approuvé, nouvelle lignée si elle est autorisée | Confirmé §14.10 |
| Migration et conflit | Candidate séparée, source préservée, comparaison de tête | Liaison explicite versions/source/cible, validation métier avant promotion et conservation de la dernière révision valide | Renforcé §14.10 |

### 11.2 Scénarios et traçabilité

Le modèle de persistance §14.11 ajoute SAVE-IMPORT-01 à 10. Le contrat client/services §29 définit les opérations d'export local/cloud, d'aperçu, de soumission, de confirmation et de consultation du statut ; il ajoute SAVE-CLIENT-IMPORT-01 à 07. Le modèle de menaces ajoute TH-SAV-10 à 12 et SEC-ID-18/19 ; la matrice de traçabilité §14.4 relie ces cas à SAVE-04, SAVE-10, SAVE-12 et aux propriétaires de domaines.

### 11.3 Verdict

Aucune contradiction avec les invariants existants n'a été trouvée. Le parcours d'import/export était déjà défini dans SAVE-04 ; les lacunes concernaient surtout les limites de révocation des copies externes, la provenance non-authentifiante, le statut du profil source/cible après suppression, le mode hors ligne et la liaison explicite anti-rejeu/validation sémantique. Ces précisions sont maintenant documentées dans le contrat source et raccordées aux menaces et exigences.

**P2.08 reste ouverte.** Restent à arbitrer : format et intégrité définitifs, chiffrement et gestion des clés, expiration éventuelle, rétention, duplication inter-profil, durée des statuts idempotents, coordination physique validation métier/promotion et procédure distincte de récupération post-suppression. Aucun test, POC, benchmark ou validation pratique n'a été réalisé.


## 12. Revue complémentaire — périmètre de confidentialité des exports

La section 14.12 du modèle de persistance et la section 29.6 du contrat client/services établissent désormais le principe de liste blanche : seuls les éléments du profil ciblé nécessaires à la reprise de campagne sont admissibles ; secrets, données de profils frères, journaux internes non nécessaires, états temporaires non justifiés et preuves d'autorisation sont exclus. Les droits et l'identité sont reconstruits à partir de la session et des domaines faisant autorité.

**Distinction importante :** le principe de liste blanche et ses exclusions sont définis au niveau contractuel, mais l'inventaire exhaustif des champs exportables n'est pas encore écrit. Chaque domaine reste propriétaire de la sélection de ses champs ; le format, les contrôles automatisés et leur preuve restent ouverts. Il n'y a donc pas de contradiction entre la règle de liste blanche publiée et le travail restant sur son contenu détaillé.

La référence du contrat client/services §29 est corrigée pour inclure §§14.1–14.12. La traçabilité §14.5 inclut les garanties d'export ; SAVE-IMPORT-11/12, SAVE-CLIENT-IMPORT-08, TH-SAV-13/14 et SEC-ID-20 restent des critères documentaires non exécutés.

**Verdict :** incohérence de référence et ambiguïté de formulation corrigées ; aucun contrôle pratique ni validation d'implémentation. P2.08 reste ouverte.


## 13. Revue complémentaire — sémantique du résultat inconnu et reprise idempotente

La relecture du contrat a identifié une ambiguïté de sûreté : UNKNOWN_OPERATION était défini comme absence de statut trouvé, mais les documents ne disaient pas explicitement que cette observation ne prouve pas l'absence d'effet. Le contrat général indiquait qu'un timeout ne vaut pas échec et recommandait la consultation du même identifiant, sans distinguer l'indisponibilité de la source, l'expiration d'une preuve et la non-acceptation positivement démontrée.

### 13.1 Correction documentaire

Le protocole §16 et le contrat client/services §30 distinguent désormais :
- NOT_ACCEPTED : preuve positive que l'opération n'a jamais été acceptée et qu'aucun effet n'a pu être commis ;
- UNKNOWN_OPERATION : issue inconnue, sans inférence de succès ou d'échec ;
- STATUS_UNAVAILABLE : source de statut inaccessible, sans information sur l'opération.

Le client conserve la même intention, clé et empreinte. Il n'émet pas une nouvelle clé ou mutation de remplacement. Le rejeu automatique n'est permis que si la garantie de déduplication est encore valable ; si sa durée est expirée ou inconnue, il faut une récupération contrôlée. Une nouvelle intention ne peut pas réutiliser une clé liée à une autre empreinte.

### 13.2 Nouveaux critères documentaires

SYNC-13 à SYNC-17 couvrent le timeout avec statut inconnu, l'indisponibilité de consultation, l'expiration de la preuve idempotente, la preuve positive de non-acceptation et la réutilisation d'une clé avec une cible/empreinte différente. Ils complètent SYNC-01 à SYNC-12 sans remplacer les scénarios existants.

### 13.3 Limites et verdict

Cette clarification renforce la sûreté logique de la reprise sans résoudre la durée de conservation, la disponibilité de consultation après restauration d'infrastructure ni le support physique des preuves idempotentes. Ces points restent ouverts via DEC-46/47 et SYNC-OPEN-01/03. Aucun délai, fournisseur, transport ou mécanisme transactionnel n'est choisi. Aucun test, POC ou validation pratique n'a été réalisé. **P2.08 reste ouverte.**


## 14. Revue complémentaire — cohérence des flux d'événements et des curseurs

La revue a confirmé que le protocole et le contrat général toléraient déjà les doublons, le désordre et les trous de séquence, et exigeaient un état autoritaire. Deux garanties de reprise restaient toutefois implicites : la frontière exacte entre un instantané et le flux qui continue d'émettre, et la relation durable entre l'état local appliqué et le curseur avancé.

Le protocole §17, le contrat client/services §31 et le modèle de persistance §7.2 précisent maintenant :
- le curseur est lié à un flux, un contexte profil/session, une époque et une séquence contiguë ; un numéro isolé n'est pas portable ;
- un événement en avance ne fait pas sauter le trou ; les doublons ne produisent pas de double effet ;
- l'état local doit être récupérable avant l'avancement du curseur ; le rejeu après crash reste idempotent ;
- l'instantané est associé à un checkpoint explicite de son flux, puis seuls les événements postérieurs sont rejoués ;
- si le curseur/l'historique est invalide ou incomplet, le client reprend par un nouvel instantané cohérent ;
- une notification ne confirme jamais à elle seule une sauvegarde, un échange, un résultat de combat ou une suppression.

SYNC-18 à SYNC-24 ajoutent les cas de conformité documentaires correspondants. Aucun transport, format, stockage, délai de rétention ou mécanisme de checkpoint physique n'est choisi. **P2.08 reste ouverte ; aucun test/POC n'a été exécuté.**


## 15. Revue complémentaire — restauration des branches et tête courante

La revue des règles existantes a confirmé la préservation des branches conflictuelles et l'interdiction de fusion générique. Un risque résiduel subsistait dans l'expression « restaurer la branche locale comme nouvelle révision » : sans préciser le parent au moment du commit, une implémentation pourrait réactiver une ancienne révision ou écraser une progression arrivée pendant le choix du joueur.

Le protocole §18, le modèle de persistance §4.5 et le contrat client/services §32 précisent désormais que toute restauration est une **nouvelle candidate enfant de la tête cloud courante**, avec source immuable et provenance explicite. La tête est revalidée atomiquement au commit. Si elle a changé depuis la présentation du choix, la résolution échoue sans déplacement de tête et nécessite une nouvelle décision du joueur. La résolution possède sa propre identité/empreinte idempotente et respecte le fencing de suppression.

SYNC-25 à SYNC-29 couvrent la restauration d'une branche ancienne, la course avec une nouvelle tête, la réponse perdue, la réutilisation d'identifiant avec empreinte différente et le fencing concurrent. P2.08 reste ouverte : atomicité physique, politique de rétention, arbitrage UX et validation pratique restent à faire. Aucun test/POC n'a été exécuté.

## 16. Revue complémentaire — compatibilité interversions et migrations

**Documents relus :** protocole cloud sync §§3–5, 9, 15, 18–19 ; persistance §§4.4–4.5, 14.10, 19–20 ; contrat client/services §§10, 29–33 ; modèle compte/profil/sauvegarde §§5 et 5.3 ; catalogue métier §9.1 ; exigences SAVE-04, SAVE-12 et SAVE-15/16.

### 16.1 Constat

Les documents antérieurs exigeaient déjà des versions de schéma/contenu/client, des migrations non destructives et la préservation de la source. La revue a identifié une lacune de précision : ils ne distinguaient pas suffisamment les dimensions de version, les versions de règles, les dépendances de contenu et les capacités effectives d'un client ancien après migration cloud. Le traitement des champs/références inconnus et les migrations partielles/concurrentes n'étaient pas raccordés à une exigence dédiée.

### 16.2 Cohérence après complément

| Sujet | Règle documentaire consolidée | Référence |
|---|---|---|
| Dimensions de version | Schéma/format, contenu/dépendances, règles et build/capacités client évalués séparément | Protocole §19.1 ; contrat §33.1 |
| Compatibilité | Matrice explicite de prise en charge, pas comparaison naïve des numéros | Protocole §19.2 ; contrat §33.2 |
| Champs/références inconnus | Préservation opaque si garantie démontrée ; sinon mutation bloquée, jamais de suppression/default silencieux | Protocole §19.3 ; persistance §20 ; contrat §33.3 |
| Migration partielle | Candidate isolée, source et tête préservées, reprise idempotente et validation métier | Protocole §19.4 ; contrat §33.4 |
| Ancien appareil reconnecté | Vérification de la tête et des capacités avant toute écriture ; mise à niveau ou lecture seule sûre | Protocole §19.5 ; contrat §33.4 |
| Migrations concurrentes | Revalidation conditionnelle de la tête ; candidate perdante conservée en conflit | SYNC-35 ; SAVE-CLIENT-VERSION-05 |
| Downgrade/correction | Aucun recul de tête ; correction par nouvelle révision traçable | SYNC-38 ; persistance §20 |

### 16.3 Scénarios et limites

SYNC-30 à SYNC-38 couvrent les versions hétérogènes, contenus absents, champs inconnus, chaînes incomplètes, migrations interrompues/concurrentes et correction post-migration. SAVE-CLIENT-VERSION-01 à 06 relient ces règles au contrat observable du client.

La lacune documentaire ciblée est maintenant couverte au niveau logique. Restent ouvertes : matrice exacte des versions supportées, politique de compatibilité ascendante/descendante, durée de support des clients, conservation opaque effective, outillage/chaînes de migration, rétention des sources, atomicité et stratégie d'exploitation. Ces choix relèvent de DEC-48 et de P4 ; aucun n'est approuvé par cette revue.

**Conclusion :** aucune contradiction bloquante détectée dans le périmètre documentaire révisé. P2.08 reste ouverte : cette clarification ne clôt pas les décisions de stockage/transaction/rétention, les dépendances restantes ni les preuves pratiques. Aucun test, POC, benchmark ou migration réelle n'a été effectué.

## 17. Revue complémentaire — cohérence des effets durables inter-domaines

### 17.1 Documents et périmètre examinés

Relecture croisée de la persistance §§4–7, 15–21, des contrats client/services §§3–4, 15, 27–34, de la matrice de frontières §§8–10, du contrat d'échange §§4–14 et du contrat Battle Authority §§6, 12–13.

### 17.2 Constat précis

Les contrats spécialisés étaient déjà plus avancés que le modèle général :
- l'échange définit réservation, double confirmation, tout-ou-rien des deux transferts, identifiant stable, reprise et cas d'échec partiel ;
- Battle Authority définit résultat scellé, fencing, outbox/rejeu, attestation et commit idempotent des récompenses ;
- la matrice de frontières nomme l'initiateur, les propriétaires des effets et la coordination attendue.

Le manque résiduel concernait le contrat commun observable pour une opération multi-domaines : les étapes préparées versus les effets engagés, la preuve nécessaire avant un statut global COMMITTED, le traitement d'une panne après un effet durable mais avant le statut global, la publication d'événements après commit et les limites d'une compensation. Les contrats de haut niveau mentionnaient transaction/saga/outbox sans un cycle générique suffisamment explicite pour ces cas.

### 17.3 Complément et alignement

La persistance §21 et le contrat client/services §34 définissent maintenant une enveloppe commune d'opération, les responsabilités par effet, les statuts observables, la reprise avec la même identité/empreinte, la preuve de durabilité avant notification, la déduplication durable des consommateurs et l'interdiction de présenter une compensation non définie comme rollback.

Le protocole cloud sync §20 ajoute SYNC-39 à SYNC-45 :
- panne après une étape durable avant statut global ;
- résultats divergents ou service indisponible ;
- notification prématurée ;
- doublon outbox/consommateur redémarré ;
- effet irréversible sans compensation sûre ;
- mutation locale valide non encore synchronisée ;
- fencing entre étapes.

Ces règles ne remplacent pas TRADE-01 à 14 ni les clauses BA ; elles les raccordent au contrat transversal. Aucun mécanisme de stockage, coordinateur physique, saga, broker, délai ou compensation produit n'est choisi.

### 17.4 Limites et verdict

La lacune documentaire transversale est couverte au niveau des garanties attendues. Restent ouverts : transaction physique commune ou coordination durable, stockage des statuts/étapes, mécanisme outbox/inbox, preuve de commit, reprise après restauration d'infrastructure, politique de compensation par effet, rétention des identifiants et preuves, et topologie des domaines.

P2.08 reste ouverte. Aucun test, POC, benchmark, intégration ou validation pratique n'a été réalisé. Le complément ne clôt pas P2.03/P2.09/P2.10 et ne sélectionne aucune technologie.


## 18. Revue complémentaire — restauration d'infrastructure et reprise cohérente

### 18.1 Périmètre réexaminé

Revue du protocole cloud sync, du cycle de vie de persistance, du contrat client/services, du brief DEC-47, du contrat de suppression, du contrat Trade et du contrat Battle Authority. La revue porte sur le risque de divergence lorsqu'un snapshot d'infrastructure est restauré à un point antérieur aux effets métier, événements ou consommations intervenus depuis.

### 18.2 Gap documentaire constaté

Les versions précédentes couvraient déjà :
- l'idempotence des opérations et la reprise après réponse perdue ;
- la distinction entre étapes préparées et effets commis ;
- la publication d'événements après durabilité et la déduplication des consommateurs ;
- le fencing suppression/révocation ;
- la restauration d'une branche de campagne sans recul de tête ;
- les contrats spécialisés d'échange et de combat.

Elles ne décrivaient toutefois pas suffisamment la restauration temporelle d'un ou plusieurs stockages alors que des effets externes au snapshot avaient déjà été appliqués. En particulier, un statut d'opération, une inbox/outbox ou un curseur restauré en arrière ne prouve ni l'absence ni l'annulation de l'effet métier. Les snapshots inter-domaines peuvent également être incohérents lorsqu'ils proviennent de points temporels ou shards distincts.

### 18.3 Complément publié dans les contrats

Le protocole §21, la persistance §22 et le contrat client/services §35 définissent maintenant :
- l'isolement avant réouverture des écritures ;
- la réconciliation des identités/empreintes et preuves par domaine propriétaire ;
- la reconstruction du statut global sans double application ;
- la distinction entre absence prouvée, effet commis, état partiel et état indéterminé ;
- le contrôle des outbox/inbox, événements redélivrés, séquences, checkpoints et curseurs ;
- la prudence en restauration partielle et snapshots incohérents ;
- la persistance des fences après snapshot et la non-résurrection ;
- le respect des frontières Trade, Battle Authority et restauration de branche.

SYNC-46 à SYNC-56 étendent les cas documentaires. Ils sont reliés à SAVE-18 et à la traçabilité §14.13.

### 18.4 Limites et verdict

Le gap de contrat logique est couvert au niveau documentaire sous réserve de preuves indépendantes fournies par les domaines propriétaires. Cela ne démontre pas que l'architecture future disposera de telles preuves ni qu'une restauration physique pourra les reconstituer.

DEC-47 reste ouverte : registre séparé, journal durable ou isolement manuel ne sont pas départagés. Aucun choix de backup/PITR, RPO/RTO, réplication, snapshot coordonné, génération globale, format, ordre de reprise, technologie ou rétention n'est fait. Les contrats Trade et Battle Authority ne sont pas remplacés ni modifiés par le contrat transversal.

P2.08 reste ouverte. Aucun test, POC, benchmark, intégration ou validation pratique n'a été réalisé.

## 19. Revue complémentaire — autorité et recevabilité des preuves post-restore

### 19.1 Gap constaté
Le protocole §21 définissait la réconciliation avec les domaines propriétaires, mais précisait insuffisamment le contenu minimal d'une attestation, la distinction effet métier/livraison d'événement et la conclusion pour une opération multi-domaines. Le coordinateur pouvait être interprété à tort comme autorité de vérité.

### 19.2 Contrat documentaire ajouté
Le protocole §22 définit identité/empreinte/effet, autorité productrice, état attesté, ordre local, intégrité/provenance, complétude, contexte de restauration et validité au point de décision. La matrice sépare campagne, collection de profil, trade, Battle Authority/récompenses, suppression/fencing, consommation d'événement et données métier.

Un trade global requiert l'attestation de la transaction et des deux mutations de collection. Pour un combat, le résultat tactique scellé par Battle Authority et l'application durable des conséquences par le domaine profil sont deux preuves distinctes. Un accusé de transport n'atteste jamais l'effet métier.

Les états CONFIRMED_COMMITTED, CONFIRMED_NOT_APPLIED, PARTIAL, INDETERMINATE et CONTRADICTORY sont ajoutés ; SYNC-57 à SYNC-64 couvrent les erreurs d'autorité, d'identité, de complétude, de fraîcheur et les contradictions. Persistance §23, contrat client/services §36, traçabilité §14.14 et SAVE-19 raccordent ces règles.

### 19.3 Limites et verdict
Le contrat logique est plus précis, mais la capacité réelle à émettre, conserver et vérifier ces preuves n'est pas démontrée. DEC-47 doit arbitrer l'autorité de réconciliation et le critère de réouverture ; les contrats propriétaires Trade, Battle, profil et suppression restent nécessaires. Aucune signature, clé, horloge, journal, quorum, stockage ou technologie n'est choisi.

P2.08 reste ouverte. Aucun test, POC, benchmark, intégration ou validation pratique n'a été réalisé.
