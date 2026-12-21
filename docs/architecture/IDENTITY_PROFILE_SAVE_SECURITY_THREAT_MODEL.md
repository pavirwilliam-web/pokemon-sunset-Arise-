# Modèle de menaces — identité, profils et sauvegardes

**Projet :** Pokémon Sunset Arise  
**Statut :** analyse documentaire proposée — non approuvée définitivement, non implémentée et non testée.  
**Portée :** compte, sessions d'authentification, installations, profils, accès aux campagnes et synchronisation des sauvegardes Web/Android.  
**Hors périmètre :** modèle de menaces Battle Authority déjà séparé ; sécurité du réseau local Android Wi-Fi/Bluetooth, à traiter dans un dossier distinct.

## 1. Objectif et règles de lecture

Ce document identifie les abus susceptibles de compromettre l'identité d'un compte, l'isolation des trois profils, la confidentialité des campagnes ou l'intégrité des sauvegardes.

- Une menace identifiée n'est pas la preuve qu'une vulnérabilité existe.
- Un contrôle formulé est une exigence de conception, pas une mesure déjà implémentée.
- Une empreinte de fichier prouve au mieux l'intégrité par rapport à une valeur attendue ; elle ne prouve pas que les données de jeu sont légitimes.
- Les composants et fournisseurs restent logiques ou candidats. Aucun protocole, fournisseur d'identité, stockage ou mécanisme cryptographique définitif n'est choisi ici.
- Toute vérification pratique exige un GO spécifique du propriétaire.

## 2. Actifs à protéger

| Actif | Propriété logique | Impact d'une compromission |
|---|---|---|
| Identité du compte et méthodes de connexion | Compte/Identité | Prise de contrôle du compte et des profils associés |
| Sessions et mécanismes de renouvellement | Compte/Identité | Usurpation persistante ou accès après révocation |
| Association des installations | Compte/Identité | Appareil non autorisé conservant un accès |
| Métadonnées des profils | Profils | Lecture, création, renommage ou suppression non autorisés |
| Identifiants et lignées de campagne | Profil | Confusion entre profils ou transfert de progression |
| Sauvegardes locales et cloud | Profil/Synchronisation | Perte, corruption, rollback ou écrasement |
| Pokémon, inventaire, monnaie et progression | Profil | Duplication, vol ou altération des ressources |
| Historique de révisions et opérations | Synchronisation | Rejeu, falsification ou impossibilité de reprise fiable |
| Données sociales de présence | Session/Présence | Divulgation d'informations privées ou corrélation abusive |

## 3. Acteurs et frontières de confiance

- **Client Web / Android :** environnement contrôlé par l'utilisateur ; ses champs, horloges, caches et déclarations ne sont pas une autorité.
- **Compte/Identité :** valide l'identité, la session, la révocation et les associations d'installations.
- **Domaine Profils :** contrôle l'appartenance, le quota, les droits et le cycle de vie des profils.
- **Domaine Synchronisation/Sauvegarde :** valide les révisions, leur parenté, leur intégrité, leur compatibilité et leur promotion.
- **Services sociaux :** ne reçoivent que les attributs publics explicitement autorisés.
- **Opérateurs et chaîne de livraison :** accès privilégié à encadrer, journaliser et limiter.
- **Réseau :** considéré comme non fiable ; un identifiant opaque ou un canal chiffré ne remplace pas l'autorisation métier.

## 4. Scénarios de menace

| ID | Scénario | Conséquence redoutée | Contrôle requis / preuve future |
|---|---|---|---|
| TH-IDP-01 | Vol ou réutilisation d'une preuve de session | Prise de contrôle d'une session | Sessions révocables, durée et renouvellement définis, protection contre rejeu ; vérifier qu'une preuve révoquée est refusée |
| TH-IDP-02 | Révocation d'une session ou installation non propagée | Appareil révoqué continuant d'accéder au compte | Révocation vérifiée côté autorité à chaque opération sensible ; vérifier les accès après révocation et reconnexion |
| TH-IDP-03 | Confusion entre compte, profil et installation | Accès à un profil non possédé | Autorisation par relation compte-profil et état d'installation, jamais par identifiant fourni seul ; tests croisés entre comptes |
| TH-IDP-04 | Énumération de comptes lors de connexion/récupération | Découverte d'identifiants ou d'existence de comptes | Réponses publiques uniformes, limitation de débit et procédure de récupération résistante à l'énumération |
| TH-IDP-05 | Liaison frauduleuse d'une identité externe ou d'un nouvel appareil | Ajout d'un moyen de connexion contrôlé par un tiers | Preuve récente et explicite du titulaire, notification et possibilité de révocation ; vérifier les parcours de liaison |
| TH-IDP-06 | Opération sensible acceptée depuis un client obsolète ou compromis | Contournement de règles ou de contrôles de sécurité | Version minimale/compatibilité et validation serveur des opérations ; vérifier refus des versions interdites |
| TH-PRO-01 | Accès direct à un profil en changeant son identifiant | Lecture ou modification d'une autre campagne | Contrôle d'appartenance à chaque lecture/écriture ; tests IDOR entre comptes et profils |
| TH-PRO-02 | Créations concurrentes contournant la limite de trois profils | Quatrième profil ou état incohérent | Quota appliqué atomiquement dans le domaine propriétaire ; test de concurrence après GO |
| TH-PRO-03 | Suppression ou renommage appliqué au mauvais profil | Perte ou corruption d'une autre campagne | Ciblage par identifiant immuable, confirmation explicite et vérification d'appartenance ; tests de séparation |
| TH-PRO-04 | Présence sociale ou notification contenant des données de campagne | Fuite de quêtes, équipe, inventaire ou progression | Liste blanche stricte des champs et projections distinctes ; inspection de réponses, événements, erreurs et notifications |
| TH-SAV-01 | Téléversement d'une sauvegarde pour le mauvais compte/profil | Substitution de campagne ou écrasement de données | Vérifier compte, profil, lignée et révision parente côté service ; tests de permutations d'identifiants |
| TH-SAV-02 | Rejeu d'une promotion de sauvegarde après réponse perdue | Double promotion ou effets répétés | Identifiant d'opération stable, statut durable et idempotence ; test de répétition après commit |
| TH-SAV-03 | Rollback vers une ancienne révision valide mais obsolète | Perte de progression ou réintroduction de ressources dépensées | Parenté et tête courante contrôlées ; restauration comme nouvelle révision, sans recul silencieux |
| TH-SAV-04 | Sauvegarde partielle/corrompue promue comme tête cloud | Perte de la dernière sauvegarde récupérable | Candidate séparée, validation complète et promotion atomique ; tests de coupure et corruption |
| TH-SAV-05 | Import d'une sauvegarde manipulée avec ressources illégitimes | Pokémon, monnaie, objets ou progression non légitimes | Validation métier des champs sensibles ; ne pas considérer le hash comme preuve de légitimité |
| TH-SAV-06 | Deux appareils écrivent à partir de la même révision | Écrasement concurrent ou duplication | Contrôle de parenté/concurrence et conflit explicite ; scénarios multi-appareils et hors ligne |
| TH-SAV-07 | Fuite de sauvegarde ou export vers un autre profil | Divulgation ou transplantation de campagne | Contrôle du profil cible, aperçu, séparation des lignées et absence de secrets dans l'export ; tests de mauvaise cible |
| TH-OPS-01 | Accès opérateur ou outil d'administration trop large | Lecture ou altération massive de données | Moindre privilège, séparation des environnements, accès temporaire et journal d'audit ; revue des rôles |
| TH-OPS-02 | Journaux, sauvegardes ou exports contiennent des secrets | Exposition secondaire de comptes et données privées | Classification, minimisation, masquage et rétention limitée ; inspection des journaux et artefacts |
| TH-OPS-03 | Compromission de la chaîne de build ou d'une dépendance | Client malveillant ou fuite de secrets | Provenance, dépendances contrôlées, secrets hors client et processus de publication vérifiable ; audit de chaîne |

## 5. Contrôles transversaux à conserver dans l'architecture

1. **Autorisation objet par objet :** vérifier compte, profil, installation, session et opération ; aucun identifiant n'est un droit.
2. **Autorité par domaine :** Compte possède l'identité ; Profils possède les relations et le quota ; Profil possède la campagne ; Synchronisation possède la promotion des révisions.
3. **Séparation des données :** présence sociale, notifications, diagnostics et sauvegardes ont des projections distinctes.
4. **Révocation effective :** une session ou installation révoquée ne doit pas conserver un droit par cache ou jeton non contrôlé.
5. **Idempotence et concurrence :** toute opération durable possède une clé stable, un statut consultable et une règle de conflit.
6. **Protection contre rollback :** la restauration crée une nouvelle révision et ne déplace pas silencieusement la tête vers le passé.
7. **Validation sémantique :** les ressources et conséquences de jeu sont validées par leur domaine métier, pas seulement par la structure ou le hash.
8. **Minimisation :** ne pas journaliser de secrets, jetons, sauvegardes intégrales ou données privées sans nécessité strictement justifiée.
9. **Compatibilité contrôlée :** versions de client, schéma, contenu et règles sont vérifiées avant écriture.
10. **Récupération :** préserver une dernière révision valide et définir les effets de chaque échec avant mise en production.

## 6. Vérifications futures proposées

| ID | Vérification | Critère de réussite | Prérequis |
|---|---|---|---|
| SEC-ID-01 | Matrice d'autorisation compte/profil/installation | Toute lecture/écriture croisée non autorisée est refusée | Contrats d'identité et profils approuvés |
| SEC-ID-02 | Révocation et renouvellement | Une preuve révoquée ne peut plus réaliser d'opération protégée | Politique de session décidée |
| SEC-ID-03 | Quota de trois profils sous concurrence | Aucun compte ne dépasse trois profils actifs | Stockage et transaction candidats sélectionnés |
| SEC-ID-04 | Isolation des profils et des campagnes | Aucune opération n'affecte un profil voisin ou d'un autre compte | Fixtures de profils approuvées |
| SEC-ID-05 | Révision, rejeu et rollback | Une répétition ne duplique pas l'effet ; une ancienne tête ne remplace pas la tête courante | Contrat de synchronisation et stockage candidats |
| SEC-ID-06 | Sauvegarde corrompue et interruption | La tête valide précédente reste récupérable | Format et pipeline de sauvegarde disponibles |
| SEC-ID-07 | Import/export et mauvaise cible | Import refusé ou isolé sans écrasement d'un autre profil | Parcours d'import approuvé |
| SEC-ID-08 | Fuites par présence, erreurs et journaux | Aucun champ privé ou secret n'apparaît dans les canaux inspectés | Classification et politique de journalisation définies |
| SEC-ID-09 | Compatibilité et contenu falsifié | Versions incompatibles et états métier invalides sont rejetés | Règles et versions épinglées |
| SEC-ID-10 | Revue des privilèges opérateur et de la chaîne de livraison | Accès et provenance sont justifiés, minimaux et traçables | Processus opérationnel défini |

## 7. Dépendances et questions non résolues

- Fournisseur et méthode d'authentification, récupération, liaison et authentification renforcée.
- Durée de session, renouvellement, révocation, détection d'abus et politique multi-appareils.
- Modèle exact des installations et appareils associés.
- Stockage et mécanisme transactionnel pour le quota de trois profils.
- Stratégie d'écriture simultanée, bail éventuel et fonctionnement hors ligne.
- Format, chiffrement, empreinte, rétention et export des sauvegardes.
- Politique de suppression de compte/profil et obligations applicables.
- Classification des journaux, accès opérateur, support et conservation.
- Sécurité du réseau local Android Wi-Fi/Bluetooth, hors de cette analyse.

## 8. Statut

**Documenté :** actifs, frontières de confiance, 20 scénarios de menace, contrôles conceptuels et 10 vérifications futures proposés.  
**À arbitrer :** mécanismes concrets, politiques de session, stockage, rétention, accès opérateur et exigences dépendant des appareils cibles.  
**Non réalisé :** aucun audit dynamique, test d'intrusion, fuzzing, test de concurrence, POC, code, intégration ou déploiement.  
**Autorisation :** ce document n'autorise aucune vérification pratique. Les SEC-ID-01 à SEC-ID-10 nécessitent un GO distinct du propriétaire. La sécurité Wi-Fi/Bluetooth local reste à analyser séparément.


## 9. Complément P2.09 — menaces spécifiques aux échanges Pokémon

Ce complément ajoute les menaces propres à une transaction d'échange à deux participants. Il s'appuie sur `POKEMON_TRADE_TRANSACTION_CONTRACT.md`. Il ne remplace pas les menaces générales d'identité, de profil, de session et de sauvegarde.

| ID | Menace | Effet redouté | Contrôle conceptuel requis |
|---|---|---|---|
| TH-TRA-01 | Falsification du profil ou du propriétaire d'un Pokémon | Vol ou transfert d'un Pokémon appartenant à un autre compte | Dériver l'acteur de la session vérifiée ; vérifier les deux relations profil-compte et la propriété métier côté service. |
| TH-TRA-02 | Double dépense / réservation concurrente | Un même Pokémon est engagé dans plusieurs échanges ou opérations incompatibles | Réservation exclusive liée à la transaction et revalidation au commit. |
| TH-TRA-03 | Modification des termes après consentement | Un joueur reçoit un Pokémon différent de celui qu'il a confirmé | Confirmation liée à `terms_version` ; toute modification invalide les confirmations précédentes. |
| TH-TRA-04 | Confirmation rejouée ou forgée | Commit sans consentement actuel des deux participants | Vérifier la session, l'acteur, la transaction et la version exacte des termes pour chaque confirmation. |
| TH-TRA-05 | Course expiration / annulation / commit | Réservation libérée puis transférée, ou échange partiel | Sérialiser les transitions terminales et le commit au même point d'autorité durable. |
| TH-TRA-06 | Coupure ou crash entre les deux transferts | Duplication, perte ou propriété asymétrique | Commit tout-ou-rien et récupération durable ; aucun état intermédiaire exposé comme réussi. |
| TH-TRA-07 | Rejeu de commande ou réponse perdue | Double transfert ou transaction fantôme | `operation_id` stable, empreinte canonique, statut durable consultable et résultat idempotent. |
| TH-TRA-08 | Révocation de session en cours d'échange | Un participant révoqué finalise une mutation protégée | Recontrôle de l'autorisation au point d'effet durable selon le contrat identité. |
| TH-TRA-09 | Fuite d'informations de transaction | Révélation des Pokémon, profils ou activités privés à un tiers | Contrôle d'accès à chaque lecture ; réponses minimales et notifications en liste blanche. |
| TH-TRA-10 | Abus d'invitations et de transactions | Spam, harcèlement, épuisement de capacité ou contention de réservations | Limitation de débit, contrôle des invitations, blocage/consentement et politique de réservation à mesurer. |

### 9.1 Vérifications futures proposées

| ID | Vérification | Critère de réussite | Prérequis |
|---|---|---|---|
| SEC-TRA-01 | Propriété inter-comptes | Un compte ne peut offrir ni transférer un Pokémon qui n'appartient pas au profil autorisé. | Backend et fixtures de profils sélectionnés. |
| SEC-TRA-02 | Réservation concurrente | Un Pokémon ne peut être réservé dans deux transactions incompatibles. | Mécanisme de réservation candidat. |
| SEC-TRA-03 | Version des termes | Une confirmation ancienne ou attachée à une autre version ne permet aucun commit. | Contrat et interface de confirmation stabilisés. |
| SEC-TRA-04 | Double consentement | Aucun transfert si une seule partie a confirmé ou si une confirmation est révoquée/invalide. | Session et commandes d'échange disponibles. |
| SEC-TRA-05 | Course expiration/commit | Un seul état terminal gagne ; réservations et propriété restent cohérentes. | Stockage transactionnel candidat. |
| SEC-TRA-06 | Crash pendant commit | Les deux transferts sont visibles ensemble ou aucun ne l'est. | Protocole de commit/reprise implémenté dans un POC autorisé. |
| SEC-TRA-07 | Idempotence | Répétition identique sans double effet ; même clé avec charge différente refusée. | Registre d'opérations durable. |
| SEC-TRA-08 | Révocation | Une révocation effective avant le point d'effet bloque le commit. | Politique d'autorisation et de révocation décidée. |
| SEC-TRA-09 | Confidentialité | Aucun tiers non autorisé ne peut lire les termes ou détails privés d'un échange. | Matrice d'accès et canaux inspectables. |
| SEC-TRA-10 | Anti-abus | Les limites et protections définies empêchent le spam au seuil accepté. | Seuils, budget et politique support arbitrés. |

**Statut :** menaces et vérifications proposées au niveau documentaire uniquement. Aucune SEC-TRA n'a été exécutée ; tout POC ou test pratique exige un GO distinct. Les règles d'éligibilité Pokémon restent dépendantes de P1.


## 10. Complément de menaces — suppression, rétention et anti-résurrection

Ce complément étend les scénarios TH-PRO/TH-SAV/TH-OPS existants. Il s'appuie sur `PERSISTENCE_DELETION_RETENTION_AND_ORPHAN_RECOVERY.md` et les exigences SAVE-06 à SAVE-12. Les IDs ci-dessous sont des ajouts documentaires proposés ; aucune menace n'est déclarée testée ni aucun contrôle implémenté.

| ID | Scénario | Conséquence redoutée | Contrôle requis / preuve future |
|---|---|---|---|
| TH-PRO-05 | Course entre demande de suppression, restauration et nouvelle mutation de campagne | Un profil supposé supprimé redevient actif ou reçoit une progression après le fencing. | Point de fencing durable et revalidation au point d'effet ; refuser les mutations d'une génération/état obsolète ; vérifier les courses après GO. |
| TH-SAV-08 | Promotion tardive d'une candidate ou rejeu d'une ancienne opération après suppression | Résurrection de la tête cloud ou d'une branche supprimée. | Vérifier l'état du profil et la précondition de révision au point de promotion ; statut idempotent consultable ; vérifier upload, retry, outbox et reconnexion. |
| TH-SAV-09 | Inventaire incomplet des branches, snapshots, transferts partiels ou données dérivées | Données supprimées encore récupérables, fuite ou résurrection par une référence oubliée. | Inventaire fondé sur propriété et dépendances ; collecte seulement après vérification de toutes les références ; vérifier les graphes de dépendance et les objets orphelins. |
| TH-OPS-04 | Restauration d'une sauvegarde d'infrastructure antérieure à une suppression | Le plan de reprise réintroduit des comptes/profils que la suppression avait clôturés. | Propager les demandes de suppression dans le processus de restauration ou réconcilier un registre minimal de suppression avant réouverture des accès ; vérifier un scénario de reprise après incident. |
| TH-OPS-05 | Exception de rétention trop large ou non expirée | Conservation excessive ou accès opérateur indu à des données supprimées. | Exception liée à une finalité, une catégorie, un rôle et une durée approuvés ; journaliser l'accès minimal ; vérifier la revue d'accès et la purge à expiration. |
| TH-OPS-06 | Nettoyage d'orphelins concurrent avec restauration ou récupération autorisée | Suppression physique d'une branche encore nécessaire à une récupération valide. | Vérification de référence, statut et préconditions au point de collecte ; opération de nettoyage répétable et récupérable ; vérifier course collecte/restauration. |

### 10.1 Vérifications futures proposées

| ID | Vérification | Critère de réussite | Prérequis |
|---|---|---|---|
| SEC-ID-11 | Suppression ciblée et séparation des portées | Seul le compte/profil/installation explicitement ciblé change d'état ; aucun voisin n'est affecté. | Contrats compte/profil, politique de portée et fixtures approuvés. |
| SEC-ID-12 | Fencing et mutations en vol | Après fencing, aucune mutation nouvelle ou retardée ne devient durable ; les opérations commises avant fencing restent cohérentes et sont traitées par leur domaine. | Protocole de suppression, mécanisme physique candidat et contrats interservices approuvés. |
| SEC-ID-13 | Anti-résurrection de synchronisation | Upload, retry, candidate, migration, outbox ou restauration obsolète ne peut pas recréer une tête/profil supprimé. | Pipeline de synchronisation et mécanisme de fencing candidats. |
| SEC-ID-14 | Exhaustivité des dépendances et nettoyage orphelin | Toutes les branches/candidates/dérivés sont inventoriés ; aucun objet encore référencé ou appartenant à autrui n'est collecté. | Modèle d'objets, registre de références et politique de collecte définis. |
| SEC-ID-15 | Restauration d'infrastructure après suppression | Une restauration ne réactive pas de données dont la suppression a été validée ; les exceptions approuvées restent isolées. | Procédure de sauvegarde/restauration et registre de suppression conçus. |
| SEC-ID-16 | Rétention et accès aux exceptions | Chaque exception a une finalité, un périmètre, un accès et une durée approuvés ; aucune donnée de campagne n'est exposée via les traces. | Politique de rétention, classification et rôles d'exploitation approuvés. |
| SEC-ID-17 | Idempotence et reprise d'une demande de suppression | Répéter ou reprendre une demande ne provoque pas de double effet ; le statut distingue suppression logique et purge différée. | Contrat d'opération durable et stockage candidat sélectionnés. |

**Statut :** TH-PRO-05, TH-SAV-08/09 et TH-OPS-04/05/06, ainsi que SEC-ID-11 à SEC-ID-17, sont des compléments documentaires proposés. Ils n'élargissent pas l'autorisation de test : toutes les vérifications restent conditionnées à un GO distinct. Les politiques légales, durées, mécanismes de fencing, stockage et purge restent ouverts.


## 11. Complément de menaces — export externe et import/restauration

Ce complément précise les menaces liées aux fichiers autonomes et aux tentatives d'import après changement de cycle de vie. Il s'appuie sur les sections 14.9–14.11 de `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md`. Les contrôles et vérifications restent documentaires.

| ID | Scénario | Conséquence redoutée | Contrôle requis / preuve future |
|---|---|---|---|
| TH-SAV-10 | Un export téléchargé est considéré comme révocable, authentique ou effaçable à distance | Fausse garantie de suppression, fuite persistante ou confiance accordée à un fichier manipulé | Avertir que les copies externes échappent au contrôle distant ; distinguer intégrité et authenticité ; ne jamais traiter les identifiants/empreintes du manifeste comme preuve de propriété. |
| TH-SAV-11 | Import d'un export ancien ou d'une source supprimée vers une cible active/fencée sans contrôle du cycle de vie | Réactivation indirecte d'un profil supprimé, transplantation de progression ou écrasement d'une autre campagne | Vérifier l'appartenance et l'état du profil cible au point de promotion ; refuser la cible fenced ; interdire l'import inter-profil par défaut et toute fusion implicite. |
| TH-SAV-12 | Rejeu d'un import ou contenu modifié sous un identifiant d'opération déjà utilisé | Double mutation, substitution de contenu ou état incohérent | Identifiant stable + empreinte canonique liée à la cible ; même clé/charge différente refusée ; validation sémantique par les domaines propriétaires. |

### 11.1 Vérifications futures proposées

| ID | Vérification | Critère de réussite | Prérequis |
|---|---|---|---|
| SEC-ID-18 | Export externe après suppression/révocation | Le produit ne promet aucune révocation distante impossible et aucun fichier n'autorise la réactivation du profil. | Parcours export/import et politique de suppression approuvés. |
| SEC-ID-19 | Import falsifié, rejoué ou dirigé vers une mauvaise cible | Les valeurs métier illégitimes, les charges différentes sous la même clé et les cibles non autorisées sont refusées sans mutation partielle. | Format/version, validation par domaine et mécanisme d'idempotence définis. |

**Statut :** TH-SAV-10 à TH-SAV-12 et SEC-ID-18/19 sont des ajouts documentaires. Aucune vérification n'a été exécutée ; un GO distinct reste obligatoire pour tout test pratique.


## 12. Complément de menaces — périmètre et confidentialité des exports

| ID | Menace | Impact | Contrôle conceptuel | Vérification future |
|---|---|---|---|---|
| TH-SAV-13 | Un export inclut des secrets d'authentification, des secrets d'installation, des données d'un profil frère ou des états internes non nécessaires | Usurpation, fuite inter-profil ou exposition de données internes persistantes | Liste blanche des données du profil ciblé ; exclusion des secrets, des autres profils/comptes et des journaux non nécessaires ; droits reconstruits côté serveur | SAVE-IMPORT-11 et SAVE-CLIENT-IMPORT-08 |
| TH-SAV-14 | Un import restaure une identité, un droit compétitif ou une autorisation déclarée dans le fichier | Attribution indue de droits ou contournement de l'autorité serveur | Le fichier ne transporte aucun droit ; identité et autorisations sont dérivées de la session et validées par les domaines propriétaires | SAVE-IMPORT-12 et SAVE-CLIENT-IMPORT-08 |

**Statut :** TH-SAV-13/14 sont des menaces documentaires candidates. Les contrôles ne sont ni implémentés ni testés ; format et liste des champs restent ouverts.


### 12.1 Vérification future proposée

| ID | Vérification | Critère de réussite | Prérequis |
|---|---|---|---|
| SEC-ID-20 | Export/import limité au profil et sans transfert de droits | Aucun secret, donnée de profil frère, identité ou droit n'est transporté ou rétabli depuis le fichier. | Liste blanche de champs et format d'export définis ; validation des domaines propriétaires. |

**Statut :** SEC-ID-20 est une vérification documentaire candidate, non exécutée.
