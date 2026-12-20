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
- Commit contenant la sortie : `f298888e8a26c44f796737ec021a981a48f46809`
- Taille vérifiée : 4 410 317 octets.
- Workflow GitHub Actions : run `50630732209`, conclusion `success`.

Le workflow a effectivement cloné la révision source épinglée, exécuté `npm ci`, `npm run build-npm`, le générateur, le contrôle JSON, puis commité le résultat.

## Volumes observés

| Ensemble | Entrées |
|---|---:|
| Pokémon et formes | 911 |
| Attaques | 685 |
| Capacités | 310 |
| Objets | 249 |
| Types | 19 |
| Conditions | 35 |
| Natures | 25 |
| Espèces/formes avec apprentissages Gen9 directs | 819 |
| Entrées d'apprentissage Gen9 | 44 965 |

Les 911 entrées Pokémon se répartissent par génération d'origine : Gen1 99, Gen2 82, Gen3 90, Gen4 110, Gen5 97, Gen6 69, Gen7 95, Gen8 123 et Gen9 146. Le tableau comprend 178 formes alternatives.

## Contrôles réussis

- Le JSON se parse correctement et son `schemaVersion` vaut 1.
- Les volumes réels correspondent aux compteurs intégrés au fichier.
- Aucun Pokémon ne dépasse le numéro National Dex 1025 et aucun numéro Pokémon nul/négatif n'a été trouvé.
- Aucune entrée Pokémon conservée n'est marquée non standard.
- Aucune attaque conservée n'a une génération supérieure à 9.
- Les 911 entrées Pokémon possèdent les six statistiques numériques `hp`, `atk`, `def`, `spa`, `spd` et `spe`.
- Les 685 attaques possèdent les champs essentiels vérifiés : type, catégorie, puissance numérique, précision exploitable (nombre ou `true`) et PP numérique.
- Aucune référence d'attaque dans les learnsets ne pointe vers une attaque absente du catalogue.
- Toutes les sources d'apprentissage conservées commencent par `9`.
- Les 19 types sont présents, dont Stellaire.
- Les échantillons Pikachu, Dracaufeu, Giratina, Ogerpon et Terapagos ont des données cohérentes de base (types, statistiques et capacités).
- Les formes de combat d'Ogerpon et Terapagos, entre autres, sont représentées.
- Les noms de hooks de comportement sont conservés : 284 attaques, 297 capacités, 162 objets, 22 Pokémon et 34 conditions ont au moins un hook listé.

## Points à corriger ou à clarifier avant de considérer la base complète

### 1. Apprentissage des formes alternatives

92 entrées n'ont pas de learnset direct. Le contrôle complémentaire montre que ces 92 entrées sont des formes alternatives : aucune espèce de base n'est dépourvue de learnset direct.

Le consommateur devra donc résoudre l'apprentissage d'une forme en utilisant le learnset de son espèce de base lorsque la forme n'a pas d'entrée dédiée. Cette règle de repli n'est pas encore matérialisée dans le JSON et doit être spécifiée avant son utilisation par le futur moteur.

### 2. Conditions globales non strictement propres à Écarlate/Violet

Le tableau `conditions` contient 35 entrées issues de la table globale Showdown. Il inclut notamment `dynamax` et `hail`, qui ne doivent pas être interprétés comme des mécaniques actives de Pokémon Écarlate/Violet.

Cette table contient aussi des états internes de simulation (verrouillage d'attaque, recharge, piégeage, etc.), pas uniquement des statuts ou effets destinés à l'interface du jeu. Il faudra classifier ces conditions par applicabilité Gen9 et par catégorie fonctionnelle, plutôt que d'importer les 35 comme une liste uniforme de statuts.

### 3. Terrains absents comme ensemble explicite

Le fichier ne possède pas de collection dédiée aux terrains (Champ Électrifié, Champ Herbu, Champ Brumeux, Champ Psychique). Les terrains ne figurent pas comme entrées nommées dans la table `Conditions` extraite par le générateur.

Leurs effets devront être documentés séparément et ajoutés à une structure dédiée ou à une documentation fonctionnelle avant l'implémentation du combat.

### 4. Type chart : encodage compact

Les tables `damageTaken` utilisent l'encodage Showdown : 0 neutre, 1 faiblesse, 2 résistance, 3 immunité. Les propriétés neutres peuvent être représentées implicitement et les nombres de clés diffèrent selon le type. Le consommateur doit appliquer la valeur neutre par défaut lorsque la clé est absente, puis convertir les valeurs en multiplicateurs. Le type Stellaire présente ici des valeurs neutres dans cette table ; ses règles particulières d'attaque/défense doivent rester traitées séparément.

### 5. Hooks non exécutables

Le JSON conserve les noms/chemins des callbacks dans `behaviorHooks`, mais ne transporte pas leur code. C'est volontaire : le fichier est une base de données statique, pas un moteur. Les effets et leur ordre d'exécution devront faire l'objet de spécifications dédiées avant toute programmation.

### 6. Dépendances de construction

Pendant `npm ci`, npm a signalé 30 vulnérabilités dans l'arbre de dépendances du paquet de construction Showdown (3 faibles, 9 modérées, 15 élevées et 3 critiques). Ce constat concerne l'environnement de construction et ne démontre pas une vulnérabilité du JSON généré. Il faudra examiner les avis et décider d'une stratégie de mise à jour sans modifier silencieusement le snapshot source épinglé.

## Conclusion

La génération et les contrôles structurels principaux sont réussis. Le fichier est une base de référence utile et cohérente pour les catalogues Gen9, mais il n'est pas encore exhaustif sur les mécaniques : repli des learnsets de formes, classification des conditions, terrains et règles Stellaire restent à spécifier.

**Statut : base générée et audit structurel effectué ; audit fonctionnel des mécaniques encore incomplet. Aucun moteur de combat n'a été programmé ou testé.**
