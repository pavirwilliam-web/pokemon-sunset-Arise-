# Protocole de validation pratique future — Pokémon Sunset Arise

**Date :** 21 décembre 2026  
**Statut :** protocole documentaire préparatoire uniquement. Aucun POC, prototype, test, import, intégration ou déploiement n'a été exécuté ou autorisé par ce document.  
**Référence étudiée :** GDevelop (client), Nakama (backend provisoire), Battle Engine Adapter avec Pokémon Showdown comme candidat de simulateur.

## 1. Objet et limites

Ce protocole transforme les lignes POC-01 à POC-14 de `ARCHITECTURE_CANDIDATE_COMPARISON_MATRIX.md` en essais futurs reproductibles, avec prérequis, critères de réussite, preuves à conserver et conditions d'arrêt.

Chaque résultat devra être classé séparément :
- **Réussi** : tous les critères obligatoires sont satisfaits et les preuves sont conservées.
- **Réussi avec réserve** : fonctionnement démontré, avec une limite non bloquante documentée.
- **Échoué** : au moins un critère obligatoire échoue.
- **Non exécuté** : aucune preuve n'a été produite.
- **Non applicable** : justification écrite et approbation du propriétaire requises.

Une capacité annoncée par un fournisseur, une capture d'écran ou un test isolé ne vaut pas validation de l'application Sunset Arise.

**Ce document n'autorise aucun test.** Chaque groupe d'essais nécessite un GO explicite du propriétaire, distinct de l'approbation de l'architecture provisoire.

## 2. Règles communes

1. Épingler les versions exactes du moteur, du backend, du simulateur, des SDK, des outils d'export, du navigateur et de l'appareil.
2. Définir les critères avant l'essai ; ne pas les modifier après observation pour déclarer un succès.
3. Utiliser des comptes et données fictifs, réinitialisables. Aucun secret ni compte personnel dans les preuves.
4. Conserver paramètres, journaux expurgés, captures pertinentes, versions et résultats.
5. Répéter les cas critiques : interruption, requête en double, reprise et conflit.
6. Distinguer ce qui est natif, fourni par un service externe, ajouté par du code spécifique ou simulé.
7. Ne pas importer de ressources ou de code tiers sans vérification des droits et autorisation distincte.
8. Toute déviation d'architecture ou de périmètre est enregistrée ; aucun contournement silencieux.

## 3. Préconditions globales

Avant le premier essai :
- périmètre et GO du propriétaire consignés ;
- environnement de test séparé de la branche et des données de production ;
- appareils, navigateurs, versions et conditions réseau définis ;
- données fictives et procédure de remise à zéro disponibles ;
- sécurité, confidentialité et conservation des preuves définies ;
- coûts, quotas, abonnements et services nécessaires approuvés ;
- procédure de retour arrière et suppression de l'environnement documentée.

Si une précondition manque, l'essai reste **bloqué**.

## 4. Ordre et critères des essais

### Phase A — Workflow et noyau d'aventure

| ID | Essai | Critères obligatoires de réussite |
|---|---|---|
| POC-01 | Workflow iPhone/cloud | Depuis l'iPhone, ouvrir, modifier, sauvegarder, versionner et restaurer un projet ; retrouver les changements après fermeture/réouverture ; identifier les étapes exigeant ordinateur ou cloud. |
| POC-02 | Carte, collisions, transitions | Déplacement tactile cohérent ; collisions ; portes/passages ; transition entre deux cartes ; reprise sans position incohérente. |
| POC-03 | PNJ, dialogue, quête | Interaction PNJ ; dialogue conditionnel ; événement exécuté selon sa condition et sans doublon ; progression conservée après sauvegarde/reprise. |
| POC-04 | Données Pokémon et combat | Charger les données ; combats simples et doubles ; cas représentatifs B1–B8 ; séparation résolution métier/affichage ; journal structuré et reproductible. |
| POC-05 | Sauvegarde et récupération | Sauvegarder, fermer, relancer ; interrompre une sauvegarde ; préserver la dernière révision valide ; détecter un format corrompu/incompatible sans écraser la copie valide. |

**Porte A :** si le workflow iPhone ou le noyau d'aventure échoue à un critère éliminatoire, suspendre la suite et documenter correction, coût et impact sur le choix du moteur.

### Phase B — Identité, cloud et opérations autoritaires

| ID | Essai | Critères obligatoires de réussite |
|---|---|---|
| POC-06 | Compte Web/Android commun | Créer un compte sur une plateforme et utiliser la même identité sur l'autre ; refaire le parcours inverse ; révoquer une session sans supprimer le compte. |
| POC-07 | Profils et synchronisation | Créer trois profils ; refuser un quatrième même avec requêtes concurrentes ; synchroniser sur deux appareils ; détecter deux révisions divergentes et préserver les deux états récupérables sans fusion silencieuse. |
| POC-08 | Échange atomique | Tester refus, acceptation, requête répétée et interruption à chaque étape critique ; transfert des deux côtés ou d'aucun ; aucune duplication, perte ou double validation. |
| POC-09 | Combat Web/Android | Session interplateforme ; équipes/actions validées par l'autorité retenue ; délai, abandon, déconnexion/reconnexion gérés ; un seul résultat final cohérent et aucune récompense dupliquée. |

**Porte B :** ne pas valider les opérations sensibles sans autorité serveur, idempotence, droits d'accès et récupération après interruption démontrés.

### Phase C — Présence et réseau local

| ID | Essai | Critères obligatoires de réussite |
|---|---|---|
| POC-10 | Présence parallèle | Avatars autorisés visibles ; dialogues, quêtes, PNJ, événements, rencontres, équipes, Pokémon, inventaires et sauvegardes restent privés ; quitter la session ne modifie aucune campagne. |
| POC-11 | Session Android Wi-Fi | Découverte/invitation contrôlée ; admission ; messages valides ; déconnexion/fin de session maîtrisée ; aucune écriture dans la campagne d'un autre joueur. |
| POC-12 | Bluetooth séparé | Permissions, découverte, compatibilité, stabilité, portée et limites évaluées ; comparaison au Wi-Fi ; décision explicite : retenu, optionnel ou abandonné. |

Le succès du Wi-Fi ne prouve pas le succès du Bluetooth. Le Bluetooth ne devient pas une exigence Web.

### Phase D — Livraison et performances

| ID | Essai | Critères obligatoires de réussite |
|---|---|---|
| POC-13 | Export et installation Android | APK généré par procédure documentée ; installation, lancement, fermeture et mise à jour sur appareils de test ; persistance et permissions vérifiées ; livraison reproductible depuis les sources épinglées. |
| POC-14 | Performance, mémoire et coûts | Mesures de chargement, fluidité, mémoire, taille des ressources, réseau et coût ; comparaison aux seuils approuvés avant l'essai ; conditions et répétitions consignées. |

Aucun seuil numérique de FPS, mémoire, temps de chargement, taille APK ou coût mensuel n'est inventé ici. Le propriétaire devra les approuver avant POC-14.

## 5. Couverture minimale du POC-04 — combats

Le POC doit couvrir des cas représentatifs, sans prétendre certifier toutes les combinaisons :
- combats simples et doubles ;
- dégâts, précision, priorité, statuts et changements de statistiques ;
- objets tenus/consommables et consommation d'action lorsque prévue ;
- EXP, Multi Exp, EV et arrondis ;
- capture en combat et capture directe hors combat comme flux distincts ;
- Dominants : restrictions et effet spécial ;
- Méga-Évolution et compatibilités ; Primo-Résurgence selon les règles validées ;
- absence de Téracristallisation ;
- reproductibilité des cas lorsque le hasard est contrôlable.

Les valeurs précises dépendent des spécifications B1–B8. Une ambiguïté bloque le cas concerné : le POC ne doit pas inventer une règle.

## 6. Preuves à conserver

Pour chaque essai : identifiant et répétition ; GO et périmètre autorisé ; date et environnement ; versions/configuration ; données de test ; étapes ; critères satisfaits/non satisfaits ; journaux expurgés et captures ; anomalies, limites et coûts ; verdict ; décision proposée (poursuivre, corriger, refaire, remplacer ou arrêter).

Un essai réussi n'autorise pas automatiquement le suivant. Les portes A, B, C et D nécessitent chacune une revue et un GO distincts.

## 7. Critères d'arrêt immédiat

Arrêter l'essai et préserver les preuves en cas de :
- perte ou altération d'une donnée qui devait rester protégée ;
- accès à un profil ou une campagne non autorisés ;
- duplication ou perte d'un Pokémon pendant un échange ;
- résultat de combat accepté depuis une source non fiable ;
- exposition d'un secret, jeton ou donnée personnelle ;
- coût ou abonnement non approuvé ;
- modification de la branche principale ou import hors périmètre ;
- dépendance à un ordinateur contredisant le workflow annoncé, sans alternative documentée.

## 8. Décisions réservées au propriétaire

À approuver avant les essais concernés : appareils minimums et navigateurs ; seuils de performance et budget ; fournisseurs et comptes de test ; UX de conflit et reprise ; portée du POC combat ; Bluetooth ; rétention des données de test ; GO de chaque phase et environnement.

## 9. État actuel

| Élément | État |
|---|---|
| Matrice POC-01 à POC-14 | Documentée dans la matrice de comparaison |
| Scénarios, critères et conditions d'arrêt | Détaillés dans ce protocole |
| Appareils et seuils | À décider |
| Fournisseurs et environnements | À approuver |
| Autorisation de POC | Non accordée par ce document |
| Tests pratiques Sunset Arise | Aucune preuve pratique recensée |
| Développement et intégration | Non autorisés |

**Conclusion :** le plan de validation est détaillé au niveau des scénarios, prérequis, critères et preuves attendues. Il reste entièrement préparatoire. Aucun POC ni développement ne commence avec cette publication.
