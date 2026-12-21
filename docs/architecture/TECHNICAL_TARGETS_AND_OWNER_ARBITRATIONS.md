# Cibles techniques et arbitrages réservés au propriétaire

**Projet :** Pokémon Sunset Arise  
**Statut :** préparation documentaire — aucune cible chiffrée n'est approuvée par ce document.  
**Périmètre :** navigateur mobile prioritaire, navigateur desktop, puis APK Android.  
**Interdiction :** ce document n'autorise aucun prototype, POC, test pratique, développement, achat, abonnement ou déploiement.

## 1. Objet

Séparer clairement :
- les **choix produit** qui nécessitent une décision du propriétaire ;
- les **seuils techniques** qui pourront être mesurés sur les candidats après autorisation ;
- les **contraintes externes** à vérifier dans les documentations officielles des plateformes et fournisseurs.

Aucune valeur de FPS, mémoire, taille, latence, disponibilité ou coût n'est inventée. Une valeur ne devient une cible approuvée que lorsque le propriétaire l'a explicitement acceptée et que son périmètre est défini.

## 2. Arbitrages qui nécessitent une décision du propriétaire

| ID | Sujet | Décision attendue | Pourquoi le propriétaire doit trancher | Peut-on mesurer à la place ? |
|---|---|---|---|---|
| OWNER-TGT-01 | Appareils minimaux | Définir les familles d'iPhone, Android et ordinateurs à supporter en priorité ; préciser si les appareils anciens sont exclus. | C'est un compromis de public cible, de qualité et de coût. | Non. Les appareils disponibles peuvent être testés ensuite, mais ne définissent pas seuls le public visé. |
| OWNER-TGT-02 | Navigateurs supportés | Définir les navigateurs prioritaires et la politique de support des versions anciennes. | Cela fixe la couverture de distribution et de maintenance. | Les compatibilités et écarts peuvent être vérifiés ensuite. |
| OWNER-TGT-03 | Fluidité attendue | Choisir la qualité visée pour exploration, menus et combats, et dire si une baisse temporaire est acceptable dans les scènes chargées. | Le niveau de confort attendu est une décision de produit. | Oui, FPS, temps d'image et saccades seront mesurés sur scènes représentatives. |
| OWNER-TGT-04 | Taille et installation | Fixer une limite souhaitée pour le téléchargement initial Web, les mises à jour et l'APK, ou confirmer qu'une distribution progressive est acceptable. | Arbitrage entre confort de téléchargement, couverture réseau et richesse du contenu. | Oui, tailles de builds et lots de ressources seront mesurées après autorisation. |
| OWNER-TGT-05 | Multijoueur | Fixer les tailles de session souhaitées séparément pour présence partagée, échange, combat et session locale Android. | Le nombre de participants change l'architecture, les coûts et la complexité. | Oui, capacité et dégradation seront mesurées après définition des scénarios. |
| OWNER-TGT-06 | Budget récurrent | Définir un plafond mensuel de départ et une règle d'évolution acceptable si le nombre de joueurs augmente. | Seul le propriétaire peut accepter la dépense et son évolution. | Les devis, quotas et coûts estimés peuvent être comparés ; la consommation réelle se mesurera plus tard. |
| OWNER-TGT-07 | Hors ligne | Définir les fonctions solo qui doivent rester accessibles sans Internet et celles qui peuvent être suspendues jusqu'à reconnexion. | C'est un choix d'expérience et de tolérance au mode dégradé. | Les capacités de stockage/cache sont vérifiables, mais pas la priorité produit. |
| OWNER-TGT-08 | Session locale Android | Confirmer le périmètre minimum : présence seule, présence + défis, ou autres interactions ; préciser si le fonctionnement sans Internet est indispensable. | Détermine la valeur de la fonctionnalité et la complexité acceptable. | Wi-Fi, découverte et reconnexion pourront être évalués séparément. |
| OWNER-TGT-09 | Conservation et récupération | Choisir les attentes produit pour l'historique récupérable des sauvegardes et les délais de restauration acceptables. | Cela engage la politique de données et les coûts de stockage. | Les temps et coûts de restauration seront mesurés ou estimés. |
| OWNER-TGT-10 | Confidentialité sociale | Définir les préférences par défaut de visibilité, invitations, blocage et présence. | Ce sont des règles produit et de confiance entre joueurs. | La conformité des contrôles pourra être vérifiée, pas la préférence à choisir. |

## 3. Valeurs techniques à mesurer ultérieurement

Ces mesures ne doivent être lancées qu'après sélection d'un candidat pertinent et GO distinct pour la phase de validation correspondante.

| Domaine | Mesures à produire | Conditions de mesure à documenter |
|---|---|---|
| Rendu | FPS moyen et bas, temps d'image, saccades, stabilité | Scènes comparables : exploration calme, densité élevée de Pokémon, météo/effets, menus et combat. |
| Mémoire | Mémoire au démarrage, après transitions, en session prolongée et pic maximal | Appareils et navigateurs identifiés ; durée et séquence reproductibles. |
| Chargement | Démarrage, ouverture d'une carte, transition, ouverture d'un combat et retour | Réseau défini, cache froid/chaud distingué, ressources représentatives. |
| Poids | Taille initiale, taille des mises à jour, ressources téléchargées par zone et taille APK | Build identifié, compression et contenu inclus précisés. |
| Sauvegarde | Durée d'écriture locale, envoi cloud, reprise après interruption, restauration | Volume de profil et conditions réseau contrôlés ; aucune perte de révision valide. |
| Synchronisation | Délai de propagation, détection de conflit, récupération et convergence | Deux appareils, modifications concurrentes et scénarios hors ligne définis. |
| Réseau | Latence aller-retour, jitter, pertes, reconnexion et stabilité | Région d'hébergement, réseau client et nombre de participants consignés. |
| Combats | Temps de réponse des commandes, cohérence de simulation, reprise et validation du résultat | Format, règles, versions et autorité du combat identifiés. |
| Capacité | Joueurs/sessions simultanés, consommation CPU/RAM, débit et coût associé | Charge progressive et profils de trafic réalistes, sans extrapolation non justifiée. |
| Exploitation | Disponibilité, erreurs, sauvegardes de service, restauration et délai de rétablissement | Période d'observation, incidents simulés autorisés et procédure documentée. |
| Workflow | Tâches réalisables depuis iPhone, opérations nécessitant un ordinateur ou service cloud | Parcours réel de modification documentaire, build et publication, une fois autorisé. |

## 4. Méthode pour fixer une cible sans inventer de seuil

Pour chaque mesure :
1. définir le scénario et l'appareil de référence ;
2. mesurer plusieurs fois dans des conditions documentées ;
3. rapporter médiane, dispersion et pire cas pertinent, pas seulement la meilleure valeur ;
4. distinguer résultat brut, limite de plateforme et objectif produit ;
5. proposer une cible réaliste et une marge de sécurité ;
6. faire approuver la cible par le propriétaire avant de la considérer comme exigence ;
7. conserver les résultats, versions et conditions afin que la mesure soit reproductible.

Une mesure effectuée sur un seul appareil ou un seul réseau ne prouve pas une compatibilité générale.

## 5. Décisions techniques qui ne doivent pas être confondues avec les arbitrages produit

Les éléments suivants doivent être instruits par comparaison documentaire et, plus tard, par validation autorisée :
- versions minimales réellement compatibles des navigateurs et d'Android ;
- capacité du moteur candidat à tenir les objectifs Web mobile et Android ;
- stratégie de chargement, mémoire et stockage ;
- architecture de synchronisation et résolution des conflits ;
- modèle d'autorité des combats et séparation éventuelle du simulateur ;
- transport temps réel, régions d'hébergement, quotas et coût unitaire ;
- faisabilité de la session locale Wi-Fi et limites Bluetooth ;
- stratégie de sauvegarde, restauration, observabilité et sécurité.

Une préférence du propriétaire ne suffit pas à prouver la faisabilité d'une solution ; une capacité technique disponible ne suffit pas non plus à imposer une fonctionnalité au produit.

## 6. Ordre conseillé

1. Définir les appareils/navigateurs prioritaires et le niveau de qualité attendu.
2. Définir les tailles de session et le périmètre hors ligne/local.
3. Fixer le plafond budgétaire et les attentes de conservation/récupération.
4. Comparer les candidats et relever leurs limites documentées.
5. Après autorisation, mesurer les performances et la capacité.
6. Présenter les résultats avec les compromis, puis demander l'approbation des seuils finaux.

## 7. État actuel et limites

- Aucun seuil chiffré n'est approuvé.
- Aucun appareil de référence n'est encore désigné dans ce document.
- Aucun benchmark, test de charge, test de navigateur, test de sauvegarde ou essai réseau n'a été exécuté.
- GDevelop/Nakama/Showdown restent soumis aux validations prévues dans les documents d'architecture ; ce document ne change pas leur statut.
- Le scénario et le Pokédex régional restent en attente des fichiers du propriétaire.
- La mission IA2 B de traçabilité indépendante reste bloquée jusqu'à un GO distinct.
- Toute phase pratique nécessite une autorisation explicite spécifique du propriétaire.
