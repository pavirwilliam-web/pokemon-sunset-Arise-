# B5 — Intelligence artificielle des adversaires

**Projet :** Pokémon Sunset Arise  
**Référence fonctionnelle :** Gen 9 / Pokémon Écarlate et Violet  
**Référence historique et technique :** Pokémon Noir 2 / Blanc 2  
**Statut :** règles générales documentées ; profils précis et paramètres de contenu à compléter  
**Périmètre :** décisions prises par les Pokémon adverses et les dresseurs pendant les combats d'aventure.

---

## 1. Principes directeurs

1. En l'absence d'une règle personnalisée, l'IA suit le comportement d'aventure des jeux Pokémon de référence.
2. L'IA doit choisir uniquement des actions réellement disponibles : attaque avec PP, changement légal, objet autorisé et disponible, ou autre action permise par la rencontre.
3. L'IA ne reçoit aucun avantage artificiel : pas de PP supplémentaires, d'objets illimités, de statistiques modifiées sans règle de rencontre, ni d'informations auxquelles l'adversaire ne devrait pas avoir accès.
4. Les décisions sont prises à partir de l'état réel du combat et des informations connues par l'adversaire. Les calculs tactiques ne doivent jamais contourner les règles normales de précision, de dégâts, d'immunité ou de résolution.
5. Le niveau tactique varie selon le dresseur et la rencontre. Tous les adversaires ne doivent pas utiliser systématiquement la meilleure décision possible.
6. Les profils d'IA sont des paramètres de données de rencontre, séparés des données intrinsèques des Pokémon et de leurs attaques.
7. Les combats simples restent le format normal. Les décisions propres aux combats doubles ne s'activent que pour les rencontres déclarées doubles dans B1.

## 2. Références et portée de leur utilisation

### 2.1 Noir 2 / Blanc 2

La décompilation documentée de Noir 2 / Blanc 2 confirme que :
- les scripts d'IA des dresseurs sont stockés séparément et exécutés selon les indicateurs attribués au dresseur ;
- plusieurs scripts peuvent être associés à un même dresseur ;
- les scripts évaluent notamment l'efficacité des attaques et certaines situations de combat ;
- les données d'un dresseur distinguent son équipe, ses objets utilisables et ses indicateurs d'IA.

Cette organisation constitue une référence technique historique utile : les comportements peuvent être composés et configurés d'un dresseur à l'autre, plutôt que codés dans une règle unique et rigide.

Elle ne signifie pas que chaque détail interne de l'IA DS doit être reproduit à l'identique. La référence fonctionnelle de combat retenue pour Sunset Arise reste Gen 9, sous réserve des règles personnalisées déjà approuvées.

### 2.2 Référence Gen 9

Les décisions tactiques doivent utiliser les règles de combat Gen 9 déjà documentées dans les autres spécifications : types, dégâts, précision, priorités, statuts, capacités, objets tenus, terrains, météo, protections, changements et formats.

Les données et scripts de simulation de Pokémon Showdown peuvent aider à vérifier les règles de combat utilisées par l'évaluation, mais son IA compétitive ou ses formats de tournoi ne constituent pas automatiquement l'IA d'aventure de Sunset Arise.

## 3. Choix des attaques par un Pokémon contrôlé par l'IA

À chaque décision, l'IA examine les attaques disponibles du Pokémon actif.

### 3.1 Vérifications obligatoires

Une attaque ne peut pas être choisie si elle est indisponible selon les règles normales du combat, notamment :
- aucun PP restant ;
- attaque désactivée, bloquée ou rendue inutilisable par un effet ;
- condition d'utilisation non satisfaite ;
- cible ou format incompatible ;
- impossibilité d'agir causée par un statut ou un effet en cours.

Les règles normales du moteur restent responsables de l'exécution finale. Une décision de l'IA ne peut pas forcer une attaque qui échouerait aux contrôles du moteur.

### 3.2 Évaluation tactique

Selon le profil d'IA attribué au dresseur ou à la rencontre, l'évaluation peut tenir compte de :
- dégâts estimés et possibilité de mettre K.-O. une cible ;
- efficacité des types et immunités connues ;
- précision et risque d'échec ;
- priorité et ordre probable des actions ;
- effets secondaires, statuts et conditions déjà présents ;
- possibilité de soigner, protéger, gêner ou renforcer un Pokémon ;
- rangs de statistiques, PV restants et effets de terrain ;
- météo, terrains, protections et capacités ;
- synergies entre les Pokémon alliés, particulièrement en combat double ;
- risques d'une attaque à contrepartie ou d'un effet défavorable.

Une attaque super efficace n'est donc pas automatiquement choisie dans toutes les circonstances : l'IA doit aussi tenir compte de sa puissance réelle, de sa précision, de ses effets et de la situation du combat.

### 3.3 Variété et égalité de scores

L'IA ne doit pas être obligée de choisir toujours la même attaque lorsque plusieurs options sont équivalentes. Une part de hasard peut départager des décisions de valeur comparable, selon le profil attribué.

Les poids numériques, seuils et probabilités de départage ne sont pas fixés dans cette spécification. Ils devront être définis et testés lors de la conception technique, sans modifier les règles normales des attaques.

## 4. Comportement des Pokémon sauvages

- Un Pokémon sauvage utilise uniquement les attaques qu'il connaît et qui sont utilisables dans son état actuel.
- Son comportement de base reste plus simple que celui d'un dresseur tactique ; il n'est pas nécessaire de lui attribuer systématiquement une stratégie d'équipe élaborée.
- Une rencontre sauvage spéciale peut déclarer un comportement plus tactique si le contenu le justifie.
- Le Pokémon sauvage ne reçoit aucun objet de sac ou ressource de dresseur non déclarée dans la rencontre.
- Les décisions de fuite éventuelle d'un Pokémon sauvage doivent respecter les règles de rencontre et les conditions du combat. Elles ne remplacent pas les règles de fuite du joueur déjà documentées dans B2.
- La capture et les réactions à une tentative de capture relèvent des règles B6, pas de l'IA de choix des attaques.

La méthode exacte de sélection des attaques sauvages (choix aléatoire parmi les attaques utilisables ou évaluation plus poussée selon la rencontre) reste un paramètre technique à arrêter à partir du comportement de référence retenu. Aucune probabilité artificielle n'est fixée ici.

## 5. Changement de Pokémon par un dresseur

L'IA d'un dresseur peut décider de remplacer son Pokémon actif lorsque les règles du combat autorisent un changement.

L'évaluation peut notamment tenir compte :
- du risque de K.-O. du Pokémon actif ;
- des attaques et types actuellement opposés ;
- des résistances et immunités disponibles dans l'équipe ;
- des attaques utilisables par les Pokémon de réserve ;
- des statuts, rangs de statistiques et effets persistants ;
- des dangers d'entrée et des effets déclenchés lors d'un changement ;
- de la stratégie déclarée pour cette rencontre.

Contraintes :
- un Pokémon K.-O. ne peut pas être envoyé ;
- un Pokémon déjà actif ne peut pas être sélectionné comme remplaçant ;
- un changement interdit par un effet ou une règle de rencontre ne peut pas être effectué ;
- l'IA ne doit pas changer de Pokémon à répétition sans raison tactique ;
- les règles de remplacement après K.-O. restent celles du moteur de combat et du document dédié.

En combat double, l'évaluation doit tenir compte des deux emplacements actifs, des partenaires et des attaques qui ciblent plusieurs positions. Les changements ne doivent pas contourner les règles de remplacement du format.

Les seuils exacts de changement et la fréquence à laquelle un profil donné envisage cette action ne sont pas fixés ici.

## 6. Objets utilisés par les dresseurs

Un dresseur peut utiliser les objets de combat que les données de sa rencontre l'autorisent à posséder.

- Les objets disponibles sont déclarés dans les données du dresseur ; l'IA ne peut pas en inventer.
- Les objets sont en quantité finie et leur stock diminue selon les règles normales.
- L'IA choisit une cible valide dans son équipe en respectant les effets et restrictions de l'objet.
- L'utilisation d'un objet suit les règles d'action de B3 : elle remplace l'action d'attaque du tour concerné et ses effets sont résolus selon l'ordre normal du combat.
- L'IA ne doit pas utiliser un objet sans effet utile, sauf comportement explicitement prévu par une rencontre.
- Les objets de soin, de restauration et de renforcement sont évalués selon l'état réel de l'équipe et les règles de l'objet.
- Les restrictions particulières des rencontres priment sur les possibilités générales.

Les dominants, boss et gardiens de temple conservent leurs restrictions personnalisées déjà documentées : le joueur ne peut pas utiliser d'objets de soin contre ces adversaires. Cette règle ne crée pas automatiquement un stock d'objets de soin ou un pouvoir spécial pour l'adversaire.

Le nombre d'objets et leur liste sont définis dans les données de chaque dresseur ou rencontre. Les valeurs précises et les seuils de déclenchement de leur utilisation restent à compléter.

## 7. Comportement en combat double

Lorsqu'une rencontre déclare explicitement un combat double :
- chaque Pokémon contrôlé par l'IA choisit une action compatible avec son emplacement ;
- l'évaluation prend en compte les deux alliés, leurs cibles et les effets de zone ;
- l'IA évite les actions qui toucheraient inutilement son partenaire, sauf si une mécanique ou une stratégie de rencontre le prévoit ;
- elle peut favoriser les synergies normales entre attaques, capacités, objets et effets de terrain ;
- les protections, redirections et priorités suivent les règles Gen 9 déjà spécifiées.

Aucune règle de combat double ne s'applique aux rencontres simples.

## 8. Profils d'IA et différences entre adversaires

Le niveau tactique est défini par les données de rencontre. L'architecture doit permettre de combiner des comportements, par exemple :
- éviter les attaques manifestement inutiles ;
- privilégier une occasion claire de mettre K.-O. ;
- évaluer les effets de statut et les changements de statistiques ;
- utiliser les changements de Pokémon de façon tactique ;
- employer les objets dans des situations pertinentes ;
- exploiter des synergies propres à un combat double.

Ces comportements sont des capacités configurables, pas une liste de difficultés imposant une échelle globale au joueur.

Principes de contenu :
- un dresseur ordinaire peut avoir une IA simple ;
- un dresseur spécialisé ou expérimenté peut exploiter davantage les forces de son équipe ;
- les rivaux et personnages récurrents peuvent avoir des profils adaptés à leur progression ;
- les champions des Primas l'Arena peuvent utiliser des équipes et synergies soigneusement construites ;
- les équipes des dominants sont des Pokémon ordinaires, sans talent spécial de boss obligatoire. Leur difficulté repose sur les attaques, les synergies avec leur allié et les règles de rencontre déjà approuvées.

Les profils exacts de chaque personnage seront associés à leurs équipes lorsque les données de contenu seront définies. Aucun personnage ne reçoit ici une équipe, un niveau ou une stratégie inventés.

## 9. Hasard, reproductibilité et équité

- Le hasard peut intervenir pour départager plusieurs actions de valeur comparable et dans les comportements explicitement aléatoires.
- L'IA ne doit pas modifier secrètement les probabilités d'une attaque, d'un effet secondaire ou d'une capture.
- Les tirages aléatoires doivent passer par le système de hasard normal du jeu et pouvoir être reproduits dans les outils de test lorsque cela est nécessaire.
- Une égalité de décision ne doit pas conduire à une action illégale.
- Les règles de victoire, défaite, égalité et K.-O. simultané restent celles de B2.

La graine aléatoire, la méthode de départage et les éventuelles exigences de reproductibilité sont des détails d'implémentation à fixer avant les tests.

## 10. Éléments exclus ou non décidés

Cette spécification n'introduit pas :
- un menu global de difficulté facile / normal / difficile ;
- des bonus cachés de statistiques, de précision, de PP ou de dégâts pour l'IA ;
- une connaissance omnisciente de l'équipe du joueur ;
- des objets illimités ;
- des stratégies compétitives imposées à tous les dresseurs ;
- des capacités ou talents de boss artificiels pour les dominants ;
- des scripts propres à des personnages dont les équipes et le scénario ne sont pas encore définis.

Les modes Easy Mode et Challenge Mode de Noir 2 / Blanc 2 sont des fonctionnalités propres à ces jeux et ne sont pas activés automatiquement dans Sunset Arise.

## 11. Données minimales à prévoir pour une rencontre contrôlée par l'IA

Une rencontre ou un dresseur pourra déclarer :
- un profil ou un ensemble de comportements d'IA ;
- les Pokémon, leur ordre et leurs données de combat ;
- les attaques connues de chaque Pokémon ;
- les objets utilisables et leurs quantités, le cas échéant ;
- le format de combat ;
- les règles particulières de changement ;
- les comportements spécifiques autorisés pour cette rencontre ;
- les éventuelles contraintes de hasard ou de script.

Les paramètres non déclarés suivent les règles générales de référence et les valeurs par défaut du système, sans créer de bonus cachés.

## 12. Points restant à compléter avant implémentation

- fixer les profils concrets et leurs paramètres numériques ;
- choisir et vérifier la méthode exacte de sélection des attaques des Pokémon sauvages ;
- fixer les seuils de soin et de changement des dresseurs ;
- établir les limites et règles d'utilisation des objets par type de dresseur ;
- définir les profils propres aux rivaux, champions, Primas l'Arena, dominants, boss et gardiens de temple lorsque leurs équipes et rencontres seront documentées ;
- tester l'IA en combat simple et double, y compris les interactions avec statuts, immunités, capacités, objets, météo, terrains et protections ;
- vérifier que chaque décision reste légale et que l'IA ne contourne aucune règle de combat.

Ces points relèvent de la configuration de contenu et de la validation technique. Ils ne bloquent pas la documentation des principes généraux de B5.

## 13. Sources de référence

- Décompilation documentée de Pokémon Noir 2 / Blanc 2, organisation des données des dresseurs et scripts d'IA : https://github.com/fuddlesworth/pokebw2/blob/main/docs/data.md
- Documentation des scripts de Noir 2 / Blanc 2 : https://github.com/fuddlesworth/pokebw2/blob/main/docs/scripts.md
- Exemple de scripts d'évaluation d'IA de Pokémon Platine, utilisé uniquement comme comparaison historique de l'architecture à scripts : https://github.com/pret/pokeplatinum/blob/main/src/battle/trainer_ai/script.s
- Présentation des différences entre Easy Mode et Challenge Mode de Noir 2 / Blanc 2 : https://www.serebii.net/black2white2/assistchallengemode.shtml

Les sources de décompilation décrivent l'organisation et le comportement du code étudié ; elles ne constituent pas une autorisation de recopier leur code dans Sunset Arise ni une certification de conformité à toutes les versions commerciales.
