# Pokémon Re:Union DX — fonctionnalités particulières repérées

Date : 22 décembre 2026  
Source : inventaire statique de l'archive Re:Union DX et noms des modules/données.  
Statut : catalogue de découverte, aucune de ces fonctions n'est automatiquement adoptée dans Sunset Arise.

Ce document liste les systèmes qui sortent du socle habituel d'un jeu Pokémon ou qui sont développés avec une profondeur particulière dans Re:Union DX. Les noms proviennent des fichiers et modules source ; ils signalent des fonctionnalités à étudier, pas une validation de leur fonctionnement exact.

## 1. Pokémon et progression

| Fonction | Ce que le nom des modules indique | Intérêt possible pour Sunset Arise |
|---|---|---|
| Pokémon Obscurs | Données et modules Shadow Pokémon, purification, chambre de purification | Variante de capture/progression avec état particulier |
| Pokémon errants | Système de roaming Pokémon | Rencontres mobiles sur plusieurs zones |
| Donjons aléatoires | Génération et paramètres de donjons | Exploration rejouable et événements dynamiques |
| Pension / élevage | Système Day Care | Reproduction et progression d'équipe |
| Plantes à baies | Croissance, entretien et récolte | Ressource d'exploration et artisanat |
| Méga-Évolution | Données, objets et gestion de Méga-Évolution | Combat stratégique et formes alternatives |

## 2. Modes de combat et défis

| Fonction | Particularité repérée | Intérêt possible |
|---|---|---|
| Battle Frontier | Génération de défis, sélection des adversaires, règles et clauses | Mode compétitif d'endgame |
| Battle Palace | Mode alternatif de combat | Règles différentes du combat standard |
| Battle Arena | Mode alternatif avec règles propres | Défi à conditions spécifiques |
| Safari | Type de combat et règles dédiées | Capture/exploration différente |
| Concours Insecte | Mode événement/compétition | Activité chronométrée ou de classement |
| Tournois à listes légales/illégales | Jeux de données de restrictions | Compétitions avec équipes autorisées et interdites |

## 3. Mini-jeux et activités annexes

- Duel.
- Triple Triad.
- Voltorb Flip.
- Machine à sous.
- Loterie.
- Minage.
- Puzzles de tuiles.

Ces systèmes peuvent apporter des activités de ville et des récompenses secondaires sans être intégrés au cœur du moteur de combat.

## 4. Services et interactions de monde

- Pokégear / téléphone et appels.
- Cartes régionales et connexions entre cartes.
- Données de métadonnées de zones et rencontres.
- Systèmes de météo et effets d'environnement.
- Gestion des baies et de la pension.
- Stockage Pokémon, stockage d'objets et services de boutique.

## 5. Combat : contenu et outillage

- Catalogue d'objets de combat et effets d'objets.
- Effets de talents et effets d'objets séparés.
- Animations de combat EBDX.
- Association des capacités à des animations via `move2anim.dat`.
- Données d'espèces et métriques de positionnement via `species.dat` et `species_metrics.dat`.
- Animations de capture/Poké Balls et effets de lancement.
- Transitions de combat, effets de statut, arrière-plans et effets d'évolution.
- Méga-Évolution et ressources graphiques associées.

## 6. Fichiers source à exploiter pour le catalogue de combat

| Fichier source | Extraction visée |
|---|---|
| `Data/items.dat` | Identifiants, noms, descriptions, prix, catégories, effets et paramètres des objets |
| `Data/moves.dat` | Capacités, descriptions, types, puissance, précision, PP, priorité et effets |
| `Data/abilities.dat` | Talents, descriptions et effets |
| `Data/species.dat` | Espèces, formes, statistiques, types, talents, évolutions et apprentissages |
| `Data/species_metrics.dat` | Positionnement/échelle des sprites de combat |
| `Data/move2anim.dat` | Liens capacité-animation |
| `Data/pokemon.ebdx` | Données Pokémon propres à l'extension EBDX |
| `Data/animationmap.ebdx` | Correspondances d'animations |
| `Data/types.dat` | Types et paramètres associés |
| `Data/messages_french.dat_game.dat` | Textes et descriptions en français |
| `Data/messages_english.dat_game.dat` | Textes et descriptions en anglais |

Les données doivent être conservées dans leur format d'origine avant toute conversion. Les descriptions et effets seront extraits à partir des octets réels, jamais reconstitués depuis les noms de fichiers.

## 7. Décision de conception

Ce catalogue sert à informer le propriétaire et à choisir ultérieurement les fonctionnalités originales à intégrer. Les systèmes de combat fondamentaux (objets, capacités, talents, effets, espèces/formes, sprites et animations) sont des sources prioritaires de données. Les mini-jeux et modes alternatifs sont des propositions séparées, pas des exigences immédiates.

Les scripts Ruby/RGSS peuvent être consultés en lecture statique pour comprendre une mécanique, mais ne sont ni exécutés ni copiés dans le moteur de Sunset Arise.
