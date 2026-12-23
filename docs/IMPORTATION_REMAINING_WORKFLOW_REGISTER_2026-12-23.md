# Registre des importations restantes et workflows — 23 décembre 2026

Ce registre sépare strictement les ressources déjà acquises/importées, les opérations en cours, les véritables fichiers encore à ajouter et les travaux qui relèvent de l'organisation ou de la conception plutôt que d'une nouvelle importation.

## Importations confirmées comme terminées

### Méga-Évolutions
- Workflow d'import EBDX : run 51272392047 — succès.
- Source EBDX figée au commit 884b3c798e780a4403e997a83c65de2512da3c20.
- 480 fichiers importés/identiques et contrôlés par SHA-256 :
  - 96 formes visuelles × 4 sprites de combat (face, dos, face shiny, dos shiny) = 384 fichiers.
  - 48 icônes PC Gen 9 normales + 48 shiny = 96 fichiers.
- Audit final : run 51272649889 — succès.
- Couverture : 93/93 entrées du Pokédex Méga avec icône PC normale et shiny ; 96/96 formes visuelles avec les quatre sprites de combat ; aucun manque détecté dans ce périmètre.
- Rapports : bibliotheque/01_POKEMON/MEGA_COUVERTURE/COUVERTURE_MEGA_93_FORMES.md et .json ; IMPORT_EBDX_MEGA_REPORT.md et IMPORT_EBDX_MEGA_MANIFEST.json.
- Les icônes Primo-Résurgence Groudon/Kyogre sont présentes (2/2 normales et 2/2 shiny). Les sprites de combat Primo restent un contrôle distinct.

### Re:Union DX
- Manifeste de staging : 19 171 ressources visuelles.
- Promotion terminée : 18 490 fichiers vers assets/reunion-dx/library/ ; 0 fichier ignoré.
- 681 fichiers d'interface exclus volontairement, car Pokémon Z/Montblanc est la source d'interface retenue.
- Les chemins Graphics/... d'origine sont conservés. Ne pas relancer un import global Re:Union DX et ne pas dupliquer ces ressources dans la bibliothèque sans besoin précis.

### Talents Pokémon Z
- Audit interne exécuté : run 51272998485.
- Rapport publié : bibliotheque/09_DONNEES_ET_MECANIQUES/catalogues-pokemon-z/RAPPORT_AUDIT_TALENTS_INTERNE.md et .json.
- 256 définitions, 1 018 sections Pokémon, 0 référence inconnue, 0 doublon de clé/ID ; 13 définitions sans attribution et 13 chevauchements normal/talent caché sont listés pour examen ultérieur.
- Cet audit est interne PBS uniquement ; aucune comparaison officielle demandée.

## Opérations en cours ou à déclencher

### Extraction des données de craft Pokémon Z
- Scripts présents : scripts/pokemon_z/prepare_craft_audit.py et audit_crafting_source.rb.
- La normalisation du nom Scripts.rxdata a été corrigée dans le script d'extraction.
- Les premiers runs ont échoué à cause d'une variable MEGA_FILE_URL vide sur les événements push, pas à cause d'une source manquante.
- Le workflow .github/workflows/audit-craft-pokemon-z-source.yml a été corrigé pour être déclenché manuellement avec ses paramètres par défaut.
- Runs anciens à laisser se terminer : 51272467465 et 51272488887. Ne pas relancer pendant qu'ils sont actifs/en attente.
- Une fois terminés, déclencher manuellement le workflow corrigé si aucun rapport n'est publié.

### Dix GIF Méga fournis par le propriétaire
- Les dix fichiers originaux sont présents dans la Library ChatGPT, mais ne sont pas encore commités dans GitHub.
- Workflow et script préparés :
  - .github/workflows/import-owner-mega-gifs.yml
  - scripts/pokemon/import_owner_mega_gifs.py
  - dossier de dépôt incoming/mega-gifs/README.md
- Après dépôt des dix fichiers dans incoming/mega-gifs/, le workflow les validera (format, dimensions, nombre de frames), les rangera dans assets/pokemon/battle/mega/animated/ sous des noms neutres et publiera un manifeste SHA-256.
- Ne pas attribuer de nom d'espèce à un GIF avant identification visuelle. Ne pas confondre sprites animés de combat et animations de transformation.
- Les premiers runs de préparation ont échoué car les binaires n'étaient pas encore dans le dépôt ; le script a ensuite été corrigé pour attendre le lot complet sans échec.

## Importations réellement dépendantes de nouvelles sources

- Audio : ambiances, sons de déplacement et d'interaction, bruitages complémentaires. Les musiques attendent toujours les fichiers ROM fournis par le propriétaire.
- Textes et polices : corpus propre à Sunset Arise et polices finales non encore fournis/sélectionnés.
- Effets visuels complémentaires : uniquement ceux qui ne sont pas déjà couverts par les packs importés ; identifier la source avant de créer un nouveau workflow.
- Primo-Résurgence : les icônes sont présentes ; inventorier séparément les sprites de combat/effets manquants avant toute récupération.

## Travaux restants qui ne sont pas de nouvelles importations

- Pokémon Z : 5 659 battlers déjà copiés ; filtrer pour ne conserver que les espèces originales/exclusives à Pokémon Z et leurs ressources pertinentes. Ne pas recopier les espèces officielles déjà existantes.
- Objets : associer les icônes déjà importées aux 906 entrées ; ne récupérer que les images réellement absentes.
- Cartes : les données brutes sont déjà présentes dans la catégorie 09 et les plans/PDF dans la catégorie 13 ; extraction structurée et préparation des futures cartes à faire.
- Croquis et Pokédex régional : documents originaux déjà importés ; extraire et croiser les 54 pages sans modifier les dessins ni résoudre les incohérences de scénario réservées à Lia numéro deux.
- Configuration : à construire après l'architecture, pas à télécharger maintenant.
- Ne pas reprendre les audits officiels de conformité CT abandonnés par le propriétaire.

## Règle d'exécution
Avant chaque workflow, vérifier qu'il n'existe pas déjà un run actif/en attente. Réutiliser les ressources acquises, éviter les doublons, préserver les crédits et ne déclarer une importation terminée qu'après vérification des fichiers et du manifeste.
