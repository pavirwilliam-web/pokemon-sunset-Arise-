# Coordination des IA — Pokémon Sunset Arise

Dernière mise à jour : 20 décembre 2026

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

### Troisième mission : inventaire général détaillé du jeu hors combat — EN COURS

**Autorisation du propriétaire :** IA numéro 2 commence cette mission immédiatement, en parallèle de la clôture de la documentation des mécaniques par ChatGPT. Il n'est pas nécessaire d'attendre la fin de cette documentation pour inventorier les ressources et systèmes hors combat.

**Statut opérationnel : EN COURS — autorisation confirmée par le propriétaire.** IA2 poursuit cette troisième mission pendant que ChatGPT termine la documentation des mécaniques. Elle n'a pas à attendre la clôture des documents de combat.

**Ordre de travail immédiat :**
1. Commencer par l'inventaire détaillé des **2 726 ressources Pokémon d'exploration Gen 9** sous `assets/pokemon/overworld/gamedatapacks/gen9/` : sous-dossiers, formats, dimensions, variantes, identifiants, métadonnées, doublons et niveau réel d'inspection. Distinguer sprites d'exploration, formes et variantes ; ne pas présumer que chaque fichier est une ressource distincte ou directement utilisable.
2. Inventorier les cartes, zones, décors et données cartographiques réellement présents, puis comparer avec les besoins déjà consignés dans les documents du projet.
3. Inventorier les ressources d'interface hors combat, les icônes, illustrations et polices, sans refaire les comptages déjà fiables.
4. Inventorier les ressources audio et leurs métadonnées ; signaler explicitement toute absence de fichiers ou de moyens de lecture/inspection.
5. Consolider les systèmes et outils hors combat, puis réunir les résultats dans l'index central et le rapport général.

Chaque étape doit être factuelle, sans importation ni modification d'assets, et ses résultats doivent être intégrés au livrable consolidé de la troisième mission.

**Point de départ obligatoire :** réutiliser le rapport déjà accepté `docs/GENERAL_ASSETS_AUDIT.md`, les deux livrables de l'audit DS et les inventaires existants. Ne pas recommencer les comptages déjà établis sans raison ; vérifier leur actualité et compléter les lacunes.

**Objectif :** produire un inventaire factuel, aussi complet que possible, de tout ce qui existe déjà dans le dépôt et de tout ce qui sera nécessaire au jeu hors combat, sans commencer le développement.

**Périmètre à couvrir :**
1. Région, île, villes, routes, cartes, zones, décors et données cartographiques.
2. Protagoniste, personnages, PNJ, sprites humains et animations d'exploration.
3. Sprites Pokémon d'exploration, formes, variantes, correspondances d'identifiants et métadonnées.
4. Interfaces, menus, HUD, sac, équipe, Pokédex, carte, dialogues et navigation mobile.
5. Musiques, ambiances, bruitages et effets sonores : formats, durées, fréquence, organisation et éventuelles licences.
6. Objets, icônes, illustrations, polices et autres ressources visuelles.
7. Données et systèmes hors combat : dialogues, événements, quêtes, rencontres, boutiques, soins, progression du protagoniste, sauvegardes, paramètres, localisation et distribution.
8. Code, bibliothèques, outils et formats déjà présents qui pourraient soutenir ces systèmes, sans choisir encore le moteur final.

**Pour chaque ressource ou famille :** indiquer le chemin exact, le nombre de fichiers, le format et les dimensions/métadonnées pertinentes, le niveau de contrôle réellement effectué, l'état (utilisable en l'état, incomplet, provisoire, à convertir, à vérifier, absent/non trouvé), les dépendances, les crédits et les restrictions connues. Distinguer clairement constat, hypothèse et besoin futur. Ne pas présenter « non trouvé dans le dépôt » comme « inexistant » sans preuve.

**Livrables :**
- Mettre à jour le rapport général existant si cela évite les doublons.
- Préparer un index structuré central (CSV ou JSON) des ressources et systèmes inventoriés, en privilégiant une source de données unique plutôt que plusieurs listes redondantes.
- Fournir une synthèse des éléments disponibles, manquants, incertains et des décisions à prendre.
- Signaler explicitement les catégories qui nécessitent encore une inspection visuelle, une lecture binaire, un test de lecture audio ou un contrôle dans un moteur.

**Limites :**
- Ne modifier, déplacer, supprimer, convertir ou importer aucun asset source.
- Ne modifier aucun document de `docs/battle/` et ne pas intervenir sur les spécifications de combat.
- Ne pas coder de moteur, de lecteur d'animation ou de système de jeu.
- Ne pas inventer le scénario ni sélectionner les personnages ou Pokémon du contenu.
- Ne pas choisir définitivement le moteur ni prendre de décisions créatives à la place du propriétaire.
- Ne jamais toucher à l'ancien projet Toryguite.

IA numéro 2 travaille sur cet inventaire jusqu'à remise d'un livrable consolidé, puis attend la revue et les instructions de coordination.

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
