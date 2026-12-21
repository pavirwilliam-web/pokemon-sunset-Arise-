# Réconciliation d'architecture — audit multijoueur IA2

Date : 21 décembre 2026  
Statut : synthèse d'intégration documentaire ; propositions à examiner par le propriétaire.  
Périmètre : confrontation de l'audit IA2 multijoueur, de sa vérification croisée et des documents d'architecture existants.  
Limites : aucun moteur, backend, fournisseur, protocole ou stockage n'est sélectionné ; aucun code, service, prototype, test pratique ou déploiement n'a été réalisé.

## 1. Documents examinés

- `IA2_MULTIPLAYER_FEASIBILITY_AUDIT.md` — capacités et limites documentaires des solutions d'identité, cloud, transactions, temps réel et réseau local.
- `IA2_MULTIPLAYER_MODEL_CROSSCHECK.md` — comparaison indépendante du modèle compte/profil/sauvegarde et des exigences NET-01 à NET-16.
- `ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md` — modèle conceptuel compte, profil, installation, session et sauvegarde.
- `CLIENT_SERVICE_CONTRACTS.md` — responsabilités et échanges conceptuels entre clients et services.
- `LOGICAL_GAME_ARCHITECTURE.md` — domaines et modules du jeu.
- `TECHNICAL_REQUIREMENTS_MATRIX.md` — exigences NET-01 à NET-16.
- `ARCHITECTURE_DECISION_REGISTER.md` — registre des décisions ouvertes et des arbitrages réservés au propriétaire.
- `ARCHITECTURE_CANDIDATE_COMPARISON_MATRIX.md` — comparaison préparatoire des moteurs, backends et sessions locales.

## 2. Conclusion de la confrontation

**Aucune contradiction fondamentale n'a été identifiée.** Les documents convergent sur les invariants suivants :

1. Un compte commun aux clients Web et Android est distinct des profils de campagne.
2. Un compte possède au maximum trois profils indépendants ; cette limite relève des règles métier et doit être protégée contre les créations concurrentes.
3. Les sauvegardes doivent être versionnées, validées et récupérables ; une stratégie aveugle « dernière écriture gagnante » est inacceptable pour l'état de campagne.
4. Les échanges persistants doivent être validés par une autorité fiable, atomiques et idempotents.
5. Les combats en ligne ont besoin d'une règle d'autorité, de validation des équipes/actions et de finalisation du résultat.
6. La Présence parallèle partage uniquement des données sociales autorisées ; chaque campagne reste privée.
7. Le réseau local Android est un sous-système distinct du backend Internet ; Wi-Fi est prioritaire à étudier, Bluetooth reste optionnel.
8. Les services gérés fournissent des primitives, pas les règles Pokémon propres au projet.

L'audit IA2 apporte principalement des preuves documentaires et des limites technologiques. Le modèle de ChatGPT apporte davantage de précision sur la structure logique des données et la lignée de sauvegarde. La vérification croisée confirme leur complémentarité.

## 3. Éléments déjà correctement couverts — pas de réécriture nécessaire

Le modèle `ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md` contient déjà :
- les quatre concepts compte, profil, installation et session ;
- la limite de trois profils ;
- l'identifiant d'installation révocable sans identifiant matériel persistant ;
- les révisions de sauvegarde avec parent, schéma, compatibilité et intégrité ;
- la comparaison de la révision de base avec la tête cloud ;
- la préservation des états divergents et de la dernière révision valide ;
- le bail d'écriture comme piste non sélectionnée ;
- l'isolation des campagnes et la séparation présence/campagne ;
- l'autorité des services pour sauvegardes, échanges et combats ;
- les exigences d'export, suppression, rétention et sécurité.

Ces éléments sont donc **déjà documentés conceptuellement**. Ils ne sont ni implémentés ni validés par des essais.

## 4. Compléments à intégrer dans la prochaine révision des contrats

Les compléments ci-dessous précisent les contrats ; ils ne prescrivent pas une pile technique.

### 4.1 Contexte d'identité et de session

Toute opération liée à une session doit faire distinguer :
- le compte authentifié ;
- le profil utilisé, dont le service vérifie la propriété ;
- l'installation cliente, révocable ;
- la session temporaire et son type (présence, échange, combat ou session locale).

Un identifiant de session ne confère jamais, à lui seul, un droit de lecture ou d'écriture sur un profil. Les participants et droits sont vérifiés à chaque opération sensible.

### 4.2 Création concurrente des profils

Le plafond de trois profils doit être appliqué dans une opération atomique côté service. Deux requêtes concurrentes ne doivent pas pouvoir créer un quatrième profil. Le nom d'affichage ne constitue jamais une clé d'identité.

### 4.3 Synchronisation et bail d'écriture

Conserver le contrôle de révision parent/tête cloud même si un bail d'écriture est éventuellement retenu. Le bail :
- reste une hypothèse à comparer, pas une décision ;
- doit avoir expiration et récupération après crash ;
- doit traiter perte réseau, progression hors ligne, horloge et prise de contrôle concurrente ;
- ne remplace ni les contrôles de version ni la récupération de conflit.

Ne jamais écraser la dernière sauvegarde valide par une révision partielle, incompatible ou issue d'une branche divergente non arbitrée.

### 4.4 Machines d'état et idempotence

Les contrats doivent décrire séparément les cycles de vie et reprises pour :
- synchronisation/sauvegarde ;
- échange ;
- combat ;
- présence/invitation ;
- session locale.

Pour toute commande rejouable, utiliser une identité d'opération stable, un résultat durable récupérable et une règle explicite en cas de répétition. Un délai d'attente client ne doit pas être interprété comme la preuve que l'opération serveur a échoué.

### 4.5 Échanges

Le service doit revérifier les deux profils et les Pokémon concernés au moment du commit. Les réservations, confirmations, expirations, annulations et reprises après coupure restent à spécifier. Le transfert des deux côtés est atomique : tout ou rien.

### 4.6 Combats

Deux modèles restent ouverts :
- serveur qui exécute ou arbitre la résolution ;
- simulation déterministe vérifiable, avec versionnement strict et autorité de validation.

La décision dépend du niveau anti-triche, des règles B1–B8, de la charge serveur, de la latence et de la capacité à exécuter la même logique côté service. Un transport pair-à-pair ne constitue pas une autorité de résultat.

### 4.7 Présence parallèle

Définir une liste blanche explicite des données sociales publiées (par exemple avatar, position sociale, orientation/animation minimale, emotes et état de connexion). La fréquence, la visibilité, la rétention et le niveau de précision de la position restent à arbitrer.

Les requêtes de présence ne doivent jamais exposer les quêtes, dialogues, PNJ, rencontres, inventaires, équipes, Pokémon, monnaies ou sauvegardes. Les interactions de campagne sont résolues uniquement dans le profil de leur initiateur.

### 4.8 Hôte local non fiable

L'hôte Android peut coordonner la découverte et le transport d'une session locale, mais ne devient pas automatiquement une autorité de confiance pour :
- comptes et authentification ;
- sauvegardes cloud ;
- échanges persistants ;
- résultats compétitifs ;
- progression d'un autre profil.

Il faut définir les fonctions disponibles sans Internet et celles qui restent désactivées faute d'autorité distante.

### 4.9 Confidentialité et cycle de vie des données

Ajouter aux contrats opérationnels les règles à définir pour :
- révocation d'une installation sans suppression du compte ;
- visibilité et blocage social ;
- export et suppression d'un profil ;
- fermeture du compte ;
- conservation des journaux d'échange et de combat ;
- expiration des données de présence ;
- rétention des sauvegardes de récupération.

Aucune durée de conservation ou règle juridique n'est fixée dans cette synthèse.

## 5. Faisabilité documentaire des familles technologiques

| Domaine | Capacités relevées par IA2 | Limite déterminante | État |
|---|---|---|---|
| Identité | Supabase Auth et Firebase Authentication ont des SDK/flux Web et Android documentés | Parcours exact inscription APK → connexion Web et récupération à valider dans le jeu | Candidats, non sélectionnés |
| Données cloud | Firestore offre persistance hors ligne Web/Android ; Supabase fournit PostgreSQL, RLS et Realtime | Firestore last-write-wins sur un même document ; Supabase ne fournit pas à lui seul la synchronisation offline métier | Comparaison nécessaire |
| Transactions | PostgreSQL permet des transactions ; fonctions backend possibles | Algorithmes d'échange, autorisations, idempotence et récupération restent à construire | Faisable sous conception |
| Temps réel | WebRTC DataChannel, WebSocket et services Realtime sont des pistes | Signalisation, TURN éventuel, autorité métier, latence, coûts et confidentialité | À comparer |
| Présence | Supabase Realtime Presence/Broadcast et Firebase Realtime Database proposent des primitives | L'isolation Présence parallèle reste entièrement une règle applicative | À concevoir |
| Local Android | Nearby Connections, Wi-Fi Direct et NSD/mDNS sont des options documentées | Permissions, versions Android, appareils, découverte, dépendances Google Play et fonctionnement sans Internet à vérifier | Wi-Fi prioritaire |
| Bluetooth | API Android disponible ; Web Bluetooth limité et non universel | Ne pas promettre une session locale navigateur ↔ APK par Bluetooth | Option secondaire |

Aucune technologie n'a été connectée à Sunset Arise. Les capacités documentées ne constituent pas une preuve d'intégration, de performance ou de compatibilité réelle sur les appareils visés.

## 6. Mise à jour des décisions ouvertes

| Décision | État après audit | Travail restant |
|---|---|---|
| Backend (DEC-03) | Trois familles — géré, sur mesure, hybride — restent ouvertes ; audit disponible | Comparer coûts, quotas, portabilité, exploitation et exigences métier |
| Identité (DEC-04) | Supabase Auth et Firebase Authentication documentés comme candidats | Parcours Web/APK, récupération, sécurité et coût |
| Stockage (DEC-05) | PostgreSQL/Firestore et autres options restent à comparer | Taille des sauvegardes, transactions, historique, restauration, quotas |
| Synchronisation (DEC-06) | Révision parent/tête et conflits explicites à conserver ; bail candidat seulement | Définir protocole, offline, récupération et concurrence |
| Autorité combat (DEC-07) | Serveur autoritaire ou simulation vérifiable | Modèle de menace, B1–B8, latence, anti-triche et charge |
| Échange (DEC-08) | Atomicité et idempotence impératives | Machine d'état, réservation, expiration, confirmation, reprise |
| Temps réel (DEC-09) | WebRTC et WebSocket à comparer ; Realtime fournisseur possible | Signalisation, relais, latence, reconnexion, confidentialité |
| Présence (DEC-10) | Service social isolé ; données autorisées à définir | Liste blanche, fréquence, interpolation, visibilité, rétention |
| Joueurs/session (DEC-11) | Toujours arbitrage propriétaire | Objectif de capacité et coût |
| Wi-Fi local (DEC-12) | Nearby Connections, Wi-Fi Direct, NSD/mDNS à examiner | Compatibilité appareils/versions, permissions, mode sans Internet |
| Bluetooth (DEC-13) | Option secondaire ; navigateur non garanti | Décider si sa valeur justifie l'étude et les contraintes |
| Offline (DEC-14) | Progression locale possible sous réserve de conflits ; opérations distantes indisponibles hors autorité | Matrice des fonctions offline/dégradées |
| Confidentialité (DEC-18) | Besoins élargis par l'audit croisé | Visibilité, blocage, export, suppression et rétention |
| Migration (DEC-19) | Lignée et migration non destructive à conserver | Schémas, contenu compatible, restauration et rollback |

## 7. Éléments qui ne sont pas des décisions

Les points suivants restent explicitement **non choisis** :
- Supabase ou Firebase ;
- PostgreSQL ou Firestore ;
- WebRTC ou WebSocket ;
- architecture serveur autoritaire ou simulation vérifiable des combats ;
- Nearby Connections ou Wi-Fi Direct ;
- bail d'écriture ou mécanisme concurrent équivalent ;
- nombre maximal de joueurs par session ;
- région d'hébergement, plan tarifaire et budget ;
- inclusion effective du Bluetooth.

Les termes « priorité d'étude » et « candidat » ne signifient pas sélection.

## 8. Ordre de travail proposé après cette réconciliation

1. Intégrer les précisions de contrats ci-dessus dans une prochaine révision documentaire des contrats client/service.
2. Actualiser le registre de décisions pour refléter que l'audit IA2 et la vérification croisée sont désormais reçus.
3. Consolider les contraintes offline, confidentialité, capacité de session et appareils minimaux avec le propriétaire, en regroupant les arbitrages.
4. Après réception du scénario/Pokédex régional, vérifier les contraintes de contenu qui pourraient affecter le moteur et les versions de données.
5. Préparer une architecture cible indépendante des fournisseurs, avec options et risques clairement comparés.
6. Présenter cette architecture au propriétaire pour validation.
7. Ne commencer aucun développement, POC ou test pratique avant validation de l'architecture et autorisation explicite.

## 9. Références internes et techniques

- [Audit IA2 multijoueur](IA2_MULTIPLAYER_FEASIBILITY_AUDIT.md)
- [Vérification croisée IA2](IA2_MULTIPLAYER_MODEL_CROSSCHECK.md)
- [Modèle compte/profil/sauvegarde](ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md)
- [Contrats client/service](CLIENT_SERVICE_CONTRACTS.md)
- [Architecture logique](LOGICAL_GAME_ARCHITECTURE.md)
- [Matrice des exigences techniques](TECHNICAL_REQUIREMENTS_MATRIX.md)
- [Registre des décisions](ARCHITECTURE_DECISION_REGISTER.md)
- [Matrice de comparaison](ARCHITECTURE_CANDIDATE_COMPARISON_MATRIX.md)

Les sources techniques officielles et leurs URL sont recensées dans le rapport IA2.

---

**Fin de la réconciliation documentaire.** Aucun choix technique définitif, code, prototype, test pratique ou déploiement n'est effectué.
