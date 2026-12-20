# Audit technique — base de données de combat Gen 9

Date de l'audit : 2026-12-20

## Objet et limites

Audit statique du fichier `data/battle/gen9_battle_database.json`, généré à partir du snapshot Pokémon Showdown `fffbaec21d70695badea6bdf6b6c2d2747c56954`.

Cet audit vérifie la cohérence structurelle, les champs essentiels, les références internes et le périmètre annoncé. Il ne constitue ni un test de simulation de combat, ni une certification d'équivalence avec les jeux officiels Pokémon Écarlate/Violet.

## Provenance et génération

- Source : https://github.com/smogon/pokemon-showdown
- Révision source : `fffbaec21d70695badea6bdf6b6c2d2747c56954`
- Générateur : `scripts/build_gen9_battle_database.js`
- Sortie : `data/battle/gen9_battle_database.json`
- Commit contenant la sortie actualisée : `a95a946` (`data: build central Gen 9 battle database`).
- Taille observée : 4 686 535 octets dans le journal de génération.
- Workflow GitHub Actions : run `50633639554`, conclusion `success`.
- Job `build` : toutes les étapes terminées avec succès.

Le workflow a cloné la révision source épinglée, installé les dépendances, construit le paquet Dex, exécuté le générateur, validé le JSON et poussé le fichier généré. Le journal confirme Node.js 22.18.0 et le snapshot Showdown exact.

## Volumes observés après correction

| Ensemble | Entrées |
|---|---:|
| Pokémon et formes | 911 |
| Attaques | 685 |
| Capacités | 310 |
| Objets | 249 |
| Types | 19 |
| Conditions | 35 |
| Terrains | 4 |
| Natures | 25 |
| Learnsets directs Gen9 | 819 |
| Learnsets de formes hérités | 92 |
| Pokémon/formes couverts par un learnset | 911 |
| Entrées d'apprentissage Gen9 après héritage | 50 896 |

Les 911 entrées Pokémon se répartissent par génération d'origine : Gen1 99, Gen2 82, Gen3 90, Gen4 110, Gen5 97, Gen6 69, Gen7 95, Gen8 123 et Gen9 146. Le tableau comprend 178 formes alternatives.

## Contrôles réussis

- Le JSON se parse correctement et son `schemaVersion` vaut 1.
- Les volumes observés correspondent aux compteurs intégrés au fichier.
- Aucun Pokémon ne dépasse le numéro National Dex 1025 et aucun numéro Pokémon nul/négatif n'a été trouvé lors de l'audit initial.
- Aucune entrée Pokémon conservée n'est marquée non standard lors de l'audit initial.
- Aucune attaque conservée n'a une génération supérieure à 9 lors de l'audit initial.
- Les 911 entrées Pokémon possèdent les six statistiques numériques `hp`, `atk`, `def`, `spa`, `spd` et `spe`.
- Les 685 attaques possèdent les champs essentiels vérifiés : type, catégorie, puissance numérique, précision exploitable (nombre ou `true`) et PP numérique.
- Aucune référence d'attaque dans les learnsets ne pointe vers une attaque absente du catalogue lors de l'audit initial.
- Toutes les sources d'apprentissage conservées commencent par `9`.
- Les 19 types sont présents, dont Stellaire.
- Les échantillons Pikachu, Dracaufeu, Giratina, Ogerpon et Terapagos ont des données cohérentes de base (types, statistiques et capacités).
- Les formes de combat d'Ogerpon et Terapagos, entre autres, sont représentées.
- Les noms de hooks de comportement sont conservés : 284 attaques, 297 capacités, 162 objets, 22 Pokémon et 34 conditions ont au moins un hook listé.
- Les quatre terrains sont présents : Champ Électrifié, Champ Herbu, Champ Brumeux et Champ Psychique. Ils sont marqués applicables à Gen9, avec leurs comportements à documenter séparément.
- Les 35 conditions sont catégorisées. 33 sont marquées `review-before-gameplay-use` et deux sont explicitement exclues de la référence Gen9 : `dynamax` et `hail`.
- Les 92 entrées de `learnsetInheritance` désignent des formes et une espèce de base existante. Chaque forme héritée possède un learnset dans le JSON, identique au learnset de sa base ; aucun des 911 Pokémon/formes n'est laissé sans learnset après héritage.

## Points restant à spécifier avant l'usage par un futur moteur

### 1. Apprentissage des formes alternatives — correction effectuée

Le générateur utilise désormais le learnset Gen9 de l'espèce de base lorsqu'une forme alternative n'a pas de learnset direct. Le JSON conserve la correspondance dans `learnsetInheritance` et matérialise le learnset hérité dans `learnsets`.

Contrôles effectués après génération :
- 819 learnsets directs et 92 learnsets hérités ;
- 911 entrées couvertes au total ;
- 0 référence vers une forme ou une base absente ;
- 0 différence entre le learnset copié d'une forme et celui de son espèce de base ;
- 0 Pokémon/formes sans learnset après héritage.

Cette règle de repli est maintenant représentée dans les données. Les éventuelles exceptions propres à certaines formes devront néanmoins être vérifiées dans la spécification fonctionnelle avant le codage du moteur.

### 2. Conditions globales — classification ajoutée, validation fonctionnelle restante

Le tableau `conditions` conserve 35 entrées issues de la table globale Showdown. Chaque entrée possède désormais `conditionCategory` et `gen9Applicability`.

Catégories utilisées :
- `major-status` ;
- `weather` ;
- `form-or-ability-state` ;
- `volatile-or-engine-internal`.

33 entrées sont classées `review-before-gameplay-use`. `dynamax` et `hail` sont classées `excluded-from-gen9-reference`. La classification améliore le tri, mais les 33 autres entrées ne doivent pas être activées automatiquement : chacune devra être confrontée aux règles Gen9 et documentée avec ses effets, durées et interactions.

### 3. Terrains — collection ajoutée, comportements à documenter

Le fichier possède maintenant une collection dédiée `terrains` comprenant :
- `electricterrain` — Champ Électrifié ;
- `grassyterrain` — Champ Herbu ;
- `mistyterrain` — Champ Brumeux ;
- `psychicterrain` — Champ Psychique.

Les quatre entrées sont marquées comme applicables à Gen9. Leur durée, déclenchement, effets précis, interactions avec les capacités/attaques/objets et conditions de fin doivent encore être spécifiés séparément avant implémentation.

### 4. Type chart : encodage compact

Les tables `damageTaken` utilisent l'encodage Showdown : 0 neutre, 1 faiblesse, 2 résistance, 3 immunité. Les propriétés neutres peuvent être représentées implicitement et les nombres de clés diffèrent selon le type. Le consommateur doit appliquer la valeur neutre par défaut lorsque la clé est absente, puis convertir les valeurs en multiplicateurs. Le type Stellaire présente ici des valeurs neutres dans cette table ; ses règles particulières d'attaque/défense doivent rester traitées séparément.

### 5. Hooks non exécutables

Le JSON conserve les noms/chemins des callbacks dans `behaviorHooks`, mais ne transporte pas leur code. C'est volontaire : le fichier est une base de données statique, pas un moteur. Les effets et leur ordre d'exécution devront faire l'objet de spécifications dédiées avant toute programmation.

### 6. Dépendances de construction

Pendant `npm ci`, npm a signalé 30 vulnérabilités dans l'arbre de dépendances du paquet de construction Showdown (3 faibles, 9 modérées, 15 élevées et 3 critiques). Ce constat concerne l'environnement de construction et ne démontre pas une vulnérabilité du JSON généré. Il faudra examiner les avis et décider d'une stratégie de mise à jour sans modifier silencieusement le snapshot source épinglé.

## Conclusion

La génération corrigée est réussie. Les learnsets des 92 formes concernées sont maintenant hérités et contrôlés, les quatre terrains disposent d'une collection explicite et les conditions sont catégorisées avec deux exclusions Gen9 explicites. Il reste à documenter les comportements et à valider fonctionnellement les conditions avant de considérer les mécaniques complètes.

**Statut : base générée, correction du générateur validée et audit structurel actualisé ; audit fonctionnel des mécaniques encore incomplet. Aucun moteur de combat n'a été programmé ou testé.**
