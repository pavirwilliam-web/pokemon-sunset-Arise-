# Dossiers de jouabilité — 28 espèces personnalisées

- Pokémon Z : **17/17 fiches produites**
- Paradoxes Re:Union DX : **11/11 fiches produites**
- Gigamax : **exclu**
- Métadonnées capture/croissance/élevage/EV/Pokédex : **28/28 espèces complètes dans les sources**
- Origines évolutives Pokémon Z documentées : **16/17**
- Espèces Pokémon Z avec formes déclarées : **2**

## Pokémon Z — données jouables extraites

| Espèce | Types | Talents | Capacités niveau | CT | Capture | Croissance | Groupes d'œufs | Évolue depuis | Formes |
|---|---|---:|---:|---:|---|---|---|---|---|
| Cefireon | FLYING | 2 | 16 | 21 | 45 | Medium | Field | Eevee | — |
| Maidible | STEEL/FAIRY | 3 | 17 | 35 | 45 | Fast | Field, Fairy | Mawile | — |
| Zippectre | GHOST | 3 | 19 | 21 | 45 | Fast | Amorphous | Banette | — |
| Soundow | NORMAL/FAIRY | 3 | 16 | 20 | 255 | Fast | Fairy | Audino | — |
| Cherrilier | POISON/GRASS | 2 | 20 | 25 | 75 | Medium | Fairy, Grass | Cherrim | Overcast Form, Sunshine Form |
| Royaleon | NORMAL | 2 | 19 | 24 | 45 | Medium | Field | Eevee | — |
| Gourmaus | NORMAL/FAIRY | 2 | 19 | 32 | 75 | Fast | Field, Fairy | Maushold | Familia de cuatro, Familia de tres |
| Halcombate | FIGHTING/FLYING | 3 | 19 | 40 | 128 | Medium | Humanlike | Hawlucha | — |
| Serdupla | POISON/DRAGON | 3 | 20 | 32 | 90 | Fluctuating | Field, Dragon | Seviper | — |
| Zanghoul | NORMAL/GHOST | 3 | 19 | 37 | 90 | Erratic | Field | Zangoose | — |
| Freyjynx | PSYCHIC/ICE | 2 | 20 | 37 | 45 | Medium | Humanlike | Jynx | — |
| Fobeto | PSYCHIC/DARK | 2 | 26 | 34 | 75 | Medium | Humanlike | Hypno | — |
| Constellar | ROCK/PSYCHIC | 1 | 24 | 42 | 45 | Fast | Mineral | Lunatone, Solrock | — |
| Luvourne | WATER/DARK | 2 | 21 | 29 | 225 | Fast | Water2 | Luvdisc | — |
| Marolier | GROUND/STEEL | 3 | 21 | 30 | 75 | Medium | Monster | Marowak | — |
| Sudrasil | ROCK/GRASS | 3 | 23 | 0 | 65 | Medium | Mineral | Sudowoodo | — |
| Auretosk | ELECTRIC/GHOST | 1 | 21 | 0 | 10 | Fast | Undiscovered | — | — |

## Paradoxes Re:Union DX — données jouables extraites

| Espèce | Types | Stats | Talents | Capacités niveau | CT | Capacité personnalisée | Capture | Croissance | Élevage |
|---|---|---:|---:|---:|---:|---|---:|---|---|
| Souffle Miracle | DRAGON/FAIRY | oui | 2 | 24 | 49 | RUEE | 4 | Slow | Field |
| Danse Mirage | ICE/FIRE | oui | 2 | 29 | 65 | TRAGEDIE | 4 | Slow | Fairy, Mineral |
| Règne Croc | STEEL/FIRE | oui | 2 | 26 | 66 | CROCROYAL | 4 | Slow | Field |
| Faufile Dard | GROUND/POISON | oui | 2 | 24 | 55 | DARDNOCIF | 4 | Slow | Bug |
| Crête Véloce | FLYING/GROUND | oui | 2 | 20 | 31 | ALLEGRO | 4 | Parabolic | Flying |
| Génome-de-fer | PSYCHIC/ELECTRIC | oui | 1 | 14 | 80 | ANNI | 0 | Slow | Undiscovered |
| Forge-de-fer | STEEL/FIRE | oui | 2 | 19 | 44 | CREMATION | 4 | Slow | Flying |
| Faux-de-fer | DARK/PSYCHIC | oui | 2 | 16 | 77 | EXECUTION | 4 | Parabolic | Field |
| Plasma-de-fer | ELECTRIC/GHOST | oui | 2 | 18 | 64 | OMBRE | 4 | Parabolic | Amorphous |
| Assaut-de-fer | STEEL/FIGHTING | oui | 2 | 21 | 51 | ASSAUT | 4 | Slow | Field |
| Canon-de-fer | WATER/STEEL | oui | 2 | 16 | 38 | ELITESHOOT | 4 | Medium | Water1, Dragon |

## Contenu complet des fiches JSON

- Statistiques de base, types, talents normaux/cachés et descriptions source.
- Capacités par niveau avec niveau d'apprentissage et définitions : type, catégorie, puissance, précision, PP, cible, priorité, chance d'effet, flags, code de fonction et description.
- Capacités d'œuf, de tuteur et machine/CT ; compatibilités CT rapprochées des objets source quand disponibles.
- Métadonnées de capture, croissance, expérience de base, EV, amitié, genre, groupes d'œufs, éclosion, dimensions, couleur, habitat, catégorie, Pokédex et objets tenus.
- Évolutions entrantes et formes déclarées réconciliées avec le registre central ; état des sprites/icônes/overworld reporté depuis ce registre.
- Données brutes Re:Union conservées pour permettre un audit ultérieur ; aucun champ source n'est remplacé par une supposition.

## Vérifications restantes avant intégration

- Confirmer dans les scripts/callbacks les effets exécutés des talents personnalisés et des capacités à function_code spécifique ; les descriptions seules ne suffisent pas.
- Pour Cherrilier et Gourmaus, récupérer les données de gameplay propres à chaque forme : les noms de formes sont connus, mais aucune fiche PBS distincte par forme n’a été trouvée dans le fichier audité.
- Vérifier les compatibilités CT par forme et les objets CT réellement actifs dans la version source de Re:Union.
- Résoudre les éventuelles ressources graphiques manquantes et les formes qui ont des variantes de données.
- Ces fiches constituent la référence de bibliothèque ; elles ne signifient pas que les espèces sont déjà intégrées au moteur.


## Traductions françaises des talents Pokémon Z

Les noms et descriptions français de l'ensemble des talents présents sur les 17 espèces Pokémon Z sont centralisés dans :
- `donnees/talents/TALENTS_POKEMON_Z_TRADUCTION_FR.md`
- `donnees/talents/TALENTS_POKEMON_Z_TRADUCTION_FR.json`

Les identifiants techniques source sont conservés. Les sept talents personnalisés ont notamment reçu les noms français proposés : Pédanterie, Royauté, Brutalité, Voix de Valkyrie, Grand Cauchemar, Épouvante et Aura dorée.

## Décision de capture — Génome-de-fer

Génome-de-fer (`GENOMEDEFER`) sera **capturable dans Pokémon Sunset Arise**. Le taux source de Re:Union DX est nul et l'espèce y est impossible à capturer, mais cette restriction ne sera pas reprise. Le taux de capture propre au jeu reste à définir lors de l'équilibrage. Cette décision est enregistrée dans le registre central et dans une fiche dédiée.


## Emplacement des données rangées dans les dossiers spécialisés

- Talents Pokémon Z en français : `donnees/talents/TALENTS_POKEMON_Z_TRADUCTION_FR.md` et `.json`.
- Compatibilités CT des 28 espèces : `donnees/compatibilites/CT_ESPECES_PERSONNALISEES.md` et `.json`.
- Capacités signature des 11 Paradoxes : `donnees/capacites_apprises/CAPACITES_SIGNATURE_PARADOXES_REUNION_FR.md` et `.json`.
- Index des espèces personnalisées : `donnees/especes/INDEX_ESPECES_PERSONNALISEES.json`.
- Fiches individuelles Pokémon Z et dossier des Paradoxes : `INDIVIDUELS/ESPECES_PERSONNALISEES/`.

Ces catalogues sont des références de bibliothèque. Ils ne signifient pas que les capacités spéciales sont déjà implémentées dans le moteur.
