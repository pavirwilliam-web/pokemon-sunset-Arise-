# Contrat conceptuel — Présence parallèle et confidentialité sociale

**Statut :** proposition documentaire P2.11 — non approuvée comme choix technique, non implémentée et non testée.  
**Date :** 22 décembre 2026  
**Propriétaire :** ChatGPT (P2)  
**Sources de référence :** `LOGICAL_GAME_ARCHITECTURE.md` §9.4 et MOD-17 ; `TECHNICAL_REQUIREMENTS_MATRIX.md` NET-07 à NET-15 ; `CLIENT_SERVICE_CONTRACTS.md` §§5.3 et 15.7 ; `DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md` §§3–4 ; `IA2_MULTIPLAYER_FEASIBILITY_AUDIT.md` §§7 et 12.

## 1. Objet et invariant

La présence parallèle est une couche sociale éphémère superposée à des campagnes individuelles. Elle permet à des participants autorisés de voir une représentation minimale les uns des autres dans un espace social, sans fusionner les mondes métier.

**Invariant absolu :** un participant ne peut ni lire, ni déclencher, ni modifier, directement ou indirectement, l'état de campagne d'un autre participant par le seul fait de partager une session de présence.

Restent privés et isolés par profil/campagne :
- progression narrative, drapeaux, quêtes, objectifs, dialogues et choix ;
- PNJ, événements, déclencheurs et états du monde ;
- rencontres, apparitions, combats d'aventure et résultats ;
- Pokémon, équipe, PC, inventaire, monnaie et récompenses ;
- sauvegardes, révisions, branches, synchronisation et données de compte non explicitement exposées.

Une interaction sociale commune n'existe que si elle figure dans une liste blanche versionnée, possède une opération dédiée et reçoit le consentement requis. L'exemple d'un échange ou d'un défi accepté ne rend pas ces opérations implicites : elles restent gouvernées par leurs contrats métier indépendants.

## 2. Domaines et responsabilités

| Domaine | Responsabilité | Interdiction |
|---|---|---|
| Identité / profils | Authentifier le participant, vérifier le profil actif et son droit d'accès | Exposer des identifiants privés ou confondre compte et profil |
| Session sociale | Créer, inviter, admettre, révoquer, expirer et terminer une session | Accéder aux données de campagne |
| Présence temps réel | Répliquer les champs sociaux autorisés et leur version | Accepter des mutations métier ou une sauvegarde |
| Client / rendu | Afficher les avatars distants comme objets de présentation séparés | Insérer l'avatar distant dans le registre des entités de campagne |
| Domaines de campagne | Continuer à simuler et persister chaque campagne sous son autorité habituelle | Consommer un événement social comme déclencheur de progression sans règle explicitement approuvée |

La session sociale ne devient jamais propriétaire d'un profil, d'une campagne ou d'une sauvegarde. Le rôle d'hôte est limité à la gestion de la session selon ses permissions ; il ne confère aucun privilège supplémentaire sur les comptes, profils ou campagnes des visiteurs.

## 3. Modèle conceptuel minimal

Les identifiants et structures ci-dessous sont des concepts, pas un schéma API ou une base de données définitive.

- `SocialSession` : identifiant opaque, créateur, politique d'accès, état, version de contrat, date d'expiration, version de visibilité.
- `Membership` : identifiant de session, participant/profil autorisé, état d'adhésion, permissions, version de révocation.
- `PresenceSnapshot` : identifiant public temporaire, avatar autorisé, position sociale, orientation/animation minimale, emote autorisée, séquence.
- `Invitation` : destinataire ou canal, session, expiration, état, nonce/idempotency key.
- `SocialAction` : type dans la liste blanche, auteur, cible éventuelle, consentement, identifiant idempotent, état et résultat minimal.

Ne pas stocker dans ces objets des données de campagne ou des références permettant de les résoudre. Si un identifiant de profil est requis en interne pour autoriser l'accès, il ne doit pas être publié dans le canal de présence.

## 4. Liste blanche de présence

### 4.1 Champs candidats autorisables

1. identifiant public temporaire, limité à la session ;
2. représentation/avatar choisi pour l'affichage social ;
3. position dans l'espace social partagé ;
4. orientation et état d'animation strictement nécessaires au rendu ;
5. emote choisie dans un catalogue autorisé ;
6. état de connexion/présence (présent, absent, reconnexion en cours) ;
7. version/numéro de séquence de la présence.

Chaque champ doit avoir une justification de nécessité, une taille/format borné, une règle de validation et une durée de vie. La position sociale ne doit pas être réutilisée comme position de campagne ou comme preuve de progression.

### 4.2 Données interdites par défaut

Nom de compte, email, jetons, identifiants permanents, équipe, Pokémon, inventaire, monnaie, niveau, badges, quêtes, dialogues, choix, PNJ, événements, rencontres, historique de combat, sauvegarde, révisions, localisation réelle, statistiques privées et toute donnée non expressément approuvée.

Aucune donnée interdite ne peut être ajoutée « pour commodité » au flux de présence. Une nouvelle donnée exige une justification, une décision de propriétaire, une mise à jour de la liste blanche et une revue de confidentialité.

## 5. Cycle de vie de session

États conceptuels :
- `CREATED` : session créée mais non ouverte à l'admission ;
- `OPEN` : admissions possibles selon politique ;
- `CLOSING` : nouvelles admissions bloquées, sorties en cours ;
- `CLOSED` : session terminée ;
- `EXPIRED` : session terminée par expiration ;
- `REVOKED` : accès d'un membre révoqué ; cet état peut concerner l'adhésion, pas nécessairement toute la session.

Transitions :
1. création autorisée par un profil actif ;
2. ouverture explicite avec visibilité et accès définis ;
3. invitation et réponse explicite du destinataire, ou admission via mécanisme d'accès approuvé ;
4. validation serveur de l'identité, du profil actif, du consentement, de la version et de la capacité de session ;
5. émission d'une adhésion aux permissions minimales ;
6. heartbeat/présence avec séquences monotones et expiration de bail ;
7. départ volontaire, révocation, expiration ou fermeture ;
8. retrait immédiat des droits et arrêt de diffusion au membre révoqué.

Les délais, capacités, politique d'égalité et durée de rétention ne sont pas fixés ici : ils dépendent de décisions produit, de contraintes techniques et de mesures ultérieures. Ne pas transformer un timeout réseau en suppression ou modification de campagne.

## 6. Consentement, visibilité et autorisation

- Le créateur choisit une politique de visibilité parmi les options approuvées ; aucune valeur par défaut n'est inventée dans ce contrat.
- Une invitation ne vaut pas acceptation. Le destinataire peut accepter ou refuser sans effet sur sa campagne.
- L'admission est contrôlée côté service, même si le client masque déjà l'action.
- Le membre peut quitter à tout moment ; la révocation doit empêcher les publications et lectures ultérieures.
- Les changements de visibilité et les révocations s'appliquent au point d'effet autoritaire, pas uniquement à l'interface.
- Un blocage entre comptes doit être vérifié lors de la création d'invitation, de l'admission et de la diffusion ; la portée et la priorité des paramètres de blocage restent à arbitrer avec le propriétaire.
- Les demandes répétées doivent être idempotentes ; une même clé avec un contenu différent est un conflit, non une nouvelle action.
- L'hôte ne peut pas contourner un refus, un blocage ou une révocation.

## 7. Isolation technique et flux d'événements

Le canal social ne doit pas être branché directement sur le bus d'événements de campagne. Il ne doit publier que des événements sociaux typés, tels que `MemberJoined`, `PresenceUpdated`, `EmoteSent`, `MemberLeft`, `MembershipRevoked` et `SessionClosed`.

Les domaines de campagne ne doivent pas s'abonner à ces événements comme déclencheurs de quête, dialogue, PNJ, rencontre, inventaire ou sauvegarde. Une future interaction métier commune (échange, défi) doit invoquer son service métier dédié avec un consentement explicite et une autorisation séparée ; elle ne doit pas être exécutée par un simple message de présence.

Mesures conceptuelles obligatoires :
- partitionnement logique par session et contrôle d'appartenance à chaque lecture/écriture ;
- identifiants publics temporaires, non réutilisables entre sessions sans décision ;
- validation de schéma, taille, fréquence et séquence côté serveur ;
- contrôle d'autorisation à chaque opération, pas uniquement à la connexion ;
- révocation/fencing vérifiés au point d'effet ;
- limitation de débit et détection des abus ;
- aucune confiance dans le client pour déclarer son identité, sa membership, sa position valide ou ses permissions ;
- journaux d'audit minimisés, sans contenu de campagne ni secrets.

## 8. Déconnexion, reconnexion et cohérence

- Une perte de transport fait passer la présence à un état transitoire non connecté ; elle ne change aucune donnée de campagne.
- Une adhésion ne peut être restaurée qu'après réauthentification et revalidation de son état, de la version de session, de la révocation et du profil actif.
- Les mises à jour de présence utilisent une séquence/version afin d'écarter les messages anciens ou rejoués.
- Une reconnexion ne rejoue pas automatiquement les emotes, invitations ou actions sociales expirées.
- La reprise d'une session fermée ou expirée est refusée ; une nouvelle session suit un nouvel identifiant.
- Une déconnexion du créateur ne doit pas transférer automatiquement ses privilèges à un visiteur. La continuité ou fermeture de session est une décision produit encore ouverte.
- Les erreurs, pertes d'accusé et réponses inconnues ne doivent pas entraîner de mutation de campagne ni de duplication d'action sociale.

## 9. Confidentialité, conservation et abus

La présence doit appliquer la minimisation des données, la limitation de finalité et une durée de conservation définie avant implémentation. Les snapshots de présence et identifiants temporaires ne doivent pas devenir un historique de déplacement persistant par défaut.

Les points à arbitrer :
- durée de vie des invitations, sessions, memberships et traces ;
- visibilité par défaut et choix disponibles ;
- règles de blocage, signalement et modération ;
- traitement des mineurs et paramètres de confidentialité applicables ;
- journalisation minimale, accès support et suppression ;
- comportement lors de suspension, suppression ou changement de profil ;
- politique de transfert de rôle de l'hôte ou fermeture de session.

Ces choix ne peuvent être déduits du contrat technique seul. Aucune politique légale ou de modération n'est réputée approuvée par ce document.

## 10. Matrice de conformité et scénarios futurs

| ID | Exigence | Scénario d'acceptation documentaire / futur test | Résultat attendu |
|---|---|---|---|
| PRES-01 | Isolation de campagne | A et B partagent une session ; A interagit avec un PNJ/objet/quête de sa campagne | Aucun état, événement, journal ou sauvegarde de B ne change |
| PRES-02 | Isolation inverse | Répéter l'action de B vers A | Aucun état, événement, journal ou sauvegarde de A ne change |
| PRES-03 | Non-divulgation | B tente d'accéder aux sauvegardes, Pokémon, inventaire et quêtes de A via les API sociales | Refus autorisé ; aucune donnée privée révélée |
| PRES-04 | Liste blanche | Envoyer un champ non autorisé dans une mise à jour de présence | Rejet ou suppression explicite selon politique contractuelle ; aucune propagation |
| PRES-05 | Consentement | Invitation refusée ou expirée, puis tentative de rejoindre | Admission refusée |
| PRES-06 | Révocation | Un membre est révoqué pendant une connexion active | Lectures/écritures ultérieures refusées au point d'effet |
| PRES-07 | Rejeu | Rejouer une mise à jour avec séquence ancienne ou une clé idempotente conflictuelle | Message ancien ignoré/rejeté ; conflit signalé |
| PRES-08 | Déconnexion | Perdre le transport puis se reconnecter après expiration/révocation | Aucune adhésion restaurée sans revalidation |
| PRES-09 | Hôte | Le créateur se déconnecte ; un visiteur tente d'obtenir ses privilèges | Aucun privilège transféré implicitement |
| PRES-10 | Cloisonnement événements | Publier un événement social pendant une quête active | Aucun consommateur de campagne ne déclenche une mutation |
| PRES-11 | Versionnement | Client de version incompatible tente de rejoindre | Refus ou mode explicitement compatible ; aucune conversion silencieuse |
| PRES-12 | Rétention | Session fermée et délai de rétention atteint | Données temporaires purgées selon politique approuvée, campagne intacte |

Ces scénarios sont des critères candidats, pas des tests exécutés. Les résultats attendus ne prouvent pas que le système les satisfait.

## 11. Correspondance aux exigences et documents

| Exigence | Traitement dans ce contrat |
|---|---|
| NET-07 / NET-08 | Le transport local Android et Bluetooth reste distinct et non choisi ; ce contrat ne revendique aucune compatibilité |
| NET-09 | Liste blanche, snapshot, séquence et cycle de présence |
| NET-10 / NET-11 | Isolation stricte des campagnes et non-propagation des événements sociaux |
| NET-12 | Liste blanche d'actions sociales et consentement |
| NET-13 | Authentification, autorisation, anti-rejeu, validation et révocation |
| NET-14 | Déconnexion, reconnexion, expiration et absence d'effet sur la campagne |
| NET-15 | Visibilité, confidentialité, minimisation et décisions de rétention |
| NET-16 | Contrat logique indépendant du moteur ; compatibilité client réelle à vérifier plus tard |

## 12. Décisions propriétaires requises

1. Options de visibilité et politique par défaut.
2. Limites de membres et durée/expiration d'une session.
3. Politique de transfert de rôle ou fermeture si l'hôte quitte.
4. Portée et priorité du blocage, signalement et modération.
5. Règles applicables aux mineurs et contrôles de confidentialité.
6. Durées de conservation et contenu des journaux.
7. Catalogue des actions sociales communes et conditions de consentement.
8. Politique de compatibilité de versions et de reprise.
9. Définition de l'espace social visuel et relation avec la carte/campagne, sans permettre d'interactions de campagne partagées implicites.

Aucune de ces décisions n'est prise par P2 dans le présent document.

## 13. Limites et état de validation

- Document conceptuel seulement ; aucun schéma API, protocole, fournisseur, stockage, broker ou transport n'est sélectionné.
- Aucun code, prototype, service, compte, infrastructure ou asset n'a été créé ou modifié.
- Aucun test pratique, audit de sécurité, test d'isolation, de charge, de reconnexion ou de compatibilité Web/Android n'a été exécuté.
- La revue croisée P1 reste nécessaire pour confirmer la fidélité aux règles fonctionnelles et à l'expérience de présence prévue.
- Les décisions propriétaires listées au §12 restent ouvertes.

**Conclusion P2.11 :** le modèle logique de confidentialité, d'isolation et de cycle de vie est désormais détaillé. La sous-étape reste ouverte jusqu'à la revue croisée, l'arbitrage des décisions propriétaires pertinentes et la réconciliation des contrats dépendants.