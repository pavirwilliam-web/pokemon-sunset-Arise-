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
7. au point de promotion, comparer de nouveau de manière atomique `base_revision_id` à la tête cloud courante ; cette vérification est obligatoire même si une comparaison a déjà été faite avant ou pendant le transfert ;
8. si la base correspond toujours, promouvoir atomiquement la candidate comme nouvelle tête ; sinon, ne pas déplacer la tête, conserver la candidate comme branche récupérable et déclarer un conflit ;
9. confirmer au client avec l'identifiant de révision et le statut durable de l'opération.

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


### 7.1 Résultat inconnu et protection contre le double effet

Une absence de statut consultable ne prouve pas qu'une opération durable n'a jamais été acceptée. Le modèle distingue NOT_ACCEPTED (preuve autoritaire d'absence d'acceptation et d'effet), UNKNOWN_OPERATION (issue non déterminée) et STATUS_UNAVAILABLE (source de statut indisponible). Le client conserve l'intention et sa clé/empreinte d'origine ; il ne crée pas de mutation de substitution. Le rejeu automatique de la même intention n'est sûr que pendant une fenêtre de déduplication dont la garantie est explicitement assurée. Si cette fenêtre est expirée ou inconnue, récupération contrôlée, sans nouvelle mutation aveugle.

La durée de cette fenêtre et le minimum de preuves conservées restent soumis à DEC-46 ; le comportement de réconciliation après restauration d'infrastructure relève également de DEC-47. Aucun délai ni mécanisme de stockage n'est fixé.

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

## 14. Stratégie conceptuelle SAVE-04 — stockage navigateur et export/import

**Statut :** politique de conception proposée, indépendante du fournisseur ; non implémentée et non validée sur navigateur ou moteur. Elle fixe les garanties attendues sans choisir d'API de stockage ni de format binaire définitif.

### 14.1 Principe : trois niveaux de protection

1. **Copie locale de travail :** permet de reprendre la partie sur le même navigateur/appareil. Elle doit être écrite de manière à ne jamais remplacer la dernière copie locale valide par un état incomplet.
2. **Révision cloud :** dès que le compte est connecté, les révisions validées côté service constituent la référence de synchronisation multi-appareils. Une copie locale non synchronisée ne doit jamais écraser silencieusement une révision cloud plus récente.
3. **Export manuel :** fichier de secours contrôlé par le joueur, destiné à la récupération, au transfert volontaire et à l'archivage. Il complète le stockage local et cloud ; il ne les remplace pas.

La progression solo peut rester jouable hors connexion dans les limites définies par le jeu. Les opérations qui exigent une autorité distante (échange, combat en ligne, validation cloud) restent indisponibles hors connexion. Une exportation ne transforme pas une sauvegarde locale en résultat compétitif certifié.

### 14.2 Politique de stockage local navigateur

- Le stockage doit être persistant autant que le navigateur et l'appareil le permettent, mais ne doit jamais être présenté comme garanti contre l'effacement, le manque d'espace, la navigation privée, les politiques de nettoyage ou la désinstallation.
- Une base structurée et transactionnelle côté navigateur est le candidat conceptuel à étudier ; IndexedDB peut être comparé au stockage fichier fourni par le moteur, sans le sélectionner à ce stade. Éviter de considérer `localStorage` comme stockage principal de sauvegardes volumineuses.
- Le jeu doit détecter et traiter les erreurs de quota, refus d'écriture, données illisibles et stockage indisponible. L'échec doit être visible et ne doit pas être annoncé comme une sauvegarde réussie.
- Une nouvelle sauvegarde locale est préparée séparément, vérifiée, puis promue comme copie courante. La dernière copie valide est conservée jusqu'à la promotion réussie. Si la plateforme le permet, garder au moins une révision locale précédente ; le nombre exact dépendra des quotas et de l'arbitrage OWNER-TGT-09.
- La sauvegarde locale identifie toujours le compte logique, le profil, la lignée, la révision parente, les versions de schéma/contenu/règles et l'état de synchronisation. Les données de profils différents ne sont jamais mélangées.
- Prévoir une information claire sur la dernière sauvegarde locale réussie, la dernière synchronisation cloud confirmée et l'existence éventuelle de changements non synchronisés.
- Les politiques navigateur de persistance renforcée (si disponibles) peuvent être évaluées après sélection du moteur et des navigateurs cibles ; elles ne doivent pas être supposées acquises.

### 14.3 Contenu logique du fichier d'export

Le format final reste à choisir. Quel que soit le conteneur, l'export doit inclure au minimum :
- une enveloppe/manifest lisible par le système avec identifiant de format et version ;
- identifiants opaques de compte/profil et de lignée, sans donnée d'authentification ;
- date de création de l'export et révision source ;
- version du schéma de sauvegarde, du contenu du jeu et des règles pertinentes ;
- contenu de sauvegarde cohérent et complet pour le profil exporté ;
- tailles et empreintes d'intégrité des composants, avec algorithme identifié dans le manifeste ;
- indication de compatibilité ou de migration requise lorsque connue.

Ne jamais exporter les mots de passe, jetons d'accès/renouvellement, clés privées, secrets d'administration ou données d'autres joueurs. Les journaux techniques et historiques sociaux ne sont pas inclus par défaut. Le fichier est un élément privé : l'interface avertit le joueur de le conserver dans un emplacement sûr et de ne pas le partager publiquement.

### 14.4 Parcours d'export

1. Le joueur ouvre la gestion du profil et choisit explicitement **Exporter cette sauvegarde**.
2. L'interface identifie clairement le profil sélectionné et la date/révision exportée.
3. Le système construit un instantané cohérent ; il n'exporte pas un état partiellement écrit ni une transaction métier en cours.
4. Il vérifie la structure, les tailles et les empreintes avant de proposer le fichier.
5. Le navigateur déclenche le téléchargement ou le partage via les mécanismes réellement disponibles. Si cette étape échoue, l'interface indique l'échec ; elle ne prétend pas que le fichier a été créé.
6. Le joueur reçoit un récapitulatif : profil, révision, date, version et avertissement de confidentialité.

L'export doit pouvoir être demandé hors connexion si une copie locale valide existe. Dans ce cas, le fichier porte explicitement l'état « non synchronisé » et la révision cloud connue au moment de l'export, le cas échéant.

### 14.5 Parcours d'import et de restauration

1. Le joueur choisit explicitement **Importer une sauvegarde** et sélectionne un fichier.
2. Le système vérifie le type, la version d'enveloppe, les limites de taille, la structure, les empreintes, les références internes et les versions requises avant toute modification durable.
3. Il affiche un aperçu : profil source, lignée, date, révision, versions et éventuelle incompatibilité. Les identifiants de fichier ne constituent jamais une preuve de propriété ni une autorisation.
4. Le joueur choisit le profil cible parmi ses profils accessibles. Par défaut, l'import vers un autre profil est refusé ; une duplication volontaire, si elle est un jour autorisée, doit être une opération distincte qui crée une nouvelle lignée et ne remplace jamais la cible.
5. Le système vérifie la compatibilité et détermine si une migration est nécessaire. Une version inconnue, plus récente ou non migrable est refusée sans altérer la sauvegarde courante.
6. L'import est préparé comme une restauration candidate/branche séparée. Il ne remplace pas directement la dernière révision valide.
7. Si le compte est connecté, le service compare la révision source/parent à la tête cloud du profil cible. En cas de divergence, il préserve les deux états et demande une résolution explicite ; aucune fusion automatique de Pokémon, objets, argent, équipe, quêtes ou événements n'est présumée sûre.
8. Après confirmation, le service ou le mécanisme local autorisé promeut la restauration comme nouvelle révision, avec identifiant d'opération idempotent et trace de provenance.
9. En cas d'échec à n'importe quelle étape, la révision active précédente reste récupérable et l'interface indique clairement le résultat.

Un fichier importé ne peut pas autoriser à lui seul les opérations compétitives. Les propriétés, échanges, récompenses et résultats de combat doivent être validés par leur service métier. Les données importées qui ne peuvent pas être vérifiées restent hors des opérations compétitives jusqu'à résolution.

### 14.6 Cas de récupération

| Situation | Comportement attendu |
|---|---|
| Cache/stockage navigateur effacé, compte connecté | Recharger la dernière révision cloud valide ; signaler toute progression locale non synchronisée qui ne peut être récupérée. |
| Stockage local indisponible ou quota atteint | Ne pas annoncer la sauvegarde comme réussie ; préserver la dernière copie valide et proposer une synchronisation cloud ou un export si disponible. |
| Appareil perdu, compte récupéré | Restaurer le profil depuis le cloud ; un export externe peut servir de secours si aucune révision cloud suffisante n'existe. |
| Fichier incomplet/corrompu | Refuser l'import sans toucher au profil cible ; expliquer que l'empreinte ou la structure est invalide. |
| Fichier d'une version plus ancienne migrable | Préparer une nouvelle révision migrée ; garder l'original et la dernière révision valide jusqu'à confirmation. |
| Fichier plus récent ou incompatible | Refuser la promotion ; conserver le fichier et les données existantes sans rétrogradation destructive. |
| Import vers le mauvais profil | Bloquer par défaut ; aucune substitution silencieuse de profil. |
| Import pendant une transaction ou synchronisation | Refuser ou différer l'opération jusqu'à un état stable ; ne jamais interrompre une transaction en cours. |
| Deux branches locales/cloud divergentes | Préserver les deux branches et demander une décision explicite ; pas de fusion automatique. |

### 14.7 Sécurité et confidentialité du fichier

- Le fichier ne contient aucun secret de session ni jeton réutilisable.
- Les empreintes détectent une corruption accidentelle, mais ne prouvent pas l'authenticité ni la légitimité du contenu.
- Le chiffrement du fichier au repos peut être proposé comme option après arbitrage UX/sécurité ; s'il dépend d'un mot de passe joueur, l'oubli de ce mot de passe doit être clairement présenté comme pouvant rendre l'archive irrécupérable. Aucun mécanisme de chiffrement ni de récupération de clé n'est choisi ici.
- Toute restauration cloud nécessite une session authentifiée et l'autorisation sur le profil cible ; le service contrôle les versions et les champs sensibles.
- Les fichiers temporaires, aperçus et copies de travail doivent être supprimés selon une politique définie après usage, dans les limites des capacités du navigateur.

### 14.8 Décisions encore réservées au propriétaire ou à l'architecture cible

- Format de fichier et algorithme d'intégrité.
- Export en clair, chiffrement optionnel ou obligatoire, et parcours de récupération de clé.
- Nombre de copies locales et nombre de révisions cloud conservées.
- Taille maximale d'un export et comportement pour un fichier trop volumineux.
- Export manuel seul ou export automatique additionnel.
- Autorisation éventuelle de dupliquer une sauvegarde vers un autre profil.
- Durées de rétention, suppression, obligations juridiques et coût.
- API de stockage locale et compatibilité par navigateur/moteur.

**Conclusion SAVE-04 :** le parcours fonctionnel de secours est désormais défini au niveau conceptuel. Le stockage local navigateur reste potentiellement évictable ; le cloud est la référence multi-appareils après synchronisation confirmée ; l'export manuel constitue une sauvegarde indépendante. Aucun format, fournisseur, API ou seuil n'est sélectionné et aucune validation pratique n'est effectuée.

## 15. Persistance des résultats de combat en ligne (NET-06)

La séparation entre état vivant du match et conséquences persistantes est détaillée dans `BATTLE_AUTHORITY_MODEL_AND_RESULT_COMMIT.md`.

- L'état de combat en cours appartient à une seule autorité logique par match. Il ne constitue pas une sauvegarde de campagne modifiable par les clients.
- Le résultat final porte un identifiant stable (result_id), l'identifiant de match, les participants autorisés, les versions des règles/données/simulateur, la séquence finale et une référence d'audit.
- Le domaine de profil vérifie l'origine autorisée, l'éligibilité, l'appartenance des profils et l'absence de résultat déjà consommé.
- Les conséquences persistantes (récompenses, statistiques, classement ou progression autorisée) sont appliquées au plus une fois. Une répétition avec le même result_id renvoie le statut déjà connu.
- Un résultat produit mais dont le commit n'est pas confirmé est repris avec le même identifiant ; un commit réussi dont l'accusé est perdu est consulté, jamais appliqué une seconde fois.
- Un résultat déclaré par le client, une session expirée ou une réponse tardive non liée à la session active ne peut pas être accepté comme preuve officielle.
- Les journaux, snapshots, preuves minimales et durées de rétention restent à choisir selon le mode de combat et les règles de confidentialité.

**Statut :** garantie métier et frontière de responsabilité documentées ; mécanisme de stockage/transaction physique non choisi, non implémenté et non testé.


## 16. Raccordement du contrat détaillé Battle Authority

Le détail des garanties de session et de résultat est désormais spécifié dans `BATTLE_AUTHORITY_DETAILED_CONTRACT.md` §§6, 7 et 12.

Précisions de cohérence :
- « état de session éphémère » décrit son cycle de vie métier et sa non-promotion en sauvegarde de campagne ; cela n'interdit pas une journalisation/sauvegarde technique temporaire durable pendant la fenêtre de reprise du match ;
- les snapshots et journaux du match appartiennent au domaine Combat/Battle Authority, avec une durée de conservation à décider ; ils ne sont pas des révisions de campagne du profil ;
- seul le résultat validé et les conséquences explicitement autorisées traversent la frontière vers le domaine Profil ;
- le `result_id` et l'empreinte du résultat permettent une reprise idempotente ; une réponse perdue conduit à consulter le statut, jamais à réappliquer la récompense ;
- les garanties d'atomicité restent des garanties métier. La transaction physique, ou le protocole durable outbox/inbox si plusieurs domaines sont impliqués, dépend du stockage et du fournisseur qui seront choisis.

La présente section complète §15 sans choisir de technologie, de rétention, de fournisseur ou de mécanisme de stockage.

**Statut :** alignement documentaire ; journalisation, restauration, transactions et idempotence non testées.


## 17. Référence croisée Battle Authority — fixtures et revue P2.10

Les garanties de session, journal, RNG, résultat et commit sont détaillées dans `BATTLE_AUTHORITY_DETAILED_CONTRACT.md`. La revue de cohérence entre les contrats est consignée dans `P2_10_BATTLE_AUTHORITY_CROSS_REVIEW.md`. Les fixtures B1/B4 du catalogue CR-10 sont versionnées dans `BATTLE_AUTHORITY_FIXTURE_PACK_V1.md`.

Les fixtures sont des données de conformité documentaires ; elles ne constituent ni des enregistrements exécutables ni une preuve que le stockage ou le simulateur satisfait les invariants. Les mécanismes physiques de transaction, outbox/inbox, fencing, snapshots et restauration restent à sélectionner et à prouver après autorisation P5.

## 18. Suppression, rétention et récupération des objets persistants

Le cycle logique de suppression, les opérations en vol, la barrière anti-résurrection et le nettoyage des objets orphelins sont détaillés dans [PERSISTENCE_DELETION_RETENTION_AND_ORPHAN_RECOVERY.md](PERSISTENCE_DELETION_RETENTION_AND_ORPHAN_RECOVERY.md).

Cette extension complète les sections 3, 4, 7, 8 et 14 sans remplacer leurs règles :
- suppression d'une installation ≠ suppression d'un profil ≠ suppression d'un compte ;
- une demande de suppression doit établir un point de fencing empêchant les nouvelles mutations et les promotions retardées ;
- les opérations déjà commises sont réconciliées selon leur autorité métier ; une réponse perdue n'autorise pas une seconde mutation ;
- têtes, historiques, branches divergentes, candidates, transferts partiels, statuts d'opération, caches et projections doivent être inventoriés avant nettoyage ;
- suppression logique, rétention exceptionnelle et purge physique sont des états distincts ;
- les copies sur appareils hors ligne et les exports déjà téléchargés ne peuvent pas être présentés comme effaçables à distance ;
- aucune durée de rétention, fenêtre de récupération ou méthode de purge n'est décidée.

**Statut :** modèle documentaire proposé ; DEL-01 à DEL-12 sont des décisions candidates non approuvées. Aucun processus de suppression ou de purge n'est implémenté ni testé.


## 19. Interverrouillage du cycle de vie avec sync, restauration et migration

Le protocole détaillé figure dans `CLOUD_SYNC_CONFLICT_RESOLUTION_PROTOCOL.md` §15 et le contrat client/services dans `CLIENT_SERVICE_CONTRACTS.md` §28. Cette section fixe le raccordement au modèle général de persistance.

- Une candidate de sauvegarde, une branche hors ligne ou une migration préparée ne confère aucun droit durable de mutation ; l'état d'autorisation du profil est revalidé au point de promotion.
- Le fencing du profil et la promotion de la tête cloud doivent être ordonnés. Une promotion commitée avant fencing reste un résultat consultable et entre dans l'inventaire de suppression ; un fencing effectif avant commit interdit la promotion.
- Une restauration d'une révision historique est une nouvelle opération et une nouvelle révision uniquement pour un profil actif et autorisé. Après fencing, elle ne peut pas réactiver le profil.
- Une migration conserve sa source valide jusqu'à validation/promotion ; une candidate migrée non promue avant fencing est bloquée et traitée selon les règles d'inventaire/rétention.
- Au retour réseau, le client consulte d'abord les opérations de résultat inconnu avec leur identifiant d'origine, puis l'état de suppression du profil, avant de reprendre une écriture.
- Une copie locale hors ligne peut subsister selon les limites de la plateforme, mais ne peut pas être automatiquement promue ou fusionnée après suppression.
- Une sauvegarde d'infrastructure restaurée ne peut pas rouvrir les écritures avant réconciliation avec les suppressions et révocations durables intervenues depuis le snapshot.

Les axes de statut restent séparés : statut de transfert/promotion, statut de suppression du profil et statut de nettoyage/rétention ne sont pas interchangeables.

**Décisions ouvertes :** ordre physique fencing/commit, support durable des preuves anti-résurrection, rétention des clés/statuts, récupération après suppression, comportement des copies locales, coordination de migration et restauration d'infrastructure. Ces sujets dépendent de P4 et des arbitrages DEL/DEC propriétaires.

**Statut :** raccordement logique documenté ; aucune technologie, transaction, TTL, migration exécutable, restauration réelle, test ou POC choisi ou réalisé.


### 14.9 Provenance, révocation et limites d'un export déjà téléchargé

Un export manuel est une copie autonome contrôlée par le joueur, et non un droit d'accès persistant au compte ou au profil.

- Le manifeste doit identifier de manière unique l'export, le profil/lignée source, la révision source, la version du format et le contexte de synchronisation au moment de la création. Il doit distinguer une révision cloud confirmée d'une copie locale comportant des changements non synchronisés.
- L'identifiant d'export, les identifiants de compte/profil, la date, la révision et les empreintes servent à la provenance et à l'intégrité ; aucun de ces éléments ne constitue à lui seul une preuve d'identité, de propriété ou d'authenticité.
- Un export téléchargé peut être copié, modifié ou conservé hors du contrôle du jeu. Une suppression ou révocation ultérieure côté serveur ne peut pas garantir l'effacement ni l'invalidation de toutes les copies déjà téléchargées. L'interface doit l'expliquer avant l'export et ne jamais promettre une révocation distante.
- Aucune expiration automatique du fichier n'est présumée : une date de création n'est pas une date d'expiration. Une éventuelle politique d'expiration, de chiffrement obligatoire ou de révocation vérifiable exige un arbitrage propriétaire et un mécanisme explicitement conçu ; aucun n'est choisi ici.
- L'import d'un export ancien ou issu d'un profil supprimé/fencé ne réactive jamais la source. Lorsque la cible cloud est accessible, son état et son autorisation sont vérifiés avant toute promotion. Si la cible est supprimée/fencée, la promotion est refusée même si le fichier est structurellement valide.
- Hors connexion, un import peut au plus rester une candidate locale non confirmée selon les capacités du client ; il ne doit pas être présenté comme une restauration cloud autorisée ni être promu à distance avant réauthentification, vérification du statut du profil et comparaison de la tête cloud.

### 14.10 Contrôles renforcés du parcours d'import

Les règles suivantes précisent §14.5 sans créer de format ni de protocole technique définitif :

1. **Aperçu de provenance :** afficher l'identifiant d'export, le profil/lignée source, la révision, la date, les versions et l'état synchronisé/non synchronisé. Les champs de provenance restent des déclarations de fichier, jamais des preuves d'autorisation.
2. **Cible explicite :** l'acteur authentifié est dérivé de la session ; le service vérifie que le profil cible appartient au compte et reste actif. Le joueur confirme le profil exact et l'effet de remplacement/restauration. L'import inter-profil reste refusé par défaut ; une duplication éventuelle est un flux séparé, explicitement approuvé, créant une nouvelle lignée.
3. **Absence de fusion implicite :** un fichier provenant d'une autre lignée ne se fusionne pas avec la campagne cible. Si la provenance ou la parenté ne permet pas une restauration sûre, le système refuse ou maintient une branche isolée jusqu'à décision explicite ; il ne combine pas automatiquement Pokémon, objets, monnaie, équipe, PC, quêtes, drapeaux narratifs ou récompenses.
4. **Anti-rejeu :** chaque tentative durable d'import/restauration possède un identifiant d'opération stable et une empreinte canonique du contenu et de la cible. Même identifiant + même empreinte = statut/résultat existant ; même identifiant + charge différente = refus. Une nouvelle tentative volontaire est une nouvelle opération et exige une confirmation explicite.
5. **Validation sémantique :** au-delà du conteneur et des empreintes, chaque domaine valide les champs dont il est propriétaire avant promotion : espèces/formes, capacités/attaques, objets, quantités, monnaie, équipe/PC, progression, récompenses, quêtes et événements selon les règles et versions applicables. Un hash ne rend pas légitime un contenu modifié.
6. **Migration isolée :** la version source, la version cible et la transformation appliquée sont traçables. La migration produit une candidate distincte ; la source et la dernière révision cible valide restent intactes jusqu'à validation métier et promotion autorisée. Une migration échouée ou non prise en charge n'entraîne aucune rétrogradation.
7. **Concurrence :** si la tête cloud cible a changé depuis la révision parent/source connue, préserver la candidate et la tête courante, puis déclarer un conflit. Une restauration validée crée une nouvelle révision dans la lignée cible ; elle ne déplace pas la tête vers le passé.
8. **Suppression et récupération :** la restauration normale concerne uniquement un profil actif et autorisé. Une éventuelle récupération après suppression est un processus distinct, avec décision propriétaire explicite ; aucun fichier exporté, cache ou snapshot historique ne peut l'autoriser à lui seul.
9. **Échec sûr :** tant que toutes les validations et la promotion ne sont pas confirmées, conserver la dernière révision cible valide. Le client distingue fichier sélectionné, candidate reçue, candidate validée, conflit, promotion confirmée et opération au résultat inconnu.

### 14.11 Cas documentaires supplémentaires — export/import

| ID | Scénario | Résultat exigé |
|---|---|---|
| SAVE-IMPORT-01 | Export local contenant des changements non synchronisés | Le manifeste et l'aperçu signalent explicitement l'état non synchronisé ; aucune autorité cloud n'est revendiquée. |
| SAVE-IMPORT-02 | Export téléchargé puis profil source supprimé/fencé | Le fichier ne réactive pas la source ; aucune promotion vers la source supprimée n'est possible. |
| SAVE-IMPORT-03 | Import hors ligne puis retour réseau | La candidate locale reste non confirmée ; réauthentification, statut du profil et tête cloud sont vérifiés avant toute promotion. |
| SAVE-IMPORT-04 | Identifiant d'opération rejoué avec même empreinte puis empreinte différente | Le premier rejouage retourne le résultat connu ; une charge différente sous la même clé est refusée. |
| SAVE-IMPORT-05 | Export valide structurellement mais ressources métier falsifiées | Les domaines concernés rejettent les valeurs illégitimes ; l'intégrité du fichier n'est pas assimilée à une légitimité métier. |
| SAVE-IMPORT-06 | Import vers un profil frère ou un autre compte | Refus par défaut ; aucun transfert de propriété ni mélange de lignées. |
| SAVE-IMPORT-07 | Import ancien alors que la tête cible a avancé | Conflit explicite ; tête valide et candidate restent séparées. |
| SAVE-IMPORT-08 | Migration interrompue ou non prise en charge | Source et dernière révision valide conservées ; aucune candidate partielle n'est promue. |
| SAVE-IMPORT-09 | Export déjà téléchargé après demande d'effacement | L'interface ne prétend pas pouvoir effacer ou révoquer à distance la copie externe. |
| SAVE-IMPORT-10 | Restauration demandée après fencing | Refus de promotion ; seule une procédure distincte de récupération post-suppression, si approuvée, pourrait être examinée. |

Ces cas sont des critères de conformité documentaires à rattacher aux futures campagnes P5/P9 après choix de la pile et GO distinct. Ils ne sont ni exécutés ni une autorisation de test.


### 14.12 Périmètre minimal et confidentialité des exports

L'export est limité aux données du profil sélectionné qui sont nécessaires à la restauration d'une campagne. Il suit le principe contractuel d'une liste blanche, à établir et réviser avec les propriétaires de domaines ; aucune collecte exhaustive des données accessibles au client n'est présumée. La présente section définit les catégories admissibles et exclues, pas encore l'inventaire exhaustif des champs.

- Les secrets d'authentification, mots de passe, jetons de session/renouvellement, clés privées, secrets d'installation et preuves d'autorisation sont exclus.
- Les données d'autres profils/comptes, secrets de service, journaux internes non nécessaires et états opérationnels temporaires ou dérivés sont exclus, sauf justification de restauration documentée.
- Le fichier ne transporte ni propriété de compte, ni identité authentifiée, ni droits compétitifs, ni autorisation d'écriture. Ces éléments sont réévalués à partir de la session et des autorités responsables lors de l'import.
- L'aperçu doit expliquer le périmètre du fichier et distinguer données de campagne, provenance déclarée et droits qui ne sont pas transférables.
- Les domaines restent propriétaires de la définition des données de campagne nécessaires ; cette clause ne fige pas encore la liste exhaustive des champs ou le format.

| ID | Scénario | Résultat exigé |
|---|---|---|
| SAVE-IMPORT-11 | Export d'un profil contenant des secrets de session, secrets d'installation ou données de profils frères accessibles au client | Les secrets et données hors périmètre sont exclus ; l'export ne transporte aucun droit ni preuve d'autorisation. |
| SAVE-IMPORT-12 | Import d'un fichier qui déclare une identité, un droit compétitif ou une autorisation serveur | Ces déclarations ne restaurent aucun droit ; les autorisations sont recalculées depuis la session et les autorités métier. |

Ces cas sont documentaires et non exécutés. La liste exacte des champs exportables, les contrôles de confidentialité du format et leur vérification automatisée restent à définir avant implémentation.


### 7.2 Curseur et état local comme point de reprise

Le curseur de synchronisation n'est pas une simple mesure de réception : il atteste que le client dispose d'un état local récupérable correspondant à la séquence contiguë indiquée, dans le flux et l'époque concernés. Un événement reçu mais non appliqué ou non persisté ne fait pas avancer le curseur. L'état local doit être rendu récupérable avant l'avancement durable du curseur ; après crash, le rejeu doit être idempotent.

Un instantané de resynchronisation est lié à une frontière explicite de séquence du même flux. L'installation de l'instantané et du checkpoint forme un point de reprise logique ; les événements postérieurs sont ensuite rejoués. Si le curseur est invalide, d'une autre époque ou si l'historique manque, le client exige un nouvel instantané cohérent au lieu de sauter les séquences absentes. Le curseur ne remplace jamais le contrôle d'autorisation ni l'état autoritaire du domaine métier.


### 4.5 Restauration d'une branche comme nouvelle révision

Une branche conflictuelle ou une révision historique sélectionnée est une source, jamais une tête à réactiver directement. Toute restauration prépare une candidate distincte, conserve la source immuable et déclare comme parent la tête cloud courante observée. Au commit, la tête attendue est comparée de nouveau de manière atomique à la tête courante, avec revalidation de l'autorisation, du fencing, de l'intégrité et de la compatibilité. Si la tête a changé, la résolution échoue en conflit sans déplacer la tête ; le joueur doit revoir explicitement son choix depuis l'état courant. Une résolution confirmée crée une nouvelle révision enfant de la tête antérieure, avec provenance vers la source choisie et identifiant d'opération stable. La restauration ne réécrit jamais l'historique ni ne fait reculer le pointeur de tête.

## 20. Compatibilité des versions de sauvegarde, de contenu et de client

Cette section complète §§4.4, 14.5, 14.10 et 19, et renvoie au protocole cloud sync §19 ainsi qu'au contrat client/services §33.

Une sauvegarde n'est pas compatible sur la seule base de son numéro de schéma. Le contexte à vérifier distingue le schéma/format de sauvegarde, les paquets de contenu et leurs dépendances, les règles de jeu/progression, ainsi que le build et les capacités du client. Les définitions statiques (Pokédex, formes, attaques, capacités, objets, cartes, quêtes et autres contenus) sont versionnées indépendamment des instances possédées par le joueur.

Avant chargement avec mutation, import, restauration ou promotion :
- déterminer si le lecteur, le validateur métier et la cible comprennent les versions et dépendances déclarées ;
- reconnaître une migration seulement si une chaîne source→cible explicitement prise en charge existe ;
- refuser ou isoler les données incompatibles sans remplacer les références inconnues par des valeurs par défaut ;
- préserver la source et la dernière révision valide jusqu'à validation métier et promotion autorisée ;
- distinguer une lecture seule réellement sûre d'un chargement qui pourrait muter ou normaliser les données. Si cette garantie n'existe pas, exiger la mise à niveau ou une récupération assistée.

Les transformations sont isolées sur une candidate et traçables par versions source/cible et identité de transformation. Les interruptions ne rendent pas une candidate partielle valide. Une migration inverse, un downgrade de client ou un retour à une ancienne version de contenu n'est pas automatiquement sûr ; toute correction après promotion produit une nouvelle révision depuis la tête courante, sans recul de l'historique.

Les anciens appareils qui reviennent après une mise à jour doivent consulter la tête et sa compatibilité avant toute écriture. Une copie locale hors ligne incompatible reste intacte et non promue ; elle n'est ni supprimée ni fusionnée silencieusement. La capacité à conserver des champs inconnus de façon opaque dépend du format et devra être démontrée ; à défaut, les écritures sont bloquées plutôt que de perdre les données.

**Cas documentaires :** SYNC-30 à SYNC-38 dans CLOUD_SYNC_CONFLICT_RESOLUTION_PROTOCOL.md §19. Ils complètent SAVE-04, SAVE-12 et SAVE-15/16. DEC-48 reste ouverte ; aucune matrice de versions, politique de support, durée, technologie ou migration réelle n'est approuvée.

**Statut :** contrat de compatibilité et de préservation documentaire ; non implémenté et non testé.

## 21. Coordination des effets durables entre domaines

Cette section précise les critères d'atomicité logique des §§6, 15–16 et 19. Elle ne remplace pas les contrats spécialisés d'échange et de combat, et ne présume pas qu'une transaction physique unique soit disponible.

### 21.1 Enveloppe commune d'une opération inter-domaines

Toute opération durable qui exige plusieurs propriétaires de données doit déclarer avant son engagement :
- un identifiant d'opération stable et une empreinte canonique de l'intention/du périmètre ;
- un domaine initiateur et un coordinateur responsable du cycle de vie de l'opération ;
- chaque effet durable attendu, son domaine propriétaire et ses préconditions/version de base ;
- les validations et autorisations requises, avec les points où elles doivent être recontrôlées ;
- l'ordre logique des étapes, la frontière d'engagement métier et le résultat observable ;
- les preuves d'étape, statuts consultables, règles de répétition et chemin de reprise ;
- les éventuelles compensations autorisées, leurs limites et la preuve qu'elles ne peuvent pas annuler un effet déjà confirmé.

Un domaine ne modifie jamais directement les données possédées par un autre. Le coordinateur demande les effets aux propriétaires et corrèle leurs résultats ; il ne devient pas propriétaire de leur sens métier.

### 21.2 Préparation, engagement et visibilité

- Une étape préparée/réservée n'est pas un effet métier confirmé et ne doit pas être présentée comme tel.
- Les consommateurs ne voient un résultat terminal réussi qu'après preuve que tous les effets requis par l'opération sont durables et cohérents.
- Si une transaction physique commune existe et est retenue, elle doit inclure les données métier nécessaires, le résultat idempotent et les événements/outbox associés dans la même unité de commit.
- Si les domaines ne partagent pas cette transaction, un protocole durable de coordination doit rendre chaque étape récupérable et idempotente. L'opération reste en cours/non confirmée tant que l'ensemble des effets requis n'est pas prouvé.
- Une étape durable suivie d'une panne avant l'enregistrement du statut global doit être retrouvée par son identifiant/empreinte ; la reprise consulte l'effet déjà commis et ne le répète pas.
- Une notification, un accusé réseau, un événement en mémoire ou une projection/cache ne constitue pas la preuve de commit. Les vues dérivées se reconstruisent depuis les faits durables et ne deviennent jamais une autorité concurrente.
- Les événements de domaine sont publiés après l'enregistrement durable de l'effet qu'ils décrivent ; leur publication peut être répétée avec un identifiant stable et les consommateurs doivent dédupliquer durablement.

### 21.3 Échec, compensation et résultats inconnus

Les états observables distinguent au minimum : non accepté avec preuve d'absence d'effet, accepté/en cours, engagé/commis, refusé sans effet, résultat inconnu nécessitant consultation, et récupération bloquée. UNKNOWN ou l'indisponibilité d'un service ne prouve jamais l'absence d'effet.

Une compensation n'est pas un rollback magique. Elle n'est admise que si le domaine propriétaire définit un effet inverse sûr, idempotent, autorisé et traçable ; elle ne doit ni supprimer une propriété déjà transférée/confirmée, ni annuler une récompense officielle déjà consommée, ni réécrire l'historique. Si aucun inverse sûr n'existe, l'opération reste en récupération contrôlée et les effets partiels ne sont pas présentés comme succès.

### 21.4 Cas d'application et frontières

- Campagne + synchronisation : une mutation de campagne validée et sa représentation dans la révision synchronisée doivent être réconciliables par un identifiant stable ; un statut « synchronisé » ne peut pas précéder la promotion cloud confirmée. Une tête cloud non promue n'annule pas automatiquement une mutation locale valide : elle reste explicitement locale/non synchronisée et récupérable.
- Échange : POKEMON_TRADE_TRANSACTION_CONTRACT.md reste propriétaire du tout-ou-rien des deux transferts et de son résultat.
- Combat + récompenses : BATTLE_AUTHORITY_DETAILED_CONTRACT.md reste propriétaire du résultat scellé et de la remise idempotente au domaine Profil.
- Suppression/révocation : le fencing et l'autorisation sont revalidés au point de chaque effet durable ; aucune étape retardée ne peut franchir la barrière.
- Présence et notifications : elles restent des projections éphémères et ne déclenchent pas seules une mutation persistante.

### 21.5 Cas documentaires de conformité

| ID | Scénario | Résultat exigé |
|---|---|---|
| SYNC-39 | Domaine A a durablement préparé/commis son étape, puis le coordinateur tombe avant statut global | Reprise par la même identité ; étape retrouvée sans double effet ; aucun succès global prématuré. |
| SYNC-40 | Deux domaines retournent des résultats différents ou l'un est indisponible | Opération non confirmée ; consultation/reprise contrôlée ; aucune conclusion par timeout. |
| SYNC-41 | Notification publiée avant preuve durable de l'effet | Violation ; le consommateur ne doit jamais traiter la notification comme commit. |
| SYNC-42 | Outbox livrée plusieurs fois ou consommateur redémarré | Déduplication durable ; aucun second effet métier. |
| SYNC-43 | Échec après un effet irréversible, compensation non définie | Pas de rollback fictif ; opération isolée en récupération contrôlée, sans succès annoncé. |
| SYNC-44 | Mutation locale valide mais promotion cloud non confirmée | Copie locale signalée non synchronisée ; tête cloud inchangée et aucune perte de la copie locale. |
| SYNC-45 | Fencing/révocation intervient entre deux étapes d'une opération | Toute étape ultérieure non autorisée est bloquée ; les effets déjà commis sont réconciliés selon leur propriétaire. |

Ces scénarios sont documentaires, non exécutés. Ils complètent SYNC-01 à SYNC-38 et les scénarios spécialisés TRADE/BA. Les mécanismes de transaction, journal, outbox/inbox, coordinateur, compensation, rétention et récupération physique restent à concevoir après arbitrages P4 et GO pratique distinct.


## 22. Restauration d'infrastructure : cohérence entre snapshots, opérations et événements

La restauration d'un stockage à un point temporel peut faire reculer le registre de coordination, une inbox, un curseur ou une outbox sans annuler les effets déjà appliqués dans un autre domaine. La restauration physique n'est donc pas une transaction métier inverse.

Avant réouverture des écritures, le périmètre restauré doit être isolé et rapproché des domaines propriétaires. Pour chaque opération potentiellement touchée, la réconciliation vérifie l'identité/empreinte, les effets attendus, les preuves durables par domaine, les statuts d'étapes, les messages publiés/consommés et les séquences/checkpoints/cursors. Le statut global n'est reconstruit qu'à partir de preuves suffisantes ; le coordinateur ou le snapshot restauré ne peut pas s'auto-certifier.

Les états de reprise doivent distinguer au minimum :
- effet durable prouvé et statut global à reconstruire ;
- absence d'effet prouvée et reprise éventuellement autorisée ;
- effets partiels dont la suite doit être récupérée par le propriétaire ;
- preuves manquantes, contradictoires ou inaccessibles, impliquant isolement et absence de mutation.

Les snapshots doivent être évalués quant à leur cohérence avec les opérations, étapes, outbox, inbox, identifiants de messages, séquences, checkpoints et curseurs. Si ces composants ou domaines sont restaurés à des points différents, aucune cohérence globale n'est présumée. Une restauration partielle par shard/zone/domaine reste isolée jusqu'à réconciliation de ses dépendances.

Les suppressions et révocations postérieures au snapshot demeurent des barrières : un état ancien ne peut pas annuler un fencing. Les têtes de campagne ne reculent pas ; les restaurations de branches suivent §4.5. Les échanges et récompenses de combat restent sous leurs contrats propriétaires spécialisés ; aucune opération ne doit être rejouée sur la seule base d'un curseur restauré.

La génération/contexte de restauration peut être consignée pour l'audit, mais aucun compteur global, journal, registre séparé, ordre de reprise ou mécanisme de réplication n'est approuvé ici. DEC-47 demeure ouverte. En l'absence de preuve indépendante suffisante, le statut reste indéterminé, l'opération est isolée et le service concerné n'accepte pas de mutation.

### 22.1 Cas documentaires

SYNC-46 à SYNC-56 du protocole cloud sync §21 couvrent le statut global en retard, les preuves contradictoires, les écarts outbox/inbox, les snapshots incohérents, la restauration partielle, les événements anciens, le fencing, les têtes de campagne et les frontières Trade/Battle. Ils sont documentaires et non exécutés.

## 23. Autorité, qualité et portée des preuves de reprise

La réconciliation post-restauration sépare la preuve d'un effet métier de la preuve de livraison/consommation de son événement. Chaque effet est attesté par son domaine propriétaire, avec identité/empreinte d'opération, référence d'effet, frontière de commit, portée d'ordre et contexte de validité. Le coordinateur recueille et rapproche ces preuves ; il n'est pas une autorité métier universelle.

Une opération composée n'est globalement commise que si tous les effets requis sont prouvés. Un état partiel reste partiel ; les effets déjà commis ne sont pas rejoués. L'absence, l'inaccessibilité, la péremption ou la contradiction d'une preuve ne démontre pas l'absence d'effet : l'opération reste indéterminée/isolée.

La matrice d'autorité et les résultats CONFIRMED_COMMITTED, CONFIRMED_NOT_APPLIED, PARTIAL, INDETERMINATE et CONTRADICTORY sont définis dans le protocole cloud sync §22. Ils s'appliquent à la campagne, aux collections de profil, aux trades, aux résultats/récompenses de combat, à la suppression/révocation et aux événements. Les contrats Trade et Battle Authority restent spécialisés ; les preuves des mutations profil restent nécessaires en complément.

Une preuve n'est pas valide uniquement parce qu'elle est signée, horodatée, présente dans un journal ou fournie par le coordinateur : autorité, intégrité, portée, lien causal, complétude et validité au point de décision doivent être établis. Aucun format cryptographique, protocole d'attestation, stockage, quorum ou journal n'est choisi. SYNC-57 à SYNC-64 sont documentaires et non exécutés.
