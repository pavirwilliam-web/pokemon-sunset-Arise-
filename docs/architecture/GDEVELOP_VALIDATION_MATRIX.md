# Matrice de validation du moteur GDevelop — Pokémon Sunset Arise

**Date :** 21 décembre 2026  
**Statut :** matrice documentaire et préparation de preuves ; GDevelop est le client/moteur de référence provisoire approuvé, mais n'est pas validé en pratique. Aucun projet de test n'a été créé et aucun POC n'est autorisé par ce document.  
**Dépendances :** IA2_ENGINE_AND_WORKFLOW_FEASIBILITY_AUDIT.md, ARCHITECTURE_PHASE_WORKPLAN.md, TECHNICAL_REQUIREMENTS_MATRIX.md, LOGICAL_GAME_ARCHITECTURE.md, ARCHITECTURE_CANDIDATE_COMPARISON_MATRIX.md, POC_VALIDATION_PROTOCOL.md, CLIENT_SERVICE_CONTRACTS.md, NAKAMA_VALIDATION_MATRIX.md.  
**Limite :** aucun asset importé, aucun code, aucune extension, aucun build, aucun compte ni service configuré.

## 1. Objectif et règle de lecture

Cette matrice précise ce qui doit être vérifié avant de considérer GDevelop apte à porter le client Sunset Arise, avec navigateur mobile en première cible, création pilotée depuis iPhone et APK Android ultérieur.

Elle sépare :

1. **Capacité documentée du produit** : fonction indiquée dans la documentation officielle ou dans l'audit IA2, avec version et limites.
2. **Capacité native du moteur** : fonction réellement fournie par l'éditeur/runtime, sans code spécifique au jeu.
3. **Construction Sunset Arise** : événements, extensions, données et adaptateurs à concevoir pour les règles du projet.
4. **Preuve pratique** : essai sur un appareil/environnement autorisé avec résultat reproductible.

Le rapport IA2 documente l'application iOS, l'éditeur événementiel, les projets cloud, les blocs JavaScript, la publication Web et le build Android. Cela ne prouve pas qu'un projet de la taille de Sunset Arise sera confortable à maintenir sur iPhone, ni que les systèmes Pokémon et les sauvegardes fonctionneront. Tous les critères de faisabilité du jeu restent donc **À prouver**.

## 2. Contraintes de référence

- Navigateur mobile et desktop : première cible jouable.
- iPhone : environnement principal de pilotage de la création, autant que possible sans programmation manuelle.
- Android : APK propre et maintenable dans une phase ultérieure.
- Monde 2D riche : cartes multiples, collisions, transitions, PNJ, dialogues, événements, quêtes, météo et Pokémon visibles.
- Règles de combat et progression B1–B8 sans substitution silencieuse.
- Comptes communs Web/Android, trois profils maximum, sauvegardes synchronisées et échanges/combats en ligne.
- Présence parallèle : avatars visibles, campagnes strictement indépendantes.
- Données du scénario et Pokédex régional en attente ; aucun nombre de cartes, espèce ou contenu régional ne doit être inventé.
- Les règles métier doivent rester séparées de l'interface et des événements spécifiques au moteur autant que possible.

## 3. Matrice de validation GDevelop

| ID | Capacité à vérifier | Exigence / besoin | Preuve documentaire à conserver | Critère d'acceptation futur | Statut initial |
|---|---|---|---|---|---|
| GDE-01 | Édition réelle depuis iPhone | PLAT-03, POC-01 | Documentation officielle de l'application iOS, fonctions disponibles, formats pris en charge, limites iPhone/iPad | Ouvrir, modifier, enregistrer et rouvrir un projet réel depuis iPhone sans perte ; identifier clairement les tâches qui exigent un autre environnement | Documenté pour l'app ; ergonomie projet à prouver |
| GDE-02 | Stockage projet, cloud et versionnement | PLAT-04, POC-01/10 | Documentation projets cloud, import/export, sauvegarde, historique et intégration Git disponible ou non | Un changement est sauvegardé, versionné, comparé, restauré et récupéré après fermeture/interruption | À vérifier |
| GDE-03 | Scènes, cartes et transitions | WORLD-01/02, POC-02 | Documentation scènes, objets, couches, collisions, variables, chargement/déchargement et limites | Carte de référence, collisions, porte, transition intérieur/extérieur, retour et reprise d'état fonctionnent sur Safari mobile | À prouver |
| GDE-04 | Événements, PNJ et quêtes | MOD-04, POC-03 | Documentation conditions/actions, sous-événements, fonctions, feuilles réutilisables et persistance des variables | PNJ, dialogue conditionnel, choix, drapeau persistant, quête et récompense exécutés une fois et restaurés après reprise | À prouver |
| GDE-05 | Architecture de données versionnées | DATA-01 à DATA-08, PLAT-04 | Documentation structures de données, variables, JSON, extensions, fonctions et limites de chargement | Données espèces, formes, objets, cartes, événements et quêtes séparées de la présentation, versionnées et importables sans duplication manuelle | À concevoir / à prouver |
| GDE-06 | Ressources graphiques et animations | UI-02, PERF-01/02 | Formats image/audio, spritesheets, animations, atlas, chargement et restrictions mémoire documentés | Ressources de référence chargées avec transparence, frames et directions correctes ; temps de chargement et mémoire mesurés | Partiel documentaire ; compatibilité des assets à prouver |
| GDE-07 | Logique métier complexe et extensions | B1–B8, MOD-05 à MOD-13 | Documentation fonctions, extensions, blocs JavaScript, cycle de vie et débogage | Les règles Pokémon restent dans des modules réutilisables et testables ; aucune règle critique dispersée dans des événements d'écran | À concevoir / à prouver |
| GDE-08 | Sauvegarde locale de campagne | SAVE-01 à SAVE-05, POC-05 | Documentation stockage navigateur, persistance, limitations Safari/iOS, cycle de vie et export/import | Fermeture brutale, redémarrage Safari, stockage indisponible ou données corrompues ne détruisent jamais la dernière copie valide | À vérifier / à prouver |
| GDE-09 | Synchronisation cloud et comptes | NET-01 à NET-04, POC-06/07 | Documentation d'intégration réseau et limites du moteur ; contrats Nakama séparés | GDevelop agit comme client ; Nakama/service autoritaire vérifie compte, profil, révisions et conflits ; aucun last-write-wins aveugle | À construire / à prouver |
| GDE-10 | Réseau et opérations multijoueur | NET-05 à NET-16, POC-08 à POC-12 | Documentation transport, WebSocket/HTTP ou SDK utilisable, sécurité navigateur et Android | Échanges, combats et présence passent par contrats communs ; aucun client n'impose une transaction ou un résultat officiel | À construire / à prouver |
| GDE-11 | Présence parallèle et isolation | NET-09 à NET-12, POC-10 | Documentation de connexion temps réel et séparation des entités de présentation | Avatar distant affiché comme entité sociale ; aucune interaction, quête, rencontre, équipe ou sauvegarde de l'autre profil n'est modifiée | À concevoir / à prouver |
| GDE-12 | Intégration du simulateur de combat | BATTLE-01 à BATTLE-13, POC-04/09 | Documentation appels réseau, formats, gestion asynchrone et compatibilité Web/Android | Le client affiche les événements d'un simulateur séparé via Battle Engine Adapter ; aucun résultat client non vérifié n'est accepté | À construire / à prouver |
| GDE-13 | Export Web et Safari mobile | PLAT-01, UI-01, POC-08 | Documentation export HTML5, hébergement, cache, mode hors ligne, navigateurs supportés | Build Web charge et reprend sur Safari iPhone et desktop ; commandes tactiles, son, stockage et mises à jour conformes | Documenté pour export ; compatibilité projet à prouver |
| GDE-14 | Packaging Android APK/AAB | PLAT-02, POC-13 | Documentation build cloud Android, formats APK/AAB, quotas, signature et mises à jour | APK installable et réinstallable ; AAB distinct si publication Play ; clé de signature sauvegardée ; mise à jour reproductible | Documenté pour build ; livraison projet à prouver |
| GDE-15 | Performance, mémoire et taille | PERF-01/02, POC-14 | Documentation limites moteur, tailles, textures, audio, chargement et profiling | Seuils approuvés par le propriétaire atteints sur iPhone et appareils Android de référence avec scène représentative | À mesurer |
| GDE-16 | Coûts, quotas, licence et dépendances | DEC-17, GATE-09/10 | Conditions MIT du moteur, conditions des services cloud/build, quotas, offres, limites de stockage et publication | Coût total et dépendances acceptés par le propriétaire ; export et récupération possibles sans enfermement non maîtrisé | À vérifier |
| GDE-17 | Workflow hybride iPhone/cloud/GitHub | PLAT-03/04, POC-01/10 | Documentation export/import, intégration dépôt, environnements cloud et limites d'édition mobile | Le propriétaire peut piloter et valider depuis iPhone ; les opérations techniques déléguées sont traçables, réversibles et restaurables | À concevoir / à prouver |

## 4. Points de vigilance spécifiques

### 4.1 Éditeur iPhone ≠ productivité garantie

L'existence d'une application iOS et de fonctions de création ne démontre pas qu'il sera possible de maintenir confortablement une région volumineuse, de nombreux PNJ, des événements complexes et des milliers de données depuis un iPhone. Le POC-01 doit mesurer le parcours réel, y compris import de fichiers, organisation, sauvegarde, correction et restauration. Si certaines opérations exigent un environnement cloud ou ordinateur, elles doivent être identifiées et prises en charge dans un workflow approuvé.

### 4.2 Événements visuels ≠ architecture métier automatiquement maintenable

Les feuilles d'événements sont utiles pour les interactions et l'orchestration, mais les règles de combat, les données Pokémon, les transactions, les migrations et les sauvegardes ne doivent pas être dispersées dans les écrans. Il faut vérifier la capacité de structurer des extensions/fonctions réutilisables et la possibilité de faire évoluer les modules sans casser les cartes et événements existants.

### 4.3 Cloud du projet éditeur ≠ sauvegarde des joueurs

Le stockage cloud des projets GDevelop sert au workflow de création. Il ne constitue pas automatiquement le cloud save des comptes Sunset Arise. Les campagnes et comptes doivent suivre les contrats indépendants client/service et la matrice Nakama. Une perte de connexion ne doit jamais transformer un état local valide en état cloud confirmé.

### 4.4 Export Web ≠ compatibilité Safari démontrée

L'export HTML5 ne prouve pas la performance ni la persistance sur Safari iOS. Il faut vérifier les limites mémoire, le cycle de vie des onglets, le stockage, les gestes tactiles, le son, la reprise après suspension et la mise à jour du contenu.

### 4.5 Build Android ≠ pipeline de publication complet

Un APK de test, un APK signé et un AAB de publication sont des livrables distincts. Le processus doit documenter la génération, la conservation sécurisée de la clé, la mise à jour, la réinstallation et la restauration des données. Les quotas et plans commerciaux sont à revérifier avant usage.

### 4.6 Combat et réseau

GDevelop reste le client. Les échanges, la présence et les résultats officiels sont validés par des services autoritaires. Pokémon Showdown demeure un candidat séparé derrière le Battle Engine Adapter ; les limites de runtime et la frontière Node.js sont décrites dans BATTLE_SERVICE_INTERSERVICE_CONTRACT.md. Aucun appel réseau du client ne peut se substituer à une validation serveur.

## 5. Correspondance avec les POC existants

Cette matrice ne crée pas de nouveaux POC et ne change pas le protocole POC-01 à POC-14.

| POC existant | Couverture GDevelop | Porte de décision |
|---|---|---|
| POC-01 — Workflow iPhone/cloud | GDE-01, GDE-02, GDE-17 | Le propriétaire peut piloter les tâches usuelles sans perte ni dépendance cachée |
| POC-02 — Carte/collisions/transitions | GDE-03 | Monde 2D et transitions fiables sur navigateur mobile |
| POC-03 — PNJ/dialogues/quêtes | GDE-04, GDE-05 | Événements réutilisables et état persistant cohérent |
| POC-04 — Données Pokémon et combat | GDE-05, GDE-06, GDE-07, GDE-12 | Données versionnées et séparation moteur/affichage/règles |
| POC-05 — Sauvegarde/récupération | GDE-08, GDE-09 | Dernière révision valide toujours récupérable |
| POC-06/07 — Compte/profils/synchronisation | GDE-09, GDE-17 | Contrats communs Web/Android et conflits protégés |
| POC-08/09 — Échange/combat en ligne | GDE-10, GDE-12 | Autorité serveur, reprise et résultat unique |
| POC-10 — Présence parallèle | GDE-10, GDE-11 | Présence sociale sans partage de campagne |
| POC-11/12 — Wi-Fi/Bluetooth local | GDE-10 | Adaptateurs locaux distincts ; compatibilité à prouver |
| POC-13 — Export Android | GDE-14 | Build signé et reproductible |
| POC-14 — Performance/coûts | GDE-15, GDE-16 | Seuils et budget préalablement approuvés |

## 6. Preuves documentaires à collecter avant tout POC

Pour chaque capacité, consigner :

- URL officielle exacte et date de consultation ;
- version GDevelop, application iOS, runtime et SDK éventuels ;
- distinction entre fonction native, extension, code JavaScript, service cloud et outil tiers ;
- plateformes, navigateurs et versions réellement supportés ;
- limites de taille, stockage, mémoire, quotas et export ;
- licence et conditions des services commerciaux ;
- statut : confirmé documentairement, partiel, non vérifié, absent ou contradictoire ;
- POC futur associé, critère de réussite et GO nécessaire.

Les tarifs, quotas, offres, restrictions et conditions de build doivent être revérifiés au moment de l'utilisation. Le rapport IA2 constitue un instantané documentaire au 21 décembre 2026, pas une garantie permanente.

## 7. Critères d'arrêt

Suspendre l'évaluation si :

- l'édition iPhone ne permet pas de sauvegarder/restaurer le travail ;
- la structure d'événements ne permet pas de séparer les règles métier de l'interface sans contournements fragiles ;
- Safari mobile perd la progression ou ne peut pas reprendre correctement ;
- les ressources ou cartes nécessaires dépassent les capacités mesurées ;
- le build Android dépend d'un abonnement, quota ou secret non approuvé ;
- une fonction réseau donne au client l'autorité sur un échange, un résultat ou une sauvegarde ;
- l'intégration nécessite d'importer du code ou des assets sans vérification des droits ;
- un test risque d'altérer la branche principale ou des données réelles.

## 8. Conclusion et statut

GDevelop reste le **client/moteur de référence provisoire approuvé**. L'audit IA2 soutient son intérêt pour le workflow iPhone et la cible Web/Android, mais souligne que les systèmes Pokémon et les garanties de sauvegarde sont à construire. La matrice organise les preuves nécessaires sans transformer les capacités documentées en validation pratique.

**État :** exigences et critères structurés ; compatibilité réelle non prouvée ; aucun projet de test, code, asset, extension, compte, build, POC, intégration ou déploiement autorisé.
