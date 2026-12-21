# Cycle de suppression, rétention et récupération des données persistantes

**Projet :** Pokémon Sunset Arise  
**Date :** 21 décembre 2026  
**Statut :** complément d'architecture logique proposé ; non approuvé comme politique produit/juridique, non implémenté et non testé.  
**Sous-étape principale :** P2.05 — Persistance, sauvegardes et cycle de vie des données.  
**Dépendances :** `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md`, `ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md`, `CLOUD_SYNC_CONFLICT_RESOLUTION_PROTOCOL.md`, `BUSINESS_DATA_MODEL_CATALOG_AND_OWNERSHIP.md`, contrats d'identité et de services.

## 1. Lacune ciblée et limites

Les documents existants décrivent la création des comptes/profils, la promotion des révisions, la synchronisation, l'import/export et les conflits. Ils indiquent que la suppression et la rétention restent à arbitrer, mais ne définissent pas encore un cycle logique complet couvrant simultanément :
- une demande de suppression et ses effets sur les nouvelles écritures ;
- les opérations déjà reçues ou en cours au moment de cette demande ;
- les révisions, branches, candidates et fichiers temporaires qui dépendent de la donnée supprimée ;
- la propagation de la suppression entre services et appareils ;
- les preuves minimales permettant d'éviter qu'une ancienne synchronisation ne ressuscite des données supprimées.

Ce document formalise les garanties candidates et les questions à arbitrer. Il ne fixe aucune durée de rétention, obligation légale, méthode d'effacement physique, politique d'annulation, ni technologie.

## 2. Invariants de séparation

1. La suppression d'une installation ne supprime ni le compte ni les profils.
2. La suppression d'un profil ne supprime pas les autres profils du compte.
3. La suppression d'un compte doit traiter ses profils et associations selon une politique globale explicite ; elle ne peut être assimilée à la suppression d'un profil isolé.
4. Une demande de suppression ne doit jamais être interprétée comme une simple déconnexion ou révocation de session.
5. Une révision, une candidate, une branche divergente et un export sont des objets distincts : leur cycle de vie doit être couvert explicitement.
6. Une opération déjà engagée ne doit pas pouvoir recréer silencieusement une donnée après la prise d'effet de la suppression.
7. Les traces minimales conservées pour l'intégrité, la sécurité, la prévention des abus ou les obligations applicables ne doivent pas réintroduire le contenu de campagne supprimé.
8. Aucune suppression ne doit toucher un profil, une transaction ou un actif appartenant à un autre compte.
9. La suppression logique, la suppression physique et l'expiration des copies/archives sont trois états différents et ne doivent pas être présentés comme équivalents.
10. Les durées, exceptions, possibilités d'annulation et obligations de conservation restent des décisions propriétaire/produit/juridiques.

## 3. Cycle de vie logique d'un profil

### 3.1 États candidats

| État | Signification | Écritures ordinaires |
|---|---|---|
| `ACTIVE` | Profil utilisable et autorisé. | Autorisées selon les contrats habituels. |
| `DELETE_REQUESTED` | Demande de suppression authentifiée reçue ; la portée est enregistrée. | Nouvelles mutations de campagne bloquées ou mises en attente selon une règle à approuver. |
| `DELETION_FENCED` | Le profil est marqué comme non inscriptible ; les opérations en vol sont recensées et réconciliées. | Refusées, sauf opérations de clôture/récupération explicitement autorisées. |
| `DELETION_PENDING` | Les dépendances ont été identifiées ; les tâches de suppression/expiration sont en cours. | Refusées. |
| `DELETED` | Suppression logique terminée selon la portée approuvée ; aucun accès ordinaire au profil. | Refusées. |
| `RETENTION_EXCEPTION` | Certaines données minimales restent isolées pour une raison autorisée et documentée. | Aucune écriture de campagne ; accès restreint à la finalité déclarée. |

Ces noms décrivent un modèle d'état conceptuel. Le nombre d'états, leur ordre exact, la possibilité de rétracter une demande et les règles d'accès doivent être arbitrés avant l'implémentation.

### 3.2 Séquence logique candidate

1. Authentifier la personne et vérifier qu'elle peut supprimer le profil ciblé.
2. Afficher clairement le compte/profil et la portée de l'opération ; exiger une confirmation explicite.
3. Enregistrer une demande stable et idempotente, avec identifiant d'opération et empreinte de la demande.
4. Établir une frontière d'écriture : toute nouvelle mutation doit constater l'état de suppression et être refusée après le fencing.
5. Recenser les opérations en vol (synchronisation, import/restauration, échange, récompense, migration, export et tâches de campagne).
6. Réconcilier chaque opération selon son autorité : soit elle avait déjà atteint son point de commit avant le fencing et son résultat est enregistré, soit elle est annulée/refusée/reprise selon son contrat ; aucun résultat incertain n'est arbitré par une simple temporisation.
7. Établir un inventaire des données et dépendances rattachées au profil : tête cloud, révisions antérieures, branches, candidates, copies locales connues, opérations de sync, métadonnées, liens d'installation, exports gérés par le service et références inter-domaines.
8. Appliquer la politique de suppression approuvée à chaque catégorie ; isoler les exceptions de rétention.
9. Vérifier que les accès ordinaires sont révoqués et qu'aucune ancienne opération ne peut promouvoir une révision après suppression.
10. Enregistrer un résultat consultable et idempotent sans exposer le contenu supprimé.
11. Traiter les copies physiques, sauvegardes d'infrastructure et supports hors ligne selon une politique de rétention distincte ; ne pas annoncer leur effacement immédiat sans preuve.

Le point de fencing doit être ordonné avec les mutations du profil. Un simple drapeau client ou une demande asynchrone non coordonnée ne suffit pas à empêcher une écriture concurrente de gagner après la suppression.

## 4. Compte et installations

### 4.1 Suppression d'un compte

Une suppression de compte est une opération de portée supérieure. L'inventaire préalable doit couvrir au minimum :
- identités de connexion et mécanismes de récupération ;
- sessions et installations associées ;
- jusqu'à trois profils et leurs lignées ;
- opérations de synchronisation, d'import/export et de restauration ;
- transactions d'échange ou de combat encore ouvertes, et résultats déjà commis ;
- données sociales de présence et invitations ;
- traces de sécurité, support et anti-abus soumises à une politique spécifique.

La suppression du compte doit empêcher l'ouverture de nouvelles sessions et mutations après le fencing du compte. Elle doit ensuite appliquer la politique décidée à chacun des profils et aux données associées. Un profil ne doit pas être supprimé deux fois ni réattribué à un autre compte.

### 4.2 Révocation d'une installation

La révocation d'une installation est distincte :
- elle bloque les accès futurs de cette installation ;
- elle invalide ou fait expirer ses sessions selon la politique d'identité ;
- elle ne supprime pas la progression cloud du compte ;
- une copie locale éventuellement présente sur l'appareil n'est plus considérée comme autorisée à synchroniser tant que l'installation n'est pas réautorisée ;
- la suppression locale de cette copie dépend des capacités de la plateforme et ne peut être garantie à distance sur un appareil hors ligne.

## 5. Opérations en vol et prévention de la résurrection

### 5.1 Matrice de traitement candidate

| Opération au moment du fencing | Traitement logique attendu | Risque à prévenir |
|---|---|---|
| Upload de sauvegarde reçu mais non promu | Bloquer la promotion ; conserver ou supprimer la candidate selon la politique de suppression et de preuve. | Une candidate tardive devient tête après suppression. |
| Promotion déjà commise avant fencing, accusé perdu | Le résultat antérieur est consultable ; la suppression traite ensuite cette révision dans son périmètre. | Rejouer l'upload comme nouvelle écriture. |
| Import/restauration en préparation | Refuser ou interrompre avant promotion ; préserver la révision active jusqu'à décision de suppression. | Import qui réactive le profil après demande. |
| Migration de sauvegarde en cours | Ne pas promouvoir la candidate migrée après fencing ; conserver la source selon la politique approuvée. | Migration retardée qui ressuscite une branche. |
| Échange en cours | Réconcilier via l'autorité d'échange : transaction déjà commise ou non ; ne pas annuler unilatéralement une transaction commise. | Duplication/perte de Pokémon ou transfert partiel. |
| Combat en cours | Appliquer les règles de session et de résultat ; empêcher tout nouveau commit de progression non autorisé après suppression. | Récompense tardive qui recrée des données de profil. |
| Export en cours | Arrêter la génération ou traiter l'export déjà livré selon la portée annoncée ; un fichier déjà téléchargé ne peut pas être effacé à distance. | Promettre l'effacement d'une copie hors contrôle. |
| Événement/outbox en attente | Rejeter ou neutraliser les événements de mutation devenus obsolètes au moyen de l'état de suppression et de la version/fencing appropriés. | Consommateur retardé appliquant une ancienne mutation. |

La suppression n'altère pas rétroactivement un échange ou un résultat compétitif correctement commis avant le fencing. Les conséquences et traces minimales conservées sont soumises à leurs propres règles de rétention et de confidentialité.

### 5.2 Barrière anti-résurrection

Toute mutation durable ciblant un profil doit vérifier, au point où son effet devient durable, que :
- le profil est toujours dans un état autorisant l'opération ;
- l'opération appartient à la bonne génération/époque de profil si un mécanisme de fencing est retenu ;
- son identifiant et son empreinte correspondent à une opération déjà connue ou à une nouvelle opération valide ;
- sa précondition de révision reste valable ;
- la suppression n'a pas déjà franchi le point d'interdiction des écritures.

La forme physique de cette barrière (transaction, comparaison conditionnelle, époque monotone, journal ou équivalent) reste ouverte. La garantie logique attendue est qu'une mutation ancienne ou retardée ne peut pas réactiver un profil supprimé.

## 6. Révisions, branches et objets orphelins

### 6.1 Inventaire des objets dépendants

La suppression d'un profil doit considérer les catégories suivantes sans présumer qu'elles partagent le même stockage :
- tête cloud active ;
- révisions parentes et historiques ;
- branches divergentes issues du mode hors ligne ;
- candidates reçues mais non promues ;
- transferts partiels et blocs temporaires ;
- statuts d'opération et clés d'idempotence ;
- curseurs et événements de synchronisation ;
- snapshots/migrations préparés ;
- copies locales sur appareils autorisés ou révoqués ;
- exports créés par le joueur ;
- caches, index, miniatures et projections dérivées.

Un inventaire incomplet peut laisser une branche récupérable non contrôlée ou permettre une résurrection. Le catalogue doit donc suivre les références de propriété et de dépendance, pas seulement la tête courante.

### 6.2 Nettoyage et collecte

Le nettoyage des candidates abandonnées, blocs incomplets, branches sans propriétaire actif et objets temporaires est une tâche distincte de la suppression logique. Il doit :
1. vérifier qu'aucune opération valide ne référence encore l'objet ;
2. vérifier qu'aucun conflit ou parcours de récupération autorisé n'en dépend ;
3. respecter les périodes de rétention et éventuelles obligations de conservation ;
4. supprimer ou rendre inaccessible l'objet selon la politique de catégorie ;
5. conserver uniquement la preuve minimale de traitement nécessaire ;
6. être répétable sans effet secondaire ni suppression d'un objet appartenant à un autre profil.

Aucun délai de grâce, seuil d'orphelin, nombre de tentatives ou intervalle de collecte n'est fixé ici. Le nettoyage doit être observable et reprendre sans transformer une erreur temporaire en suppression de données valides.

## 7. Rétention et exceptions

Les catégories suivantes nécessitent des décisions séparées :

| Catégorie | Question à arbitrer |
|---|---|
| Données de campagne et collection | Effacement immédiat logique ou période de récupération ; portée des révisions historiques. |
| Révisions divergentes et candidates | Conservation pendant résolution, puis expiration ; traitement des branches abandonnées. |
| Métadonnées de compte/profil | Quelles métadonnées minimales restent nécessaires pour empêcher une réutilisation incorrecte d'identifiants ? |
| Transactions d'échange | Preuve minimale de transfert, litige et anti-fraude ; séparation d'avec les données de campagne. |
| Résultats de combat | Historique, classement, support, anti-triche et visibilité selon le mode. |
| Sécurité et journaux | Finalité, accès, minimisation, durée et procédure d'effacement. |
| Présence et données sociales | Expiration des états éphémères et suppression des associations persistantes. |
| Sauvegardes d'infrastructure | Délai de purge, restauration après incident et propagation des demandes de suppression. |
| Exports téléchargés | Avertissement au joueur ; aucune capacité de suppression distante d'un fichier déjà sorti du service. |
| Copies locales hors ligne | Effacement à la prochaine connexion si possible ; impossibilité de garantir l'effacement d'un appareil inaccessible. |

Une exception de rétention doit être limitée à une finalité, une catégorie, un accès autorisé et une durée à décider. Elle ne doit pas maintenir un accès de jeu au profil supprimé. Les règles légales applicables et les responsabilités de traitement doivent être vérifiées avant mise en production.

## 8. Récupération, annulation et réutilisation d'identifiants

Les décisions suivantes sont réservées :
- la demande de suppression est-elle rétractable avant ou après le fencing ?
- existe-t-il une période de récupération, et pour quelles catégories ?
- une restauration depuis une révision conservée est-elle possible, et qui l'autorise ?
- le même compte peut-il être recréé avec une identité de connexion antérieure ?
- un identifiant de profil supprimé peut-il être réutilisé ? Le modèle conceptuel recommande de ne pas réutiliser les identifiants opaques, mais ce point doit être approuvé.
- comment les demandes répétées, concurrentes ou partiellement exécutées sont-elles idempotentes ?
- comment informer le joueur des copies locales ou exports qu'il contrôle encore ?

Si une récupération est autorisée, elle doit créer une nouvelle opération traçable et rétablir explicitement les droits ; elle ne doit pas simplement retirer un marqueur de suppression pendant qu'une tâche de purge est en cours.

## 9. Contrats de résultat et erreurs

Une demande de suppression devrait exposer un statut métier non ambigu, sans divulguer de données supprimées :
- reçue et authentifiée ;
- portée validée ;
- écritures clôturées ;
- suppression logique effectuée ;
- exceptions de rétention restantes ;
- nettoyage différé en attente ;
- terminée selon la politique applicable ;
- refusée ou bloquée avec motif non sensible.

Un délai d'attente côté client ne prouve ni succès ni échec. Le même identifiant d'opération doit permettre de consulter le résultat et de reprendre le traitement sans recommencer les mutations. Les erreurs partielles doivent distinguer l'accès déjà bloqué du nettoyage physique encore en attente.

## 10. Décisions ouvertes à attribuer

| ID candidat | Décision | Responsable logique proposé | Phase de résolution |
|---|---|---|---|
| DEL-01 | Portée et confirmation de suppression d'un profil | Produit / propriétaire | Avant UX finale |
| DEL-02 | Portée, ordre et confirmation de suppression d'un compte | Produit / identité | Avant mise en production |
| DEL-03 | Rétractation, délai de récupération et restauration | Produit / propriétaire | Avant contrat final |
| DEL-04 | Durées de rétention par catégorie et exceptions | Produit / exploitation / conseil juridique | Avant mise en production |
| DEL-05 | Point de fencing et coordination des opérations en vol | Architecture / domaines propriétaires | P4 puis preuve P5 |
| DEL-06 | Inventaire des révisions, branches, candidates et dérivés | Sauvegarde / synchronisation | P2 puis conception P4 |
| DEL-07 | Nettoyage des objets orphelins et reprise des tâches | Architecture / exploitation | P4 puis preuve P5 |
| DEL-08 | Propagation aux appareils hors ligne et limites d'effacement distant | Client / identité / produit | P4 |
| DEL-09 | Traitement des transactions déjà commises et preuves minimales | Échanges / combat / exploitation | Contrats P2 et P4 |
| DEL-10 | Non-réutilisation des identifiants et anti-résurrection | Identité / profils | P2/P4 |
| DEL-11 | Traitement des exports déjà téléchargés | Produit / UX / confidentialité | Avant UX finale |
| DEL-12 | Purge des sauvegardes d'infrastructure et restauration après incident | Exploitation / sécurité | Avant mise en production |

Les IDs sont des identifiants de suivi proposés dans ce document ; ils ne remplacent pas les DEC du registre d'architecture et ne valent pas approbation.

## 11. Critères d'acceptation documentaires

Avant d'affirmer que le cycle de suppression/rétention est suffisamment spécifié :
1. les parcours compte, profil et installation sont distincts ;
2. les états et le point de fencing sont définis et attribués ;
3. les opérations en vol ont une règle de réconciliation par domaine ;
4. les révisions, branches, candidates et dérivés sont inventoriés ;
5. aucune ancienne opération ne peut ressusciter un profil supprimé ;
6. les catégories de rétention et exceptions ont un propriétaire et une finalité ;
7. le nettoyage des objets orphelins est idempotent et protégé contre la suppression croisée ;
8. les limites des exports téléchargés et appareils hors ligne sont expliquées ;
9. les statuts de suppression distinguent blocage des accès et purge physique ;
10. les décisions juridiques/produit et les preuves techniques futures sont clairement séparées.

## 12. État et non-objectifs

**Apport documentaire :** cycle logique de suppression, fencing, opérations en vol, prévention de résurrection, inventaire des objets dépendants, nettoyage des orphelins, rétention par catégorie et décisions attribuées.

**Non réalisé :** politique juridique, durée chiffrée, API, schéma physique, base de données, job de purge, effacement distant, code, test, POC, benchmark ou validation pratique.

**Dépendances :** arbitrages propriétaire/produit, politique d'identité, contrats d'échange et de combat, choix techniques P4 et preuves P5. Les données du scénario et du Pokédex ne sont pas nécessaires pour définir ces invariants de cycle de vie.



## 13. Préservation du fencing après restauration d'infrastructure

Une restauration de snapshot peut remettre en ligne un état de compte, profil ou installation antérieur à une demande de suppression, une révocation ou un fencing déjà effectif. Le snapshot restauré ne peut pas annuler cette barrière.

Avant toute réouverture des écritures ou accès protégés, le service doit vérifier l'état courant de suppression/révocation auprès de l'autorité retenue par DEC-47. Si cette autorité est indisponible, si les preuves sont contradictoires ou si le fencing ne peut pas être établi, le périmètre concerné reste isolé et non mutatif. Les opérations et événements retardés ne peuvent pas recréer un profil, réactiver une installation ou promouvoir une candidate après fencing.

Cette règle s'applique aussi aux restaurations partielles et aux reprises de messages/outbox/inbox. La collecte d'orphelins ne doit pas être lancée sur un inventaire restauré incomplet avant réconciliation des références et des effets métier.

**Limite :** aucune autorité physique, aucun registre/journal, génération, délai, procédure de reprise ou rétention n'est choisi. DEC-47 reste ouverte ; règle documentaire non implémentée et non testée.

## 14. Recevabilité de la preuve de suppression après restauration

La preuve qu'un compte, profil ou installation est fenced doit être fournie par l'autorité propriétaire de son état de suppression/autorisation, avec l'identité de la cible, la portée de la demande, la référence de l'opération et la transition de fencing applicable. Une notification, un snapshot ancien ou un accusé de livraison ne suffit pas.

La reprise d'un périmètre protégé exige une preuve valide au point de décision que le fencing courant est connu et respecté. Si l'autorité est inaccessible, si la preuve ne couvre pas la bonne cible ou si une révocation/suppression plus récente est possible, le périmètre reste non mutatif. Un profil ou une installation ne peut pas être réactivé sur la base d'une preuve historique de statut actif.

Cette section précise la qualité attendue de la preuve ; elle ne désigne pas de service physique ni de registre. Elle s'applique avec le contrat transversal du protocole cloud sync §22 et reste soumise à DEC-47.
