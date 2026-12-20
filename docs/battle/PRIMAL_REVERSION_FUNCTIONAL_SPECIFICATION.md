# Primo-Résurgence — spécification fonctionnelle de Sunset Arise

Date : 20 décembre 2026  
Projet : Pokémon Sunset Arise  
Statut : mécanique officielle à intégrer au périmètre de conception ; spécification de référence documentée, disponibilité dans le jeu à décider avec le Pokédex et le contenu  
Référence principale : Pokémon Rubis Oméga / Saphir Alpha (Gen VI), avec vérification des retours dans Pokémon Soleil / Lune, Ultra-Soleil / Ultra-Lune et Pokémon Legends: Z-A — Mega Dimension.

## 1. Décision de périmètre

La **Primo-Résurgence** doit être prise en compte dans la conception de Sunset Arise, en complément de la Méga-Évolution. Elle constitue un système de transformation distinct, et non une Méga-Évolution supplémentaire.

Les deux seules espèces officiellement capables de Primo-Résurgence dans les jeux principaux sont :
- **Kyogre → Primo-Kyogre**, avec l'**Orbe Bleu** ;
- **Groudon → Primo-Groudon**, avec l'**Orbe Rouge**.

Cette spécification documente les règles Pokémon de référence. Elle ne confirme pas encore que Kyogre, Groudon ou leurs orbes seront disponibles dans le Pokédex ou l'aventure Sunset Arise.

## 2. Objets requis

- Kyogre doit tenir l'**Orbe Bleu** pour devenir Primo-Kyogre.
- Groudon doit tenir l'**Orbe Rouge** pour devenir Primo-Groudon.
- Les orbes sont des objets tenus ; ils ne sont pas consommés par la transformation.
- Le Pokémon doit tenir l'orbe correspondant. L'orbe ne peut pas déclencher la transformation de l'autre espèce.
- Aucun Méga-Anneau, Méga-Gemme ou autre dispositif de Dresseur n'est requis pour la Primo-Résurgence.
- Dans l'export PokeAPI déjà présent dans le dépôt, l'Orbe Rouge porte l'ID d'objet 467 et l'Orbe Bleu l'ID 468 ; ces identifiants sont des références de données, pas des IDs internes définitifs imposés au moteur.
- Comme pour les Méga-Gemmes dans les règles de combat principales, l'orbe correspondant ne peut pas être retiré par les manipulations ordinaires d'objet pendant le combat.

## 3. Déclenchement et durée

Référence Gen VI (Rubis Oméga / Saphir Alpha) :
- La Primo-Résurgence se déclenche **automatiquement** lorsque Kyogre ou Groudon tenant l'orbe approprié entre en combat.
- Aucun bouton d'activation manuelle n'est requis.
- La transformation intervient après la résolution des pièges d'entrée et avant l'activation des capacités qui modifient la météo.
- La transformation n'est pas limitée à une seule utilisation par Dresseur ou par combat.
- La forme Primo persiste jusqu'à la fin du combat ; un retrait puis un retour sur le terrain ne ramène pas le Pokémon à sa forme normale.
- Un Pokémon Primo mis K.-O. puis réanimé pendant le même combat conserve sa forme Primo selon les règles de référence.

Les adaptations de Pokémon Legends: Z-A peuvent présenter un comportement différent hors combat : dans ce jeu, la forme Primo reste active jusqu'au rappel du Pokémon. Cette règle propre à Z-A ne remplace pas la référence de combat Gen VI pour Sunset Arise.

## 4. Coexistence avec la Méga-Évolution

La Primo-Résurgence est indépendante de la limite d'une Méga-Évolution par Dresseur :
- Un Dresseur peut effectuer une Méga-Évolution et une ou plusieurs Primo-Résurgences au cours du même combat.
- Les Pokémon ayant subi une Primo-Résurgence peuvent coexister dans une équipe avec un Pokémon Méga-Évolué.
- Les Primo-Résurgences ne consomment pas l'utilisation de Méga-Évolution du Dresseur.
- Kyogre et Groudon peuvent chacun subir leur Primo-Résurgence au cours du même combat s'ils sont présents et tiennent leur orbe respectif.

La Primo-Résurgence ne doit donc pas apparaître comme une action concurrente du bouton Méga-Évolution dans l'interface. Elle se déclenche automatiquement à l'entrée du Pokémon.

## 5. Changements de forme et statistiques

Les formes Primo utilisent leurs **statistiques de base exactes**, et non un bonus uniforme ajouté aux statistiques individuelles. Les PV de base ne changent pas ; le total des statistiques de base augmente de 100.

Ordre des statistiques : PV / Attaque / Défense / Attaque Spéciale / Défense Spéciale / Vitesse.

| Pokémon | Forme Primo | Type avant | Type après | Stats de base avant | Stats de base après | Talent après |
|---|---|---|---|---|---|---|
| Kyogre | Primo-Kyogre | Eau | Eau | 100 / 100 / 90 / 150 / 140 / 90 | 100 / 150 / 90 / 180 / 160 / 90 | Mer Primaire |
| Groudon | Primo-Groudon | Sol | Sol / Feu | 100 / 150 / 140 / 100 / 90 / 90 | 100 / 180 / 160 / 150 / 90 / 90 | Terre Finale |

- Le type de Kyogre reste Eau.
- Groudon gagne le type Feu en plus de Sol.
- Le talent de la forme Primo remplace le talent de la forme normale pendant la transformation.
- Les valeurs exactes des formes Primo sont déjà présentes dans la base PokeAPI du dépôt sous `pokemon_forms.csv`, `pokemon_stats.csv`, `pokemon_types.csv` et `pokemon_abilities.csv`.

## 6. Effets météorologiques des talents

**Mer Primaire** (Primo-Kyogre) :
- Installe une pluie torrentielle spéciale.
- Les capacités offensives de type Feu échouent tant que l'effet météorologique spécial est actif, sous réserve des interactions canoniques telles que Air Lock et Ciel Gris.
- Les capacités et talents ordinaires qui tentent de remplacer la météo ne supplantent pas cet effet spécial.

**Terre Finale** (Primo-Groudon) :
- Installe un soleil ardent spécial.
- Les capacités offensives de type Eau échouent tant que l'effet météorologique spécial est actif, sous réserve des interactions canoniques telles que Air Lock et Ciel Gris.
- Les capacités et talents ordinaires qui tentent de remplacer la météo ne supplantent pas cet effet spécial.

Les interactions exactes entre Mer Primaire, Terre Finale et Souffle Delta de Méga-Rayquaza doivent suivre les règles canoniques de priorité des météos extrêmes. Elles seront couvertes dans la matrice météo/capacités lors de l'audit transversal du moteur.

## 7. Animation et présentation

La transformation doit être visuellement identifiable et distincte de la Méga-Évolution :
- animation dédiée de l'Orbe Bleu ou de l'Orbe Rouge ;
- réaction énergétique propre à la Primo-Résurgence ;
- transition vers le sprite ou modèle de Primo-Kyogre / Primo-Groudon ;
- présentation du changement de forme et du talent associé ;
- effets visuels cohérents avec la mer primordiale ou la terre dévastée, si le runtime et la scène de combat les prennent en charge.

Les animations et effets doivent pouvoir être accélérés ou désactivés par les options de présentation sans désactiver la mécanique. Les ressources graphiques et leurs licences devront être vérifiées séparément. Aucun asset n'est importé ou réutilisé par cette spécification.

## 8. Données de contenu à compléter

- Décider si Kyogre et Groudon appartiennent au Pokédex de Sunset Arise.
- Décider si les formes Primo sont disponibles pour le joueur, les adversaires ou les deux.
- Définir l'obtention de l'Orbe Bleu et de l'Orbe Rouge (progression, exploration, quêtes, rencontres spéciales).
- Définir si les orbes peuvent être conservés, transférés ou réattribués hors combat selon les règles ordinaires d'objets tenus.
- Définir les rencontres qui autorisent ou interdisent la Primo-Résurgence.
- Définir les animations, sprites, effets sonores et licences.
- Vérifier les interactions de Mer Primaire et Terre Finale avec toutes les capacités, talents, météos et le Souffle Delta de Méga-Rayquaza.

## 8.1 Compatibilité avec les autres transformations

La coexistence avec la Méga-Évolution, le cas de Méga-Rayquaza et des trois météos spéciales, ainsi que les changements de forme ordinaires sont détaillés dans `FORME_TRANSFORMATION_COMPATIBILITY_MATRIX.md`. La Primo-Résurgence reste indépendante de la limite d'une Méga-Évolution par Dresseur.

## 9. Sources

- Bulbapedia — Primo-Résurgence, objets requis, déclenchement, formes, statistiques et différences entre jeux : https://bulbapedia.bulbagarden.net/wiki/Primal_Reversion
- Serebii — Primo-Pokémon dans Rubis Oméga / Saphir Alpha, activation automatique et coexistence avec la Méga-Évolution : https://www.serebii.net/omegarubyalphasapphire/primal.shtml
- Bulbapedia — Orbe Rouge et Orbe Bleu : https://bulbapedia.bulbagarden.net/wiki/Red_and_Blue_Orb
- Bulbapedia — Mer Primaire : https://bulbapedia.bulbagarden.net/wiki/Primordial_Sea
- Bulbapedia — Terre Finale : https://bulbapedia.bulbagarden.net/wiki/Desolate_Land
- Pokémon.com — présentation officielle de Rubis Oméga / Saphir Alpha et de la Primo-Résurgence : https://www.pokemon.com/omegaalpha
- Pokémon Legends: Z-A — DLC Mega Dimension : https://legends.pokemon.com/en-us/dlc

Cette spécification décrit le comportement de référence et les besoins de contenu. Elle ne constitue pas une implémentation du moteur ni une validation des ressources graphiques.
