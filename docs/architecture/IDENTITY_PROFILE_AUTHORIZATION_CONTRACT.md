# Contrat conceptuel d'identité et d'autorisation des comptes et profils

**Projet :** Pokémon Sunset Arise  
**Statut :** proposition documentaire — non implémentée, non testée et non approuvée comme conception technique définitive.  
**Portée :** règles d'identité, d'autorisation, de propriété des profils, d'installations et de sessions pour les clients Web et Android.  
**Dépendances :** `CLIENT_SERVICE_CONTRACTS.md`, `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md`, `IDENTITY_PROFILE_SAVE_SECURITY_THREAT_MODEL.md`.

## 1. Objectif et vocabulaire

Ce contrat fixe les garanties métier minimales qui doivent rester vraies quelle que soit la technologie d'identité ou de stockage retenue.

- **Compte** : identité principale du joueur, commune au navigateur et à Android.
- **Profil** : partie indépendante appartenant à un seul compte ; maximum de trois profils actifs par compte.
- **Installation** : instance cliente enregistrée (navigateur ou installation Android), révocable indépendamment du compte et des profils.
- **Session d'authentification** : contexte temporaire établissant que le client agit au nom d'un compte.
- **Session de jeu/sociale** : contexte de présence, d'échange ou de combat ; elle ne remplace jamais l'authentification du compte.
- **Opération sensible** : action qui crée, supprime, restaure, transfère ou modifie durablement des données, des droits ou des ressources.

Les identifiants sont opaques. Un nom affiché, un identifiant de profil fourni par le client ou une présence sociale ne constitue jamais une preuve de propriété.

## 2. Invariants obligatoires

1. Un compte authentifié ne peut accéder qu'à ses propres profils, sauf accès interne strictement autorisé et audité.
2. Un profil appartient à un seul compte. Son propriétaire ne peut pas être changé par une simple mise à jour de métadonnées.
3. Un compte possède au maximum trois profils actifs ; le quota est contrôlé atomiquement par l'autorité Profil.
4. Les identifiants de compte, profil, installation et session sont distincts et non interchangeables.
5. Une session expirée, révoquée ou invalide ne permet aucune nouvelle opération protégée.
6. La révocation d'une installation ou d'une session ne supprime ni le compte ni ses profils.
7. La suppression d'un profil ne modifie jamais les autres profils du compte.
8. Les opérations sensibles vérifient l'autorisation au moment de leur effet durable, pas seulement à l'ouverture de l'écran ou à la création de la requête.
9. Le client ne choisit jamais lui-même son rôle, son propriétaire, ses permissions ou le résultat d'une vérification d'accès.
10. La présence sociale et les sessions de jeu ne donnent aucun accès implicite aux sauvegardes, équipes, inventaires ou données privées de campagne.

## 3. Matrice d'autorisation conceptuelle

| Acteur | Ressource | Accès autorisé | Interdit |
|---|---|---|---|
| Client non authentifié | Parcours public de création/connexion/récupération | Opérations publiques limitées | Lire ou modifier compte, profil ou sauvegarde |
| Compte authentifié | Ses propres métadonnées de compte | Lire et modifier les champs autorisés | Modifier les identifiants internes ou les preuves de sécurité |
| Compte authentifié | Ses profils | Lister, créer dans la limite, renommer, demander suppression | Accéder aux profils d'un autre compte |
| Session valide liée au compte | Un profil de ce compte sélectionné | Lire/écrire selon les droits et règles du service | Changer le propriétaire ou contourner le quota |
| Installation enregistrée | Son propre état d'association | Consulter ses métadonnées et demander sa révocation | Révoquer arbitrairement une autre installation |
| Session sociale | Données publiques explicitement autorisées | Présence et interactions sociales de la session | Lire campagne, sauvegarde, équipe, PC, inventaire ou monnaie |
| Opérateur interne autorisé | Ressource selon fonction et motif | Accès limité, contrôlé, journalisé et révisable | Accès général non justifié ou invisible |

Cette matrice exprime les permissions métier. Les rôles techniques, scopes et mécanismes de délégation restent à définir.

## 4. Contrôles par opération

### 4.1 Création de compte et ouverture de session

- Vérifier la preuve d'authentification avec le mécanisme retenu.
- Ne jamais révéler si une adresse ou un identifiant est déjà enregistré au-delà des réponses publiques décidées.
- Créer un contexte de session associé au compte authentifié, à l'installation et au contexte client minimal nécessaire.
- Ne jamais accepter un `account_id` envoyé par le client comme preuve d'identité.
- Ne pas inclure de secret d'authentification dans les journaux, erreurs, URL ou données analytiques.

### 4.2 Sélection et accès à un profil

Chaque lecture ou écriture de profil doit vérifier côté service :
1. la validité de la session ;
2. l'identité du compte portée par cette session ;
3. l'existence du profil ciblé ;
4. l'appartenance du profil à ce compte ;
5. le droit correspondant à l'opération ;
6. l'état du profil (actif, suppression en cours, supprimé ou récupération autorisée).

Un identifiant de profil deviné, copié depuis un autre appareil ou reçu via une invitation sociale ne contourne aucune de ces vérifications.

### 4.3 Création et quota des profils

- La création doit être atomique vis-à-vis du quota de trois profils actifs.
- Deux créations concurrentes ne peuvent pas faire dépasser le quota.
- Une réponse perdue suivie d'une répétition avec le même identifiant d'opération ne crée pas un doublon.
- Les profils supprimés, archivés ou en récupération doivent être comptabilisés selon une politique explicite à définir ; le service ne doit pas interpréter silencieusement leur statut pour libérer une place.
- Le nom de profil n'est ni unique à l'échelle globale ni un identifiant d'autorisation.

### 4.4 Renommage et suppression

- Le renommage exige une session valide et la propriété vérifiée ; il ne change pas l'identifiant du profil.
- La suppression exige une confirmation explicite liée au profil ciblé et à une opération identifiable.
- La suppression doit être idempotente et ne doit jamais cibler plusieurs profils par défaut.
- La période de récupération, la rétention et l'effacement définitif restent à arbitrer.
- Une suppression en cours doit bloquer les écritures ordinaires incompatibles.

### 4.5 Installations et révocation

- Une installation est associée à un compte après authentification réussie.
- Le compte peut consulter des métadonnées minimales de ses installations et demander la révocation d'une installation autorisée.
- Une révocation doit empêcher l'installation concernée d'ouvrir de nouvelles sessions protégées ; l'invalidation des sessions déjà émises doit suivre une politique de propagation à définir.
- Une installation révoquée ne peut pas supprimer ou réinitialiser les profils.
- L'identifiant d'installation ne constitue pas à lui seul un facteur d'authentification.

### 4.6 Sessions et renouvellement

- Les sessions ont une durée de validité et un état contrôlé par le service.
- Le renouvellement ne peut être accepté qu'à partir d'une preuve de renouvellement valide et non révoquée.
- La rotation, la détection de réutilisation, l'expiration, la révocation et la propagation entre services doivent être spécifiées avant implémentation.
- Les erreurs d'authentification ne doivent pas divulguer de secrets ni d'informations internes.
- Les délais de propagation de révocation et les garanties hors ligne restent des décisions ouvertes.

## 5. Concurrence, répétition et changement d'état

Toute commande qui modifie durablement un compte, un profil ou une installation doit inclure conceptuellement :
- une identité d'opération stable pour la déduplication ;
- le compte et la ressource ciblés ;
- la version de contrat ;
- une précondition de version ou d'état lorsque nécessaire ;
- le résultat explicite et corrélable.

Le service doit vérifier les droits et les préconditions au point d'effet. Une répétition ne doit pas exécuter deux fois la même mutation. Une modification concurrente doit être rejetée ou signalée comme conflit ; elle ne doit pas écraser silencieusement un état plus récent.

## 6. Erreurs et réponses minimales

Les réponses doivent distinguer, sans fuite d'information :
- authentification absente ou invalide ;
- session expirée ou révoquée ;
- ressource inexistante ou non accessible ;
- opération interdite ;
- conflit de version/état ;
- quota atteint ;
- confirmation requise ;
- opération déjà traitée ;
- indisponibilité temporaire.

Pour limiter l'énumération, « inexistant » et « appartenant à un autre compte » peuvent devoir produire une réponse publique identique. La politique exacte doit être fixée selon les parcours de compte.

## 7. Journalisation et confidentialité

- Journaliser les événements de sécurité nécessaires : ouverture/fermeture de session, renouvellement, révocation, refus d'accès, changement de profil et opérations administratives.
- Associer les événements à des identifiants de corrélation et aux identifiants internes minimaux.
- Ne jamais journaliser mots de passe, jetons, secrets de renouvellement ou sauvegardes complètes.
- Restreindre l'accès aux journaux, définir leur rétention et protéger leur intégrité.
- Éviter de placer des données privées de campagne dans les événements de présence ou les diagnostics clients.

## 8. Cas de contrôle à couvrir avant validation pratique

| ID | Scénario | Résultat exigé |
|---|---|---|
| ID-AUTH-01 | Requête sans session valide vers un profil | Refus sans divulgation de données |
| ID-AUTH-02 | Compte A demande le profil du compte B | Refus équivalent à une ressource non accessible |
| ID-AUTH-03 | Client falsifie le compte ou le propriétaire dans la charge utile | Identité issue de la session, champs falsifiés ignorés ou rejetés |
| ID-PROF-01 | Trois profils actifs puis tentative de quatrième création | Refus atomique |
| ID-PROF-02 | Deux créations concurrentes alors qu'il reste une place | Une seule création acceptée |
| ID-PROF-03 | Même création répétée avec le même identifiant d'opération | Un seul profil créé |
| ID-PROF-04 | Suppression d'un profil | Les autres profils restent inchangés |
| ID-SESS-01 | Utilisation d'une session révoquée | Refus selon la garantie de propagation définie |
| ID-SESS-02 | Installation révoquée tente une nouvelle session | Refus |
| ID-PRIV-01 | Session de présence demande une donnée de campagne | Aucune donnée privée retournée |
| ID-CONC-01 | Deux modifications concurrentes d'un même profil | Conflit explicite ou sérialisation cohérente, jamais écrasement silencieux |

Ces cas sont des exigences de validation futures, pas des tests exécutés.

## 9. Décisions toujours ouvertes

1. Fournisseur et méthode d'identité (mot de passe, fournisseur tiers, passkeys ou combinaison).
2. Politique de récupération et d'association/dissociation des identités.
3. Durées de session, renouvellement, rotation et délai maximal de révocation.
4. Modèle de rôles internes et procédure d'accès de support.
5. Politique de suppression, archivage, récupération et rétention des profils.
6. Traitement du quota en cas de suppression différée ou de restauration.
7. Mécanismes techniques de concurrence, transactions et déduplication.
8. Politique hors ligne : opérations autorisées localement et revalidation à la reconnexion.
9. Protection des données, export et suppression du compte selon les obligations applicables.

Aucun fournisseur, protocole, stockage, format de jeton ou durée chiffrée n'est sélectionné ici.

## 10. État et limites

Le contrat rend explicites les règles d'autorisation et les cas de validation attendus pour les comptes, profils, installations et sessions. Il complète les contrats clients et persistance sans les remplacer.

**Non réalisé :** implémentation, configuration d'identité, schéma physique, API définitive, POC, test de sécurité, test de concurrence, audit externe ou déploiement.  
**Prérequis restant :** revue de cohérence avec les contrats existants, arbitrage des politiques ouvertes, puis autorisation distincte avant toute validation pratique.
