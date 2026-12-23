# Analyse fonctionnelle du Craft — Pokémon Z v2.19.0

## Portée

Cette note synthétise les éléments vérifiés dans les données d'événements déjà présentes dans le dépôt et dans le rapport d'audit statique :
- `RAPPORT_AUDIT_CRAFT_EVENTS_POKEMON_Z.json`
- `RAPPORT_AUDIT_CRAFT_EVENTS_POKEMON_Z.md`
- `RAPPORT_AUDIT_CRAFT_SOURCE_POKEMON_Z.json`
- `RAPPORT_AUDIT_CRAFT_SOURCE_POKEMON_Z.md`

L'audit des événements a désérialisé 508 fichiers de cartes et 101 événements communs sans erreur. Il s'agit d'une analyse statique : les événements n'ont pas été exécutés dans le jeu.

## Parcours et systèmes identifiés

### 1. Introduction à l'Alchimie Pokémon — carte 16

Les événements 16, 25 et 26 sont des variantes du même tutoriel d'Olivier. Ils annoncent l'octroi d'une recette d'Alchimie Pokémon pour le **Polvo Explosivo**, puis demandent au joueur d'en fabriquer une unité.

Les commandes de remise d'objets repérées dans ces variantes donnent :
- `POLVOBRILLANTE`
- `BRASACANDENTE`

L'événement 17, nommé `olivier`, vérifie ensuite si le joueur possède encore ces deux ingrédients et les redonne si leur quantité est inférieure à 1. Cela confirme qu'ils sont requis dans cette étape du tutoriel, mais le détail complet de la recette doit être rapproché de la définition de recette dans le rapport source.

### 2. Fabrication de Poké Ball en prison — carte 227 et carte 228

Sur la carte 227 :
- l'événement 1 présente la fabrication d'une Poké Ball ;
- l'événement 3 indique que les ingrédients sont une **Baya Meloc** (Baie Pecha) et un **Guijarro** (caillou/galet) ;
- le texte précise que la baie peut être obtenue auprès d'un prisonnier et que le galet doit être recherché à l'extérieur ;
- l'événement 1 indique que Ferrofaz prend des notes sur la fabrication.

Sur la carte 228 :
- l'événement 25 correspond au poste/pot d'alchimie ;
- il propose de fabriquer la Poké Ball et affiche un message lorsqu'aucun ingrédient n'est disponible.

Les événements de la carte 227 placent également des objets de quête `POLVODEHUESO` et `ECTOPLASMA` dans l'environnement ; ils ne doivent pas être confondus avec les deux ingrédients explicitement nommés dans le dialogue de la recette de Poké Ball.

### 3. Recette de Polvo Explosivo et destruction de rochers — événement commun 58

L'événement commun `TenerGolpeRoca` :
- vérifie la présence d'au moins un `BRASACANDENTE` ;
- vérifie la présence d'au moins un `POLVOBRILLANTE` ;
- propose de créer du `POLVOEXPLOSIVO` ;
- consomme une unité de chacun des deux ingrédients ;
- remet un `POLVOEXPLOSIVO`.

Cela établit une utilisation fonctionnelle du Polvo Explosivo pour casser des rochers. Le tutoriel d'Olivier fournit précisément les deux matériaux requis.

### 4. Llave Mercúrica — événement commun 61

L'événement commun `TenerMercurica` vérifie trois matériaux :
- `POLVODEHUESO`
- `EXTRACTOSOMBRIO`
- `ECTOPLASMA`

Si les trois sont présents, le joueur peut confirmer la fabrication. L'événement consomme une unité de chacun et remet `LLAVEMERCURICA`. Il s'agit d'une fabrication événementielle utilisée pour ouvrir une porte, elle correspond aussi à la recette du menu `LLAVEMERCURICA`, seuil 11.

### 5. Bois et Coupe — événement commun 59

L'événement commun `TenerCorte` vérifie la présence de `MADERA` et en consomme une unité. C'est une utilisation d'un matériau dans une interaction liée à Coupe ; ce n'est pas une recette du menu d'Alchimie à proprement parler.

### 6. Compteur de recettes — carte 24

L'événement 47 de la carte 24 affiche :
`Has obtenido \v[926] recetas de Alquimia Pokémon de 50.`

La variable de jeu 926 est utilisée pour afficher le nombre de recettes obtenues sur 50. La page du tutoriel d'Olivier contient une commande de contrôle de variable qui affecte précisément la valeur 3 à la variable 926 au moment où la recette de Polvo Explosivo est donnée. Les événements communs utilisent ensuite cette même variable pour vérifier les paliers 3, 12 et 13. Comme le menu source utilise `$game_variables[RECETAS_CRAFTEO]` et que les événements utilisent l'ID 926, la correspondance entre `RECETAS_CRAFTEO` et la variable 926 est confirmée par les données.
Les commandes repérées vérifient notamment :
- événement commun 58, Polvo Explosivo : variable 926 au moins égale à 3 ;
- événement commun 59, Hachuela Endeble : variable 926 au moins égale à 12 ;
- événement commun 61, Llave Mercúrica : variable 926 au moins égale à 13 ;
- carte 24, événement 47 : variable 926 au moins égale à 46 pour le jalon « Consigue al menos 46 ».
Le seuil de menu de Hachuela Endeble est 10 et celui de Llave Mercúrica est 11 ; les événements correspondants imposent donc des paliers narratifs supplémentaires (12 et 13).

### 7. Manuel des ingrédients — événement commun 62

L'événement commun `LibroAlquimia` ouvre un manuel pour obtenir des ingrédients alchimiques. Il affiche quatre images nommées `alquimia1`, `alquimia2`, `alquimia3` et `alquimia4`, avec des commandes d'affichage de texte entre les pages. Le contenu graphique existe donc en quatre planches ; leur lecture visuelle détaillée reste à faire.

## Éléments à ne pas confondre

La carte 115 contient des énigmes/recettes culinaires de Zafra utilisant deux baies, avec des effets de soin et des contraintes de couleur. Elles relèvent d'un système de cuisine/concours distinct ; elles ne sont pas automatiquement des recettes du système d'Alchimie Pokémon.

## Progression narrative du compteur 926 — premières correspondances établies

L'audit des pages d'événements a permis de retrouver le fonctionnement concret du compteur :

1. Sur la carte 66, événement 1, la séquence d'introduction (lettre de la professeure Olivier et préparation de la nouvelle partie) affecte la valeur **2** à la variable 926.
2. Sur la carte 16, le tutoriel d'Olivier affecte ensuite la valeur **3** à cette variable au moment où il annonce la recette de Polvo Explosivo et remet `POLVOBRILLANTE` et `BRASACANDENTE`. Trois variantes de cet événement (événements 16, 25 et 26) portent le même bloc de progression ; elles correspondent à des variantes de scène, pas à trois recettes différentes.
3. **47 événements de carte distincts** affichent le message « ¡Has encontrado otra página de Alquimia Pokémon! » puis « Tu catálogo de creación se ha ampliado. » et ajoutent exactement 1 à la variable 926.

Les 47 événements de découverte sont localisés sur les cartes :
`17, 23, 27, 29, 36, 39, 43, 46, 56, 58, 79, 81 (2 événements), 90, 91, 95, 96, 100, 107, 110, 113, 121, 123, 128, 138, 156, 159, 163 (2 événements), 177, 183, 234 (2 événements), 242, 258, 263, 269, 287, 292, 299, 323, 339, 354, 358, 367, 373 et 392`.

Cela établit le mécanisme général : l'introduction initialise le compteur, Olivier donne le premier palier du tutoriel, puis les pages d'Alchimie cachées dans le monde augmentent le compteur une par une. Il reste à associer les 47 événements à leurs noms de lieux lisibles et à vérifier les éventuelles pages ou incréments supplémentaires dans les événements communs, désormais inclus dans l'audit corrigé.

## Règle de disponibilité des 50 recettes

Le script `pbItemCrafter` confirme que chaque recette est ajoutée au menu lorsque `$game_variables[RECETAS_CRAFTEO]` atteint son seuil :
- Poké Ball Casera : seuil 0 ;
- Amuleto Normal : seuil 1 ;
- Amuleto Volador : seuil 2 ;
- Polvo Explosivo : seuil 3 ;
- Super Ball Casera : seuil 4 ;
- Hachuela Endeble : seuil 10 ;\n- Llave Mercúrica : seuil 11.

La liste complète des 50 seuils et de leurs ingrédients est dans `RAPPORT_AUDIT_CRAFT_SOURCE_POKEMON_Z.json`. Cette règle prouve le fonctionnement du verrouillage dans le menu ; l'audit événementiel a déjà relié plusieurs seuils à des événements, mais le rattachement exhaustif des incréments à leurs déclencheurs narratifs reste en cours.

## Ce qui est confirmé et ce qui reste ouvert

### Confirmé
- Le système source contient 50 recettes structurées dans le rapport d'audit des scripts.
- Le joueur reçoit une recette de Polvo Explosivo au cours du tutoriel d'Olivier.
- Les ingrédients `POLVOBRILLANTE` et `BRASACANDENTE` sont fournis pour ce tutoriel.
- L'événement commun 58 consomme ces deux matériaux pour créer du Polvo Explosivo.
- L'événement commun 61 consomme Polvo de Hueso, Extracto Sombrío et Ectoplasma pour remettre une Llave Mercúrica.
- La carte 227 décrit les ingrédients de la Poké Ball comme une Baie Pecha et un galet ; la carte 228 propose la fabrication au poste d'alchimie.
- La variable 926 est affichée comme compteur de recettes obtenues sur 50 et est la variable utilisée par `RECETAS_CRAFTEO` dans les événements analysés.
- Le tutoriel d'Olivier affecte 3 à la variable 926 lorsqu'il donne la recette de Polvo Explosivo.
- Les événements communs vérifient les paliers 3, 12 et 13 pour des fabrications spécifiques.

### À vérifier avant de considérer la progression comme entièrement documentée
- L'identité exacte entre la variable 926 et `RECETAS_CRAFTEO`.
- Toutes les commandes qui incrémentent ou modifient le compteur de recettes.
- Les 50 conditions de déblocage dans leur ordre réel, avec les quêtes, PNJ, objets ou événements correspondants.
- Le contenu complet du manuel `LibroAlquimia`.
- Les effets et usages exacts des 50 objets fabriqués, au-delà des recettes elles-mêmes.

## Prochaine étape technique

Exploiter le rapport enrichi des pages d'événements afin de retrouver les commandes précédant et suivant les dialogues de remise de recette, puis rapprocher ces commandes de toutes les références à `RECETAS_CRAFTEO` dans les scripts. Ne pas déclarer les conditions de déblocage terminées tant que cette correspondance n'est pas établie.
