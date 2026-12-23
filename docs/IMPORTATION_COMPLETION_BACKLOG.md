# Backlog de complétion des importations — Pokémon Sunset Arise

Dernière mise à jour : 23 décembre 2026

## Règle de suivi

Ce registre distingue strictement :
- **Acquis / importé** : les fichiers sont déjà présents dans le dépôt, dans assets ou dans la bibliothèque.
- **À classer / structurer** : les ressources sont déjà acquises ; il ne faut pas les télécharger une seconde fois.
- **Importation réellement manquante** : le fichier binaire ou la donnée n'est pas dans le dépôt.
- **Bloqué par une source ou une autorisation** : un workflow ne doit pas publier de ressources tierces tant que le périmètre de redistribution n'est pas confirmé.

Un audit ou une vérification technique restant à faire ne signifie pas que l'importation manque.

## Éléments déjà acquis — ne pas relancer inutilement

| Catégorie | État acquis |
|---|---|
| Pokémon de base 001–1025 | Les workflows de récupération des ressources 906–1025 et des icônes PC Gen 9 ont réussi : runs 50930696242 et 50933417178. |
| Pokémon Z | Import des ressources Pokémon Z terminé avec succès : run 51180476889. |
| Overworld Pokémon Gen 9 | Import GameDataPacks terminé : run 50623635697. |
| Personnages humains DS | Packs HGSS / Gen 5 déjà importés et conservés. |
| Interface Galar | Import et assemblage effectués ; runs d'assemblage dont 51167348979. |
| PokéSprite | Icônes PC/équipe et objets déjà importés ; crédits conservés. |
| Cris Pokémon | Import Gen 1–9 terminé : run 50873947070. |
| Bruitages communautaires | Import CC0 et effets originaux terminé : run 50874008066. |
| Re:Union DX — graphiques | 18 489 fichiers graphiques sont déjà présents dans assets/reunion-dx/library/Graphics. Ne pas les télécharger à nouveau. |
| Re:Union DX — staging | 683 fichiers sont présents dans assets/reunion-dx/staging : 635 interface, 44 combat/effets, 1 Pokémon et 1 objet. |
| Re:Union DX — données | 39 fichiers de données sont déjà présents sous assets/reunion-dx/data/source. Import de données de combat réussi : run 51158867308. |
| Cartes Pokémon Z | 507 fichiers de données de cartes et métadonnées sont déjà conservés dans la catégorie 09. |
| Documents régionaux | Croquis, cartes et documents du Pokédex régional déjà importés dans les catégories 01 et 13. |

## Importations réellement manquantes ou incomplètes

### 01 — Pokémon et formes

- **Méga-Évolutions** : le dossier assets/pokemon/battle/mega/animated ne contient que son README. Les dix GIF reçus et inscrits dans le registre ne sont pas encore commités.
- **Couverture des formes Méga récentes** : les icônes PokéSprite Gen 8 couvrent les Méga historiques, mais pas les 45 nouvelles entrées Méga de Legends: Z-A et du DLC Mega Dimension. Le workflow d'audit local doit confirmer les chemins exacts avant toute récupération.
- **Sprites de combat Méga** : aucun fichier binaire n'est présent dans le dossier dédié aux animations Méga. Les dix GIF reçus doivent être identifiés et importés avant association aux formes.
- **Primo-Résurgence** : garder un suivi séparé des Méga. Les icônes Groudon/Kyogre Primo existantes ne prouvent pas la présence des animations de combat.

### 04 — Monde, tilesets et environnement

- Les ressources graphiques brutes Re:Union DX sont déjà dans assets/reunion-dx/library/Graphics.
- Le travail restant est de les classer, de sélectionner les ressources compatibles et de les promouvoir vers les catégories finales. Ne pas traiter les 579 candidats environnement comme des téléchargements manquants.
- Le workflow de staging approuvé a réussi : run 50934214530. La promotion a réussi : run 51158659924.

### 06 — Objets

- Les images et données déjà acquises doivent être associées aux 906 entrées du catalogue d'objets.
- Rechercher uniquement les icônes réellement absentes après rapprochement des identifiants ; ne pas re-télécharger le pack PokéSprite.

### 07 — Audio

- Cris Pokémon et bruitages CC0 déjà importés.
- Les ambiances, sons de déplacement et d'interaction restent à compléter.
- Le lot Re:Union DX contient 4 191 candidats audio dans l'archive source analysée, mais ils ne sont pas importés dans le dépôt. Publication à bloquer tant que le droit de redistribution de ces fichiers précis n'est pas confirmé.
- Les musiques restent en attente des fichiers ROM fournis par le propriétaire.

### 08 — Effets visuels

- Le pack graphique Re:Union DX est déjà conservé dans la bibliothèque brute et 44 ressources de combat/effets sont en staging.
- Les dix GIF Méga binaires restent à importer.
- Compléter les effets de capture/transformation/combat uniquement après repérage des fichiers réellement absents et validation des droits.

### 09 — Données et mécaniques

- Les données Pokémon Z déjà importées sont conservées.
- L'extraction du craft doit récupérer recettes, quantités, effets et déblocages depuis les sources runtime, sans publier Scripts.rxdata brut.
- Les données Re:Union DX déjà présentes sous assets/reunion-dx/data/source ne doivent pas être téléchargées à nouveau.
- Les données de montures et autres données runtime restent à extraire si elles sont disponibles dans les sources.

### 10 — Textes et polices

- Le corpus de textes propre à Sunset Arise et les polices retenues ne sont pas encore importés.
- L'archive Re:Union DX contient 85 candidats texte/polices, non importés. Vérifier les droits avant toute publication.

### 11 — Documentation

- Centraliser les documents de provenance, de crédits et de conception dans la bibliothèque sans déplacer ni perdre les originaux déjà conservés dans docs/.

### 13 — Croquis et plans

- Les documents originaux sont déjà importés.
- Reste l'extraction structurée des 54 pages et le croisement cartes / embranchements / Pokédex. Ce n'est pas une nouvelle importation.

## Attention au rapport de comparaison Re:Union DX

Le rapport du run 50921097207 comparait les fichiers sources à seulement 211 fichiers de bibliotheque/. Il a donc signalé 28 871 fichiers sans correspondance, mais ce résultat ne tient pas compte des 18 489 graphiques déjà acquis dans assets/reunion-dx/library/Graphics ni des autres dossiers assets/. Ce chiffre ne doit pas être utilisé comme une liste de fichiers manquants. Le comparateur devra être corrigé pour inclure les ressources déjà présentes sous assets/ avant de proposer de nouveaux imports.

## Workflows lancés le 23 décembre

| Workflow | Run | État au lancement du registre |
|---|---:|---|
| Audit source craft Pokémon Z — ancienne tentative | 51268144857 | Reprise de l'ancien commit ; échec initial dû à la casse de Scripts.rxdata. |
| Audit source craft Pokémon Z — nouvelle exécution | 51271376528 | En attente, déclenchée après correction de l'extraction et ajout du déclencheur push. |
| Audit de couverture des 93 formes Méga — première exécution | 51271507089 | En cours. |
| Audit de couverture des 93 formes Méga — exécution après correction du script | 51271529449 | En attente. |

Le workflow historique Re:Union DX Mega Evolution (run 50898750547) a réussi, mais son rapport de 112 fichiers candidats n'était pas un inventaire complet des 93 formes Méga : il contenait des faux positifs et des ressources génériques.

## Sources de référence

- Référentiel des Méga-Évolutions : https://bulbapedia.bulbagarden.net/wiki/Mega_Evolution
- Workflow d'audit de couverture Méga : .github/workflows/audit-mega-library-coverage.yml
- Script d'audit : scripts/pokemon/audit_mega_coverage.py
- Workflow d'extraction craft : .github/workflows/audit-craft-pokemon-z-source.yml
