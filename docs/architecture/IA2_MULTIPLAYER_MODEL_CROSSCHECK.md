# IA2 — vérification croisée du modèle comptes/profils/sauvegardes

Date : 21 décembre 2026  
Statut : revue documentaire indépendante, après autorisation du propriétaire (« Go »).  
Périmètre : comparaison de `ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md`, de l'audit IA2 multijoueur et de la matrice des exigences NET-01 à NET-16.  
Limites : aucun fichier d'architecture existant modifié ; aucun fournisseur, protocole ou moteur sélectionné ; aucun code, service, prototype ou test exécuté.

## 1. Documents comparés

| Document | Rôle | Contrôle |
|---|---|---|
| `docs/architecture/ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md` | Modèle conceptuel compte, profil, appareil, session et sauvegarde | Lu sur `main` |
| `docs/architecture/IA2_MULTIPLAYER_FEASIBILITY_AUDIT.md` | Capacités et limites documentaires des solutions backend/réseau | Lu sur `main` |
| `docs/architecture/TECHNICAL_REQUIREMENTS_MATRIX.md` | Exigences NET-01 à NET-16 et invariant Présence parallèle | Lu sur `main` |

## 2. Conclusion générale

**Aucune contradiction fondamentale n'a été trouvée** entre le modèle logique de ChatGPT et les conclusions de faisabilité IA2. Les deux documents convergent sur les points structurants : compte multiplateforme distinct des profils, campagnes isolées, sauvegarde versionnée avec conflits explicites, opérations sensibles autoritaires, présence sociale séparée et Wi-Fi local Android à étudier avant Bluetooth.

Le modèle de ChatGPT est plus précis sur la structure des données et les invariants de sauvegarde ; le rapport IA2 est plus précis sur les capacités et limites des technologies candidates. Ils sont complémentaires, mais ne doivent pas être considérés comme une architecture cible validée.

**Résultat de revue : alignement conceptuel satisfaisant, avec compléments à intégrer à la prochaine révision de l'architecture et plusieurs décisions toujours ouvertes.**

## 3. Vérification détaillée des invariants

| Sujet | Modèle comptes/profils | Audit IA2 | Résultat |
|---|---|---|---|
| Compte commun Web/Android | Une identité partagée et persistante | Auth Web/Android documentée chez plusieurs fournisseurs | Aligné ; parcours croisé à tester ultérieurement |
| Maximum trois profils | Contrainte de compte, profils indépendants | Règle métier à imposer côté backend | Aligné ; exiger une création atomique concurrente |
| Appareils | Installation révocable distincte du compte | Plusieurs appareils/sessions à gérer | Aligné ; modèle conceptuel du document est plus précis |
| Sessions | Sessions temporaires distinctes des sauvegardes | Présence, trade, combat et local traités comme flux séparés | Aligné ; faire de la session un objet métier explicite dans les contrats API |
| Sauvegardes | Révisions, parent, intégrité, compatibilité, dernière version valide | Versionnement, conflits, reprise, sauvegardes valides | Aligné et renforcé par le modèle |
| Conflits | Comparaison de la révision de base avec la tête cloud ; pas de fusion aveugle | Risque last-write-wins et besoin d'arbitrage | Aligné ; le modèle fournit une règle concrète à conserver |
| Writer unique | Bail serveur ou mécanisme équivalent proposé, non choisi | Conflits multi-appareils signalés, mécanisme à définir | Complément utile à formaliser dans l'architecture cible |
| Migration | Versionnée, non destructive, conserve la version précédente | Migrations et restauration identifiées comme risques | Aligné ; prévoir essais de migration autorisés plus tard |
| Échanges | Transaction atomique, verrou/réservation, idempotence | Backend autoritaire, commit atomique, reprise après coupure | Aligné ; détails de réservation et expiration restent ouverts |
| Combats | Service autoritaire, règles, délais, abandon et reprise | Serveur autoritaire ou simulation déterministe vérifiable | Aligné ; choix du modèle d'autorité non résolu |
| Présence parallèle | Contexte social séparé de la campagne privée | Isolation par profil et présence sociale séparée | Aligné ; aucun partage implicite de campagne |
| Session Android locale | Hôte/session locale, Wi-Fi prioritaire, Bluetooth non présumé | Nearby Connections, Wi-Fi Direct, NSD ; Bluetooth secondaire | Aligné ; Android natif ne garantit pas une session Web ↔ APK locale |
| Sécurité/confidentialité | Révocation, autorisation, minimisation, suppression/export, anti-rejeu | Auth, RLS/règles, validation, chiffrement, abus | Aligné ; politiques de conservation et modèle de menace restent à détailler |

## 4. Compléments importants apportés par le nouveau modèle

Les éléments ci-dessous ne sont pas des contradictions ; ils précisent des décisions qui étaient plus générales dans l'audit IA2.

### 4.1 Quatre concepts plutôt que trois niveaux

Le rapport IA2 distinguait compte, profil et appareil. Le modèle ajoute explicitement la **session** comme quatrième concept avec durée de vie propre. Cette distinction est nécessaire : une session de présence, de combat ou d'échange ne doit pas être assimilée à une sauvegarde ou à un appareil.

À conserver : chaque session possède un identifiant, un but, des participants, un cycle de vie et une politique d'expiration. Son identifiant ne doit jamais conférer automatiquement l'accès à un profil.

### 4.2 Lignée de sauvegarde

Le modèle précise une lignée de campagne avec révision, parent, version de schéma, compatibilité de contenu, intégrité et dernière révision valide. C'est un raffinement important de la recommandation IA2 « versions + journal + restauration ».

À conserver :
- comparer la révision de base envoyée avec la tête cloud actuelle ;
- accepter une nouvelle révision uniquement après validation et stockage durable ;
- préserver l'état local divergent comme candidat récupérable ;
- refuser toute écriture partielle qui écraserait la dernière révision valide ;
- ne pas fusionner automatiquement Pokémon, inventaire, monnaie, quêtes ou flags narratifs.

### 4.3 Écrivain actif et bail

Le modèle propose un seul écrivain actif par profil, avec bail serveur ou mécanisme équivalent. L'audit IA2 avait signalé les conflits multi-appareils sans prescrire de mécanisme.

Ce mécanisme mérite une étude, mais **ne doit pas être retenu sans traiter** : expiration du bail, appareil qui s'éteint, perte réseau, jeu hors ligne, récupération d'un bail abandonné, horloge et concurrence de deux appareils. Un bail ne remplace pas la comparaison de révisions ni la récupération de conflit.

### 4.4 Installation d'appareil et confidentialité

Le modèle recommande un identifiant d'installation révocable et évite les identifiants matériels persistants. C'est un complément de minimisation de données à intégrer aux exigences NET-13/15. Les appareils doivent être révocables sans supprimer compte ni profils.

### 4.5 Export, suppression et rétention

Le modèle mentionne explicitement l'export/suppression de données, la distinction suppression de compte/suppression de profil, les sauvegardes et les durées de rétention. L'audit IA2 les avait identifiés comme décisions ouvertes, mais ne les avait pas détaillés.

À formaliser avant mise en service : conséquences d'une suppression de profil, suppression du compte, conservation légale/opérationnelle des transactions, durée des journaux de combat, rétention des données de présence éphémères et traitement des sauvegardes de récupération.

## 5. Matrice de couverture NET-01 à NET-16

| Exigence | Couverture dans le modèle | Couverture dans l'audit IA2 | Observation / action d'architecture |
|---|---|---|---|
| NET-01 Compte multiplateforme | Identité commune et récupération | Supabase/Firebase Auth documentés | Définir parcours et politique de liaison/récupération |
| NET-02 Trois profils | Relation compte → 0 à 3 profils | Contrôle backend requis | Contrainte transactionnelle et concurrence |
| NET-03 Progression multi-appareil | Révisions et copies locales/cloud | Services possibles, client offline à concevoir | Définir protocole de synchronisation |
| NET-04 Intégrité | Révision valide, intégrité, migration et reprise | Limites offline et conflits documentées | Définir stockage durable, historique et restauration |
| NET-05 Échanges | Transaction atomique et idempotence | PostgreSQL/transaction backend adaptés sous réserve | Définir machine d'état, réservation, expiration et reprise |
| NET-06 Combats | Autorité et résultat serveur | WebRTC/WebSocket et modèles d'autorité comparés | Choisir après décision sur anti-triche et règles B1–B8 |
| NET-07 Session locale | Hôte/session, isolation et admission | Nearby/Wi-Fi Direct/NSD documentés | Vérifier appareils et versions après autorisation |
| NET-08 Bluetooth | Option non présumée | API Android, Web Bluetooth limité | Garder optionnel ; ne pas promettre navigateur |
| NET-09 Présence | Données sociales éphémères | Presence/Broadcast/WebRTC documentés | Définir champs publiés, fréquence et durée de vie |
| NET-10 Isolation | Campagne privée par profil | Isolation backend requise | RLS/règles et tests négatifs par profil |
| NET-11 Interactions privées | Résolution dans le contexte de l'acteur | Non automatique dans les services | Contrat de commandes séparant monde privé et présence |
| NET-12 Interactions partagées | Actions explicites et consenties | Sessions/invitations possibles | Liste blanche d'actions et confirmations |
| NET-13 Sécurité | Auth, révocation, anti-rejeu, minimisation | Auth/RLS/règles/chiffrement documentés | Modèle de menace et autorisations détaillées |
| NET-14 Déconnexion | Scénarios de reprise | Présence/offline/transaction à concevoir | Machines d'état distinctes pour save/trade/battle/session |
| NET-15 Confidentialité | Visibilité, suppression, export, rétention | Politiques ouvertes | Définir valeurs par défaut et droits utilisateur |
| NET-16 Interfaces communes | Frontières de service indépendantes du client | SDK et APIs multiplateformes possibles | Contrats API communs, logique métier serveur |

## 6. Points restant insuffisamment définis

Ces points sont des questions de conception, pas des défauts de cohérence.

1. **Contrat d'identité des participants :** définir comment une session référence compte, profil et installation sans exposer l'identifiant interne ni autoriser un profil non possédé.
2. **Sélection du profil actif :** règles si plusieurs appareils tentent de jouer simultanément au même profil ; comportement si un compte utilise deux profils sur deux appareils.
3. **Bail et offline :** politique de reprise et de conflit si le bail expire alors qu'un appareil reste hors ligne.
4. **Stockage des sauvegardes :** instantanés, journal d'événements, stockage objet, compression, chiffrement et limites de taille.
5. **Compatibilité de contenu :** comportement lorsqu'un appareil a une version de contenu différente de celle de la dernière sauvegarde.
6. **Suppression et rétention :** séparer suppression d'un profil, fermeture de compte, journaux transactionnels et obligations de récupération.
7. **Session locale sans Internet :** préciser si la découverte et la présence locale doivent fonctionner sans authentification en ligne, et quelles fonctions sont alors désactivées.
8. **Hôte local non fiable :** définir les limites de confiance ; un hôte Android ne doit pas devenir arbitre d'un échange en ligne ou d'un résultat compétitif.
9. **État de présence :** définir ce qui est publié, à qui, à quelle fréquence, et si la position sociale correspond à une carte/zone sans révéler la progression privée.
10. **Opérations communes :** définir si échange/défi acceptés sont seulement lancés depuis la présence ou si l'espace partagé offre des points d'interaction ; dans tous les cas, la transaction reste dédiée et autoritaire.

## 7. Recommandations de réconciliation

Pour la prochaine révision par le responsable de l'architecture :

1. Garder le modèle de quatre concepts : compte, profil, installation, session.
2. Adopter la lignée de sauvegarde et la comparaison parent/révision comme exigences conceptuelles, sans choisir encore de format ou de stockage.
3. Conserver « un écrivain actif par profil » comme hypothèse à évaluer, pas comme décision irrévocable.
4. Ajouter les exigences explicites de suppression/export/rétention et minimisation des identifiants d'appareil.
5. Définir des contrats séparés pour campagne, sauvegarde, présence, trade, battle et session locale.
6. Traiter chaque opération sensible comme une machine d'état idempotente, avec résultat durable et reprise documentée.
7. Prévoir des tests négatifs d'isolation : tenter de lire/modifier un profil étranger, injecter une action de campagne depuis une session sociale, rejouer une transaction et synchroniser une ancienne révision.
8. Ne pas démarrer de preuve de concept tant que le propriétaire n'a pas validé l'architecture et autorisé explicitement les essais.

## 8. Décision IA2

- **Alignement :** confirmé au niveau documentaire entre le modèle et l'audit.
- **Contradiction bloquante :** aucune identifiée.
- **Compléments :** quatre concepts, lignée de sauvegarde, bail d'écriture, révocation d'installation, export/suppression/rétention.
- **Choix techniques :** toujours ouverts.
- **Tests et implémentation :** non autorisés et non réalisés.

Ce rapport est une vérification croisée IA2. Il ne remplace pas et ne modifie pas le modèle d'architecture de ChatGPT. La responsabilité de fusionner les conclusions dans l'architecture globale reste au responsable de cette documentation.

## 9. Références internes

- [Modèle compte, profil et sauvegarde cloud](ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md)
- [Audit IA2 faisabilité multijoueur](IA2_MULTIPLAYER_FEASIBILITY_AUDIT.md)
- [Matrice des exigences techniques](TECHNICAL_REQUIREMENTS_MATRIX.md)
- [Architecture logique du jeu](LOGICAL_GAME_ARCHITECTURE.md)

---
**Fin de vérification croisée IA2.** Aucun autre document d'architecture n'a été modifié.