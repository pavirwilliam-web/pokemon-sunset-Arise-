# Cycle de vie des données, persistance et cohérence

**Projet :** Pokémon Sunset Arise  
**Statut :** complément documentaire à l'architecture logique — non implémenté, non testé et non approuvé comme conception technique définitive.  
**Portée :** cycle de vie des comptes, profils, sauvegardes, transactions et données éphémères ; règles de cohérence entre navigateur, APK Android et services.  
**Dépendances :** `ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md`, `CLIENT_SERVICE_CONTRACTS.md`, `LOGICAL_GAME_ARCHITECTURE.md`.

## 1. Objectif et invariants

Ce document rend explicites les frontières de persistance qui doivent être respectées quelle que soit la technologie finalement retenue.

Invariants déjà établis :
- Un compte commun est utilisable depuis le navigateur et l'APK Android.
- Un compte possède au maximum trois profils de jeu indépendants.
- Chaque profil conserve sa propre campagne, son équipe, son PC, son inventaire, sa progression et ses sauvegardes.
- Une campagne peut continuer localement en mode dégradé hors connexion, mais les opérations nécessitant une autorité distante restent indisponibles.
- Les sauvegardes locales et cloud sont reliées par des révisions ; une divergence n'est jamais résolue par écrasement silencieux.
- Les échanges en ligne sont atomiques ; un résultat compétitif en ligne doit être validé par une autorité fiable.
- La Présence parallèle ne partage ni ne modifie les données de campagne.
- Les données éphémères de présence et de session ne deviennent pas des données de sauvegarde par accident.

Ce document ne choisit ni base de données, ni format de sauvegarde, ni stockage objet, ni protocole, ni politique de rétention.

## 2. Classification des données et règles de persistance

| Classe | Exemples | Persistance attendue | Propriétaire logique | Règle de cohérence |
|---|---|---|---|---|
| Identité de compte | identifiant, méthodes d'authentification, état de sécurité | Durable | Compte | Accès authentifié ; aucune donnée de campagne dans le compte |
| Métadonnées de profil | identifiant, nom, apparence, statut, dates | Durable | Profil | Maximum trois profils actifs ; contrôle côté service |
| Campagne | position, temps de jeu, météo locale, quêtes, drapeaux narratifs, PNJ, événements | Locale + révisions cloud | Profil/campagne | Une lignée de révisions par profil ; pas de fusion implicite |
| Collection et économie | Pokémon, équipe, PC, objets, argent, récompenses | Locale + révisions cloud | Profil | Changements validés dans le contexte du profil ; transactions cohérentes |
| Référentiels statiques | espèces, formes, capacités, objets, règles | Versionnée avec le contenu du jeu | Publication de contenu | Une sauvegarde déclare les versions nécessaires |
| Ressources binaires | sprites, sons, cartes, interfaces | Paquet/manifeste versionné | Publication de contenu | Provenance, version et droits suivis séparément |
| Installation cliente | identifiant d'installation, plateforme, version, curseur de sync | Métadonnées limitées | Installation | Révocable sans supprimer compte ou profils |
| Présence sociale | avatar public, position sociale, emote, état en ligne | Éphémère | Session de présence | Liste blanche ; expiration ; jamais autorité de campagne |
| Session de jeu en ligne | participants, état temporaire, séquences | Éphémère pendant la session ; résultat minimal durable si nécessaire | Service de session/jeu | Reconnexion par état faisant autorité |
| Transaction d'échange | offre, confirmations, réservation, résultat | Durable le temps nécessaire à l'intégrité et à la reprise | Service d'échange | Commit tout-ou-rien et idempotence |
| Résultat de combat | règleset, résultat, preuve minimale, historique autorisé | À définir selon mode et politique | Service de combat | Ne pas accepter un résultat compétitif non vérifié |

La classification est logique : une même technologie physique peut héberger plusieurs classes, à condition que leurs droits, cycles de vie et règles d'accès restent séparés.

## 3. Cycle de vie d'un compte et de ses profils

### 3.1 Compte
1. Création via un mécanisme d'identité à choisir.
2. Association éventuelle d'identités de connexion supplémentaires selon une procédure sûre.
3. Utilisation du même compte sur Web et Android.
4. Consultation et révocation des installations/sessions.
5. Export ou suppression selon une politique à définir.

La révocation d'une installation ne supprime pas les profils. La suppression du compte ne doit pas être assimilée à la suppression d'un seul profil.

### 3.2 Profil
1. Création uniquement si le compte possède moins de trois profils actifs.
2. Attribution d'un identifiant opaque permanent, distinct du nom affiché.
3. Initialisation d'une nouvelle lignée de campagne.
4. Utilisation sur une installation autorisée.
5. Renommage éventuel sans changement d'identité.
6. Suppression seulement après confirmation explicite et selon une politique de récupération/rétention à définir.

Le contrôle du maximum de trois profils doit être atomique côté service. Deux demandes concurrentes ne peuvent pas créer un quatrième profil. La suppression d'un profil ne doit jamais toucher les deux autres.

### 3.3 Installation et changement d'appareil
Une installation possède un lien révocable avec le compte, mais n'est pas propriétaire de la progression. Après connexion sur un nouvel appareil :
- le client récupère les métadonnées de profils autorisés ;
- il identifie le profil choisi ;
- il compare la révision locale connue et la tête cloud ;
- il restaure, synchronise ou présente un conflit selon le résultat ;
- il ne copie jamais un état de profil vers un autre profil par défaut.

## 4. Cycle de vie d'une sauvegarde

Une sauvegarde logique représente un état cohérent d'un profil à un point donné. Son stockage physique (fichier complet, blocs, documents ou autre) reste ouvert.

### 4.1 Création locale
- Le client prépare un état de profil cohérent.
- Il associe l'état au bon `profile_id`, à la lignée de campagne, au schéma et aux versions de contenu/règles nécessaires.
- Il conserve la dernière copie locale valide jusqu'à validation de la nouvelle.
- Une interruption pendant l'écriture ne doit pas transformer un état partiel en sauvegarde valide.

La fréquence, les déclencheurs, la stratégie de journalisation et le format restent à définir après choix du moteur et examen des contraintes navigateur/mobile.

### 4.2 Proposition et promotion cloud
Une proposition de sauvegarde contient au minimum, conceptuellement :
- identifiant d'opération stable ;
- compte et profil ciblés ;
- identifiant de lignée ;
- identifiant de révision parente attendue ;
- version du schéma et du contenu ;
- taille/empreinte ou preuve d'intégrité adaptée ;
- contenu ou référence vers le contenu transféré.

Étapes logiques :
1. authentifier et autoriser ;
2. vérifier que le profil appartient au compte ;
3. vérifier le schéma, le contenu et l'intégrité ;
4. comparer la révision parente à la tête cloud ;
5. stocker la nouvelle révision comme candidate ;
6. vérifier que le stockage est complet et durable ;
7. promouvoir atomiquement la candidate comme nouvelle tête ;
8. confirmer au client avec l'identifiant de révision.

Une candidate incomplète, incompatible ou corrompue ne devient jamais la tête cloud. Si la réponse de confirmation est perdue, le client interroge le statut avec le même identifiant d'opération.

### 4.3 Révision et restauration
Chaque révision appartient à une seule lignée de profil et conserve une référence à sa parente. Une restauration ne réécrit pas l'historique : elle crée une nouvelle révision à partir de l'état choisi, avec une trace de l'opération de restauration. La durée et le nombre de révisions conservées restent ouverts.

### 4.4 Migration
Une migration :
- identifie explicitement la version source et la version cible ;
- valide que le client/service comprend les données ;
- produit une candidate distincte ;
- conserve la source jusqu'à validation de la candidate ;
- peut être annulée sans détruire la dernière révision utilisable.

Une mise à jour du jeu ne doit pas interpréter silencieusement une sauvegarde ancienne avec des règles ou données incompatibles.

## 5. Cohérence multi-appareils et progression hors ligne

### 5.1 Règle générale
Le même profil peut être utilisé sur plusieurs appareils, mais cela ne signifie pas que plusieurs copies divergentes peuvent écrire simultanément sans coordination. La règle d'écriture concurrente (bail, verrou logique, comparaison optimiste ou autre) reste à choisir.

### 5.2 Cas de synchronisation

| État observé | Réponse attendue |
|---|---|
| Aucun état local, cloud valide | Télécharger et vérifier la révision cloud |
| Local et cloud identiques | Continuer ; état synchronisé |
| Local fondé sur la tête cloud actuelle | Proposer/promouvoir une nouvelle révision après validation |
| Cloud plus récent que la base locale | Déclarer divergence ; préserver la copie locale avant toute restauration |
| Deux branches ont progressé hors ligne | Préserver les deux états ; demander une résolution explicite ou appliquer une fusion conçue et validée |
| Téléchargement interrompu | Garder la copie locale valide |
| Téléversement interrompu | Garder la tête cloud valide et reprendre avec le même identifiant d'opération |
| Client obsolète ou contenu incompatible | Bloquer l'écriture incompatible ; expliquer la mise à jour ou la récupération nécessaire |

Aucun mécanisme de fusion automatique des équipes, Pokémon, objets, monnaies, quêtes ou événements n'est présumé sûr.

### 5.3 Capacités disponibles hors ligne
La campagne solo peut continuer avec les données locales valides et les fonctions qui ne nécessitent pas une autorité distante. En revanche, tant qu'une règle technique fiable n'est pas définie :
- pas d'échange en ligne hors connexion ;
- pas de combat compétitif en ligne hors connexion ;
- pas de promotion cloud ni de confirmation de transaction sans service ;
- pas de validation d'un résultat compétitif par l'hôte local Android ;
- pas de synchronisation automatique qui écrase une branche cloud plus récente.

La disponibilité exacte des fonctionnalités solo hors ligne dépendra du moteur, du stockage local et des règles de sauvegarde validées.

## 6. Frontières transactionnelles

| Opération | Unité cohérente minimale | Résultat en cas d'échec |
|---|---|---|
| Création de profil | Contrôle du quota + création du profil + initialisation de sa lignée | Aucun profil supplémentaire |
| Promotion d'une sauvegarde | Vérification complète + création de révision + déplacement de la tête | Ancienne tête conservée |
| Restauration | Lecture de la révision choisie + création d'une nouvelle tête | Révision courante conservée |
| Échange | Retrait du Pokémon A + attribution à B + retrait du Pokémon B + attribution à A | Les deux côtés restent inchangés |
| Récompense de combat en ligne | Validation du résultat + application des conséquences autorisées au profil | Pas de récompense partielle ni double |
| Révocation d'installation | Révocation des accès de l'installation | Compte et profils conservés |
| Présence | Publication/expiration d'un état social | Aucune conséquence sur campagne |

Ces unités décrivent les garanties attendues, pas la disponibilité d'une transaction multi-enregistrements dans une technologie candidate.

## 7. Idempotence et reprise

Pour toute opération durable, l'identifiant d'opération doit être stable lors des répétitions. Le service doit pouvoir distinguer :
- opération jamais reçue ;
- opération reçue/en cours ;
- opération validée ;
- opération refusée ou annulée ;
- résultat inconnu côté client mais consultable côté service.

Un délai d'attente ne signifie pas que l'opération a échoué. Une réponse perdue après commit ne doit pas entraîner une deuxième création, un deuxième échange, une deuxième récompense ou une deuxième promotion de sauvegarde.

La durée de conservation des clés d'idempotence et statuts consultables est à définir en fonction du risque et du coût.

## 8. Suppression, export et rétention

Les politiques suivantes ne sont pas encore arbitrées, mais les frontières doivent être préservées :
- suppression d'un profil : portée limitée à ce profil et à ses données associées, selon les obligations de conservation applicables ;
- suppression du compte : traitement des profils, identités liées, appareils et données associées ;
- révocation d'une installation : retrait des accès futurs sans effacement de progression ;
- export : données du compte/profils accessibles au titulaire dans un format à définir ;
- données transactionnelles : conservation minimale nécessaire à l'intégrité, à la prévention des fraudes et au support, avec accès contrôlé ;
- présence : expiration rapide, durée exacte à définir ;
- journaux techniques : minimisation, absence de secrets, rétention limitée.

Aucune durée chiffrée n'est inventée ici. Les durées, obligations juridiques et procédures doivent être déterminées avant mise en production.

## 9. Protection et validation des données

Contrôles à spécifier lors de l'architecture technique :
- validation de taille, structure, schéma et références ;
- authentification et autorisation par compte/profil/session ;
- intégrité des sauvegardes et vérification des versions ;
- protection des transferts et des données stockées ;
- limites de débit et de taille ;
- protection contre rejeu et duplication ;
- séparation des environnements et des droits d'administration ;
- sauvegarde/restauration de l'infrastructure ;
- journalisation minimale des opérations critiques ;
- procédure de récupération testable avant lancement.

Une empreinte d'intégrité ne prouve pas à elle seule que le contenu est légitime : les champs sensibles et les changements de propriété doivent être validés par l'autorité métier appropriée.

## 10. Questions restant ouvertes

| Question | Pourquoi elle reste ouverte |
|---|---|
| Sauvegarde complète, incrémentale ou hybride ? | Dépend du volume, de la fréquence, du stockage et de la capacité de migration |
| Écriture unique ou bail multi-appareil ? | Dépend de l'expérience hors ligne et des capacités de coordination |
| Durée et nombre de révisions ? | Arbitrage coût/récupération |
| Fusion assistée ou choix entre branches ? | Aucune fusion de campagne n'est approuvée |
| Politique de sauvegarde locale navigateur/Android ? | Dépend du moteur, des quotas et des API disponibles |
| Format de sérialisation et migration ? | Dépend du modèle de données final et du moteur |
| Rétention/suppression/export ? | Arbitrages produit, opérationnels et juridiques |
| Données conservées après échange/combat ? | Dépend des besoins de support, historique et anti-abus |
| Local session Wi-Fi : état transitoire seulement ou effets persistants ? | Les droits de l'hôte ne sont pas définis ; aucun pouvoir d'écriture sur la campagne d'autrui n'est implicite |

## 11. Critères d'acceptation documentaires

Avant de considérer la conception de persistance suffisamment détaillée :
1. chaque donnée persistante a un propriétaire logique ;
2. chaque opération durable a une unité de cohérence et un résultat d'échec défini ;
3. chaque reprise d'opération sensible est idempotente ;
4. les révisions divergentes sont conservées sans écrasement silencieux ;
5. une migration/restauration préserve une révision valide récupérable ;
6. les trois profils restent isolés et le quota est atomique ;
7. la présence n'expose aucune donnée privée de campagne ;
8. les échanges et récompenses ne peuvent pas être partiellement appliqués ;
9. les limites du mode hors ligne sont explicites ;
10. les politiques de rétention, suppression, export et coûts sont identifiées comme décisions ouvertes.

## 12. État et suite

Cette étape complète le modèle de comptes/profils/sauvegardes et les contrats client-services. Elle ne les remplace pas et ne choisit pas une technologie.

**Non réalisé :** implémentation, schéma de base de données, format de sauvegarde, code, migration réelle, prototype, test, déploiement.

**Dépendances toujours ouvertes :** audit multijoueur IA2, décision technique finale, scénario et Pokédex régional pour les structures exactes de contenu.

**Suite documentaire :** consolider la matrice de traçabilité entre exigences de sauvegarde/réseau et ces contrats, puis réviser les arbitrages ouverts à la lumière du rapport multijoueur IA2 lorsqu'il sera livré.

## 13. Précisions de traçabilité des exigences SAVE et NET

La matrice détaillée de correspondance est disponible dans `REQUIREMENTS_CONTRACTS_PERSISTENCE_TRACEABILITY.md`.

Deux précisions sont importantes pour la suite :
- **SAVE-02 — moments sûrs de sauvegarde :** le modèle de révision et de promotion est défini conceptuellement, mais la liste des états où une sauvegarde manuelle ou automatique est permise doit être reliée aux états réels du jeu (transition, dialogue, combat, échange, événement, etc.). Elle ne peut pas être inventée avant la consolidation des règles et du scénario.
- **SAVE-04 — stockage navigateur et export/import :** avant mise en production, il faudra définir un parcours de secours complet : déclenchement explicite, sélection du profil cible, format/version, contrôle d'intégrité, protection du fichier, vérification de compatibilité, confirmation avant remplacement et conservation d'une révision valide en cas d'échec. Aucun format ou mécanisme technique n'est choisi ici.

Les autres écarts structurants restent : autorité du match et preuve du résultat (NET-06), politique détaillée de présence (NET-09/12), modèle de menace et cycle de vie des données sensibles (NET-13/15).

**Statut :** précisions documentaires uniquement ; aucun mécanisme de sauvegarde, export/import, test ou migration n'est implémenté.
