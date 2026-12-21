# Récolte et ressources — spécification fonctionnelle de conception

**Projet :** Pokémon Sunset Arise  
**Statut :** direction de conception approuvée par le propriétaire le 21 décembre 2026 ; catalogue détaillé proposé, à raccorder au scénario et au Pokédex régional.  
**Périmètre :** ressources récoltables, matériaux obtenus sur l'environnement ou auprès des Pokémon, usages et fabrication.  
**Non-périmètre :** implémentation moteur, emplacements définitifs, taux de drop, prix, quantités de recettes et équilibrage final.

## 1. Décision de conception

La référence Pokémon Z est utilisée principalement pour enrichir la variété des matériaux et des objets fabriquables, pas pour reproduire aveuglément toutes ses recettes ou tous ses effets.

La priorité est de proposer :
- un nombre conséquent de ressources différentes que le joueur peut récolter, trouver, récupérer ou obtenir comme récompenses ;
- une utilité identifiable pour presque chaque ressource ;
- plusieurs débouchés pour les ressources courantes, afin d'éviter les objets sans intérêt ;
- des ressources rares utilisées pour les objets avancés, les charmes et les améliorations ;
- une boucle de récolte compatible avec un jeu 2D en vue de dessus.

Les recettes exactes de Pokémon Z ne sont pas considérées comme connues lorsqu'elles ne sont pas documentées par une source vérifiable. Les recettes et quantités de Légendes Pokémon : Arceus peuvent servir de référence documentée pour certains principes de fabrication, mais ne sont pas automatiquement copiées dans Sunset Arise.

## 2. Compatibilité avec la présentation 2D

Les récoltes et objets doivent fonctionner dans une exploration 2D en vue de dessus, avec des interactions lisibles sur une carte.

Sont adaptés :
- ramasser une plante, une pierre, un minerai, un fruit ou un objet posé ;
- inspecter un arbre, un rocher, un point d'eau ou un élément du décor ;
- récupérer un matériau après une interaction ou une activité de jeu ;
- obtenir des matériaux comme récompenses de quête, de combat ou de Pokémon ;
- utiliser un objet avec une icône, une animation courte, un effet d'état ou une modification de données.

Ne pas reprendre tels quels les effets dont l'intérêt repose sur une simulation spatiale ou une mise en scène 3D qui n'existe pas dans le jeu. Les fumigènes de Pokémon Z sont donc exclus du catalogue de base. Une fonction équivalente ne serait envisageable que si elle possède un effet 2D utile et distinct, après décision séparée.

## 3. Sources de ressources

Chaque ressource devra déclarer une ou plusieurs sources possibles, sans imposer que toutes soient présentes dans chaque zone :

1. **Récolte environnementale :** plantes, baies, fleurs, champignons, bois, fibres, pierres, minerais, cristaux et éléments naturels.
2. **Milieux aquatiques :** algues, coquillages, perles, dépôts minéraux et ingrédients de rive ou de pêche si cette activité existe dans le contenu.
3. **Récompenses de Pokémon :** matériaux organiques ou élémentaires obtenus après une rencontre, une capture, une quête ou une interaction explicitement définie. Les ressources ne sont pas automatiquement lâchées par toutes les espèces.
4. **Objets cachés et fouilles :** ressources découvertes en inspectant des points prévus par les cartes.
5. **Quêtes, événements et marchands :** ressources particulières, rares ou impossibles à récolter librement.
6. **Transformation :** matériaux bruts pouvant être préparés ou combinés pour produire un ingrédient intermédiaire.

La disponibilité réelle dépendra des zones, des espèces et des événements du scénario. Aucun emplacement ou Pokémon donneur n'est fixé ici.

## 4. Catalogue initial de ressources candidates

Les noms ci-dessous constituent un catalogue de conception. Les matériaux signalés comme « référence Z » sont rapportés dans les guides consultés ; les autres sont des propositions de contenu pour Sunset Arise. Aucun n'est encore associé à un emplacement de carte définitif.

### 4.1 Végétaux et ingrédients naturels

| Ressource | Statut de référence | Usages prévus |
|---|---|---|
| Noigrume | Référence Pokémon / Arceus | Base des Poké Balls et variantes. |
| Baie Oran | Référence Pokémon / Arceus | Potions et nourriture simple. |
| Poireau médicinal | Référence Arceus | Soins et préparations médicinales. |
| Vivichoke | Référence Arceus | Rappels et préparations de soin avancées. |
| Champignon élastique | Référence Arceus | Appâts, nourriture et préparations de récupération. |
| Fougère Caster | Référence Arceus | Préparations de terrain et appâts. |
| Racine Sootfoot | Référence Arceus | Préparations de terrain et ingrédients de soin. |
| Bois | Référence Z | Supports, manches, composants de fabrication et appâts. |
| Fibre végétale | Proposition Sunset Arise | Cordages, filets, supports et objets de capture. |
| Fibre élastique | Référence Z | Cordages souples, composants de capture et objets nécessitant une matière extensible. |
| Fleur médicinale | Proposition Sunset Arise | Potions, baumes et remèdes d'altérations. |
| Herbe aromatique | Proposition Sunset Arise | Appâts, nourriture et préparations attractives. |
| Racine énergisante | Proposition Sunset Arise | Soins, restauration et objets d'amélioration. |
| Sucre féerique | Référence Z | Nourriture, appâts spéciaux et charmes de type Fée. |
| Rosée du matin | Référence Z | Soins, préparations de purification et charmes. |
| Fruit acidulé | Proposition Sunset Arise | Appâts ciblés et préparations de capture. |

### 4.2 Roches, minerais et matériaux minéraux

| Ressource | Statut de référence | Usages prévus |
|---|---|---|
| Galet | Référence Arceus | Fabrication de Poké Balls. |
| Pépite de fer | Référence Arceus | Balls avancées, outils et composants métalliques. |
| Copeaux de fer | Référence Z | Balls, composants d'amélioration et pièces métalliques. |
| Gravier sec | Référence Z | Balls, préparations minérales et appâts terrestres. |
| Minerai étrange | Référence Z | Objets rares, charmes et composants d'évolution. |
| Poudre minérale | Proposition Sunset Arise | Balls, remèdes et préparations de charmes. |
| Cristal élémentaire | Proposition Sunset Arise | Charmes de type et améliorations spécialisées. |
| Éclat évolutif | Proposition Sunset Arise | Fabrication ou restauration d'objets d'évolution, sous réserve d'équilibrage. |
| Pierre polie | Proposition Sunset Arise | Supports de charmes et composants d'objets avancés. |

### 4.3 Ressources aquatiques et fluides

| Ressource | Statut de référence | Usages prévus |
|---|---|---|
| Eau vitale | Référence Z | Potions, remèdes et préparations de soin. |
| Fluide onirique | Référence Z | Objets rares, charmes et préparations spéciales. |
| Perle d'eau douce | Proposition Sunset Arise | Charmes Eau, soins avancés et objets précieux. |
| Algue médicinale | Proposition Sunset Arise | Potions, baumes et appâts aquatiques. |
| Sel cristallisé | Proposition Sunset Arise | Conservations, préparations et nourriture. |
| Écaille nacrée | Proposition Sunset Arise | Charmes Eau/Glace et objets avancés. |

### 4.4 Matériaux organiques et ressources obtenues auprès des Pokémon

| Ressource | Statut de référence | Usages prévus |
|---|---|---|
| Belle fourrure | Référence Z | Tissus, appâts et composants de fabrication. |
| Poudre d'os | Référence Z | Objets avancés, préparations et composants rares. |
| Pokétoxine | Référence Z | Remèdes contre le poison, objets de type Poison et composants spécialisés. |
| Braise | Référence Z | Charmes Feu, préparations thermiques et objets spécialisés. |
| Écaille résistante | Proposition Sunset Arise | Améliorations défensives et charmes. |
| Poudre scintillante | Proposition Sunset Arise | Charmes, appâts rares et préparations spéciales. |
| Plume légère | Proposition Sunset Arise | Charmes Vol, appâts et composants légers. |
| Glande électrique | Proposition Sunset Arise | Charmes Électrik et objets de restauration spécialisés. |
| Carapace solide | Proposition Sunset Arise | Composants défensifs, supports et objets avancés. |
| Fragment spectral | Proposition Sunset Arise | Charmes Spectre et préparations rares. |

Les ressources issues des Pokémon devront être cohérentes avec leur anatomie, leur type ou leur comportement. Elles ne doivent pas encourager une collecte répétitive incohérente : les méthodes d'obtention, les quantités et les fréquences seront équilibrées et documentées.

## 5. Débouchés : donner une fonction aux ressources

Les ressources doivent alimenter plusieurs familles d'objets. Une même ressource peut avoir plusieurs usages, mais chaque usage devra être justifié et équilibré.

| Famille d'objets | Débouchés de ressources |
|---|---|
| Poké Balls et variantes | Noigrumes, bois, fibres, minerais, copeaux de fer, galets et matériaux spécialisés. |
| Soins | Baies, plantes médicinales, racines, eau vitale, algues et ingrédients rares. |
| Rappels et soins avancés | Ingrédients médicinaux rares, vivichokes et fluides spéciaux. |
| Objets d'évolution | Éclats évolutifs, minerais étranges, cristaux et ressources associées à l'environnement ou au type. |
| Charmes | Composants naturels et Pokémon liés au type du charme ; les 18 types peuvent avoir des familles de composants distinctes. |
| Améliorations de statistiques | Matériaux spécialisés, ressources rares et composants issus de Pokémon ; les objets obtenus doivent respecter l'équilibrage des statistiques/EV. |
| Améliorations de PP | Ingrédients rares et composants spécifiques, sans rendre les objets de PP illimités ou trop faciles à obtenir. |
| Nourriture et appâts | Baies, champignons, fruits, herbes aromatiques, algues et ingrédients liés aux préférences des Pokémon. |
| Objets de quête et collection | Minerais étranges, fragments spectraux, perles et matériaux rares, uniquement si le scénario leur donne un rôle. |

Les catégories capture, charmes, évolution, soins et améliorations sont prioritaires, conformément au périmètre retenu après l'étude de Pokémon Z. La nourriture et les appâts peuvent également servir de débouché secondaire aux ressources naturelles.

## 6. Règles de conception pour éviter les ressources inutiles

1. Toute ressource intégrée au catalogue final doit avoir au moins un usage documenté : fabrication, amélioration, quête, commerce, nourriture/appât ou collection.
2. Les ressources courantes doivent avoir plusieurs débouchés lorsque cela est pertinent.
3. Les ressources rares doivent avoir une valeur claire et ne pas être consommées dans des recettes triviales.
4. Une ressource ne doit pas être ajoutée uniquement pour gonfler artificiellement le nombre d'objets.
5. Les ressources partageant une fonction doivent rester distinctes si leur provenance, rareté ou usage crée une décision intéressante pour le joueur.
6. Les objets de progression majeurs ne doivent pas devenir farmables sans limite si cela contourne les récompenses de scénario.
7. Les ressources obtenues sur les Pokémon doivent être définies par espèce ou groupe cohérent, pas distribuées aléatoirement sans logique.
8. Les matériaux doivent être visibles et identifiables dans le sac, avec une description indiquant au minimum leur famille et leurs usages connus.

## 7. Boucle de récolte et de fabrication — comportement fonctionnel cible

La boucle cible est :

1. le joueur repère une ressource ou un point de récolte dans une zone ;
2. il interagit avec ce point et reçoit une ressource selon les règles de contenu ;
3. la ressource rejoint une catégorie dédiée de l'inventaire ;
4. le joueur consulte les usages connus et les objets qu'il peut fabriquer ;
5. il fabrique l'objet si la recette est connue et si les ingrédients requis sont disponibles ;
6. les ingrédients sont consommés et l'objet final est ajouté à l'inventaire ;
7. les ressources rares peuvent aussi être conservées pour une quête, un charme ou une amélioration future.

La fabrication peut être proposée depuis des établis/ateliers et, si le design le confirme, depuis un kit portable. Le lieu exact et les restrictions ne sont pas encore arbitrés. Aucun temps réel de fabrication ni aucune animation 3D n'est requis.

## 8. Données à compléter lorsque le scénario et le Pokédex régional seront disponibles

Pour chaque ressource retenue, le catalogue final devra préciser :

- identifiant stable et nom affiché ;
- description et icône ;
- famille et rareté ;
- source d'obtention (zone, type de point de récolte, espèce ou quête) ;
- conditions éventuelles (heure, météo, progression, capacité) ;
- quantité obtenue et fréquence ;
- usages et recettes qui la consomment ;
- possibilité de vente/achat et valeur, si autorisée ;
- règles de stockage et d'empilement ;
- provenance de la décision et statut (confirmé, proposé, à arbitrer).

Les ressources proposées dans ce document ne doivent pas être attribuées à une espèce, une zone ou une quête avant l'extraction des données du propriétaire.

## 9. Références et limites de vérification

- Pokémon Z : les guides consultés recensent des familles de matériaux telles que Braise, Pokétoxine, Copeaux de fer, Fluide onirique, Poudre d'os, Belle fourrure, Fibre élastique, Eau vitale, Sucre féerique, Bois, Gravier sec, Rosée du matin et Minerai étrange. Les guides publics consultés ne documentent pas de façon fiable l'ensemble des ingrédients et quantités de chaque recette.
- Légendes Pokémon : Arceus : référence documentée pour la récolte, les établis/ateliers, le kit de fabrication et plusieurs recettes exactes (par exemple Poké Ball, Super Ball, Potion et Rappel). Ces recettes servent de comparaison, pas de règles automatiquement transposées.
- Les fumigènes et effets fondés sur une mise en scène 3D ne font pas partie du catalogue de base de Sunset Arise.

**Règle de traçabilité :** toute recette exacte intégrée au jeu devra être sourcée ou explicitement créée et validée pour Sunset Arise. Aucune quantité d'ingrédient n'est inventée dans cette spécification.
