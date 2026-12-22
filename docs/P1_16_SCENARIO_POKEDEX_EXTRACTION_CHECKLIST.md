# P1.16 — Checklist d'extraction du scénario et du Pokédex régional

**Projet :** Pokémon Sunset Arise  
**Responsable :** IA2 — P1  
**Statut :** transcription propriétaire du scénario (60 pages) archivée dans le dépôt ; extraction documentaire possible à partir de cette transcription ; Pokédex régional et catalogues détaillés de contenu encore attendus  
**Portée :** inventaire, extraction et traçabilité des données de contenu uniquement. Aucun contenu régional ou narratif n'est créé dans ce document.

## 1. Constat de disponibilité des sources

L'arborescence `main` contrôlée le 22 décembre 2026 contient :
- le snapshot PokéAPI V2 sous `data/pokemon/pokeapi/v2/csv/` (187 tables, commit amont épinglé dans le README du snapshot) ;
- les audits de données/cartes et les spécifications fonctionnelles P1 ;
- des ressources d'assets et leurs notes de provenance.

Le scénario principal préparé par le propriétaire est transcrit dans `docs/scenario/FAN_GAME_SCENARIO_BIBLE.md` (60 pages) et accompagné d'un registre de décisions. Cette transcription est désormais une source documentaire exploitable ; elle ne doit être ni remplacée ni réécrite. Le PDF original et ses éventuelles annexes ne sont pas archivés comme fichiers distincts dans le dépôt : les passages ambigus ou les éléments non repris dans la transcription devront être vérifiés auprès de la source originale. Le Pokédex régional propriétaire n'a pas été retrouvé. Le snapshot PokéAPI est une base générique de données Pokémon ; il ne définit pas le Pokédex régional Sunset Arise, les rencontres personnalisées, les personnages, les cartes ou le scénario.

**Entrées encore nécessaires du propriétaire pour compléter l'extraction :**
1. le Pokédex régional retenu (liste des espèces et formes autorisées) ;
2. les éventuels fichiers distincts de cartes, lieux, PNJ, quêtes, équipes, événements et récompenses, en particulier les équipes détaillées des dresseurs, champions et Dominants ;
3. les décisions complémentaires qui ne sont pas explicitement intégrées à la transcription ;
4. le PDF original et ses annexes, si une vérification de fidélité ou un passage absent de la transcription l'exige ;
5. les sources/permissions relatives aux assets personnalisés associés aux personnages, lieux et événements.

L'extraction peut commencer pour les données explicitement présentes dans la transcription, avec références à ses pages/sections. Les champs absents restent « À confirmer par le propriétaire ».

Formats possibles à recevoir : Markdown, PDF, DOCX, XLSX, CSV, JSON, images lisibles ou archives documentées. La réception d'un fichier n'autorise pas à présumer que toutes ses annexes ou références sont incluses.

## 2. Règles d'extraction obligatoires

- Conserver les fichiers sources intacts ; enregistrer leur chemin, nom, version/date, auteur déclaré et empreinte disponible.
- Attribuer à chaque élément extrait un identifiant de travail stable, sans remplacer les identifiants originaux du propriétaire.
- Chaque donnée extraite doit pointer vers une localisation source vérifiable (fichier, page, section, ligne, feuille/cellule ou identifiant d'enregistrement).
- Distinguer strictement : décision propriétaire explicite, donnée textuelle extraite, interprétation nécessaire, proposition IA2 et question non résolue.
- Ne jamais compléter une valeur absente par une supposition. Inscrire `À confirmer par le propriétaire` avec l'impact et les options si nécessaire.
- Préserver les variantes, exceptions, branches et conditions ; ne pas fusionner des personnages, lieux, formes ou quêtes sur la seule similarité de leurs noms.
- En cas de contradiction entre deux sources, conserver les deux références et ouvrir un point d'arbitrage ; ne pas choisir silencieusement.
- Ne pas importer ou convertir des assets pendant cette étape. La provenance, les crédits et les droits sont référencés séparément.
- Les données PokéAPI servent de référentiel externe pour les espèces, formes, types, statistiques, attaques, capacités, évolutions, objets et données génériques. Elles ne prévalent jamais sur le Pokédex et les décisions du propriétaire.
- Ne pas utiliser les rencontres PokéAPI d'autres jeux comme rencontres Sunset Arise par défaut. Leurs lieux, méthodes, taux et groupes de versions sont spécifiques aux jeux représentés par la source.

## 3. Matrice d'extraction et de destination

| Domaine à extraire | Champs à relever sans les inventer | Sources P1 à rapprocher | Destination de travail |
|---|---|---|---|
| Région et géographie | nom officiel, hiérarchie région/ville/route/lieu, connexions, accès, ordre narratif, prérequis | P1.02, P1.03 | registre des lieux et graphe des connexions ; P3 cartes |
| Cartes et zones | identifiant source, lieu parent, entrées/sorties, couches/zones, points d'intérêt, limites | P1.02, P1.04 | index des cartes et matrice de transitions ; P3 assets |
| PNJ et personnages | identifiant, nom, rôle, lieu, état, conditions d'apparition, affiliations, équipe éventuelle | P1.04, P1.06, P1.11 | registre PNJ et personnages |
| Dialogues et choix | nœud/ligne, locuteur, conditions, choix, branche, drapeaux lus/écrits, conséquences | P1.04, P1.15 | graphe de dialogues et table de drapeaux |
| Quêtes | ID, titre, type, donneur, prérequis, étapes, objectifs, déclencheurs, validation, échec/abandon si spécifié, récompenses, conséquences | P1.15 | catalogue des quêtes et graphe de dépendances |
| Événements | ID, lieu, déclencheur, conditions, fréquence, état préalable, effets, portée campagne | P1.03, P1.04, P1.15 | registre des événements et conditions |
| Rencontres sauvages | lieu/zone, espèce, forme, niveau/plage, méthode, taux, heure/météo/conditions, comportement, capture autorisée | P1.03, P1.05 | tables de rencontres Sunset Arise |
| Équipes de dresseurs | dresseur, ordre, espèce/forme, niveau, attaques, objets tenus/sac, format, règles spéciales | P1.06, P1.08, P1.11 | fiches de rencontre/dresseur |
| Dominants, boss, champions | identité, lieu, équipe, règles de rencontre, restrictions, récompenses, progression/déblocage | P1.05, P1.06, P1.10, P1.11 | catalogue des rencontres spéciales |
| Pokédex régional | espèce, forme, numéro régional si défini, inclusion/exclusion, variantes, évolution, disponibilité | P1.05, P1.07, P1.12, P1.13 | registre d'inclusion du Pokédex |
| Formes et transformations | forme, conditions, objet, capacité, restrictions, disponibilité et statut approuvé | P1.12, P1.13 | matrice de formes liée à B7/B8 |
| Objets et inventaire | ID, nom, catégorie, effet, acquisition, restriction, usage, statut d'objet clé/quête/tenu | P1.09, P1.10, P1.14 | catalogue d'objets Sunset Arise |
| Économie et services | boutique/service, lieu, catalogue, prix, stock, accès, monnaie, vente/achat, règles de renouvellement | P1.14 | catalogue de commerces/services |
| Récompenses et progression | déclencheur, bénéficiaire, EXP protagoniste/Pokémon, Poképièces, ressources, déblocage | P1.10, P1.14, P1.15 | tables de récompenses et progression |
| Assets liés au contenu | identifiant d'asset, personnage/lieu/forme associé, source, auteur, licence/autorisation, crédits | P3 et audits de provenance | manifeste d'assets et liens de provenance |

## 4. Ordre de traitement après réception

1. Inventorier toutes les pièces reçues et vérifier si le propriétaire les désigne comme versions complètes ou partielles.
2. Créer un manifeste source : nom, type, taille, date/version, auteur déclaré, empreinte et statut de complétude.
3. Construire l'index des lieux, personnages, quêtes, événements, rencontres et espèces sans réécriture narrative.
4. Extraire les tables structurées en conservant les libellés et références originaux.
5. Relier les éléments entre eux : lieux ↔ PNJ ↔ dialogues ↔ quêtes ↔ événements ↔ rencontres ↔ récompenses.
6. Comparer les données Pokédex du propriétaire au snapshot PokéAPI uniquement pour enrichir/contrôler les champs canoniques ; consigner les espèces/formes absentes ou divergentes.
7. Croiser les résultats avec B1–B8 et les spécifications hors combat ; créer une liste de contradictions et de questions propriétaire.
8. Faire relire au propriétaire les ambiguïtés créatives et les décisions non explicitement écrites avant de figer les catalogues.
9. Mettre à jour P1.02–P1.15 uniquement lorsque des données nouvelles modifient réellement leurs règles ou leurs preuves ; ne pas rouvrir une sous-étape pour simple ajout de contenu P3.
10. Préparer les exports/manifestes de contenu pour P3, sans choisir de format runtime ni de moteur (P4/P5).

## 5. Contrôles de qualité avant validation d'un extrait

- [ ] Chaque enregistrement possède un ID stable et une référence source.
- [ ] Les doublons potentiels ont été signalés, pas supprimés sans arbitrage.
- [ ] Les champs obligatoires absents sont identifiés.
- [ ] Les liens entre lieu, PNJ, dialogue, quête, événement, rencontre et récompense sont vérifiables.
- [ ] Les espèces/formes figurent dans la liste du propriétaire ou sont explicitement soumises à validation.
- [ ] Les équipes, niveaux, attaques, objets et règles spéciales proviennent du scénario ou d'une décision approuvée.
- [ ] Les prix, taux, probabilités, fréquences et récompenses ne sont pas déduits de jeux de référence.
- [ ] Les divergences avec B1–B8 et les décisions P1 sont enregistrées.
- [ ] Les assets ont une provenance et un statut de droits distincts des données fonctionnelles.
- [ ] Les éléments non résolus sont attribués au propriétaire ou à la phase appropriée.

## 6. Registre initial des dépendances

| ID | Dépendance | État observé | Impact | Action |
|---|---|---|---|---|
| P1.16-SRC-01 | Scénario complet Sunset Arise | Transcription propriétaire de 60 pages archivée dans `docs/scenario/FAN_GAME_SCENARIO_BIBLE.md` ; PDF original et annexes non archivés comme fichiers distincts | Permet l'extraction des éléments transcrits ; les passages ambigus et annexes restent à vérifier | Extraire sans réécriture depuis la transcription ; demander l'original/annexes uniquement pour vérification ou données manquantes |
| P1.16-SRC-02 | Pokédex régional approuvé | Non retrouvé dans l'arborescence contrôlée | Bloque l'inclusion/exclusion des espèces et formes | Attendre la liste du propriétaire |
| P1.16-SRC-03 | Catalogues séparés (cartes, équipes, objets, événements) | Non retrouvés comme sources propres au jeu | Peut compléter ou préciser le scénario principal | Inventorier les annexes lors de la réception |
| P1.16-SRC-04 | Source détaillée du Mew Caf | Non retrouvée dans `docs/` ; seule la vente des objets Pouvoir est mentionnée dans B4 | Empêche de consolider les services spécialisés P1.14 | Demander le document ou la décision détaillée |
| P1.16-SRC-05 | Preuves d'assets narratifs/régionaux | Non évaluées pour des sources encore absentes | Bloque la validation de provenance des assets liés au contenu | Évaluer après réception des sources |

## 7. Références internes et limites des sources de données

- `docs/EXPLORATION_AND_OVERWORLD_SYSTEMS_SPECIFICATION.md` : règles générales hors combat, économie, quêtes et déplacements.
- `docs/battle/GEN9_ADVENTURE_BATTLE_FORMATS_AND_ENCOUNTER_RULES_PROPOSAL.md` (B1) : formats et règles des rencontres.
- `docs/battle/GEN9_ADVENTURE_BATTLE_FLOW_AND_SAVE_STATE.md` (B2) : déclenchement, capture, récompenses et persistance.
- `docs/battle/GEN9_ADVENTURE_BAG_AND_BATTLE_ITEM_USE.md` (B3) : objets utilisables en combat et limites de périmètre.
- `docs/battle/GEN9_ADVENTURE_REWARDS_AND_PROGRESSION.md` (B4) : EXP, EV, récompenses et progression.
- `docs/battle/GEN9_ADVENTURE_OPPONENT_AI.md` (B5) : profils tactiques et données de rencontre.
- `docs/battle/GEN9_MEGA_EVOLUTION_FUNCTIONAL_SPECIFICATION.md` et `PRIMAL_REVERSION_FUNCTIONAL_SPECIFICATION.md` (B7) : transformations.
- `docs/battle/FORME_TRANSFORMATION_COMPATIBILITY_MATRIX.md` (B8) : compatibilité des formes.
- `docs/third-party/pokeapi/FUNCTIONAL_AUDIT.md` et `docs/third-party/pokeapi/README.md` : portée du snapshot générique PokéAPI et limites.
- `docs/third-party/pokeapi/LICENSE.md` : licence BSD-3-Clause du snapshot logiciel, sans octroi des droits sur les marques ou médias Pokémon.

**Statut final de cette préparation :** checklist et mapping prêts ; la transcription de la bible propriétaire est intégrée et peut servir à une extraction documentaire traçable. Le Pokédex régional approuvé et les catalogues détaillés (notamment équipes et rencontres) restent à fournir/identifier. Le PDF original et ses annexes ne sont pas archivés comme fichiers distincts. L'extraction doit rester limitée aux éléments explicitement transcrits ; aucune donnée absente ne doit être inventée.


## 8. Mise à jour de provenance — 22 décembre 2026

La transcription propriétaire des 60 pages est maintenant archivée dans `docs/scenario/FAN_GAME_SCENARIO_BIBLE.md`. Cette intégration remplace l'ancien constat d'absence de toute copie du scénario. Le PDF original et ses annexes ne sont pas archivés séparément ; ils ne bloquent pas l'extraction des passages transcrits, mais peuvent être nécessaires pour contrôler une ambiguïté ou récupérer une information non transcrite. Le Pokédex régional reste une entrée distincte à fournir ou à désigner. Le scénario doit être structuré, non réécrit. Cette distinction remplace toute formulation qui pourrait laisser entendre que le scénario n'existe pas côté propriétaire.
