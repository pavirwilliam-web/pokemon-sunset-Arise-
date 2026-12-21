# Coordination des IA — Pokémon Sunset Arise

Dernière mise à jour : 21 décembre 2026

## Objectif

Deux intervenants IA contribuent au projet en parallèle : ChatGPT et l'IA numéro 2. Leurs responsabilités sont séparées afin d'éviter les doublons, les conflits de fichiers et les modifications contradictoires.

Le dépôt concerné est `pavirwilliam-web/pokemon-sunset-Arise-`.

## Règle commune obligatoire avant toute modification

Avant toute modification du dépôt, l'IA annonce :
1. le travail précis qu'elle va effectuer ;
2. les chemins exacts des fichiers qu'elle prévoit de créer ou modifier ;
3. les éventuelles ressources externes concernées.

Elle vérifie que ces fichiers ne sont pas en cours de modification par l'autre IA. Si le périmètre chevauche celui de l'autre IA, elle suspend la modification et demande une coordination.

Après modification, elle communique les chemins, le commit, les contrôles réellement effectués et les éventuelles limites. Aucune IA ne doit prétendre qu'un élément a été vérifié si elle ne l'a pas réellement contrôlé.

Les deux IA peuvent consulter le dépôt entier pour comprendre le projet. Les restrictions ci-dessous concernent les modifications, pas la lecture.

---

## ChatGPT — Responsable principal de la documentation et de la coordination

### Mission actuelle

Poursuivre la documentation et la validation des mécaniques et données du jeu, notamment les systèmes de combat B1 à B8 et les mécaniques fondamentales restantes. Réunir et contrôler les livrables avant la conception de l'architecture.

L'audit technique et visuel des sprites Méga EBDX est terminé au niveau documenté dans `docs/battle/MEGA_BATTLE_SPRITES_ASSET_AUDIT.md` ; aucun sprite n'a encore été importé.

### Domaine principal de ChatGPT

- mécaniques et règles de combat ;
- déroulement des combats, sauvegarde d'état liée aux combats, sac et objets en combat ;
- récompenses et progression après combat ;
- IA des adversaires ;
- capture en combat et hors combat ;
- Méga-Évolution et Primo-Résurgence ;
- formes Pokémon et matrice de compatibilité ;
- sprites, animations et ressources Pokémon de combat ;
- documents dans `docs/battle/` et audits associés.

### Restrictions de l'IA numéro 2

Ne pas modifier les fichiers de `docs/battle/`, les audits de combat, les sprites Pokémon de combat, les ressources Méga/Primo, ni les documents techniques d'animation de combat.

---

## IA numéro 2 — Responsable de l'audit des ressources générales hors combat

### Bilan des mesures dimensionnelles — trois packs (20 décembre 2026)

La dernière version de l'index `docs/third-party/ds-human-overworlds/TECHNICAL_INDEX_IA2.csv` a été contrôlée : les **1 064/1 064 PNG** disposent désormais d'une mesure réelle enregistrée à partir de leur signature et de leur en-tête IHDR.

Répartition vérifiée dans le CSV :
- VanillaSunshine Gen 4 : **234/234 PNG mesurés** ;
- PurpleZaffre Gen 4 : **495/495 PNG mesurés** ;
- PurpleZaffre Gen 5 : **335/335 PNG mesurés**.

Le rapport `docs/third-party/ds-human-overworlds/TECHNICAL_AUDIT_IA2.md` précise les niveaux de contrôle : 104 PNG ont en plus fait l'objet d'un parcours structurel des chunks jusqu'à IEND et les 1 064 PNG uniques ont été ouverts visuellement. La mesure des dimensions et l'inspection visuelle sont terminées pour les 1 064 PNG. La mesure des dimensions ne signifie pas que les 1 064 flux IDAT ont été décodés intégralement ; la transparence effective par pixel et la validation structurelle approfondie restent à faire.

**Statut :** la couverture de l'index, les mesures dimensionnelles et l'inspection visuelle des 1 064 PNG sont terminées. Les contrôles approfondis restants doivent être distingués de ces mesures et consignés sans extrapolation. Le livrable de cette deuxième mission a été remis et contrôlé ; les réserves techniques restent documentées. Après validation de coordination par le propriétaire, IA2 peut poursuivre sa troisième mission distincte d'inventaire général hors combat.

### Résolution du blocage technique et progression IA2 — 20 décembre 2026

Le premier accès aux blobs PNG par la récupération GitHub en texte avait échoué avec **HTTP 400 : « GitHub Fetch only accepts UTF-8 text »**. Une méthode alternative a été trouvée : récupérer chaque fichier avec l'encodage **Base64**, puis afficher l'image pour inspection.

**Résultat vérifié :** Les 1 064 PNG de l'index ont maintenant tous été récupérés et affichés avec succès. La dernière passe a traité les 52 entrées jusque-là non marquées (entrées 1 012 à 1 064) ; le CSV recense désormais **1 064/1 064 PNG uniques inspectés visuellement**. Les planches humaines de 256 × 256 montrent fréquemment une organisation apparente en 4 colonnes × 4 rangées, avec des cellules candidates de 64 × 64 ; certaines variantes d'action n'occupent toutefois qu'une partie de la grille. Les ressources examinées comprennent aussi des objets, sprites Pokémon, effets et autotiles. Les 22 familles de dimensions sont désormais représentées visuellement, y compris 192 × 192. Les planches de 512 × 512 et 1 024 × 1 024 présentent des organisations différentes des sprites humains 256 × 256. Il s'agit d'observations visuelles, pas d'une validation du mapping des directions, de l'ordre des frames ou de leur cadence.

**Le blocage d'accès binaire est levé et l'inspection visuelle est achevée.** Les contrôles restant ouverts sont le décodage exhaustif des flux IDAT des 1 064 PNG, la mesure programmatique de la transparence effective pixel par pixel et le contrôle approfondi de l'intégrité des fichiers qui n'ont pas fait l'objet du parcours de chunks. Le canal alpha signalé dans l'en-tête PNG ne prouve pas que les pixels de fond soient transparents.

Aucun asset source ne doit être modifié, converti, déplacé ou importé. Les contrôles et limites doivent continuer à être consignés sans extrapolation.

### Première mission : audit statique général — TERMINÉE ET VALIDÉE

Rapport remis : `docs/GENERAL_ASSETS_AUDIT.md`. L'audit statique du dépôt et une seconde passe de classification des noms/variantes sont acceptés comme livrable de première passe. Limites conservées : les images n'ont pas toutes été ouvertes, les animations n'ont pas été validées, aucun test moteur/appareil n'a été réalisé. Aucun asset n'a été modifié ou importé.

### Deuxième mission : audit technique des sprites humains DS — LIVRÉE, AUDIT CROISÉ EFFECTUÉ

Périmètre strict : `assets/characters/overworld/ds/source-packs/` et les documents de provenance/audit associés hors de `docs/battle/`.

Objectif réalisé : transformer l'inventaire des 1 064 PNG présents dans les trois packs en un index technique exploitable pour préparer ultérieurement l'exploration, sans sélectionner définitivement les personnages du scénario. La classification prudente identifie 865 fichiers comme personnages ou sprites humains probables ; les 199 autres sont classés en Pokémon non humains, objets, effets/animations/décors ou autotiles.

Travail demandé :
1. Recenser chaque PNG par pack, chemin, nom et dimensions réelles.
2. Détecter transparence, format, dimensions atypiques, fichiers corrompus et doublons binaires exacts.
3. Regrouper les noms en catégories prudentes (protagoniste, classe/PNJ, action/état, objet/effet, incertain) sans déduire un rôle non prouvé.
4. Identifier les planches qui semblent être des grilles de frames ; relever les dimensions de cellule possibles, directions et états indiqués par les noms, en distinguant hypothèse et validation visuelle.
5. Inspecter visuellement un échantillon représentatif de chaque pack et de chaque famille de dimensions/noms ; consigner les cas non inspectés.
6. Signaler les variantes de marche/course/vélo/surf et autres actions, sans inventer leur ordre ni leur cadence si elles ne sont pas vérifiables.
7. Contrôler les notices de provenance et crédits déjà présentes, sans déclarer les droits juridiquement certifiés.
8. Produire un index CSV ou Markdown et un rapport complémentaire séparé, après avoir annoncé les chemins proposés.

Limites : ne pas modifier, convertir, déplacer ou importer les images ; ne pas coder de lecteur d'animation ; ne pas choisir les sprites des personnages du scénario ; ne pas toucher aux assets ou documents de combat.

Livrable attendu : chemins exacts, résultats mesurés, méthode, limites, anomalies, index consultable et liste des contrôles encore nécessaires. L'IA numéro 2 s'arrête après ce livrable et attend validation.

Examiner le dépôt et dresser un inventaire factuel des catégories suivantes :

- cartes, île, régions, zones, environnements et décors ;
- protagoniste, personnages, PNJ et sprites d'exploration ;
- animations d'exploration et interactions dans le monde ;
- interfaces, menus, HUD et éléments graphiques hors combat ;
- musiques, ambiances et effets sonores ;
- icônes, illustrations et autres ressources visuelles ;
- ressources techniques nécessaires à l'exploration et aux systèmes hors combat.

Pour chaque catégorie, indiquer :
1. les éléments réellement présents dans le dépôt, avec leurs chemins ;
2. les éléments présents mais incomplets ou provisoires ;
3. les éléments prévus dans la conception mais absents du dépôt, uniquement si une source du projet permet de l'établir ;
4. les ressources réutilisables possibles ;
5. les lacunes, incertitudes et dépendances à clarifier.

**Bilan de remise :** les deux livrables (`TECHNICAL_AUDIT_IA2.md` et `TECHNICAL_INDEX_IA2.csv`) ont été remis et leur cohérence a fait l'objet d'un audit croisé. Les 1 064 dimensions sont renseignées ; les limites de contrôle restent explicites. La mission d'inventaire technique est donc livrée et l'inspection visuelle exhaustive est acquise ; la certification complète des PNG reste à faire. IA2 attend une nouvelle instruction avant tout autre travail.

### Troisième mission : audit ciblé des lacunes et documentation des ressources hors combat — LIVRÉE, REVUE EN ATTENTE

**Autorisation du propriétaire :** mission réduite et recentrée, avec deux priorités supplémentaires expressément validées : vérifier la couverture et la compatibilité de l'interface Galar téléchargée, et exploiter la documentation officielle/amont des projets déjà réutilisés.

**Principe directeur : éviter tout travail redondant.** Le rapport `docs/GENERAL_ASSETS_AUDIT.md`, l'audit et l'index DS, les notices de provenance/crédits et les documentations amont constituent le point de départ. Ne pas refaire les comptages, dimensions ou inventaires déjà fiables. Ne pas produire une documentation parallèle si la documentation du projet source répond déjà au besoin.

#### 0. Socle de la mission réduite — à conserver intégralement

Les tâches suivantes constituent le cœur de la mission initialement validée. Les vérifications de l'interface Galar et des documentations amont décrites ci-dessous s'y ajoutent ; elles ne les remplacent pas.

1. **Contrôler les lacunes documentaires réelles** : vérifier les informations essentielles déjà présentes dans les rapports et notices, notamment provenance, crédits, conditions d'utilisation, restrictions et dépendances. Corriger ou compléter uniquement les manques factuels utiles ; ne pas recopier les informations déjà fiables.
2. **Compléter les catégories réellement non couvertes** : examiner seulement les éléments hors combat qui restent insuffisamment documentés et pourraient être nécessaires pour préparer le jeu, en particulier les données cartographiques/cartes/zones/décors, l'audio (musiques, ambiances, effets) et les systèmes/outils hors combat. Les absences constatées dans le dépôt doivent rester qualifiées « non trouvées dans le dépôt » et, si nécessaire, « à confirmer hors dépôt ».
3. **Consolider l'existant** : réutiliser et compléter `docs/GENERAL_ASSETS_AUDIT.md` ainsi que l'index central existant ou en préparation. Ne créer ni inventaire parallèle ni nouvelle liste exhaustive. Ajouter uniquement les informations nouvelles et utiles, avec les références vers les documents sources.

Pour chaque lacune, préciser si elle est nécessaire **avant l'architecture**, **avant le développement/l'intégration**, ou seulement **plus tard**. Ne pas lancer un chantier pour une information qui n'est pas nécessaire à la prochaine étape du projet.

#### 1. Vérification prioritaire de l'interface Galar téléchargée

Ressources ciblées : `assets/ui/galar/montmoguri/graphics/` (122 fichiers selon l'audit existant), avec les notices et références amont déjà présentes, notamment `docs/third-party/montmoguri/IMPORT_SOURCE.md` et `CREDITS.md`.

- Examiner les fichiers et la documentation amont pour établir quels écrans et composants sont effectivement couverts : menus, HUD, sac, équipe, stockage/boîtes, résumé Pokémon, Pokédex, carte, dialogues/fenêtres, popups et navigation mobile, selon ce qui existe réellement.
- Comparer cette couverture aux systèmes déjà spécifiés dans le projet. Distinguer les éléments couverts, partiellement couverts, absents et non requis à ce stade.
- Vérifier les formats, tailles, dépendances, conventions et contraintes décrites par le projet source, ainsi que les hypothèses d'intégration qu'on peut établir sans moteur.
- Évaluer la compatibilité technique à deux niveaux : (a) ce qui est vérifiable maintenant à partir des fichiers et de la documentation ; (b) ce qui ne pourra être confirmé qu'après choix du moteur et essai sur navigateur/Android.
- Ne jamais qualifier l'interface de « compatible » ou « prête à intégrer » sans preuve. Ne pas lancer de conversion, adaptation, intégration ou test moteur.

Livrable : une matrice courte « besoin du jeu / ressource présente / couverture / compatibilité vérifiable / réserve ou dépendance ». Recommander seulement les vérifications réellement bloquantes avant de pouvoir démarrer l'architecture ou le développement.

#### 2. Exploitation des documentations des projets et ressources déjà réutilisés

Identifier les projets externes déjà importés ou dont une part importante est réutilisée, puis consulter en priorité leurs documentations existantes : guides d'installation/intégration, formats et structures, métadonnées, dépendances, limites, licences, crédits et recommandations des auteurs.

Point de départ non exhaustif :
- GameDataPacks Gen9 et ses notices amont/provenance ;
- Montmoguri / ressources UI Galar et projet source `pokeemerald-expansion` ;
- PokéSprite et ses fichiers README/licence ;
- packs de sprites humains DS et leurs crédits/notices ;
- toute autre ressource déjà identifiée dans `docs/GENERAL_ASSETS_AUDIT.md` et les notices `docs/third-party/`.

Pour chaque source, relever uniquement :
1. le projet d'origine et les liens/documents de référence ;
2. ce que le projet fournit réellement et à quelle partie de Sunset Arise cela peut servir ;
3. les prérequis, formats, dépendances ou règles d'utilisation indispensables ;
4. les limites de compatibilité ou d'adaptation connues ;
5. les crédits/licences/restrictions à préserver ;
6. les informations absentes qui empêcheraient réellement de réutiliser la ressource.

Ne pas recopier les documentations amont. Fournir un résumé utile et des liens vers les documents sources. Ne pas supposer qu'un code ou système du projet d'origine a été importé lorsque seuls ses graphismes ou données le sont.

#### 3. Audit limité des lacunes hors combat réellement utiles

Réutiliser les audits et notices existants pour contrôler seulement les lacunes qui pourraient empêcher la préparation de l'architecture ou le démarrage ultérieur du jeu : ressources cartographiques et audio non encore localisées dans le dépôt, données/systèmes hors combat insuffisamment décrits, dépendances techniques importantes, provenance ou conditions d'utilisation manquantes.

- Distinguer « non trouvé dans le dépôt » de « inexistant » ; demander confirmation uniquement si cette distinction change une décision nécessaire.
- Ne pas refaire l'inventaire détaillé des 2 726 sprites Pokémon Gen9 ni celui des 1 064 PNG DS.
- Ne pas refaire les comptages UI Galar, PokéSprite, icônes ou autres familles déjà recensées.
- Ne pas entreprendre de mesures exhaustives, inspection pixel par pixel ou contrôles approfondis qui ne sont pas nécessaires à une décision immédiate.
- Les éléments utiles plus tard mais non bloquants doivent être classés « à traiter après choix du moteur » ou « avant intégration », sans devenir des chantiers immédiats.

#### Livrables et périmètre

- Mettre à jour `docs/GENERAL_ASSETS_AUDIT.md` uniquement si une correction ou une information nouvelle utile évite une redondance ; ne pas créer un second inventaire général.
- Si un index central existe déjà ou est en préparation, le compléter seulement avec les champs manquants réellement utiles ; ne pas dupliquer les listes existantes.
- Remettre une synthèse priorisée : « nécessaire avant architecture », « nécessaire avant développement/intégration », « à traiter plus tard », « déjà couvert par la documentation amont ».
- Citer les chemins et liens exacts des sources consultées et indiquer ce qui a réellement été lu ou vérifié.

**Limites obligatoires :**
- Ne modifier, déplacer, supprimer, convertir ou importer aucun asset.
- Ne modifier aucun fichier de `docs/battle/` ni aucune spécification de combat.
- Ne coder aucun moteur, lecteur d'animation ou système de jeu ; ne pas intégrer l'interface.
- Ne choisir ni moteur ni solution créative à la place du propriétaire.
- Ne pas inventer le scénario, les personnages ou le contenu.
- Ne jamais toucher à l'ancien projet Toryguite.

**Remise IA2 — 20 décembre 2026 :** synthèse consolidée ajoutée à `docs/GENERAL_ASSETS_AUDIT.md`, section 10. Aucun nouvel index parallèle n'a été créé. Le contrôle des 122 fichiers UI Galar distingue 71 PNG (en-têtes IHDR lus), 48 BIN et 3 PAL ; les écrans couverts et les dépendances GBA non importées sont documentés. Les documentations amont Montmoguri, GameDataPacks, PokéSprite, PokéAPI, DS et Pokémon Showdown ont été rapprochées des imports locaux. **Vérification complémentaire du 21-12-2026 :** la provenance Gen 9 GameDataPacks est confirmée ; un parcours des sous-arbres non récursifs du commit épinglé a retrouvé le dossier source exact et une comparaison exhaustive a établi 2 726/2 726 noms et SHA Git blob identiques (aucun manque, ajout ou écart). La fausse alerte initiale provenait d'un arbre récursif API tronqué. L'arbre `main` ne contient aucun fichier Tiled courant ni fichier audio courant ; les données de lieux PokéAPI ne sont pas des cartes Sunset Arise. Aucun asset, script source, fichier de combat ou moteur n'a été modifié. Les vérifications d'intégration UI et mobile restent conditionnées au choix et à l'autorisation du moteur. **IA2 s'arrête ici et attend la revue/validation du propriétaire avant toute autre mission.**

### Livrable attendu

Créer un rapport d'audit séparé, après avoir annoncé le chemin proposé et vérifié qu'il ne chevauche aucun fichier déjà utilisé. Le rapport doit distinguer clairement :
- « présent et inspecté » ;
- « présent mais non vérifié en profondeur » ;
- « mentionné dans la documentation, ressource absente » ;
- « non trouvé dans le dépôt » ;
- « à confirmer ».

Fournir un résumé priorisé des manques, mais ne pas décider à la place du propriétaire du projet quels éléments doivent être supprimés ou ajoutés.

### Interdictions pendant ces missions d'audit

- Ne modifier aucun fichier de `docs/battle/`.
- Ne pas modifier, déplacer ou supprimer les assets existants.
- Ne pas importer de ressources externes.
- Ne pas commencer le développement du moteur ou des systèmes de jeu.
- Ne pas modifier les ressources Pokémon de combat, Méga ou Primo.
- Ne pas présenter une ressource simplement envisagée comme déjà décidée ou existante.

Après remise de chaque livrable, IA numéro 2 attend la coordination et la validation avant d'entreprendre une autre phase. Aucune modification ou importation d'assets n'est autorisée dans cette deuxième mission.

---

## Périmètres partagés ou à coordonner

Certains éléments peuvent toucher les deux domaines : interface de combat versus interface d'exploration, animations d'un personnage pendant un combat versus animations dans le monde, sons de combat versus musiques et sons d'exploration.

En cas de doute, ne pas modifier. Signaler le fichier et demander une décision de coordination.

## État global du projet

Le projet est toujours en phase de documentation, d'inventaire, de recherche de ressources et de spécification.

Les documents de combat B1 à B8 ont été développés à des degrés divers, mais cela ne signifie pas que tous les contenus du jeu sont documentés ni que le moteur est implémenté. Le scénario reste en conception et plusieurs éléments du contenu global restent à inventorier ou définir.

Ordre de travail confirmé par le propriétaire du projet :
1. ChatGPT termine et valide méthodiquement la documentation des mécaniques et données du jeu ;
2. en parallèle, IA numéro 2 poursuit et consolide l'inventaire général des ressources et systèmes hors combat ;
3. réunir, contrôler et valider la documentation et l'inventaire avant de passer à la conception de l'architecture ;
4. commencer le développement du moteur de jeu et du moteur de combat seulement après validation de l'architecture et autorisation explicite du propriétaire.

Aucune IA ne doit commencer le développement du moteur avant une autorisation explicite du propriétaire du projet.

## Principes de qualité

- Respecter les décisions explicites du propriétaire du projet.
- Quand une mécanique standard Pokémon n'a pas été personnalisée, utiliser la référence Pokémon appropriée au lieu de multiplier les questions évidentes.
- Distinguer les mécaniques Pokémon historiques communes, les spécificités DS, les évolutions des jeux 3D et les extensions originales de Sunset Arise.
- Ne pas confondre audit, proposition, spécification, importation, implémentation et test.
- Préserver les crédits et conditions d'utilisation des ressources externes ; une autorisation rapportée par le propriétaire ne doit pas être présentée comme vérifiée indépendamment par l'IA.
- Ne jamais toucher à l'ancien projet Toryguite.


---

## Nouvelle phase — Architecture technique (21 décembre 2026)

Le propriétaire a validé le passage à la préparation de l'architecture technique. Le scénario et le Pokédex régional sont mis en attente jusqu'à réception des fichiers préparés par le propriétaire ; cette attente ne bloque pas l'étude d'architecture générique. Aucun contenu narratif ou régional ne doit être inventé pour combler cette attente.

### ChatGPT — Mission active : architecture globale et exigences techniques

ChatGPT est responsable de la conception transversale. Il travaille en parallèle de l'audit de faisabilité confié à IA numéro 2 et ne se limite pas à attendre son rapport.

Travaux à mener :
1. Transformer les spécifications B1 à B8 et la spécification d'exploration/hors combat en exigences techniques vérifiables, en séparant les invariants du jeu des choix dépendant du moteur.
2. Définir une architecture logique indépendante du moteur : exploration, cartes, événements, entités/PNJ, système Pokémon et données, combats, IA, capture, quêtes/progression, inventaire/économie, interface, audio, sauvegardes et distribution.
3. Décrire les responsabilités de chaque module, leurs interfaces, les flux d'événements et les dépendances, sans écrire de code.
4. Définir les modèles de données et formats à prévoir pour Pokémon, équipes, rencontres, objets, cartes, événements, dialogues, quêtes, progression et sauvegardes ; marquer les champs qui attendent le scénario/Pokédex.
5. Définir les exigences non fonctionnelles : performance mobile, tactile, reprise après fermeture, intégrité et migration des sauvegardes, fonctionnement navigateur, accessibilité de base, sécurité et résilience.
6. Établir une matrice de compatibilité des ressources existantes et des besoins techniques, sans modifier ni importer d'assets.
7. Préparer les critères d'évaluation et les tests de preuve de concept qui seront nécessaires pour valider le moteur et le workflow, sans lancer de prototype ni de développement.
8. Confronter ensuite cette architecture logique au rapport IA2 et aux capacités vérifiées des candidats, puis préparer une architecture cible à soumettre au propriétaire.

Livrable de travail ChatGPT : `docs/architecture/ARCHITECTURE_PHASE_WORKPLAN.md`, puis des spécifications d'architecture complémentaires uniquement lorsque leur périmètre est suffisamment établi.

### IA numéro 2 — Nouvelle mission proposée : audit indépendant de faisabilité moteurs/outils

Statut : mission préparée pour transmission à IA2 ; elle n'est pas réputée commencée tant qu'IA2 ne l'a pas reçue et acceptée explicitement.

Objectif : comparer les moteurs, studios et outils pertinents pour construire Pokémon Sunset Arise, en vérifiant leurs capacités à partir de documentation officielle et/ou d'essais documentés existants. Ne pas choisir le moteur à la place du propriétaire.

Axes d'étude :
1. DreamMist : état réel du projet, fonctionnalités documentées, maturité, éditeur, formats, limites, dépendances, licence, export et maintenance.
2. OpenMon et autres candidats Web 2D pertinents : état du code, technologies, fonctionnalités réutilisables comme références, charge de développement et limites.
3. Alternatives de moteurs/éditeurs : pertinence pour une aventure 2D riche, cartes multiples, événements, scripts, combats complexes, données Pokémon et interface personnalisée.
4. Workflow de création et maintenance depuis iPhone : ce qui est réellement possible dans le navigateur mobile, ce qui exige un ordinateur, ce qui peut être délégué à un environnement cloud et les limites d'ergonomie.
5. Distribution : navigateur mobile/desktop, packaging Android/APK, mises à jour, signature, stockage local, sauvegardes et éventuelles synchronisations.
6. Coûts, licences, dépendances, risques de pérennité, quotas et éventuelles restrictions de distribution.
7. Matrice comparative sourcée : capacité, preuve/source, statut (confirmé, partiel, non vérifié, absent), risque, coût/effort et questions ouvertes.
8. Recommandation conditionnelle : candidats à tester en priorité et critères éliminatoires, sans décision finale.

Livrable attendu : `docs/architecture/IA2_ENGINE_AND_WORKFLOW_FEASIBILITY_AUDIT.md`.

Limites obligatoires pour IA2 :
- aucun code, prototype ou développement ;
- aucun choix final de moteur ;
- aucune modification des assets ou des fichiers de combat ;
- aucun scénario ou contenu régional inventé ;
- aucune modification de la documentation d'architecture rédigée par ChatGPT sans coordination préalable ;
- ne pas toucher à l'ancien projet Toryguite.

### Coordination et ordre de validation

1. ChatGPT avance sur l'architecture logique et les exigences techniques.
2. IA2 mène en parallèle l'audit indépendant de faisabilité, après réception de la mission.
3. Les deux livrables sont confrontés ; les divergences et hypothèses sont identifiées.
4. ChatGPT prépare l'architecture cible et les critères de validation.
5. Le propriétaire examine et valide l'architecture.
6. Aucun développement, prototype moteur ou intégration n'est autorisé avant validation de l'architecture et GO explicite du propriétaire.
7. Le scénario/Pokédex régional seront intégrés dès réception et viendront compléter les données dépendantes du contenu, sans invalider les principes d'architecture déjà validés.
---
## Complément de mission — faisabilité multijoueur et multiplateforme (21 décembre 2026)

Ce complément précise la mission d'audit IA2 déjà préparée. Il ne signifie pas que la mission a été transmise, acceptée ou commencée. Le propriétaire doit la transmettre manuellement.

### Axes supplémentaires à auditer

1. **Comptes multiplateformes** : possibilité d'utiliser la même identité sur navigateur et APK, authentification, récupération de compte, gestion des sessions et séparation compte/profils/appareils.
2. **Sauvegarde cloud** : synchronisation multi-appareil, stockage, versionnement, conflits, reprise après interruption, sécurité et fonctionnement dégradé/hors ligne.
3. **Échanges Pokémon** : transactions atomiques et autoritaires, prévention des duplications/pertes, confirmations, déconnexion et traçabilité.
4. **Combats en ligne** : compatibilité navigateur/Android, transport, synchronisation des actions, modèle d'autorité, latence, abandon, reconnexion et intégrité des résultats.
5. **Présence dans le monde** : sessions partagées, invitations, visibilité, synchronisation des avatars et positions, capacité à conserver une simulation individuelle de chaque campagne.
6. **Sessions locales Android** : hébergement par un joueur, découverte et connexion Wi-Fi local ; étudier Bluetooth séparément, ses API, permissions et limites.
7. **Backend et exploitation** : comparer les options de services indépendants du moteur pour identité, stockage, transactions, matchmaking/présence et sécurité ; relever coûts, quotas, régions, maintenance, dépendance fournisseur et possibilités d'export.
8. **Compatibilité du workflow** : administration et maintenance de ces services depuis le workflow iPhone/cloud envisagé ; tâches nécessitant un ordinateur ou une console d'administration externe.

### Invariant non négociable à évaluer

Le concept de **Présence parallèle** : plusieurs joueurs peuvent se voir dans un espace partagé, mais chacun conserve une campagne strictement indépendante. La présence d'un visiteur ne doit pas déclencher ou modifier les quêtes, dialogues, PNJ, événements, rencontres, inventaire, équipe, Pokémon ou sauvegarde de l'hôte, et inversement. Seules les interactions sociales explicitement autorisées sont communes. L'audit doit vérifier si les candidats permettent de maintenir cette isolation et identifier les risques ; il ne doit pas simplifier cette exigence en coopération narrative partagée.

### Format attendu dans le rapport IA2

Ajouter une matrice dédiée avec, pour chaque capacité : preuve officielle ou essai documenté, compatibilité navigateur, compatibilité Android, dépendance à un backend externe, statut (confirmé/partiel/non vérifié/absent), limites, coût/effort et risques. Séparer les capacités natives du moteur de celles qui exigeraient un service externe ou du développement spécifique.

Évaluer Wi-Fi local comme priorité d'étude et Bluetooth comme option distincte. Ne pas déclarer une fonction réalisable sur la seule base d'une API théorique : préciser les restrictions des navigateurs mobiles et des versions Android réellement documentées.

### Limites inchangées

- Aucun code, prototype, service, compte ou infrastructure à créer.
- Aucun moteur ou fournisseur à choisir à la place du propriétaire.
- Aucun asset à modifier/importer.
- Aucun contenu narratif ou régional à inventer.
- Aucune modification des documents d'architecture de ChatGPT sans coordination.
- Aucun travail sur Toryguite.
- Les essais pratiques restent soumis à validation de l'architecture et autorisation explicite.

---
> **Mise à jour de coordination — 21 décembre 2026 :** GO explicite du propriétaire reçu. Le propriétaire ne peut pas transmettre le message à IA2 ; la transmission effective reste en attente. IA2 n'a donc pas encore reçu ni commencé cette mission. Aucun nouveau GO du propriétaire ne sera requis après transmission.

## IA2 — Mission suivante préparée : audit dédié de faisabilité multijoueur et multiplateforme

**État de la mission actuelle :** l'audit documentaire des moteurs et du workflow a été remis dans `docs/architecture/IA2_ENGINE_AND_WORKFLOW_FEASIBILITY_AUDIT.md`. Le livrable est présent sur le dépôt. Il couvre les candidats moteurs et le workflow, mais ne contient pas d'audit dédié des capacités multijoueur et multiplateforme détaillées ci-dessous.

**Statut de l'autorisation : GO EXPLICITE ACCORDÉ PAR LE PROPRIÉTAIRE le 21 décembre 2026.**  
**Statut de transmission : EN ATTENTE — le propriétaire ne peut pas transmettre directement le message à IA2 pour le moment.**  
**Statut d'exécution : IA2 N'A PAS ENCORE REÇU/ACCEPTÉ LA MISSION ET NE L'A PAS COMMENCÉE.**

### Consigne impérative d'enchaînement

L'audit moteur/workflow actuel est terminé et remis. Le propriétaire a donné explicitement son GO pour cette mission multijoueur le **21 décembre 2026**. Cette autorisation est acquise et ne doit pas être redemandée.

**Blocage actuel :** le propriétaire indique qu'il ne peut pas transmettre lui-même le message de mission à IA2. Le GO est donc consigné dans ce fichier, mais IA2 n'est pas réputée en avoir été informée, l'avoir reçue ou acceptée. La transmission effective à IA2 reste à réaliser par un canal disponible.

Tant qu'IA2 n'a pas effectivement reçu la mission, ne pas prétendre qu'elle a commencé ses recherches, créé le rapport ou modifié le dépôt. Dès réception, IA2 peut commencer l'audit sans demander un second GO au propriétaire. À la fin, elle remet le rapport puis s'arrête en attente d'une nouvelle instruction.

### Mission à lancer uniquement après le GO : faisabilité multijoueur et multiplateforme

**Livrable prévu :** `docs/architecture/IA2_MULTIPLAYER_FEASIBILITY_AUDIT.md`.

Réaliser un audit indépendant, documentaire et sourcé des possibilités techniques nécessaires à Pokémon Sunset Arise :

1. **Identité et comptes multiplateformes** : compte unique utilisable sur navigateur et APK Android, authentification, récupération de compte, sessions, profils de partie indépendants (jusqu'à trois) et association de plusieurs appareils.
2. **Sauvegarde cloud et synchronisation** : progression accessible sur plusieurs appareils, versionnement, conflits, reprise après interruption, mode hors ligne/dégradé, intégrité et prévention des pertes ou duplications.
3. **Échanges Pokémon en ligne** : transactions atomiques, autorité serveur, confirmations, déconnexions, prévention des duplications/pertes et traçabilité.
4. **Combats en ligne** : compatibilité navigateur/Android, synchronisation des actions, latence, autorité et validation des résultats, abandon et reconnexion.
5. **Présence parallèle dans le monde** : avatars visibles et positions synchronisées dans un espace partagé, tout en conservant une simulation et une campagne propres à chaque joueur.
6. **Sessions locales Android** : hébergement par un joueur, découverte et connexion en Wi-Fi local en priorité ; Bluetooth étudié séparément avec ses API, permissions, limites et compatibilités réelles.
7. **Backend et exploitation** : options de services pour identité, stockage, synchronisation, échanges, combats, matchmaking et présence ; sécurité, confidentialité, coûts, quotas, régions, maintenance, dépendance fournisseur et portabilité.
8. **Compatibilité navigateur et Android** : distinguer les capacités réellement documentées des fonctions nécessitant un service externe, du code spécifique ou des essais ultérieurs.

### Invariant non négociable : Présence parallèle

Plusieurs joueurs peuvent se voir et partager un espace social, mais chacun conserve strictement sa propre aventure. La présence ou les actions d'un visiteur ne doivent pas déclencher ni modifier les quêtes, dialogues, PNJ, événements, rencontres, inventaire, équipe, Pokémon ou sauvegarde de l'hôte, et inversement. Seules les interactions sociales explicitement autorisées sont communes. Ne pas transformer cette exigence en coopération narrative ou en progression partagée.

### Méthode et forme du rapport

- Utiliser en priorité des sources officielles et les documentations techniques des plateformes et fournisseurs.
- Pour chaque capacité, indiquer la preuve, le statut (confirmé, partiel, non vérifié ou absent), la compatibilité navigateur, la compatibilité Android, les dépendances externes, les coûts/efforts, les limites et les risques.
- Séparer clairement les fonctions natives des moteurs, les services backend nécessaires et le développement spécifique.
- Ne pas confondre une API théoriquement disponible avec une fonctionnalité effectivement utilisable sur les navigateurs mobiles et versions Android ciblés.
- Comparer les options sans choisir définitivement un fournisseur ni une architecture à la place du propriétaire.
- Confronter les conclusions aux exigences NET-01 à NET-16 et aux modules MOD-14 à MOD-17 déjà documentés.

### Limites obligatoires

- Aucun code, prototype, service, compte ou infrastructure à créer.
- Aucun test pratique, déploiement, achat ou abonnement.
- Aucun asset à modifier ou importer.
- Aucune modification des documents d'architecture rédigés par ChatGPT sans coordination préalable.
- Aucun scénario ou contenu régional à inventer.
- Ne jamais toucher à l'ancien projet Toryguite.

**Fin de mission :** remettre le rapport et les sources, signaler les incertitudes et décisions nécessaires, puis s'arrêter. Toute étape suivante nécessitera une nouvelle validation explicite du propriétaire.

---

## IA2 — Missions complémentaires proposées pour la suite (21 décembre 2026)

Ces missions sont **des propositions en attente de GO**. Elles ne remplacent pas la mission multijoueur déjà autorisée ci-dessus et ne doivent pas être lancées en parallèle. IA2 doit d'abord terminer l'audit multijoueur/multiplateforme, remettre son rapport, puis attendre une nouvelle instruction du propriétaire.

### Mission suivante A — Revue indépendante de l'architecture technique provisoire

**Statut : PROPOSÉE — GO NON ACCORDÉ — NE PAS COMMENCER.**

**Livrable proposé :** `docs/architecture/IA2_INDEPENDENT_ARCHITECTURE_REVIEW.md`.

Objectif : effectuer une revue critique indépendante de `docs/architecture/PROVISIONAL_TECHNICAL_ARCHITECTURE.md`, sans réécrire l'architecture et sans remettre en cause une décision simplement par préférence.

Vérifications attendues :
1. Vérifier que les responsabilités attribuées à GDevelop, Nakama et au simulateur Pokémon Showdown sont cohérentes avec leurs documentations officielles.
2. Examiner en priorité la séparation entre le runtime JavaScript/TypeScript de Nakama et le simulateur Showdown fonctionnant sous Node.js : relever les incompatibilités, frontières de service, échanges API, authentification interservices, validation des commandes et risques de sécurité.
3. Vérifier que les échanges Pokémon, sauvegardes, profils et résultats de combat ont un propriétaire de données et une autorité clairement définis.
4. Contrôler les flux de connexion, reprise de session, synchronisation multi-appareil et gestion des erreurs/déconnexions.
5. Vérifier que la Présence parallèle conserve l'isolation des campagnes individuelles.
6. Identifier les dépendances externes, composants non décidés, hypothèses non prouvées et risques d'exploitation.
7. Distinguer les défauts bloquants, les améliorations importantes et les sujets qui peuvent attendre les POC autorisés.
8. Fournir des références précises aux sections des documents et aux sources officielles consultées.

**Limites :** aucun code, POC, test pratique, déploiement ou intégration ; ne pas modifier les documents de ChatGPT ; ne pas choisir un autre moteur ou backend. Le rapport doit proposer des corrections motivées, pas les appliquer.

### Mission suivante B — Matrice indépendante de traçabilité des exigences

**Statut : PROPOSÉE — GO NON ACCORDÉ — NE PAS COMMENCER.**

**Livrable proposé :** `docs/architecture/IA2_REQUIREMENTS_TRACEABILITY_AUDIT.md`.

Objectif : contrôler indépendamment que les besoins déjà décidés dans B1 à B8 et les documents d'exploration/hors combat sont bien représentés dans l'architecture logique et les contrats techniques.

Vérifications attendues :
1. Lire les spécifications B1 à B8 ainsi que les documents d'exploration/hors combat pertinents.
2. Pour chaque exigence, relever son identifiant/source, le module responsable, le contrat ou modèle de données associé, les dépendances et le statut de couverture.
3. Classer chaque exigence : couverte, partiellement couverte, non couverte, contradictoire, dépendante du scénario/Pokédex ou à valider par POC.
4. Vérifier notamment les règles de combat, objets consommant une action, capture directe, apparitions massives, Dominants, Prima Arenas, Méga-Évolution/Primo-Résurgence, progression, sauvegardes et exigences réseau.
5. Rechercher les contradictions entre les documents de spécification, l'architecture logique, les contrats client-service et la matrice technique.
6. Signaler les exigences oubliées ou traduites de manière ambiguë, sans inventer de nouvelles règles de jeu.
7. Produire une matrice exploitable et une courte liste des corrections documentaires prioritaires.

**Limites :** aucun code, POC, test pratique ou modification des documents sources ; ne pas inventer le scénario ou le Pokédex régional ; ne pas toucher aux assets ni aux documents de combat. Les écarts doivent être rapportés à ChatGPT et au propriétaire pour arbitrage.

### Règle de séquencement des missions A et B

- L'audit multijoueur déjà autorisé reste prioritaire et doit être transmis à IA2 dès qu'un canal est disponible.
- Après remise de cet audit, IA2 s'arrête et attend le GO du propriétaire.
- La mission A ne commencera qu'après un GO explicite distinct.
- Après la mission A, IA2 remet son rapport puis attend un nouveau GO.
- La mission B ne commencera qu'après ce nouveau GO explicite.
- Aucune mission ne vaut autorisation de développement, de prototype, d'intégration ou de test pratique.
