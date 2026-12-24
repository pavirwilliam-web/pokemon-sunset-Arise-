# Index central de la documentation existante

**Contrôle effectué :** 24 décembre 2026.  
**Principe :** centraliser les repères sans recopier les documents déjà conservés dans `docs/`, `assets/`, `third_party/` ou les catégories spécialisées de la bibliothèque.

## Documentation générale du projet

Le dossier [`docs/`](../../docs/) contient **193 fichiers documentaires** recensés :

| Emplacement | Nombre | Contenu dominant |
|---|---:|---|
| Racine de `docs/` | 29 | Charte, feuille de route, audits généraux, décisions et rapports de phase |
| `docs/architecture/` | 63 | Architecture, contrats, persistance, comptes, synchronisation et multijoueur |
| `docs/audits/` | 1 | Audit externe |
| `docs/battle/` | 53 | Système de combat, IA, règles Gen 9, Mega et animation |
| `docs/coordination/` | 6 | Répartition du travail et missions de Lia numéro deux |
| `docs/resources/` | 9 | Acquisition, inventaires et audits de ressources |
| `docs/scenario/` | 3 | Bible et décisions de scénario |
| `docs/third-party/` | 26 | Documentation de composants et ressources tierces |
| `docs/world-design/` | 3 | Conception du monde |

Repères principaux : [feuille de route et état du projet](../../docs/PROJECT_MASTER_ROADMAP_AND_STATUS.md), [registre central des décisions](../../docs/P1_OWNER_DECISION_REGISTER.md), [audit général des ressources](../../docs/GENERAL_ASSETS_AUDIT.md), [registre de récupération](../../docs/IMPORTATION_REMAINING_WORKFLOW_REGISTER_2026-12-23.md), [coordination des IA](../../docs/coordination/AI_WORK_SPLIT.md).

Les fichiers de pilotage à la racine du dépôt restent également à leur emplacement d'origine : `README.md`, `AI_1_DIRECTOR_BRIEF.md` et `AI_2_DEVELOPER_INSTRUCTIONS.md`.

## Documentation de provenance conservée avec les ressources

Ces documents sont déjà rangés auprès des ressources concernées. Ils ne doivent pas être copiés une seconde fois dans cette catégorie.

| Source | Volume recensé | Utilité |
|---|---:|---|
| [`assets/reunion-dx/`](../../assets/reunion-dx/) | 4 documents | Réconciliation staging/bibliothèque et repères des lots Re:Union DX |
| [`assets/pokemon-z/source-data/`](../../assets/pokemon-z/source-data/) | 33 fichiers texte/documentaires | README source, données PBS et textes de données ; les données restent classées dans `09_DONNEES_ET_MECANIQUES` |
| [`assets/audio/`](../../assets/audio/) | 23 documents | Provenance, licences, notices et sommes de contrôle audio |
| [`assets/characters/`](../../assets/characters/) | 4 documents | Crédits et notices des packs de personnages |
| [`assets/tilesets/`](../../assets/tilesets/) | 5 documents | Provenance et notices des ressources d'environnement |
| [`assets/ui/pokemon-royal/`](../../assets/ui/pokemon-royal/) | 6 notices/manifests | Manifests d'import et README des extractions d'interface |
| [`third_party/pokemon-showdown/`](../../third_party/pokemon-showdown/) | 26 documents | Documentation et notices du snapshot Pokémon Showdown |

## Documents déjà classés directement dans 11_DOCUMENTATION

Les documents d'audit et de récupération déjà présents à la racine de cette catégorie sont conservés tels quels :

- `PERIMETRE_RECUPERATION_POKEMON_Z.md`
- `POKEMON_Z_RECUPERATION_CIBLEE.md`
- `REUNION_DX_ANALYSE_INVENTAIRE_SOURCE_COMPLET.md`
- `REUNION_DX_AUDIT_PERMANENT.md`
- `REUNION_DX_INSPECTION_VISUELLE.md`
- `REUNION_DX_PLAN_AUDIT_COMPLET_ET_SELECTION.md`
- `REUNION_DX_RECUPERATION_PAR_CATEGORIES.md`
- `REUNION_DX_SELECTION_COMPATIBILITE.md`
- `REUNION_DX_GRAPHICS_SOURCE_COVERAGE_2026-12-24.md` — couverture des familles graphiques Re:Union DX, destinations, alias et reliquats non sélectionnés.

Les sous-dossiers `architecture`, `autorisations`, `compatibilite`, `credits`, `dimensions_et_formats`, `fiches_techniques`, `historique_validations`, `licences` et `provenance` sont des emplacements de classement ; ils ne contiennent pour l'instant que leurs README de réservation.

## Règles de classement

1. Garder les documents de conception du jeu dans `docs/` et les documents spécialisés de bibliothèque dans leur catégorie actuelle.
2. Garder les notices de provenance et licences auprès de leur ressource source lorsqu'elles font partie du paquet d'origine.
3. Utiliser cet index comme point d'entrée transversal ; ne pas créer de copies concurrentes.
4. Ne pas considérer les données PBS, scripts ou textes extraits d'un jeu tiers comme des dialogues Sunset Arise validés. Leur contenu doit être étudié et classé dans la catégorie de données appropriée avant toute réutilisation.
5. Les droits, autorisations et périmètres de redistribution doivent être vérifiés par ressource ; la simple présence d'un fichier de licence ou d'un manifeste ne vaut pas autorisation universelle.
