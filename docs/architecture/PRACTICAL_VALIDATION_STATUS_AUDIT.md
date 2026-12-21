# Audit du statut de validation pratique — Pokémon Sunset Arise

**Date :** 21 décembre 2026  
**Statut général :** aucune validation pratique du projet exécutée. Les capacités ci-dessous sont classées selon les preuves documentaires publiques et les audits présents dans le dépôt.  
**Périmètre :** GDevelop, Nakama, Pokémon Showdown et leur compatibilité architecturale.  
**Important :** cet audit ne constitue ni un POC, ni un test d'exécution, ni une intégration.

## 1. Résumé exécutif

| Composant | Confirmé documentairement | Validation pratique Sunset Arise | Verdict actuel |
|---|---|---|---|
| GDevelop | Application iOS, édition mobile annoncée, export HTML5 et packaging Android documentés | Aucun projet Sunset Arise ouvert/édité/testé/exporté sur iPhone | Non validé en pratique |
| Nakama | Services de comptes, stockage, matchmaking et multijoueur autoritaire documentés | Aucun serveur Sunset Arise, aucune règle métier ou transaction testée | Non validé en pratique |
| Pokémon Showdown | Architecture serveur Node.js et simulateur de combat documentés | Aucun moteur adapté à B1–B8, aucun test de conformité | Non validé en pratique |
| Combinaison | Architecture logique cohérente si les composants restent découplés | Aucun échange réel de données entre composants | Non validée en pratique |

La décision GDevelop + Nakama + candidat Showdown demeure une **référence provisoire de conception**, pas une preuve de compatibilité globale.

## 2. GDevelop — client et workflow iPhone

### Confirmé par documentation publique
- Une application GDevelop pour iOS est annoncée pour créer et modifier des projets depuis un téléphone.
- La documentation GDevelop décrit l'export Web/HTML5.
- La documentation décrit le packaging Android en APK ou AAB via les services de build.
- Les fonctionnalités de l'application mobile et les quotas varient selon l'offre ; la page tarifaire consultée distingue notamment les limites Free, Silver, Gold et Pro.

### Non vérifié pour Sunset Arise
- Créer, ouvrir et maintenir un projet structuré d'une taille représentative depuis l'iPhone du propriétaire.
- Éditer confortablement des événements complexes, des objets, des scènes et des ressources volumineuses sur écran iPhone.
- Importer et organiser le volume réel de sprites, animations et cartes.
- Gérer les performances, mémoire, chargements et transitions d'une région étendue.
- Faire fonctionner une sauvegarde de campagne réelle dans Safari iOS.
- Exporter puis tester le même projet sur plusieurs navigateurs mobiles et desktop.
- Vérifier la chaîne de production APK et l'identité de compte partagée Web/Android.

### Verdict
**Faisabilité de principe confirmée par documentation ; workflow réel et capacité du projet non validés.** La taille de projet, l'ergonomie iPhone, la sauvegarde et la performance restent des portes éliminatoires.

Sources officielles :
- https://gdevelop.io/blog/gdevelop-ios-no-code-open-source-game-engine-mobile
- https://wiki.gdevelop.io/gdevelop5/publishing/
- https://wiki.gdevelop.io/gdevelop5/publishing/android_and_ios/
- https://gdevelop.io/pricing/individual

## 3. Nakama — backend et multijoueur

### Confirmé par documentation publique
- Nakama propose authentification, comptes, stockage, fonctionnalités sociales, matchmaking et sessions multijoueurs.
- Le multijoueur autoritaire est pris en charge par des gestionnaires de match et de la logique serveur personnalisée.
- Les règles de gameplay ne sont pas automatiques : le développeur doit définir les règles de session et les validations côté serveur.
- Le runtime JavaScript/TypeScript intégré est un environnement Goja limité à ES5. Il ne prend pas en charge les bibliothèques qui dépendent de Node.js, des API navigateur ou d'extensions natives. Il est sandboxé et ne peut pas lancer de processus système.

### Non vérifié pour Sunset Arise
- Création et connexion d'un compte depuis le client GDevelop Web.
- Connexion du même compte depuis un futur client Android.
- Limite atomique de trois profils par compte.
- Synchronisation multi-appareils avec révisions et résolution de conflits.
- Transactions d'échange tout-ou-rien et reprise idempotente.
- Autorité serveur des combats et conservation de l'état après déconnexion.
- Isolation de la Présence parallèle et confidentialité des campagnes.
- Coûts, quotas, disponibilité et charge correspondant au public cible.

### Verdict
**Les capacités génériques nécessaires existent ; l'architecture métier Sunset Arise n'est pas implémentée ni testée.** Nakama est un candidat crédible, pas un backend validé pour le jeu.

Sources officielles :
- https://heroiclabs.com/docs/nakama/server-framework/introduction/
- https://heroiclabs.com/docs/nakama/server-framework/typescript-runtime/
- https://heroiclabs.com/docs/nakama/concepts/multiplayer/authoritative/

## 4. Pokémon Showdown — simulateur de combat

### Confirmé par documentation publique
- Le dépôt décrit une architecture composée d'un serveur de jeu, d'un client et d'un serveur de connexion.
- Le serveur de jeu et le simulateur sont écrits en TypeScript et exécutés sur Node.js.
- Le serveur gère les salons, les combats et la simulation ; le code de simulation se trouve dans le sous-système sim/.

### Point de compatibilité important
Le runtime JavaScript intégré de Nakama n'est pas un runtime Node.js et ne prend pas en charge les bibliothèques qui dépendent de Node, des API navigateur ou des extensions natives. Il ne faut donc pas intégrer directement le serveur/simulateur Showdown dans ce runtime.

L'architecture doit maintenir le simulateur derrière un adaptateur et étudier une exécution séparée compatible Node.js, avec un contrat réseau/API contrôlé. Cette séparation est une orientation d'architecture à valider ; aucun service séparé n'est actuellement construit ou choisi comme infrastructure définitive.

### Non vérifié pour Sunset Arise
- Construire et exécuter le simulateur isolé avec ses dépendances dans l'environnement de déploiement cible.
- Appeler le simulateur depuis l'orchestration Nakama avec sécurité, authentification et reprise.
- Comparer toutes les règles B1–B8 aux mécaniques du simulateur.
- Implémenter les Dominants, Méga-Évolutions, Primo-Résurgence et règles propres au projet.
- Vérifier les formats de données, les équipes, les objets et les résultats persistants.
- Vérifier séparément les licences du code, des données et des ressources Pokémon tierces.

### Verdict
**Base technique intéressante pour la simulation, mais intégration et conformité aux règles Sunset Arise non validées.** L'architecture d'exécution doit être séparée du runtime Nakama.

Source officielle :
- https://github.com/smogon/pokemon-showdown/blob/master/ARCHITECTURE.md

## 5. Compatibilité entre les trois composants

| Liaison | État documentaire | Test réel |
|---|---|---|
| GDevelop → Nakama | SDK/clients et intégration à concevoir autour de contrats | Non effectué |
| Nakama → simulateur Showdown isolé | Architecture par adaptateur envisageable | Non effectué |
| GDevelop → simulateur de combat | Passage par les services/contrats définis | Non effectué |
| Web ↔ Android | Identité et progression communes prévues | Non effectué |
| Présence ↔ campagne privée | Isolation définie dans les contrats | Non effectué |

Aucune preuve ne démontre actuellement que les trois composants communiquent ensemble dans un jeu Sunset Arise.

## 6. Portes de validation à exécuter plus tard

Ces essais sont proposés comme critères de validation. Ils ne sont pas lancés par ce document.

### GATE-GD — GDevelop
1. Ouvrir et modifier un projet de test depuis iPhone.
2. Construire une scène top-down avec collisions, transitions, interactions et interface tactile.
3. Charger un échantillon représentatif de ressources.
4. Tester sauvegarde, fermeture, reprise et corruption simulée.
5. Exporter une version Web et vérifier Safari iOS et un navigateur desktop.
6. Produire un APK de test et vérifier l'exécution sur Android.
7. Documenter les quotas, coûts, limites et tâches qui nécessitent un ordinateur.

### GATE-NA — Nakama
1. Déployer un environnement de test séparé.
2. Connecter deux clients et un même compte sur deux appareils.
3. Vérifier trois profils maximum, y compris créations concurrentes.
4. Tester sauvegarde versionnée, conflit, reconnexion et idempotence.
5. Tester échange atomique avec coupures réseau contrôlées.
6. Tester match autoritaire, validation des actions et reconnexion.
7. Vérifier l'isolation des données de Présence parallèle.

### GATE-PS — Showdown
1. Préparer un environnement Node.js isolé.
2. Construire et lancer le simulateur sans l'interface publique Showdown.
3. Exposer une interface minimale et authentifiée au service d'orchestration.
4. Tester un combat simple puis double.
5. Comparer chaque mécanique de B1–B8 et répertorier les extensions nécessaires.
6. Vérifier versions, déterminisme/reproductibilité, logs et reprise.
7. Faire une revue de licences du code, des dépendances, des données et des assets.

### GATE-INT — intégration
1. Faire communiquer le client GDevelop, le backend Nakama et l'adaptateur de combat.
2. Tester l'authentification et la sélection de profil.
3. Tester un combat de bout en bout sans autoriser le client à imposer le résultat.
4. Vérifier que les résultats persistants sont appliqués une seule fois.
5. Vérifier les journaux et l'absence de fuite des données privées.

## 7. Autorisation et statut des travaux

- Recherche et audit documentaire : effectués.
- Vérification du statut du dépôt : effectuée.
- Test d'édition iPhone : non effectué.
- Test d'export Web/Android du projet : non effectué.
- Serveur Nakama Sunset Arise : non déployé.
- Simulateur Showdown adapté : non intégré.
- Test d'intégration des trois composants : non effectué.
- Prototype/POC : non créé.
- Développement : non commencé.

**Conclusion :** la validation pratique reste entièrement à faire. Les preuves documentaires réduisent les incertitudes, mais elles ne remplacent pas les essais sur appareils et services réels. Toute exécution des portes GATE-GD, GATE-NA, GATE-PS ou GATE-INT nécessite un GO explicite du propriétaire.
