# Bibliothèque principale — Pokémon Sunset Arise

Cette arborescence est le répertoire de destination des ressources retenues pour le jeu. Elle est créée comme **squelette vide** : aucun fichier candidat ou archive n'est automatiquement validé par sa présence ici.

## Périmètre Pokémon Z

- Sélection globale demandée et règles de classement : [PERIMETRE_RECUPERATION_POKEMON_Z.md](11_DOCUMENTATION/PERIMETRE_RECUPERATION_POKEMON_Z.md). Ce document couvre les Pokémon exclusifs, tous les personnages/PNJ, les objets, le craft, le monde, les montures éventuelles et les données de combat.

## Règles d'organisation
- Pokémon : catégories de ressources, puis identification de chaque espèce par son numéro National Dex.
- Animations : intégrées au dossier de la ressource concernée (Pokémon, personnage, interface, effet, etc.).
- Tilesets et cartes : deux familles indépendantes. Les cartes référencent les tilesets sans les dupliquer.
- Un fichier ne doit avoir qu'un emplacement de référence. Les autres systèmes le référencent par manifeste ou identifiant.
- Sources originales, versions converties et fichiers réellement utilisés doivent rester identifiables.
- Ne pas intégrer un fichier avant contrôle de provenance, droits/conditions, intégrité, dimensions, compatibilité et correspondance.

## Statuts de sélection
1. Candidat : repéré dans le dépôt ou une source, non évalué.
2. Sélectionné : retenu pour examen et préparation.
3. Validé : contrôlé et accepté pour le jeu.
4. Rejeté : non retenu ; conserver la raison dans le registre d'audit hors de cette bibliothèque.

La bibliothèque ne doit contenir à terme que les ressources validées. Les README de ce squelette décrivent le contenu attendu et ne constituent pas des ressources de jeu.

## Familles
- `01_POKEMON/` — Ressources classées par catégorie, puis par numéro National Dex. Chaque espèce disposera d'une fiche de correspondance reliant ses sprites overworld, sprites de combat, icônes PC/équipe, cris, formes et données. Ne pas créer de doublons entre catégories.
- `02_PERSONNAGES/` — Ressources des protagonistes, rivaux, personnages du scénario, PNJ et dresseurs. Les animations propres à un personnage restent rangées avec ce personnage.
- `03_INTERFACE/` — Interface Gen 8 retenue comme base, puis adaptations et écrans spécifiques à Sunset Arise. Conserver les sources originales séparées des adaptations.
- `04_TILESETS/` — Tilesets validés, rangés par environnement et par familles de décors. Les ressources communes ne doivent pas être dupliquées dans chaque biome.
  - Fonds et sols de combat : collection séparée dans `04_TILESETS/fichiers/environnements-combat/`, avec manifestes et provenance. Ne pas les confondre avec les tilesets du monde.
- `05_CARTES/` — Cartes et données spatiales du monde. Les cartes référencent les tilesets ; elles ne contiennent pas de copies de ces ressources.
- `06_OBJETS/` — Icônes, graphismes et données visuelles des objets, équipements, Poké Balls et Méga-objets.
- `07_AUDIO/` — Musiques, ambiances et effets sonores. Les cris Pokémon ont leur emplacement de référence dans 01_POKEMON/cris et ne sont pas dupliqués ici.
- `08_EFFETS_VISUELS/` — Effets graphiques réutilisables : particules, auras, explosions, statuts, capture, météo et transformations. Les animations spécifiques à une espèce ou un personnage restent avec cette ressource.
- `09_DONNEES_ET_MECANIQUES/` — Données structurées et spécifications des systèmes du jeu. Distinguer les règles documentées des données et des futures implémentations moteur.
- `10_TEXTES_ET_POLICES/` — Textes, dialogues, descriptions, polices et ressources de localisation. Éviter de recopier ici les textes déjà intégrés dans les données Pokémon ou objets.
- `11_DOCUMENTATION/` — Provenance, crédits, permissions rapportées, licences, compatibilité, formats et historique de validation de chaque famille de ressources.
- `12_CONFIGURATION/` — Valeurs et paramètres du jeu, séparés des documents explicatifs et des ressources graphiques/audio.
- `13_CROQUIS_ET_PLANS/` — Documents graphiques de conception : croquis régionaux, plans de villes et villages, routes, zones sauvages, grottes, donjons, temples, repaires et chenaux. Les originaux y sont conservés sans retouche ; les transcriptions et analyses restent dans `docs/world-design/`.

## À ne pas confondre
- Ce dossier n'est pas l'inventaire de tous les téléchargements.
- La présence d'un dossier ne signifie pas que la famille est complète.
- Une permission rapportée par le propriétaire doit être consignée avec sa portée et ses conditions ; elle ne vaut pas automatiquement pour d'autres sources.

## Contrôle des ressources extraites de Pokémon Z

- [Revue globale des 10 120 fichiers, du rangement et des doublons](REVUE_GLOBALE_RESSOURCES_POKEMON_Z.md)
- [Revue détaillée des doublons et lacunes des objets / du craft](06_OBJETS/REVUE_DOUBLONS_POKEMON_Z.md)

## Suivi de récupération Pokémon Z

- [État de récupération des personnages, objets, craft, monde et données de jeu](SUIVI_RECUPERATION_RESSOURCES_POKEMON_Z.md)
- [Plan de récupération des données source Pokémon Z v2.19.0](09_DONNEES_ET_MECANIQUES/PLAN_RECUPERATION_DONNEES_SOURCE_POKEMON_Z.md)

## Personnages et PNJ Pokémon Z

- [Revue des sprites de personnages, PNJ et ressources de monde](02_PERSONNAGES/REVUE_PERSONNAGES_PNJS_POKEMON_Z.md)


## Croquis et plans de conception

- [Dossier 13 — Croquis et plans](13_CROQUIS_ET_PLANS/README.md)
- [Index de conception du monde](../docs/world-design/README.md)
