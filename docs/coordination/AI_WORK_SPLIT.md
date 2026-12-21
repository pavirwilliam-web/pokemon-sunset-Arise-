# Coordination des IA — Pokémon Sunset Arise

Dernière mise à jour : 21 décembre 2026

## Objectif

Deux intervenants IA contribuent au projet en parallèle : ChatGPT et l'IA numéro 2. Leurs responsabilités sont séparées afin d'éviter les doublons, les conflits de fichiers et les modifications contradictoires.

Le dépôt concerné est `pavirwilliam-web/pokemon-sunset-Arise-`.

## Autorité actuelle — mise à jour du 21 décembre 2026

La répartition des responsabilités ci-dessous contient des consignes et comptes rendus historiques. **Pour toute mission actuelle, l'accord de référence est `DUAL_AI_WORKING_AGREEMENT.md`, complété par `LIA2_P1_AUTONOMOUS_MANDATE.md` : ChatGPT est propriétaire de P2 (architecture, contrats, données, persistance et sécurité) ; Lia numéro deux / IA2 est propriétaire de P1 (règles fonctionnelles du jeu, exploration, rencontres, capture, combats d'aventure, progression, IA des adversaires, économie et quêtes).** En cas de contradiction, ces deux documents récents prévalent. Les missions antérieures listées ci-dessous restent un historique et ne constituent pas le mandat courant.

## Règle commune obligatoire avant toute modification

Avant toute modification du dépôt, l'IA annonce :
1. le travail précis qu'elle va effectuer ;
2. les chemins exacts des fichiers qu'elle prévoit de créer ou modifier ;
3. les éventuelles ressources externes concernées.

Elle vérifie que ces fichiers ne sont pas en cours de modification par l'autre IA. Si le périmètre chevauche celui de l'autre IA, elle suspend la modification et demande une coordination.

Après modification, elle communique les chemins, le commit, les contrôles réellement effectués et les éventuelles limites. Aucune IA ne doit prétendre qu'un élément a été vérifié si elle ne l'a pas réellement contrôlé.

Les deux IA peuvent consulter le dépôt entier pour comprendre le projet. Les restrictions ci-dessous concernent les modifications, pas la lecture.

---

## Historique antérieur — ChatGPT, documentation générale et mécaniques de combat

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

## Historique des missions IA2 — inventaire et audits de ressources hors combat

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

### Troisième mission : audit ciblé des lacunes et documentation des ressources hors combat — LIVRÉE ET REVUE DOCUMENTAIRE TERMINÉE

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

## Historique de la phase architecture technique — remplacé par l'accord du 21 décembre 2026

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

Statut : TERMINÉE — rapport livré sur `main` dans `docs/architecture/IA2_ENGINE_AND_WORKFLOW_FEASIBILITY_AUDIT.md` (commit `6eda0657bd596cd58030f4a7e0269b4c52295bd9`). Le rapport atteste une mission documentaire reçue et exécutée ; aucun test pratique ni choix final de moteur n'en découle.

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
> **Mise à jour de coordination — 21 décembre 2026 :** le GO explicite du propriétaire a été reçu et la mission multijoueur a été exécutée par IA2. Le rapport `docs/architecture/IA2_MULTIPLAYER_FEASIBILITY_AUDIT.md` a été publié (commit `75c74e2c4c6643875c4f6a067c892e78bcc578dc`). Une vérification croisée du modèle comptes/profils/sauvegardes a également été publiée dans `docs/architecture/IA2_MULTIPLAYER_MODEL_CROSSCHECK.md` (commit `5a565151f18d6f0d80d86788b6b62f832e0dabe4`). La transmission n'est plus en attente ; la mission est terminée et IA2 s'est arrêtée dans l'attente d'une nouvelle instruction.

## IA2 — Mission exécutée : audit dédié de faisabilité multijoueur et multiplateforme

**Statut : TERMINÉE — RAPPORT PUBLIÉ — VÉRIFICATION CROISÉE PUBLIÉE.**

- Audit principal : [`IA2_MULTIPLAYER_FEASIBILITY_AUDIT.md`](https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/blob/main/docs/architecture/IA2_MULTIPLAYER_FEASIBILITY_AUDIT.md).
- Vérification croisée : [`IA2_MULTIPLAYER_MODEL_CROSSCHECK.md`](https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/blob/main/docs/architecture/IA2_MULTIPLAYER_MODEL_CROSSCHECK.md).
- Conclusion de la revue croisée : aucune contradiction fondamentale avec le modèle comptes/profils/sauvegardes ; les compléments et points de réconciliation sont consignés dans le rapport.
- Aucun code, prototype, service, compte, infrastructure, asset ou intégration n'a été créé/modifié dans le cadre de cette mission. Aucun choix définitif de moteur ou de fournisseur n'a été effectué.
- La mission est close. Toute mission complémentaire proposée ci-dessous reste soumise à son propre GO explicite.

### Périmètre réalisé

L'audit indépendant a couvert l'identité et les comptes multiplateformes, la sauvegarde cloud, les échanges Pokémon, les combats en ligne, la Présence parallèle, les sessions locales Android (Wi-Fi et Bluetooth), les options backend et les contraintes navigateur/Android. Il confronte les capacités documentées aux exigences NET-01 à NET-16 et aux modules MOD-14 à MOD-17.

### Invariant non négociable : Présence parallèle

Plusieurs joueurs peuvent se voir et partager un espace social, mais chacun conserve strictement sa propre aventure. La présence ou les actions d'un visiteur ne doivent pas déclencher ni modifier les quêtes, dialogues, PNJ, événements, rencontres, inventaire, équipe, Pokémon ou sauvegarde de l'hôte, et inversement. Seules les interactions sociales explicitement autorisées sont communes. Le rapport conserve cet invariant sans le transformer en coopération narrative ou en progression partagée.

### Limites de la mission

Aucun code, prototype, test pratique, déploiement, achat, abonnement, asset ou infrastructure n'a été créé ou modifié. Les choix techniques restent à arbitrer par le propriétaire ; les essais pratiques nécessitent une validation et une autorisation distinctes.


## IA2 — Missions complémentaires proposées pour la suite (21 décembre 2026)

La mission multijoueur, la mission A et la mission B sont terminées et leurs rapports sont remis. La troisième mission hors combat est également livrée et sa revue documentaire est terminée ; IA2 attend une nouvelle instruction distincte du propriétaire.

### Mission A — Revue indépendante de l'architecture technique provisoire

**Statut : TERMINÉE — GO reçu — rapport livré et consulté.**

Livrable reçu : `docs/architecture/IA2_INDEPENDENT_ARCHITECTURE_REVIEW.md`. La revue confirme la cohérence conceptuelle générale et identifie les lacunes à corriger avant validation, notamment le runtime Nakama/Showdown, le contrat interservices, la propriété de l'état vivant, les appels synchrones sur la boucle temps réel, le commit du résultat et la sécurité service-à-service. ChatGPT a commencé la réconciliation documentaire et a préparé `docs/architecture/BATTLE_SERVICE_INTERSERVICE_CONTRACT.md`.



**Livrable remis :** `docs/architecture/IA2_INDEPENDENT_ARCHITECTURE_REVIEW.md`.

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

**Statut : TERMINÉE — GO REÇU — RAPPORT PUBLIÉ.**

**Livrable :** `docs/architecture/IA2_REQUIREMENTS_TRACEABILITY_AUDIT.md` (commit `856174dc81f620a47456d6c12f49ce6bb7c6b96c`).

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
- Après remise de l'audit multijoueur, IA2 a attendu l'instruction suivante.
- La mission A a ensuite été autorisée séparément, réalisée et remise dans `IA2_INDEPENDENT_ARCHITECTURE_REVIEW.md`.
- Le GO distinct pour la mission B a été reçu le 21 décembre 2026 ; l'audit indépendant est publié dans `docs/architecture/IA2_REQUIREMENTS_TRACEABILITY_AUDIT.md` (commit `856174dc81f620a47456d6c12f49ce6bb7c6b96c`).
- La mission B est close ; la mission hors combat a également été revue et close (voir `docs/architecture/IA2_GENERAL_ASSETS_AUDIT_REVIEW.md`). IA2 attend une nouvelle instruction distincte.
- Aucune mission ne vaut autorisation de développement, de prototype, d'intégration ou de test pratique.


### Mise à jour de statut — revue indépendante A reçue

La revue indépendante A est désormais terminée et consultée. ChatGPT prend en charge l'intégration de ses conclusions dans les documents d'architecture. **La mission B est également terminée et remise** dans `docs/architecture/IA2_REQUIREMENTS_TRACEABILITY_AUDIT.md`. Elle relève deux écarts prioritaires de matrice (BATTLE-08 et BATTLE-10) et plusieurs compléments de traçabilité. IA2 attend une nouvelle instruction distincte.


### Mise à jour — revue documentaire de la mission hors combat terminée

La revue ChatGPT du livrable IA2 consigné dans `docs/GENERAL_ASSETS_AUDIT.md` §10 est terminée. Le rapport de revue est disponible dans `docs/architecture/IA2_GENERAL_ASSETS_AUDIT_REVIEW.md`.

**Décision :** troisième mission IA2 acceptée et clôturée au niveau documentaire, avec réserves conservées (notamment révisions immuables des branches Montmoguri, limites de droits, compatibilité UI non testée, données de cartes/scénario/audio hors dépôt et validations techniques futures). Ces réserves ne constituent pas des livrables IA2 non remis ; elles dépendent des arbitrages, fichiers du propriétaire, du choix du moteur ou d'une autorisation pratique ultérieure.

**État global IA2 :** audit général initial, audit technique des sprites humains DS, audit ciblé hors combat, audit multijoueur, revue indépendante A et traçabilité B sont remis. Aucun travail IA2 actif restant n'est identifié. IA2 attend une nouvelle mission explicite. Aucun développement, POC, intégration ou test pratique n'est autorisé par cette clôture.


### Mise à jour — audit indépendant moteurs/outils reçu (21 décembre 2026)

Le rapport IA2 `docs/architecture/IA2_ENGINE_AND_WORKFLOW_FEASIBILITY_AUDIT.md` est présent sur `main`, publié par le commit `6eda0657bd596cd58030f4a7e0269b4c52295bd9`. Il compare DreamMist, GDevelop, Construct 3 et plusieurs références, ainsi que les workflows iPhone/Web/Android, les sauvegardes, les licences, les coûts et les critères éliminatoires.

**Statut :** mission documentaire livrée. La revue de ChatGPT est consignée dans `docs/architecture/IA2_ENGINE_AND_WORKFLOW_AUDIT_REVIEW.md`. L'audit ne constitue ni un essai sur iPhone, ni un POC, ni une validation technique finale, ni un choix de moteur. La référence provisoire GDevelop + Nakama + candidat Showdown demeure inchangée jusqu'à décision du propriétaire.

IA2 n'a pas de mission active supplémentaire identifiée dans le cadre de cet audit ; toute nouvelle mission distincte doit être autorisée par le propriétaire. Aucun développement, prototype, intégration ou test pratique n'est autorisé par cette mise à jour.


## Mission ponctuelle IA2 — revue indépendante du contrat détaillé Battle Authority (21 décembre 2026)

**Statut : AUTORISÉE PAR LE PROPRIÉTAIRE — instruction consignée ; rapport non encore remis.**

Instruction complète : `docs/coordination/IA2_BATTLE_AUTHORITY_CONTRACT_REVIEW_MISSION.md`.

Objectif : effectuer une revue documentaire critique de `docs/architecture/BATTLE_AUTHORITY_DETAILED_CONTRACT.md`, contrôler sa cohérence interne, sa cohérence avec les contrats interservices et la persistance, sa fidélité aux règles B1–B8 et la couverture CR-01 à CR-10.

**Livrable unique :** `docs/architecture/IA2_BATTLE_AUTHORITY_CONTRACT_REVIEW.md`.

**Périmètre de modification IA2 :** uniquement le rapport de revue ci-dessus. Les documents sources sont en lecture seule. Aucun code, POC, test pratique, service, intégration, asset ou déploiement.

**Séparation des travaux :** IA2 réalise la revue indépendante ; ChatGPT poursuit en parallèle la consolidation documentaire de l'architecture. Les deux travaux ne doivent pas modifier les mêmes fichiers.

**Séquence des missions :** cette revue est une mission ponctuelle hors numérotation 17–28. Elle ne remplace pas la mission 16, ne la valide pas et ne lève pas son blocage. Les missions 17 à 28 restent inactives jusqu'à correction et validation indépendante de la mission 16, puis GO global distinct du propriétaire.

**Arrêt obligatoire :** après remise du rapport et transmission du commit, IA2 s'arrête et attend une nouvelle instruction.


---

## P1 to P2 handoff — B5 AI observation fixture source refresh (21 December 2026)

**From:** Lia numéro deux / IA2 (P1 owner)  
**To:** ChatGPT (P2 owner)  
**Priority:** source-manifest maintenance; no gameplay-rule change

IA2 corrected a stale sentence in docs/battle/GEN9_ADVENTURE_OPPONENT_AI.md §8.2. The corrected wording now consistently states that prior knowledge of the player's complete team is an optional advanced-profile proposal, inactive by default, and available only if the owner explicitly approves a scouting policy and the encounter declares its permitted information scope.

- Previous B5 blob SHA cited by the P2 fixture pack: 2bb9f76fd012714072c77757a862c2172e9a4721
- New B5 blob SHA after correction: 9a4405f87b0b355f175fcf847d5c68b57ac16870
- IA2 source correction commit: 90c430ae5b4d5870d2301439920be97d9ff4c8c8
- P2 fixture affected: docs/architecture/BATTLE_AUTHORITY_FIXTURE_PACK_V1.md, §8 Addendum V1.2 (BA-FX-B5-OBSERVATION-DEFAULT-01 and BA-FX-B5-OBSERVATION-ADVANCED-SCOUTING-BLOCKED).

**Requested P2 action:** refresh the B5 source blob SHA in the fixture pack's source manifest and re-check the fixture wording against the corrected B5 §§1.4, 8.2 and 10. Review any source-manifest references in the CR-10 catalogue as needed. The default boundary fixture remains valid; the optional advanced scouting case remains blocked pending owner approval.

**Ownership boundary:** IA2 has not edited the P2 fixture pack, CR-10 catalogue, or Battle Authority contract. This handoff does not authorize implementation or testing.
