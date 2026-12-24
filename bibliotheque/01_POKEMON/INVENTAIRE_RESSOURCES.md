# Inventaire des ressources Pokémon

Dernière vérification : 22 décembre 2026  
Branche : `main`

Cette fiche relie les ressources déjà présentes à la bibliothèque cible. Les décomptes sont des comptages de fichiers Git ; ils ne prouvent ni une couverture complète du Pokédex, ni la compatibilité des animations, ni la validation visuelle de chaque sprite.

## 1. Ressources déjà présentes

| Famille | Emplacement actuel | Contenu constaté | État |
|---|---|---:|---|
| Sprites animés de combat | `assets/pokemon/showdown/` | 6 296 GIF | Présents ; provenance exacte des images à clarifier |
| Sprites PC / équipe | `assets/pokemon/box/pokesprite/gen8/` | 2 710 PNG | Présents ; autorisation de redistribution rapportée par le propriétaire |
| Pokémon visibles en exploration | `assets/pokemon/overworld/gamedatapacks/gen9/` | 2 726 PNG | Présents ; autorisation de modification et redistribution rapportée par le propriétaire |
| Sprites Méga animés dédiés | `assets/pokemon/battle/mega/animated/` | README de registre seulement | 10 GIF décrits comme reçus, mais fichiers binaires non commités |
| Cris Pokémon | `assets/audio/pokemon-cries/pokeapi/pokemon/` | 2 024 OGG | Présents ; voir l'inventaire audio et ne pas dupliquer |

### Détail des sprites Showdown

Le dossier contient 6 296 GIF répartis dans l'arborescence ainsi :
- 1 476 GIF directement à la racine du dossier ;
- 3 140 GIF dans `back/` ;
- 102 GIF dans `female/` ;
- 1 578 GIF dans `shiny/`.

Ces nombres ne doivent pas être additionnés à des nombres d'espèces : plusieurs fichiers représentent des formes, variantes, états ou vues différentes.

**Point de provenance à résoudre avant validation :** le workflow `.github/workflows/import-showdown-gifs.yml` copie actuellement `sprites/pokemon/other/showdown` depuis `PokeAPI/sprites` sur la branche mobile `master`. Le document `docs/third-party/pokemon-showdown/LICENSE.md` décrit la licence MIT du logiciel/données Pokémon Showdown et précise qu'elle ne couvre pas les œuvres Pokémon ou les illustrations tierces. Une autorisation rapportée pour des GIF Smogon ne doit pas être automatiquement étendue à cette autre source. Épingler la révision et consigner la permission correspondant exactement au dépôt d'images avant de classer ces GIF comme validés.

### PokéSprite Gen 8 — sprites PC et équipe

- 1 352 PNG réguliers et 1 353 PNG shiny, soit 2 705 images, plus 5 images de support.
- Source et crédits : `docs/third-party/pokesprite/IMPORT_SOURCE.md`.
- Le propriétaire rapporte une autorisation de redistribution publique pour le projet. Conserver les crédits et distinguer les droits des images Pokémon de la licence du code/documentation du dépôt source.
- Ces sprites sont une base Gen 8 ; ils ne prouvent pas une couverture graphique complète Gen 9.

### GameDataPacks Gen 9 — overworld

- 2 726 PNG dans la collection Scarlet/Violet.
- Source, révision épinglée, artistes et crédits : `docs/third-party/gamedatapacks-gen9/IMPORT_SOURCE.md`.
- Le propriétaire rapporte une autorisation de modification/conversion et d'utilisation dans les versions navigateur et Android, avec crédits.
- La table espèce/forme/identifiant, les dimensions, l'alpha, les offsets et les animations doivent encore être vérifiés. Le nombre de fichiers ne prouve pas la couverture de chaque forme attendue.

## 2. Méga-Évolution et Primo-Résurgence

- Le registre `assets/pokemon/battle/mega/animated/README.md` décrit dix GIF reçus, leurs dimensions et leur nombre de frames.
- **Les dix GIF ne sont pas présents dans Git** à la date de cet inventaire : seul le README existe.
- Il faut récupérer les fichiers binaires depuis les pièces jointes/source conservées par le propriétaire, confirmer chaque espèce et forme, puis les déposer sans les renommer d'après une identité supposée.
- Distinguer les sprites animés du Pokémon Méga/Primo de l'animation de transformation, des effets visuels, des icônes et des objets (Méga-Anneau / Gemme).
- Aucun ensemble complet de sprites Primo-Résurgence n'est validé dans cette arborescence.

## 3. Lacunes à combler

1. **Provenance des GIF de combat :** confirmer la source exacte et la portée de l'autorisation, épingler la révision du dépôt d'images et corriger le dossier de crédits.
2. **Correspondance des espèces et formes :** établir un index reliant numéro National Dex, nom, forme, shiny, sexe si disponible, vue avant/arrière et source.
3. **Sprites d'exploration :** contrôler visuellement les frames, directions, offsets, dimensions, ombres et tailles ; éviter un inventaire exhaustif par nom avant que la table de correspondance soit définie.
4. **Couverture Gen 9 :** repérer les espèces et formes absentes des ressources Gen 8, notamment formes régionales, paradoxes et formes récentes, puis chercher des ressources compatibles.
5. **Méga et Primo :** récupérer les dix GIF reçus, puis combler les formes manquantes et séparer transformation, sprite de combat, icône et effets.
6. **Compatibilité navigateur/mobile :** vérifier poids, cadence, transparence, dimensions et formats sans présumer du moteur final.

## 5. Résultat du croisement strict des six familles

Une comparaison automatique des chemins du dépôt `main`, avec le dictionnaire espèce/slug PokéSprite Gen 8, a été effectuée le 22 décembre 2026.

**905 espèces de base sur 905 entrées du référentiel PokéSprite Gen 8 satisfont actuellement la présence des six groupes de fichiers suivants :**

1. GIF de combat face avant ;
2. GIF de combat face arrière ;
3. GIF de combat shiny face avant ;
4. GIF de combat shiny face arrière ;
5. sprite overworld normal avec planche multi-directions ;
6. sprite overworld shiny avec planche multi-directions ;
7. sprite d'équipe/PC normal ;
8. cri Pokémon OGG.

Cela correspond à quatre familles fonctionnelles : combat animé (quatre GIF), overworld (normal + shiny), équipe/PC (normal) et cri. Le sprite PC shiny n'est pas une condition de ton critère ; il est également présent pour les 905 espèces de base croisées.

**Périmètre exact :** les 905 espèces de base du référentiel Gen 8, du numéro National Dex 001 au 905. Cela ne valide pas automatiquement toutes les formes régionales, formes alternatives, Méga-Évolutions, formes Gigamax, différences de sexe, formes de motifs ou formes spéciales. Ces formes doivent être croisées séparément, forme par forme.

Les espèces 906 à 1025 ne sont pas couvertes par le PokéSprite Gen 8 actuel pour la paire de sprites PC/équipe normal + shiny ; elles ne passent donc pas ce critère strict même si d'autres ressources existent.

**Contrôle de prudence :** le croisement confirme la présence des fichiers attendus par nom/chemin. Un sprite overworld échantillon (Bulbizarre, normal) a été ouvert et montre une planche multi-directions ; les 905 planches n'ont pas encore fait l'objet d'un contrôle visuel individuel, ni d'un test d'animation dans le moteur. Le résultat signifie « kit de ressources présent dans le dépôt », pas encore « Pokémon intégré, rencontré ou capturable dans le scénario ».


## 6. Règles de rangement

- Ne pas dupliquer les fichiers déjà présents sous `assets/pokemon/` dans `bibliotheque/01_POKEMON/` tant que la migration vers un emplacement canonique n'est pas planifiée avec les workflows.
- Les cris sont référencés ici comme famille Pokémon, mais leur emplacement technique reste actuellement sous `assets/audio/pokemon-cries/`.
- Une ressource ne devient « validée » qu'après provenance et droits documentés, identification espèce/forme, contrôle visuel et test technique approprié.
- Le Pokédex régional et la sélection des espèces de la région restent en attente du document de scénario/Pokédex fourni par le propriétaire ; ne pas inventer la sélection régionale à partir des seuls packs disponibles.


## Complément Re:Union DX — icônes, empreintes et œufs

Le paquet source `assets/reunion-dx/library/Graphics/Pokemon/` a été classé dans `fichiers/reunion-dx/Graphics/Pokemon/` : 3 536 contenus binaires uniques importés, issus de 4 072 chemins source (icônes normales, icônes shiny, empreintes, œufs et ombres). Les doublons exacts et les blobs déjà présents sont consignés comme alias dans `REUNION_DX_POKEMON_GRAPHICS_IMPORT_MANIFEST.json`.

Les chiffres sont des contenus importés, pas des espèces validées. La couverture shiny, les variantes et la compatibilité en jeu restent à vérifier séparément.


## Complément Re:Union DX — suiveurs Pokémon

Les sous-dossiers `Followers/` et `Followers shiny/` de `assets/reunion-dx/library/Graphics/Characters` ont été classés dans `fichiers/reunion-dx/Graphics/Characters/` : 2 662 contenus uniques importés depuis 2 759 chemins source. Les alias et contenus déjà présents sont répertoriés dans `REUNION_DX_FOLLOWER_SPRITES_IMPORT_MANIFEST.json`.

Ces fichiers sont des sprites candidats ; leur nombre ne prouve pas une couverture complète des 1 025 espèces ni des formes.
