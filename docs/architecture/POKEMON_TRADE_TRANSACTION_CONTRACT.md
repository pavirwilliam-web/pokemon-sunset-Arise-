# Contrat détaillé des transactions d'échange Pokémon

**Projet :** Pokémon Sunset Arise  
**Sous-étape :** P2.09 — échanges Pokémon  
**Statut :** proposition documentaire ; non implémentée, non testée et non approuvée comme architecture technique définitive.  
**Portée :** cycle de vie d'un échange en ligne entre deux profils, réservation des Pokémon, consentement, validation au commit, atomicité, reprise et audit.  
**Références :** `CLIENT_SERVICE_CONTRACTS.md` §5.4 et §§4, 8–9 ; `ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md` §7.1 ; `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` §§6–7 ; `DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md` §§2–4 ; `ARCHITECTURE_IA2_MULTIPLAYER_RECONCILIATION.md` §4.5 ; DEC-08.

## 1. Objectif et garanties

Un échange est une transaction métier entre deux profils autorisés. Le client affiche et transmet les choix ; il ne possède jamais l'autorité de transférer un Pokémon.

Garanties obligatoires :

1. Chaque partie est authentifiée et autorisée sur le profil participant.
2. Chaque Pokémon proposé est identifié par un identifiant opaque et sa propriété est vérifiée côté autorité Profil.
3. Les deux parties consentent à la même version exacte des termes.
4. Les Pokémon concernés sont réservés pendant la fenêtre de transaction selon une politique de durée à définir.
5. La propriété des deux Pokémon est revérifiée au point du commit, pas seulement lors de la création de l'offre.
6. Les deux transferts et l'enregistrement du résultat constituent une seule opération logique atomique : les deux transferts réussissent, ou aucun ne réussit.
7. Les répétitions, réponses perdues et reconnexions ne créent ni duplication ni perte.
8. Une session locale ou un client pair-à-pair ne peut pas valider un échange persistant.
9. Les événements temps réel annoncent les changements ; l'état durable du service d'échange reste la référence.

## 2. Acteurs et responsabilités

| Domaine/acteur | Responsabilité |
|---|---|
| Identité/Compte | Authentifier les participants, gérer les sessions et révocations. |
| Profils | Vérifier l'appartenance des profils et l'état des profils au moment des opérations. |
| Campagne/Profil | Autorité métier sur la propriété actuelle des Pokémon, leur disponibilité et les mutations de collection. |
| Transaction d'échange | Orchestrer l'offre, les confirmations, les réservations, l'expiration, le commit, l'idempotence et le résultat consultable. |
| Client Web/Android | Présenter les termes, recueillir les confirmations et afficher le statut confirmé ; aucune mutation propriétaire autonome. |
| Présence/Session | Acheminer invitations et notifications sociales sans exposer les données privées des campagnes. |

La séparation peut être logique au sein d'un même backend. Ce tableau ne prescrit pas des processus ou serveurs séparés.

## 3. Identité d'une transaction et version des termes

Chaque transaction possède au minimum :

- `trade_id` : identifiant opaque stable de la transaction ;
- `operation_id` : identifiant stable de chaque commande à effet durable ;
- `terms_version` : version monotone des termes proposés ;
- participants et profils ciblés, déterminés depuis les sessions authentifiées et vérifiés côté service ;
- identifiants des deux Pokémon offerts ;
- état courant, motif non sensible de refus/annulation et résultat durable ;
- références de réservation et d'expiration, lorsque présentes ;
- versions de contrat et de règles applicables.

Une confirmation est liée à `trade_id` **et** `terms_version`. Toute modification d'un participant, d'un Pokémon ou d'un terme métier incrémente la version et invalide les confirmations précédentes. Il est interdit de réutiliser une confirmation donnée pour une version différente.

L'horloge d'un appareil ne fait pas autorité pour l'ordre, l'expiration ou le commit.

## 4. Machine d'état conceptuelle

| État | Signification | Transitions possibles |
|---|---|---|
| `DRAFT` | Offre en préparation, non visible comme engagement ferme. | `OFFERED`, `CANCELLED`. |
| `OFFERED` | Proposition publiée ; le Pokémon de l'initiateur est réservé selon une échéance de service. | `TERMS_LOCKED`, `CANCELLED`, `EXPIRED`, `REJECTED`. |
| `TERMS_LOCKED` | Les deux Pokémon et profils sont identifiés ; les deux réservations sont actives ; termes versionnés et immuables pour cette version. | `CONFIRMING`, `CANCELLED`, `EXPIRED`, `REJECTED`. |
| `CONFIRMING` | Une ou deux confirmations explicites ont été enregistrées pour la même version des termes. | `READY_TO_COMMIT`, `TERMS_LOCKED` si modification autorisée avec nouvelle version, `CANCELLED`, `EXPIRED`, `REJECTED`. |
| `READY_TO_COMMIT` | Les deux confirmations concordent sur la même version ; les contrôles finaux restent obligatoires. | `COMMITTING`, `CANCELLED` avant engagement irréversible, `EXPIRED`, `REJECTED`. |
| `COMMITTING` | Le service tente l'unique opération durable de transfert. | `COMMITTED` ou `REJECTED`/état récupérable selon résultat transactionnel. |
| `COMMITTED` | Les deux changements de propriété et le résultat de transaction sont durablement enregistrés. État terminal. | Consultation seulement. |
| `CANCELLED` | Annulation confirmée avant commit ; réservations libérées. État terminal. | Consultation seulement. |
| `EXPIRED` | Échéance de service atteinte avant commit ; réservations libérées après arbitrage atomique avec le commit. État terminal. | Consultation seulement. |
| `REJECTED` | Contrôles métier ou sécurité refusés ; aucun transfert partiel. État terminal sauf reprise explicitement autorisée par une nouvelle transaction. | Consultation seulement. |

Les états internes peuvent varier, mais les résultats observables doivent distinguer offre, confirmation, engagement, commit, annulation, expiration et refus. Un timeout réseau ne constitue jamais à lui seul une transition métier.

## 5. Réservation des Pokémon

- Lorsqu'une offre est publiée, l'autorité Profil vérifie la propriété et la disponibilité du Pokémon de l'initiateur, puis crée une réservation atomique liée à `trade_id` et à `terms_version`.
- Lorsque le destinataire choisit son Pokémon, la propriété et la disponibilité de ce second Pokémon sont vérifiées et une réservation correspondante est créée.
- Un Pokémon ne peut pas être simultanément réservé dans deux échanges incompatibles ni être transféré, libéré, consommé ou modifié par une opération concurrente incompatible pendant sa réservation.
- La réservation n'est pas un transfert de propriété : le Pokémon reste la propriété du profil source jusqu'au commit.
- Les réservations expirent selon une durée et une politique de renouvellement à arbitrer ; aucune durée chiffrée n'est inventée ici.
- L'expiration, l'annulation et le commit doivent être sérialisés par une autorité durable : une course ne peut pas à la fois libérer la réservation et transférer le Pokémon.
- Si une réservation est perdue, expirée ou invalidée, le commit est refusé et les deux collections restent inchangées.

Les règles détaillées d'éligibilité (espèces/formes échangeables, restrictions de scénario, Pokémon temporairement indisponibles, objets tenus, effets d'évolution ou autres effets liés à l'échange) doivent provenir des spécifications fonctionnelles P1. Aucune règle non confirmée n'est ajoutée par ce contrat.

## 6. Double confirmation et verrouillage des termes

1. L'initiateur publie une offre contenant son Pokémon et le profil destinataire autorisé.
2. Le destinataire accepte l'invitation et choisit son Pokémon.
3. Le service vérifie les deux profils, les deux propriétaires et la disponibilité des Pokémon ; il crée les réservations nécessaires.
4. Le service fige les termes sous une version précise et affiche à chaque partie un récapitulatif équivalent : identité sociale autorisée du partenaire, Pokémon offert et reçu, et avertissements fonctionnels définis par P1.
5. Chaque partie confirme explicitement cette version.
6. Si un terme change, les confirmations antérieures deviennent invalides ; les deux parties doivent confirmer la nouvelle version.
7. Lorsque les deux confirmations sont présentes, la transaction devient prête à être engagée, mais le transfert n'est pas encore déclaré réussi.

Le service ne doit jamais déduire un consentement de la simple présence dans une session, de l'ouverture d'un écran, d'une confirmation ancienne ou d'un timeout.

## 7. Contrôles au point de commit

Immédiatement avant l'effet durable, l'autorité vérifie de nouveau :

- les deux sessions et autorisations sont valides selon la règle de révocation ;
- les deux profils existent, sont actifs et appartiennent aux participants authentifiés ;
- les deux confirmations concernent exactement la version courante des termes ;
- les deux Pokémon existent toujours, appartiennent toujours aux profils sources et satisfont les règles P1 applicables ;
- les deux réservations sont actives, liées à cette transaction et non expirées ;
- aucun verrou, combat, autre échange ou état de collection incompatible ne rend le transfert illégal ;
- la transaction n'est pas déjà commise, annulée ou expirée ;
- les préconditions de version des collections sont encore valides.

Si un contrôle échoue, aucun des deux Pokémon ne change de propriétaire. Le résultat est explicite et consultable.

## 8. Commit atomique et coordination durable

L'unité logique de commit comprend :

1. retirer le Pokémon A de la collection du profil A ;
2. attribuer le Pokémon A au profil B ;
3. retirer le Pokémon B de la collection du profil B ;
4. attribuer le Pokémon B au profil A ;
5. enregistrer le résultat durable de `trade_id`, la version des termes, les deux transferts et l'identifiant de l'opération ;
6. marquer la transaction `COMMITTED` et consommer les réservations.

Ces effets sont indivisibles du point de vue métier. Il ne doit exister aucun état visible où A a reçu le Pokémon de B sans que B ait reçu celui de A.

Si les données sont réparties entre plusieurs domaines ou stockages, une transaction physique unique n'est pas présumée disponible. Une alternative (transaction coordonnée, journal durable, saga avec états préparés et compensation sûre, ou autre) doit prouver qu'aucun état intermédiaire ne peut être présenté comme un échange réussi. Une compensation ne doit pas créer de duplication ni effacer un transfert déjà confirmé.

Le statut `COMMITTED` n'est publié qu'après preuve du commit durable complet. Un événement de notification peut être rejoué ; il ne déclenche jamais une seconde mutation.

## 9. Idempotence, reprise et déconnexion

- Chaque commande durable utilise un `operation_id` stable associé à une empreinte canonique de sa charge.
- Même `operation_id` + même empreinte : retourner le statut/résultat déjà enregistré sans répéter l'effet.
- Même `operation_id` + empreinte différente : refuser comme conflit d'idempotence.
- Une réponse perdue après commit conduit à consulter `trade_id` ou le même `operation_id`, jamais à créer une seconde transaction.
- Une déconnexion avant commit ne vaut ni acceptation ni annulation implicite ; la transaction reste consultable et suit sa politique d'expiration.
- Une déconnexion après commit ne revient pas sur le transfert ; les deux profils récupèrent leur état depuis l'autorité Profil.
- Les événements peuvent être dupliqués ou désordonnés ; le client les déduplique et relit le statut autoritaire en cas de doute.
- Les réservations et opérations préparées ont une politique de récupération après panne ; une reprise ne doit pas réappliquer une étape déjà commise.

## 10. Annulation et expiration

- Chaque participant peut demander l'annulation tant que le point de commit irréversible n'a pas été franchi, sous réserve des règles d'état.
- Le service sérialise annulation, expiration et commit ; un seul résultat terminal peut gagner.
- Une annulation ou expiration libère toutes les réservations associées de manière idempotente.
- Une annulation demandée après commit est refusée ; le transfert ne peut pas être présenté comme annulé.
- Les durées, avertissements, renouvellements, délais de grâce et règles de priorité entre expiration et commit restent à arbitrer.

## 11. Confidentialité, audit et anti-abus

- Les listes de transactions ne révèlent que les échanges auxquels le compte/profil a droit.
- Les notifications sociales ne transportent pas de données de sauvegarde, de campagne ou d'inventaire complet.
- Les journaux conservent le minimum nécessaire : identifiants de transaction/opération, profils pseudonymisés, versions des termes, transitions, résultat et motif de refus non sensible.
- Aucun secret de session, jeton ou contenu complet de sauvegarde n'est journalisé.
- Des limites de débit, protections anti-spam, contrôles d'invitation et mesures anti-harcèlement sont nécessaires ; leurs seuils restent à mesurer.
- Les accès support éventuels suivent les contrôles just-in-time et d'audit définis pour l'identité.

## 12. Cas de conformité documentaires pour P5/P9

| ID | Scénario | Résultat attendu |
|---|---|---|
| TRADE-01 | Offre avec Pokémon appartenant à un autre compte | Refus ; aucune réservation. |
| TRADE-02 | Deux offres concurrentes du même Pokémon | Une réservation au plus ; l'autre est refusée ou mise en attente sans transfert. |
| TRADE-03 | Le destinataire choisit un Pokémon indisponible | Refus ; aucun engagement des deux collections. |
| TRADE-04 | Une seule partie confirme | Aucun commit ; statut en attente. |
| TRADE-05 | Modification des termes après une confirmation | Anciennes confirmations invalidées ; nouvelle double confirmation requise. |
| TRADE-06 | Déconnexion avant commit | État consultable ; aucun transfert partiel. |
| TRADE-07 | Déconnexion après commit mais avant accusé | Consultation du même identifiant retrouve `COMMITTED` ; aucun second transfert. |
| TRADE-08 | Expiration concurrente avec commit | Un seul résultat terminal gagne ; aucune réservation fantôme ni transfert partiel. |
| TRADE-09 | Révocation d'une session avant le point d'effet | Refus si la révocation est effective avant le commit durable. |
| TRADE-10 | Même identifiant d'opération, charge identique puis différente | Première répétition retourne le résultat ; charge différente rejetée. |
| TRADE-11 | Échec entre les mutations des deux collections | Aucune moitié d'échange visible ; récupération sûre. |
| TRADE-12 | Événements dupliqués ou désordonnés | État final lu depuis l'autorité ; aucune mutation répétée. |
| TRADE-13 | Pokémon impliqué dans un combat ou une autre opération incompatible | Commit refusé ou différé selon règle P1 explicite ; aucune propriété modifiée. |
| TRADE-14 | Compte A tente de lire une transaction privée de B | Refus sans divulgation de son existence ou de son contenu. |

Ces cas sont des spécifications de tests futurs, pas des tests exécutés. Les critères métier exacts de TRADE-13 dépendent de P1.

## 13. Décisions ouvertes

| Sujet | État |
|---|---|
| Autorité logique et atomicité tout-ou-rien | Exigences établies ; stockage/coordination physique non choisi. |
| Durée de réservation et renouvellement | Arbitrage propriétaire/UX et mesure ultérieure. |
| Durée de vie d'une offre et d'une transaction | À définir ; aucun délai chiffré inventé. |
| Politique d'annulation et priorité expiration/commit | Règles conceptuelles définies ; délais et UX ouverts. |
| Éligibilité des Pokémon, effets d'échange et restrictions de campagne | Dépend des règles P1 ; ne pas inventer. |
| Échanges entre profils du même compte / auto-échange | À arbitrer. |
| Historique visible au joueur et rétention d'audit | À arbitrer selon confidentialité, support et coût. |
| Transport temps réel et notifications | P2.09 ne choisit aucun transport ; voir DEC-09. |
| Stockage, transaction distribuée, outbox/inbox et reprise physique | P4/P5 après choix technique et GO. |
| Limites de débit et protections anti-abus | À mesurer et arbitrer. |

## 14. Critères de complétude documentaire P2.09

P2.09 pourra être proposée à la clôture documentaire lorsque :

1. le contrat client/service, la matrice de domaines, le modèle compte/profil et le présent contrat emploient les mêmes responsabilités ;
2. la propriété et la disponibilité des deux Pokémon sont vérifiées au point de commit ;
3. les confirmations sont liées à une version immuable des termes ;
4. la réservation, l'annulation, l'expiration et le commit ont des transitions concurrentes sûres ;
5. l'atomicité des deux transferts et du résultat est définie au niveau métier ;
6. la reprise/idempotence couvre réponse perdue, déconnexion et répétition ;
7. les règles P1 non spécifiées restent des dépendances explicites ;
8. les cas TRADE-01 à TRADE-14 sont reliés aux exigences et menaces ;
9. les limites documentaires et l'absence de validation pratique sont visibles.

## 15. État final

Ce contrat approfondit P2.09 et DEC-08 sans sélectionner de fournisseur, de base de données, de protocole ou de moteur de jeu.

**Non réalisé :** API, code, transaction réelle, réservation en base, outbox, notifications, test, benchmark, POC ou déploiement.

**Suite documentaire :** raccorder TRADE-01 à TRADE-14 à la matrice NET/SAVE et au modèle de menaces, puis relire les contrats client/service et de frontières. Les décisions de durée, auto-échange, éligibilité P1 et mécanisme transactionnel restent ouvertes.
