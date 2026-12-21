# Arbitrages d'architecture encore ouverts — analyse et recommandations

**Date :** 21 décembre 2026  
**Statut :** analyse documentaire et recommandations conditionnelles. Aucun arbitrage réservé au propriétaire n'est pris par ce document. Aucun code, POC, test, déploiement, achat ou intégration n'est autorisé.

## 1. Objet

La référence de travail approuvée est GDevelop + Nakama, avec Pokémon Showdown étudié comme candidat pour la simulation de combat derrière un adaptateur. Cette référence ne prouve pas la compatibilité pratique.

La revue des documents d'architecture fait ressortir six sujets qui doivent être clarifiés avant de figer l'architecture technique cible. Les exigences déjà établies restent des invariants ; les recommandations ci-dessous proposent des directions de travail, pas des décisions du propriétaire.

## 2. Synthèse des sujets

| Priorité | Sujet | État actuel | Recommandation de travail |
|---|---|---|---|
| Bloquant | Autorité des combats en ligne | Deux modèles ouverts : résolution serveur ou simulation déterministe vérifiable | Prendre la validation serveur comme exigence minimale ; comparer le coût et les garanties d'une résolution serveur complète avec un modèle hybride vérifiable. Aucun résultat compétitif ne doit être accepté sur simple déclaration client. |
| Bloquant | Jeu hors ligne et synchronisation | Fonctions hors ligne et arbitrage de conflits pas encore définis | Autoriser seulement les fonctions locales explicitement désignées ; bloquer hors ligne les échanges persistants, combats officiels et présence Internet ; préserver les branches de sauvegarde en conflit. |
| Bloquant | Source de vérité des données | Propriétaires logiques décrits, autorité détaillée selon les modes à préciser | Formaliser une matrice par type de donnée et par contexte : serveur, campagne locale, hôte local ou contenu statique signé/versionné. |
| Important | Migration et compatibilité | Versions séparées prévues, politique de compatibilité non définie | Versionner séparément schéma, contenu, règles, contrats et client ; migrer sans détruire l'ancienne révision ; refuser explicitement les versions non prises en charge. |
| Important | Confidentialité et cycle de vie | Export, suppression, rétention, blocage et journaux non arbitrés | Définir les catégories de données, les finalités, les accès, les durées et les parcours export/suppression avant ouverture publique. |
| Important | Sessions locales Android | Wi-Fi prioritaire en étude ; hôte non fiable ; protocole non sélectionné | Concevoir l'hôte comme relais de transport seulement ; séparer admission locale, identité de compte et opérations persistantes ; évaluer Bluetooth séparément. |

## 3. Arbitrage 1 — Autorité des combats

### Ce qui est déjà établi
- Les résultats compétitifs ne peuvent pas être déclarés uniquement par un client.
- Les équipes, actions, versions de règles et résultats doivent être validés.
- La reconnexion, l'abandon, les délais et les litiges doivent avoir des règles explicites.
- Pokémon Showdown est un candidat de simulation, pas un service déjà intégré.

### Options à comparer
1. **Résolution serveur complète** : le service de combat exécute les actions et produit l'état final. Garanties plus directes, mais besoin d'un service d'exécution fiable, de capacité, de persistance de session et d'exploitation.
2. **Simulation déterministe vérifiable** : les clients simulent, le service contrôle les entrées et vérifie le résultat. Peut réduire le calcul serveur, mais exige une déterminisation rigoureuse, une vérification indépendante et une résistance démontrée aux manipulations.
3. **Hybride** : service serveur pour valider l'état initial, les actions et la finalisation ; simulateur isolé pour exécuter les règles. La séparation exacte reste à démontrer.

### Recommandation conditionnelle
Ne pas confondre le transport réseau et l'autorité de combat. Garder le service de combat derrière un contrat indépendant du moteur et de Nakama. Étant donné que le runtime TypeScript de Nakama (Goja) ne peut pas héberger directement l'environnement Node.js de Pokémon Showdown, étudier Showdown comme service Node séparé ou composant exécuté dans un environnement compatible, avec authentification interservices et validation des requêtes. Ne pas l'embarquer directement dans le runtime Nakama.

**À décider par le propriétaire :** exigences différentes éventuelles entre combats amicaux et compétitifs, politique de déconnexion/abandon, et niveau de priorité donné à l'anti-triche par rapport à la latence et au coût.

## 4. Arbitrage 2 — Mode hors ligne

### Invariant de sécurité
Une progression locale ne devient pas automatiquement une progression cloud faisant autorité. Une opération qui dépense, transfère ou attribue une ressource ne doit pas être rejouée aveuglément après reconnexion.

### Matrice de travail proposée

| Fonction | Hors ligne : proposition prudente | Après reconnexion |
|---|---|---|
| Exploration avec contenu déjà disponible | Oui, sous réserve du stockage local et des règles du jeu | Synchroniser la progression selon le protocole de conflit |
| Sauvegarde locale | Oui, avec révisions locales et intégrité | Proposer une nouvelle révision, ne jamais écraser sans comparer |
| Consultation des données déjà chargées | Oui | Rafraîchir les données si une nouvelle version est disponible |
| Authentification distante et récupération de compte | Non | Reprendre après authentification |
| Présence Internet et invitations distantes | Non | Rejoindre une nouvelle session après validation |
| Échanges persistants | Non | Ne pas mettre en file comme commande à rejouer automatiquement |
| Combat officiel en ligne | Non | Créer une nouvelle session validée |
| Session locale Wi-Fi Android | À étudier séparément, éventuellement sans Internet | Ne pas lui donner de droits cloud implicites |
| Bluetooth local | Option non confirmée | Ne pas présumer de compatibilité Web |

Cette matrice est une recommandation conservatrice, pas une décision finale sur la quantité de contenu jouable hors ligne.

**À décider par le propriétaire :** quelles activités d'aventure doivent rester jouables sans Internet, si une première connexion est obligatoire, et comment l'interface explique une progression locale en attente de synchronisation.

## 5. Arbitrage 3 — Source de vérité par donnée

Une matrice d'autorité devrait être validée avant tout développement métier. Base de travail :

| Donnée | Autorité proposée | Précaution |
|---|---|---|
| Compte, authentification, installations | Service d'identité | Le client ne choisit pas son niveau d'accès |
| Liste et métadonnées des profils | Service profils | Limite de trois appliquée atomiquement |
| Campagne en mode solo hors ligne | Copie locale active, identifiée par révision | Elle n'écrase pas une tête cloud plus récente |
| Campagne synchronisée | Service de sauvegarde pour la révision acceptée | Conflit explicite si la parenté ne correspond pas |
| Catalogue espèces, capacités, objets et règles | Publication de contenu versionnée | Les clients doivent annoncer la version utilisée |
| Échange persistant | Service d'échange transactionnel | Tout ou rien, idempotence et preuve de statut |
| Combat en ligne | Service/modèle d'autorité de combat à arbitrer | Le client ne peut pas imposer le résultat |
| Présence sociale | Service de présence éphémère | Liste blanche ; aucune donnée de campagne privée |
| Session locale Wi-Fi | Hôte/relais pour le transport seulement | Aucun pouvoir sur compte, sauvegarde cloud ou transaction |

Le terme « autorité locale » ne signifie pas que l'appareil est digne de confiance pour les services en ligne. Il signifie uniquement que le jeu doit pouvoir conserver un état de campagne local lorsque la connexion est absente.

## 6. Arbitrage 4 — Migration et compatibilité

### Recommandation de modèle
Garder séparés les numéros de version suivants :
- application cliente ;
- contrat réseau ;
- schéma de sauvegarde ;
- données de référence et contenu ;
- règles de combat ;
- simulateur et adaptateur.

Une sauvegarde doit déclarer les versions dont elle dépend. Une migration doit :
1. vérifier que la version source est reconnue ;
2. conserver la révision source intacte ;
3. produire une nouvelle révision dans un espace distinct ;
4. valider structure, références, intégrité et cohérence ;
5. promouvoir la nouvelle révision seulement après validation ;
6. conserver une possibilité de retour arrière selon une politique approuvée.

Ne pas présumer qu'une seule version précédente sera toujours supportée : cette fenêtre de compatibilité dépendra des capacités de contenu, du coût de maintenance et des versions réellement distribuées.

**À décider par le propriétaire :** politique de support des anciennes versions, obligation éventuelle de mise à jour avant connexion, et durée de conservation des révisions récupérables.

## 7. Arbitrage 5 — Confidentialité et cycle de vie

Avant une ouverture publique, créer une matrice de cycle de vie pour chaque catégorie :
- données de compte et de récupération ;
- installations et sessions ;
- profils et sauvegardes ;
- échanges et résultats de combat ;
- présence, invitations, blocages et signalements ;
- journaux techniques et de sécurité.

Pour chaque catégorie, préciser : finalité, champs minimaux, personnes/services autorisés, visibilité, durée de conservation, export, suppression, sauvegarde de sécurité, et exceptions nécessaires à la prévention de fraude ou au support.

Principes de travail :
- ne pas journaliser les mots de passe, jetons ou secrets ;
- ne pas répliquer les données privées de campagne dans la présence ;
- révoquer une installation sans supprimer implicitement le compte ;
- distinguer suppression logique, période de récupération et suppression définitive ;
- ne pas annoncer une suppression complète tant que les copies, journaux et sauvegardes concernées ne sont pas traités conformément à la politique définie.

**À décider par le propriétaire :** politique sociale et de blocage, conservation des journaux, export/suppression des profils, et juridictions/fournisseurs acceptables. Les obligations applicables devront être vérifiées avant lancement public.

## 8. Arbitrage 6 — Sessions locales Android

### Recommandation de frontière
L'hôte Android peut découvrir les participants, faire appliquer une admission à la session et relayer les messages. Il reste un client non fiable pour les données persistantes.

Séparer les responsabilités :
- **identité du compte** : ne pas partager les secrets de connexion avec l'hôte ;
- **admission à la session** : invitation ou code temporaire, durée et révocation ;
- **transport** : Wi-Fi local prioritaire, Bluetooth étudié à part ;
- **état de campagne** : privé à chaque participant ;
- **opérations persistantes** : pas de transfert de Pokémon, monnaie ou sauvegarde via la seule autorité de l'hôte.

Prévoir l'arrêt de l'hôte, sa perte de réseau, son départ, l'expiration de la session et la reconnexion. La politique de migration d'hôte ne doit pas être présumée ; elle peut être exclue du premier périmètre si elle complexifie trop la première version.

**À décider par le propriétaire :** nombre de participants, besoin d'un hôte remplaçable, fonctionnement sans Internet, et éventuelle portée de la session locale au-delà de présence/défis.

## 9. Ordre conseillé pour fermer les arbitrages

1. Propriétaires et autorités des données, notamment campagne locale/cloud.
2. Périmètre hors ligne et règle de résolution des conflits.
3. Autorité des combats et exigences distinctes amicaux/compétitifs.
4. Contrat de session locale et rôle de l'hôte.
5. Politique de versions et migrations.
6. Confidentialité, export, suppression et rétention.
7. Après ces arbitrages, mettre à jour les contrats techniques et définir les essais ciblés.

Cet ordre évite de figer un protocole réseau ou un schéma de stockage avant de savoir quelles opérations et quelles garanties ils doivent porter.

## 10. Ce qui reste volontairement non décidé

Ce document ne choisit pas :
- le modèle final d'autorité des combats ;
- le périmètre exact des fonctionnalités hors ligne ;
- les règles d'arbitrage et d'interface des conflits de sauvegarde ;
- le transport temps réel Web/Android ;
- le protocole Wi-Fi ou Bluetooth ;
- le nombre de participants aux sessions locales ;
- les seuils de performance, coûts, quotas et fournisseurs ;
- les durées de conservation, règles de suppression et juridictions ;
- les versions minimales de navigateurs et Android.

## 11. État et prochaine étape

Les six sujets sont désormais structurés en options, invariants, recommandations conditionnelles et questions réservées au propriétaire. Il s'agit d'une consolidation documentaire, pas d'une validation technique.

**Prochaine étape de ChatGPT :** mettre en cohérence le registre de décisions avec la référence provisoire déjà approuvée, puis préparer une liste courte des arbitrages produit qui nécessitent réellement une réponse du propriétaire. Les POC restent soumis à des GO distincts.


## 12. Mise à jour après l'audit IA2 multijoueur

Les rapports `IA2_MULTIPLAYER_FEASIBILITY_AUDIT.md` et `IA2_MULTIPLAYER_MODEL_CROSSCHECK.md` ont été remis et examinés. La vérification croisée ne relève aucune contradiction fondamentale avec le modèle compte/profil/sauvegarde. Elle renforce les sujets ouverts ci-dessous, sans sélectionner de fournisseur.

### 12.1 Backend et persistance

Nakama reste la référence provisoire approuvée en DEC-24, mais sa validation métier reste à faire. Supabase et Firebase restent dans la comparaison : Supabase fournit une base relationnelle, Auth, RLS et Realtime mais pas une synchronisation offline complète ; Firestore propose du cache offline mais son « last write wins » ne protège pas seul les campagnes ; les transactions en attente de Realtime Database ne sont pas garanties après redémarrage.

**Conséquence :** comparer les solutions par fonction (identité, stockage, transaction, synchronisation, présence, temps réel, exploitation et coût), sans déclarer un gagnant sur la seule présence d'un SDK.

### 12.2 Sessions et autorité

Le modèle doit distinguer compte, profil, installation et session. Un seul écrivain actif par profil est une hypothèse à étudier, pas une décision ; son traitement des baux expirés et du jeu hors ligne reste à définir.

Pour les combats, transport pair-à-pair et autorité sont distincts. WebRTC/WebSocket ne choisissent pas le modèle d'arbitrage. Résolution serveur, simulation déterministe vérifiable et modèle hybride restent ouverts.

### 12.3 Session locale

Wi-Fi Android reste prioritaire à étudier. Nearby Connections, Wi-Fi Direct et réseau Wi-Fi existant sont des pistes, sans sélection. Une capacité Android native ne démontre pas l'interopérabilité avec un navigateur. Bluetooth demeure optionnel ; Web Bluetooth ne permet pas de garantir une disponibilité universelle.

### 12.4 Présence parallèle

La vérification IA2 confirme l'alignement de l'invariant. Les données sociales doivent être limitées à une liste blanche ; les autorisations et l'isolation des campagnes doivent être imposées côté service. L'hôte local n'obtient aucun pouvoir sur les transactions persistantes.

### 12.5 État des arbitrages

Aucun des sujets réservés au propriétaire n'est fermé par les audits. Les choix de backend, de stockage, d'autorité de combat, de transport, de réseau local, de nombre de joueurs, de budget, de versions minimales et de rétention restent ouverts. Les audits ne constituent pas une validation pratique.

## 13. Cibles techniques : décisions du propriétaire et mesures futures

Le détail est consigné dans `TECHNICAL_TARGETS_AND_OWNER_ARBITRATIONS.md`.

Les décisions réservées au propriétaire sont les choix de public et d'expérience : appareils/navigateurs prioritaires, fluidité attendue, poids de téléchargement acceptable, nombre de participants par session, budget récurrent, périmètre hors ligne/local, conservation des sauvegardes et préférences de confidentialité.

Les valeurs techniques ne doivent pas être inventées pour remplir ces cases. Elles seront mesurées sur des candidats et appareils identifiés : FPS et temps d'image, mémoire, chargements, taille des builds, durées de sauvegarde/synchronisation/restauration, latence, reconnexion, capacité, coûts observés et disponibilité.

**Règle de décision :** une mesure fournit une preuve ; elle ne décide pas à elle seule de l'objectif produit. Les résultats seront présentés avec leurs conditions et compromis, puis les cibles proposées devront être approuvées par le propriétaire.

**État :** aucun seuil chiffré n'est approuvé et aucune mesure pratique n'a été exécutée. Les choix de backend, d'autorité de combat, de transport, de réseau local et de fournisseurs restent ouverts selon les arbitrages déjà consignés. Cette section n'autorise aucun POC, test, développement ou déploiement.
