# Revue ChatGPT du livrable IA2 — audit des ressources générales hors combat

**Projet :** Pokémon Sunset Arise  
**Livrable examiné :** `docs/GENERAL_ASSETS_AUDIT.md`, section 10 (mission IA2 du 20–21 décembre 2026)  
**Coordination :** `docs/coordination/AI_WORK_SPLIT.md`  
**Statut de la revue :** revue documentaire terminée ; livrable accepté au niveau documentaire, avec réserves explicitement conservées.  
**Périmètre de la revue :** cohérence interne, traçabilité des références, respect du mandat et vérification ciblée de la présence des notices et répertoires annoncés dans le dépôt GitHub.

## 1. Conclusion

La troisième mission IA2 est **complète au niveau documentaire**. La section 10 de `GENERAL_ASSETS_AUDIT.md` répond au mandat réduit : elle vérifie la couverture réelle de l'interface Galar, distingue graphismes et systèmes non importés, rapproche les ressources importées de leurs documentations amont, réexamine les lacunes cartographiques/audio et classe les suites par priorité.

**Avis : accepté pour clôture documentaire.** Cela ne signifie ni que les ressources sont prêtes à intégrer, ni que leurs droits ont fait l'objet d'un avis juridique, ni que leur fonctionnement a été testé dans un moteur.

## 2. Contrôles de cohérence effectués

| Axe demandé | Constat de revue | Avis |
|---|---|---|
| UI Galar : couverture des écrans | La matrice distingue sac, équipe, stockage, résumé, fenêtres, popup de lieu, Pokédex, menus et tactile ; elle qualifie correctement la couverture de partielle. | Conforme |
| UI Galar : formats et dépendances | PNG, BIN et PAL sont séparés ; l'audit ne présente pas les fichiers BIN/PAL comme décodés ou compatibles web. Le code GBA amont est explicitement signalé comme non importé. | Conforme |
| UI Galar : compatibilité | La compatibilité d'intégration et mobile reste non démontrée jusqu'au choix du moteur et à un essai autorisé. | Conforme |
| GameDataPacks Gen 9 | La notice épingle un commit ; le rapport indique une comparaison des noms et SHA Git blob 2 726/2 726, sans différence. | Conforme au rapport ; preuve reproductible non refaite dans cette revue |
| PokéSprite | L'import est correctement limité aux répertoires d'objets et de données ; la licence du dépôt est distinguée des droits des illustrations. | Conforme |
| PokéAPI | Les CSV sont décrits comme référentiel de données, non comme cartes ou contenu régional Sunset Arise ; limites de validation relationnelle explicites. | Conforme |
| Sprites humains DS | Le rapport conserve la limite entre inspection visuelle/IHDR et décodage IDAT/transparence effective. | Conforme |
| Pokémon Showdown | Le code tiers est distingué du moteur d'exploration ; la mission ne dérive pas vers l'audit combat. | Conforme |
| Cartes et audio | Les absences sont qualifiées « non trouvées dans le dépôt » et non comme inexistence absolue ; les données PokéAPI ne sont pas confondues avec des cartes de jeu. | Conforme |
| Périmètre et interdictions | La mission n'a pas modifié les assets ni les spécifications de combat, et n'a lancé aucune intégration ou validation moteur selon les éléments consignés. | Conforme au rapport |

Les notices et répertoires cités ont été retrouvés dans le dépôt : Montmoguri, GameDataPacks Gen 9, PokéSprite, PokéAPI et packs DS. Le répertoire UI Galar et ses familles attendues sont présents.

## 3. Réserves à conserver

1. **Montmoguri : provenance par branche.** La notice `IMPORT_SOURCE.md` nomme six branches amont, mais ne fixe pas de SHA immuable pour chaque branche/fichier. Le rapport IA2 le signale correctement. À améliorer avant redistribution publique ou nouvelle synchronisation des ressources ; cela ne bloque pas la clôture de l'audit documentaire.
2. **Droits et autorisations.** Les autorisations directes sont rapportées par le propriétaire. La présente revue ne les vérifie pas juridiquement et ne doit pas les présenter comme une licence publique générale. Les crédits et notices doivent rester attachés aux ressources.
3. **UI Galar.** La présence de graphismes ne fournit ni les scripts, ni les interactions, ni la navigation, ni les systèmes de stockage/équipe. La compatibilité GDevelop/web/Android reste non testée.
4. **Monde et scénario.** Les cartes, connexions, événements et contenu audio propres au jeu ne sont pas localisés dans le dépôt à la date de l'audit. Les éléments déclarés hors dépôt restent à fournir/confirmer par le propriétaire avant la conception détaillée des cartes et événements. Ne pas inventer ces données.
5. **GameDataPacks.** Le rapport décrit un contrôle exhaustif des 2 726 SHA Git blob au commit épinglé. Cette revue accepte le constat rapporté, mais n'a pas reproduit indépendamment le téléchargement/comparaison de l'ensemble des fichiers.
6. **Absence de tests.** Aucun test d'intégration, rendu mobile, décodage exhaustif BIN/PAL ou validation moteur n'est inclus dans l'acceptation documentaire.

## 4. Priorités de suite confirmées

| Priorité | Sujet | Déclencheur |
|---|---|---|
| Avant architecture du monde | Fichier scénario/lieux et liste des cartes, connexions et événements propres au jeu | Remise des éléments par le propriétaire |
| Avant architecture UI | Arbitrer les écrans indispensables absents du pack Galar : Pokédex, menu principal, options, carte et parcours tactile | Décisions produit du propriétaire |
| Avant intégration UI | Interpréter/décoder les BIN/PAL et définir leur conversion éventuelle | Moteur choisi et essai autorisé |
| Avant intégration des données | Vérifier relations et filtres de versions PokéAPI | Conception du pipeline de données |
| Avant production audio | Confirmer/sourcer musiques, ambiances et effets | Décision de contenu/audio |
| Avant redistribution ou mise à jour de Montmoguri | Épingler les révisions exactes de chaque branche/fichier et conserver les crédits/permissions correspondants | Toute nouvelle publication ou synchronisation |
| Plus tard | Vérifications avancées d'animations, transparence, mappings et performance | Pipeline d'intégration défini |

Aucun de ces points ne donne à IA2 l'autorisation de modifier les assets, d'intégrer l'interface, de choisir le moteur ou de lancer des essais.

## 5. Décision de revue

- La mission IA2 « audit ciblé des lacunes et documentation des ressources hors combat » est **clôturée après revue documentaire**.
- Les réserves ci-dessus sont des dépendances de phases ultérieures, pas des tâches IA2 non livrées.
- Les missions IA2 multijoueur, A et B sont également indiquées comme remises dans le fichier de coordination ; elles restent des audits consultatifs, sans autorisation de développement.
- IA2 n'a pas de mission active connue après ces livrables. Toute nouvelle mission exige une instruction distincte du propriétaire.
- Aucun code, asset, fichier de combat, prototype, POC, test pratique ou déploiement n'a été créé ou lancé par cette revue.

**Fin de revue — clôture documentaire de la mission IA2 hors combat.**
