# Architecture logique du jeu — Pokémon Sunset Arise

Date : 21 décembre 2026  
Statut : architecture logique déclinée dans la référence provisoire GDevelop + Nakama + candidat Showdown ; faisabilité pratique non validée.  
Aucun code, prototype, test d'intégration ou choix de moteur n'est réalisé par ce document.

## 1. Objectif et principes

Cette architecture transforme les spécifications existantes en domaines techniques cohérents sans présumer du moteur, du langage ou de l'éditeur final.

Principes :
1. Un noyau de jeu unique porte l'état faisant autorité de chaque campagne.
2. Les règles, le contenu et la présentation sont séparés.
3. Chaque module possède ses données et les expose par des interfaces explicites.
4. Une couche d'application orchestre les transitions et les événements transversaux.
5. Les catalogues et contenus sont pilotés par des données versionnées lorsque pertinent.
6. Les règles métier restent indépendantes des API du moteur.
7. Seul un état cohérent et sûr peut être sauvegardé.
8. Le scénario et le Pokédex régional restent en attente ; aucun contenu concret n'est inventé.

L'architecture est une proposition logique, pas une preuve de faisabilité d'un moteur.

## 2. Vue en couches

### 2.1 Présentation et plateforme
Interface, navigation, contrôles tactiles/clavier, rendu des cartes et sprites, animations, effets, audio, stockage local et adaptateurs navigateur/Android. Cette couche transmet les intentions du joueur et affiche les résultats ; elle ne décide pas des règles métier.

### 2.2 Application et orchestration
Gestion de session et de profil actif, coordination des transitions exploration/dialogue/menu/combat/résultats, traitement des commandes, priorité des événements, chargement des contextes et identification des points sûrs de sauvegarde.

### 2.3 Domaine — règles du jeu
Monde/exploration ; temps/météo/monde vivant ; entités/PNJ/dialogues/événements ; données Pokémon ; combats/IA/capture/transformation ; quêtes/progression/récompenses ; inventaire/économie ; stockage Pokémon ; sauvegardes.

### 2.4 Données et ressources
Catalogues de référence, contenu du scénario, cartes et déclencheurs, ressources graphiques/audio, sérialisation, stockage, versionnement et migration. Les données statiques du jeu sont distinctes de l'état évolutif d'une partie.

## 3. Modules et responsabilités

### MOD-01 — Application, session et navigation
**Responsabilités :** démarrer l'application ; afficher l'écran titre ; créer, sélectionner, charger et supprimer jusqu'à trois profils indépendants ; maintenir le contexte de session ; orchestrer les passages entre exploration, dialogue, menus, combat et résultats ; interdire les transitions incompatibles (ex. sauvegarde pendant un combat).

**Données :** état temporaire de session et référence au profil actif, sans copie parallèle de sa progression.

**Interfaces/événements :** reçoit les commandes d'interface ; appelle les opérations métier ; reçoit les changements d'état ; signale au module de sauvegarde les points sûrs.

**Erreurs :** profil absent/invalide, chargement interrompu, transition impossible. Revenir à un écran sûr sans écraser une sauvegarde valide.

### MOD-02 — Monde, cartes et exploration
**Responsabilités :** carte active, zones connectées, transitions, déplacements, collisions, obstacles, interactions du décor et accès aux bâtiments selon la référence fonctionnelle Pokémon Noir 2/Blanc 2 ; position du joueur et des entités ; vélo, vol et nage selon conditions et restrictions décidées.

**Données :** définitions statiques des cartes (dimensions, couches, collisions, connexions, entrées, déclencheurs, placements) et état dynamique local (position, objets interactifs, entités présentes). Les identifiants et cartes précises attendent le scénario.

**Interfaces/événements :** consulte progression et conditions d'accès ; émet des événements de déplacement, entrée/sortie de carte, interaction et transition ; reçoit les résultats orchestrés.

**Erreurs :** connexion invalide, destination inaccessible, collision incohérente, déclencheur manquant ; refuser la transition et conserver le dernier état cohérent.

### MOD-03 — Horloge, météo et monde vivant
**Responsabilités :** temps fondé sur le temps écoulé en jeu (pas l'horloge réelle du téléphone), jour/nuit, six météos (pluie, soleil, neige, orage, tempête de sable, brouillard), effets environnementaux, comportements des Pokémon visibles (repos, approche/fuite, réaction au joueur, groupes) et apparitions massives selon B2.

**Données :** temps de jeu, période, météo et états environnementaux persistants/temporaires. L'éligibilité des espèces et emplacements des apparitions dépend du scénario/Pokédex.

**Interfaces/événements :** reçoit déplacement, entrée de zone et progression du temps ; émet changements de période, météo, comportements et événements d'apparition ; informe monde, rendu, rencontres et sauvegarde.

**Erreurs :** temps incohérent, météo non définie, événement expiré ; borner les mises à jour pour ne pas bloquer l'exploration.

### MOD-04 — Entités, PNJ, dialogues et événements
**Responsabilités :** entités interactives, dialogues, conditions, déclencheurs, scripts de contenu, services et événements ; appliquer les priorités d'événements. Un événement prioritaire peut annuler l'ouverture d'un combat conformément aux règles décidées.

**Données :** définitions PNJ/événements/dialogues/services et état persistant des événements déjà réalisés. Le contenu concret attend le scénario.

**Interfaces/événements :** reçoit les interactions et changements de progression ; demande les transitions à l'orchestrateur ; émet début/fin de dialogue, événement déclenché/terminé, demande de combat ou de service ; appelle les modules spécialisés via leurs interfaces.

**Erreurs :** condition inconnue, dialogue absent, événement récursif ou référence invalide ; sortie contrôlée et trace diagnostique.

### MOD-05 — Référentiel Pokémon et règles individuelles
**Responsabilités :** catalogues espèces/formes, types, statistiques, talents, capacités, apprentissages, évolutions, natures et objets ; création/validation des Pokémon individuels ; niveau, expérience, PV, statut, IV, EV, nature, talent, capacités, objet tenu et forme.

**Données :** catalogues statiques versionnés et instances individuelles persistantes, chaque Pokémon possédé ayant un identifiant stable. Le Pokédex régional et les espèces/formes spécifiques attendent le fichier du propriétaire.

**Interfaces/événements :** fournit des lectures validées aux combats, résumés, stockage et progression ; reçoit des commandes de modification ; émet création, mise à jour, montée de niveau, évolution et changement de forme.

**Erreurs :** espèce/capacité/talent/forme inconnue ou valeurs hors limites ; rejeter ou isoler les données invalides sans corrompre le profil.

### MOD-06 — Combats, IA, capture et transformations
**Responsabilités :** contexte de rencontre ; combats simples/doubles ; tours, priorités, actions, changements, effets, victoire/défaite/égalité ; IA B5 sans triche ni bonus cachés ; capture en combat et capture directe hors combat comme flux distincts ; EXP, Multi Exp, EV et récompenses ; Méga-Évolution et Primo-Résurgence selon spécifications.

**Données :** état temporaire du combat (combattants, terrain, effets, tours, actions, RNG, journal), paramètres de rencontre et d'IA. Les équipes et rencontres scénaristiques restent à renseigner.

**Interfaces/événements :** reçoit une demande de combat/capture ; lit les données Pokémon et objets via interfaces ; émet début, résolution de tour, capture, victoire, défaite, égalité et résultat final ; renvoie les conséquences à l'orchestrateur.

**Erreurs :** équipe invalide, action impossible, donnée manquante, état incohérent ; interruption uniquement si les règles l'autorisent.

**Frontière :** le combat ne décide pas du placement sur la carte ni des dialogues/écrans suivants. Il renvoie un résultat structuré ; l'orchestrateur applique les conséquences et transitions.

### MOD-07 — Quêtes, progression et récompenses
**Responsabilités :** quêtes, objectifs, conditions et validations ; cinq niveaux du protagoniste et déblocages ; récompenses ; victoires et rangs de dresseurs (Débutant, Duelliste, Master Duelliste), équipes renforcées et délais de revanche selon B2.

**Données :** progression de campagne, expérience/niveau du protagoniste, quêtes, objectifs, compteurs et rangs de dresseurs. Les seuils, PNJ, quêtes et récompenses précises attendent le scénario.

**Interfaces/événements :** reçoit événements du monde, dialogues, combats et achats ; émet progression de quête, quête terminée, progression protagoniste, fonctionnalité débloquée, rang changé et revanche disponible ; demande les récompenses au module inventaire.

**Erreurs :** objectif/récompense inconnue, progression déjà appliquée ou compteur incohérent. Les récompenses doivent être idempotentes pour éviter un double crédit après reprise.

### MOD-08 — Inventaire, économie, boutiques et fabrication
**Responsabilités :** objets et quantités, Poképièces, achats/ventes, marchés, bazar, Mew Caf, utilisation des objets dans le monde et en combat, ressources et recettes de fabrication lorsque définies.

**Données :** inventaire, monnaies, ressources, transactions, catalogues d'objets/prix/boutiques/recettes. Les prix et catalogues de contenu restent à renseigner.

**Interfaces/événements :** reçoit commandes d'achat/vente/utilisation/récompense/fabrication ; vérifie les conditions ; émet ajout/retrait/utilisation d'objet, changement de monnaie et transaction terminée. Ne modifie pas directement un Pokémon ou une quête.

**Erreurs :** fonds/quantité insuffisants, objet indisponible, cible invalide ou effet non applicable. Respecter B3 : effet impossible = objet non consommé et tour non perdu.

### MOD-09 — Équipes, PC, élevage et services spécialisés
**Responsabilités :** équipe active, stockage/boîtes, dépôt/retrait, services décidés (apprentissage, CT, EV, juge IV, suivi EV, gestion d'équipes, objets compétitifs, élevage), conditions d'accès du Mew Caf.

**Données :** organisation des boîtes, équipes sauvegardées, services débloqués, pensionnaires/œufs si élevage activé. PNJ et conditions d'accès restent liés au scénario.

**Interfaces :** utilise le référentiel Pokémon pour lire/modifier les individus ; progression pour les déblocages ; inventaire pour coûts et objets ; émet dépôt, retrait, apprentissage et éclosion.

**Erreurs :** équipe invalide, boîte pleine, Pokémon introuvable, opération interdite ou service non débloqué.

### MOD-10 — Sauvegarde, chargement, reprise et migration
**Responsabilités :** jusqu'à trois profils ; sérialisation d'un état cohérent ; sauvegarde manuelle/automatique selon B2 ; récupération de la dernière sauvegarde valide après fermeture brutale/coupure ; versionnement et migration ; stratégie de stockage navigateur et étude export/import.

**Données :** enveloppes de sauvegarde par profil, métadonnées, version de schéma, marqueurs d'intégrité et état de campagne. Aucun état transitoire de combat/action critique.

**Interfaces :** reçoit une demande uniquement après confirmation d'un point sûr par l'orchestrateur ; émet sauvegarde validée/échouée, récupération disponible, profil chargé et migration requise.

**Erreurs :** quota insuffisant, écriture interrompue, corruption, version inconnue ou migration échouée. Ne jamais remplacer la dernière sauvegarde valide par une écriture partielle. Double emplacement, journal ou écriture atomique restent des solutions à comparer selon le stockage disponible.

### MOD-11 — Interface, accessibilité et présentation
**Responsabilités :** écrans, menus, HUD, dialogues, équipe, sac, résumé, carte, quêtes, boutiques et résultats ; adaptation tactile et tailles d'écran ; lisibilité et retours d'action. L'interface demande une action et affiche le résultat validé ; elle ne porte pas les règles métier.

**Données :** état temporaire d'interface (écran, sélection, focus, pagination, préférences), sans copie de la campagne.

**Interfaces :** envoie commandes à l'application ; lit des modèles de présentation dérivés des modules métier ; réagit aux événements de session/progression.

**Erreurs :** données indisponibles, écran incompatible avec l'état courant ou navigation interrompue ; retour à un écran valide.

### MOD-12 — Ressources, animations, rendu et audio
**Responsabilités :** chargement/cache/libération des sprites, tilesets, UI, animations, effets et sons ; adaptation aux formats du moteur ; rendu de l'exploration, météo, Pokémon visibles, combats et transformations ; maîtrise mémoire et chargements ; conservation des crédits/provenances.

**Données :** manifeste des ressources, métadonnées, chemins, dimensions, variantes, dépendances et crédits. Aucune ressource n'est présumée compatible avant vérification.

**Interfaces :** reçoit des demandes par identifiants logiques de contenu ; fournit les ressources prêtes au rendu ou une erreur contrôlée ; ne décide pas de l'état du jeu.

**Erreurs :** fichier absent, format non supporté, ressource trop lourde, animation incomplète ou licence incertaine ; fallback uniquement si cela ne masque pas une erreur bloquante.

### MOD-13 — Plateforme et distribution
**Responsabilités :** isoler navigateur mobile/desktop et emballage Android ; adaptateurs de stockage, cycle de vie, audio, entrée, plein écran ; build, signature, packaging, versionnement et publication ; identifier les tâches réalisables depuis iPhone et celles exigeant cloud/ordinateur.

**Données :** configuration de plateforme et métadonnées de build/distribution, sans règles de jeu.

**Interfaces :** expose des services techniques abstraits au noyau ; ne modifie jamais directement la campagne.

**Erreurs :** stockage/autorisation indisponible, espace insuffisant, perte de focus, suspension/reprise, échec de packaging ou mise à jour.

## 4. Contrats entre modules et flux

### 4.1 Commandes et événements
Une **commande** est une demande qui peut être acceptée ou refusée (achat, combat, sauvegarde). Un **événement** est un fait validé (capture, quête terminée, météo changée). Un événement de réussite n'est publié qu'après validation et application de l'opération.

Les événements transversaux sont distribués par l'orchestrateur ou un mécanisme contrôlé. Les dépendances directes sont limitées aux interfaces stables nécessaires.

### 4.2 Chargement d'une partie
1. La plateforme démarre l'application.
2. L'application affiche l'écran titre et demande les profils.
3. Le joueur sélectionne un profil.
4. Le module sauvegarde vérifie intégrité, version et dernière sauvegarde valide.
5. Une migration éventuelle est préparée sans détruire la source valide.
6. L'état de campagne est restauré.
7. Le monde charge la carte et les entités nécessaires.
8. Temps, météo et événements persistants reprennent depuis l'état sauvegardé.
9. L'exploration s'affiche lorsque les éléments indispensables sont prêts.

### 4.3 Interaction et événement prioritaire
1. Le monde détecte interaction ou déclencheur.
2. Le module événements vérifie conditions et priorité.
3. L'orchestrateur décide du contexte à ouvrir.
4. Si un événement prioritaire annule un combat, la demande est rejetée avant le démarrage du combat.
5. Le module concerné exécute l'action.
6. Les événements validés mettent à jour quêtes, inventaire et progression.
7. L'orchestrateur revient à un état cohérent et identifie éventuellement un point sûr.

### 4.4 Combat
1. Le monde/événement demande un combat.
2. L'orchestrateur vérifie restrictions et construit la rencontre.
3. Le module combat exécute le combat selon les règles.
4. Il renvoie un résultat final structuré.
5. L'orchestrateur applique capture, états Pokémon, EXP, EV, argent, objets, progression et événements.
6. Le combat se ferme et monde/interface retrouvent un état cohérent.
7. Une sauvegarde automatique peut être demandée après le combat, uniquement à un point sûr.

### 4.5 Sauvegarde
1. L'orchestrateur identifie un point sûr autorisé.
2. Il vérifie l'absence de combat, dialogue bloquant ou événement critique.
3. Le module sauvegarde collecte un instantané cohérent des données persistantes.
4. L'instantané est sérialisé et écrit avec protection contre interruption.
5. La nouvelle sauvegarde n'est marquée valide qu'après vérification.
6. L'ancienne sauvegarde valide n'est remplacée qu'après confirmation de la nouvelle.

## 5. Catégories de données

### 5.1 Référentiels statiques
Catalogues espèces/formes, statistiques, talents, capacités, évolutions, objets et règles ; définitions génériques d'événements/quêtes ; définitions de cartes/collisions/connexions ; métadonnées des ressources. Ils sont versionnés avec le jeu et ne sont pas dupliqués intégralement dans chaque sauvegarde.

### 5.2 Données de contenu
Lieux, cartes et connexions concrètes ; PNJ/dialogues/services/équipes ; quêtes/objectifs/récompenses ; rencontres et espèces éligibles ; boutiques/prix/recettes ; événements narratifs et déclencheurs. Ces données attendent le scénario et le Pokédex régional.

### 5.3 État persistant de campagne
Profil et version de schéma ; carte/position/état des zones ; temps/période/météo ; Pokémon individuels, équipe, stockage et œufs ; inventaire/Poképièces/ressources ; progression et déblocages ; quêtes/objectifs ; événements réalisés ; dresseurs, victoires, rangs, équipes renforcées et revanches ; paramètres persistants. Le modèle détaillé sera défini dans le document de sauvegarde.

## 6. Propriété et cohérence des données

| Donnée | Module propriétaire |
|---|---|
| Position, carte et objets du monde | Monde / exploration |
| Temps, météo, événements environnementaux | Simulation du monde |
| Dialogues et événements réalisés | Entités / événements |
| Pokémon individuels et caractéristiques | Référentiel Pokémon |
| Combat en cours | Combat |
| Quêtes, progression et rangs | Quêtes / progression |
| Inventaire, Poképièces et transactions | Inventaire / économie |
| Équipes et boîtes | Stockage Pokémon |
| Profil, sauvegarde et version | Sauvegarde |
| Sélection d'écran et focus | Interface / session |

Une donnée persistante a un seul propriétaire. Les autres modules demandent une modification par commande et reçoivent un événement après validation. Les opérations susceptibles d'être rejouées après interruption doivent être idempotentes ou protégées par un identifiant d'opération afin d'éviter les doubles récompenses.

## 7. Exigences transversales

- Calculs de combat, capture, EXP, EV et progression déterministes et testables ; hasard isolable en test.
- Chargement progressif, libération des ressources inutilisées et limitation de la simulation hors écran.
- Toutes les opérations principales réalisables au tactile.
- Fonctionnement solo autant que possible sans réseau permanent ; limites de stockage Web à vérifier.
- Validation des données importées, sauvegardes et migrations.
- Journal technique des erreurs, transitions, migrations et échecs de sauvegarde.
- Lisibilité, contraste, zones tactiles adaptées et réduction des animations si possible.
- Une ressource ou erreur de stockage ne doit pas corrompre toute la campagne.

## 8. Dépendances et points ouverts

### 8.1 Scénario/Pokédex
Cartes, lieux, connexions, entrées et déclencheurs ; PNJ, dialogues, services et équipes ; quêtes, conditions, seuils et récompenses ; espèces régionales, rencontres et paramètres d'apparitions massives ; catalogues, prix, objets et recettes ; événements et conditions narratives. Ces éléments restent en attente des fichiers du propriétaire.

### 8.2 Moteur et plateforme
Workflow éditeur depuis iPhone/cloud ; cartes/collisions/événements ; séparation données/règles ; combat personnalisé B1–B8 ; spritesheets, animations et entités nombreuses ; stockage navigateur, export/import et récupération ; packaging APK/signature/mises à jour ; performances sur appareils mobiles. À confronter à l'audit IA2, aux documentations officielles et à des preuves de concept autorisées.

### 8.3 Conception à détailler
Format des données et identifiants stables ; fréquence de simulation du monde vivant ; pause du temps selon menus/dialogues/combats ; stratégie RNG et reproductibilité ; transaction et écriture de sauvegarde selon API disponibles ; migrations entre versions de contenu ; format d'export/import.

## 9. Critères architecturaux pour le choix du moteur

Un candidat ne doit pas être retenu uniquement parce qu'il affiche une carte 2D ou lance un combat simple. Il doit permettre, directement ou par extensions maîtrisables :
1. séparer données, règles, présentation et persistance ;
2. charger plusieurs cartes connectées ;
3. orchestrer des événements et transitions complexes ;
4. héberger un combat personnalisé conforme à B1–B8 ;
5. contrôler sauvegarde et reprise de manière fiable ;
6. fonctionner sur navigateurs mobiles et permettre un APK Android ;
7. rester maintenable dans le workflow réellement accessible au propriétaire.

L'audit IA2 et les preuves ultérieures mesureront ces capacités. GDevelop est désormais le moteur/client de référence provisoire approuvé ; ce choix reste réversible et non validé techniquement.

## 10. Statut et suite

Cette première architecture logique définit les modules et leurs frontières. Elle n'est pas une architecture cible validée.

Prochaines étapes :
1. modèle conceptuel détaillé des données persistantes et des sauvegardes ;
2. exigences non fonctionnelles et matrice des risques ;
3. matrice de compatibilité ressources/besoins sans modifier les assets ;
4. confrontation avec l'audit IA2 et les documentations officielles ;
5. architecture cible à soumettre au propriétaire.

Aucun code, prototype, test d'intégration, import d'assets ou choix final de moteur n'est autorisé. Le développement reste conditionné à la validation explicite de l'architecture par le propriétaire.
---

## 9. Extension d'architecture — comptes, réseau et multijoueur multiplateforme

Statut : exigences ajoutées le 21 décembre 2026 ; conception logique à examiner, non validée. Aucun service, protocole, moteur ou fournisseur n'est choisi. Aucun système réseau n'est implémenté ou testé.

### 9.1 Objectifs fonctionnels

- Les joueurs peuvent échanger des Pokémon et participer à des combats en ligne, notamment depuis la version navigateur.
- Un compte utilisateur créé depuis l'APK doit pouvoir être utilisé depuis le navigateur, et inversement.
- Le joueur peut retrouver sa progression sur plusieurs appareils après authentification et synchronisation.
- Sur Android, un joueur peut héberger une session locale que d'autres rejoignent. Le Wi-Fi local est la voie prioritaire à étudier ; Bluetooth reste une possibilité secondaire à évaluer.
- Plusieurs joueurs peuvent être présents dans un même espace de monde et voir leurs avatars respectifs.
- La présence d'un visiteur ne doit jamais fusionner ni altérer les aventures individuelles.

### 9.2 Distinction identité, profil et appareil

Trois niveaux doivent rester distincts :
1. **Compte utilisateur** : identité commune aux plateformes, authentification et droits en ligne.
2. **Profil de partie** : campagne indépendante, avec un maximum de trois profils conformément aux règles déjà définies. Chaque profil possède son propre état narratif et sa propre sauvegarde.
3. **Appareil/session** : navigateur ou installation Android actuellement connectée, avec ses capacités locales et son état temporaire.

L'identifiant du compte ne remplace pas l'identifiant du profil. La synchronisation doit permettre de retrouver les profils autorisés sur un autre appareil sans mélanger les campagnes. Les règles de création, association, récupération de compte et conflits de synchronisation restent à spécifier.

### 9.3 Nouveaux domaines logiques

Ces responsabilités peuvent être des modules ou des services séparés selon le moteur et l'architecture cible ; leur découpage final reste ouvert.

**MOD-14 — Identité, authentification et comptes**
- Inscription, connexion, déconnexion, récupération de compte et gestion des sessions.
- Identité indépendante de la plateforme ; mêmes comptes utilisables sur navigateur et APK.
- Contrôle d'accès aux profils et opérations en ligne.
- Ne stocke pas les règles métier ni ne modifie directement une campagne.

**MOD-15 — Synchronisation et sauvegarde cloud**
- Synchroniser les profils entre appareils après authentification.
- Définir versionnement, intégrité, reprise après interruption, conflits et stratégie de résolution.
- Préserver les sauvegardes locales valides ; une synchronisation incomplète ne doit jamais détruire la dernière version récupérable.
- Prévoir les états hors ligne, en attente, synchronisé et conflit.
- Définir précisément l'autorité des données pour chaque opération ; ne pas appliquer une règle simpliste « dernière écriture gagnante » aux opérations sensibles.

**MOD-16 — Services multijoueur en ligne**
- Gérer demandes et transactions d'échange, combats en ligne, invitations, présence, création/rejoindre/quitter une session et reconnexion.
- Valider côté serveur les opérations qui affectent des ressources ou Pokémon transférés afin d'empêcher duplications, pertes et falsifications.
- Garantir l'idempotence des transactions et leur traçabilité.
- Définir matchmaking/invitations, délais d'attente, abandon, déconnexion, reprise et résultats.
- Les échanges et combats doivent rester utilisables par les clients navigateur et Android via des interfaces communes.

**MOD-17 — Sessions locales et présence parallèle**
- Découvrir/rejoindre une session Android locale ; étudier Wi-Fi local en priorité et Bluetooth en option, sans présumer de leur compatibilité simultanée ni de leurs limites.
- Synchroniser les avatars et les informations minimales nécessaires à la présence dans le monde.
- Distinguer la session de présence partagée des états individuels de campagne.
- Permettre à un joueur de rejoindre l'espace de monde d'un ami sans prendre le contrôle de sa campagne.

### 9.4 Règle fondamentale : présence parallèle et isolation des aventures

La présence partagée est une couche sociale superposée à deux campagnes indépendantes, et non une campagne coopérative fusionnée.

Pour chaque joueur, restent strictement individuels :
- scénario, progression narrative et drapeaux d'événements ;
- quêtes, objectifs, dialogues et choix ;
- état des PNJ et interactions avec eux ;
- événements déclenchés ou terminés ;
- rencontres, apparitions et état des Pokémon sauvages ;
- équipe, PC, inventaire, monnaie, objets et récompenses ;
- position de progression et sauvegarde de campagne.

Le visiteur apparaît comme un avatar distant dans l'espace partagé, mais ses actions ne doivent pas déclencher, valider, annuler ou modifier les événements narratifs de l'hôte. Réciproquement, l'état narratif de l'hôte ne doit pas modifier la progression du visiteur.

Les interactions communes devront être explicitement définies comme sociales et autorisées : par exemple présence, emotes ou échanges/combat lancés par un service multijoueur dédié. Elles ne deviennent jamais des modifications implicites du scénario ou de la campagne de l'autre joueur.

Les interactions avec un PNJ, un objet, un déclencheur, une porte, une quête ou un événement de campagne sont résolues dans le contexte individuel du joueur qui agit. Si l'espace visuel est commun, le résultat de cette interaction reste privé à ce joueur. Les détails de représentation des divergences de monde devront être conçus sans inventer de contenu scénaristique.

### 9.5 Autorité, sécurité et cohérence

- L'authentification identifie le compte ; l'autorisation vérifie l'accès au profil, à la session et à l'opération demandée.
- Les clients ne doivent pas être considérés comme autorités fiables pour les échanges, les résultats compétitifs ou les modifications sensibles de données.
- Les opérations critiques doivent être validées et enregistrées de manière atomique côté service autoritaire, avec identifiants d'opération et protection contre rejeu/double exécution.
- Chiffrer les communications et protéger les jetons de session selon les capacités des plateformes.
- Prévoir validation des entrées, limitation des abus, journalisation utile sans exposer de données privées, et mécanismes de signalement/blocage si les fonctions sociales l'exigent.
- Définir confidentialité, visibilité de présence, invitations et consentement à rejoindre une session.
- Ne jamais exposer les données narratives, inventaires ou sauvegardes d'un joueur à un autre par le seul fait de partager un monde.

### 9.6 Flux réseau conceptuels

**Connexion et récupération multiplateforme**
1. Le client navigateur ou Android authentifie le compte.
2. Le service vérifie l'identité et les droits.
3. Le joueur choisit un profil parmi ceux de son compte.
4. Le service de synchronisation compare versions et intégrité locale/cloud.
5. Les conflits sont présentés ou résolus selon des règles définies par type de donnée ; aucune sauvegarde valide n'est écrasée par une opération partielle.
6. Le profil cohérent est chargé dans la session locale.

**Échange en ligne**
1. Les joueurs consentent à une proposition d'échange.
2. Le service vérifie comptes, profils, Pokémon éligibles et état courant.
3. Les deux côtés confirment les termes exacts.
4. Une transaction atomique transfère les Pokémon ; en cas d'échec, aucun côté ne perd son Pokémon.
5. Un résultat traçable est renvoyé aux deux clients.

**Combat en ligne**
1. Les joueurs créent ou rejoignent un défi.
2. Les règles, équipes et paramètres sont validés.
3. Le service coordonne le combat et l'échange des actions/résultats selon un modèle d'autorité à déterminer.
4. Les déconnexions, délais, abandons et résultats sont traités selon des règles explicites.
5. Les conséquences autorisées sont appliquées à chaque profil sans modifier la progression narrative de l'autre.

**Présence parallèle**
1. Un hôte ouvre une session et définit sa visibilité/accès.
2. Un visiteur rejoint avec consentement et autorisation.
3. Les clients échangent les données minimales d'avatar et de position.
4. Chaque client continue de simuler et résoudre sa propre campagne.
5. Les interactions de campagne restent locales ; seules les interactions sociales explicitement prévues sont partagées.
6. À la sortie ou déconnexion, chaque campagne demeure cohérente et indépendante.

**Session locale Android**
1. L'hôte démarre une session locale.
2. Les appareils découvrent la session par un mécanisme compatible avec la plateforme.
3. L'invité accepte et rejoint.
4. Les messages de présence sont synchronisés ; les règles d'isolation restent identiques au mode en ligne.
5. La session se termine sans fusion de sauvegardes ni transfert implicite de progression.

### 9.7 Dépendances et questions ouvertes

À étudier avant le choix du moteur : transport réseau navigateur/Android, connectivité Web, backend, authentification, stockage cloud, autorité serveur, hébergement de sessions locales Android, découverte réseau, restrictions Bluetooth, reconnexion, coûts d'exploitation, confidentialité, sécurité et maintenance.

Le Wi-Fi local est une priorité d'étude, pas une décision d'implémentation. Bluetooth est optionnel et ne doit pas devenir un critère éliminatoire avant étude. Le fonctionnement des échanges et combats depuis le navigateur est une exigence de compatibilité, pas la preuve qu'un moteur ou service candidat la satisfait.

### 9.8 Critères d'acceptation à définir avant tout test

- Un compte créé sur Android peut se connecter au navigateur avec les mêmes identifiants, et réciproquement.
- Un profil retrouve une progression cohérente sur un autre appareil, avec récupération après interruption et gestion explicite des conflits.
- Un échange ne peut ni dupliquer ni faire perdre un Pokémon en cas d'échec ou de déconnexion.
- Les combats en ligne sont accessibles depuis navigateur et Android.
- Une session Android locale peut être rejointe par Wi-Fi local si la faisabilité est confirmée ; Bluetooth est évalué séparément.
- Deux joueurs voient leurs avatars dans la session partagée.
- Les interactions, quêtes, dialogues, événements, PNJ, inventaires, équipes et sauvegardes de chaque joueur restent indépendants.
- Quitter ou perdre la connexion ne fusionne ni ne corrompt les campagnes.

Ces critères sont des objectifs à vérifier ultérieurement, pas des tests déjà exécutés.


## 8. Déclinaison de la référence technique provisoire

La référence approuvée est GDevelop pour le client, Nakama pour les services de jeu et Pokémon Showdown comme candidat à adapter derrière un Battle Engine Adapter. Les responsabilités et flux détaillés sont définis dans `PROVISIONAL_TECHNICAL_ARCHITECTURE.md`.

Principes à appliquer aux modules existants :
- les événements GDevelop présentent et orchestrent les commandes ; ils ne deviennent pas l'unique emplacement des règles métier ;
- les opérations d'identité, profils, sauvegardes cloud, échanges et multijoueur passent par des contrats applicatifs contrôlés ;
- le simulateur de combat est isolé derrière un adaptateur et ne modifie jamais directement les données persistantes ;
- les résultats sensibles sont validés et appliqués par le domaine propriétaire avec idempotence ;
- les données de campagne et les données de présence restent strictement séparées ;
- les référentiels, versions de règles, contenu et état de campagne restent distincts.

Cette déclinaison ne démontre pas la capacité de GDevelop, de Nakama ou de Showdown. Aucun code tiers n'est intégré, aucun test n'est réalisé et le développement reste non autorisé.

## 9. Matrice de responsabilités par domaine

La synthèse des propriétaires logiques et frontières entre client, domaine de jeu et services est disponible dans `DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md`. Elle complète les modules et flux définis dans cette architecture logique, notamment pour les domaines ajoutés de compte, synchronisation, échanges, combat en ligne, présence et session locale.

Cette référence ne change pas la séparation des campagnes et ne sélectionne aucun fournisseur ou protocole.


## Présentation des combats — contrat de données et catalogue d'événements

Le rendu des animations et effets audio relève de la couche de présentation, séparée des règles du domaine combat. Les événements métier déjà résolus sont consommés par un lecteur de séquences de données versionnées ; ce lecteur ne modifie jamais les résultats de combat et doit disposer de solutions de repli si une ressource manque.

- Le format des séquences et du catalogue de ressources est défini dans [`BATTLE_PRESENTATION_ANIMATION_DATA_CONTRACT.md`](../battle/BATTLE_PRESENTATION_ANIMATION_DATA_CONTRACT.md).
- Les identifiants d'événements, déclencheurs, enveloppes, payloads, ordre causal et fallbacks sont définis dans [`BATTLE_PRESENTATION_EVENT_CATALOG.md`](../battle/BATTLE_PRESENTATION_EVENT_CATALOG.md).

Ces documents restent des contrats documentaires à valider avec les spécifications de combat et l'architecture technique avant toute implémentation.


## Matrice des ressources de présentation des combats

La correspondance entre événements, animations, audio et fallbacks est définie dans [`BATTLE_PRESENTATION_EVENT_ASSET_MAPPING.md`](../battle/BATTLE_PRESENTATION_EVENT_ASSET_MAPPING.md). Elle ne déclare aucun média acquis ou validé.


## Bibliothèque des effets partagés

Les familles visuelles et sonores réutilisables, leurs règles de composition, de superposition et d'accessibilité sont définies dans [`BATTLE_PRESENTATION_SHARED_EFFECT_FAMILIES.md`](../battle/BATTLE_PRESENTATION_SHARED_EFFECT_FAMILIES.md).

## Classification des attaques Gen9

La classification initiale des 685 IDs d'attaques du snapshot Gen9, avec familles visuelles/sonores et candidates dédiées, est documentée dans [`GEN9_MOVE_PRESENTATION_CLASSIFICATION.md`](../battle/GEN9_MOVE_PRESENTATION_CLASSIFICATION.md) et ses données détaillées dans `data/battle/gen9_move_presentation_classification.json`. Cette classification reste à revoir et ne constitue pas une intégration de médias.
