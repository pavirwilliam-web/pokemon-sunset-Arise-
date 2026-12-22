# B5 — Intelligence artificielle des adversaires

**Projet :** Pokémon Sunset Arise  
**Référence fonctionnelle :** Gen 9 / Pokémon Écarlate et Violet  
**Référence historique et technique :** Pokémon Noir 2 / Blanc 2  
**Statut :** spécification tactique enrichie ; paramètres numériques, profils et validation technique à compléter  
**Périmètre :** décisions prises par les Pokémon adverses et les dresseurs pendant les combats d'aventure.

---

## 1. Principes directeurs

1. En l'absence d'une règle personnalisée, l'IA suit le comportement d'aventure des jeux Pokémon de référence.
2. L'IA doit choisir uniquement des actions réellement disponibles : attaque avec PP, changement légal, objet autorisé et disponible, ou autre action permise par la rencontre.
3. L'IA ne reçoit aucun avantage artificiel : pas de PP supplémentaires, d'objets illimités, de statistiques modifiées sans règle de rencontre, ni d'informations auxquelles l'adversaire ne devrait pas avoir accès.
4. Les décisions sont prises à partir de l'état réel du combat et des informations accessibles au profil d'IA. La connaissance préalable de la composition complète de l'équipe du joueur (Pokémon, statistiques, attaques et talents), inspirée du modèle documenté dans Run & Bun, est autorisée par décision propriétaire du 22 décembre 2026 pour le seul profil « Run&Bun-1.07-Documented-Fidelity » dès le début du combat. Elle n'est pas accordée au profil « Run&Bun-Inspired », qui reste limité à l'état courant et aux informations révélées ou explicitement accessibles. Cette autorisation ne comprend ni les commandes futures/non résolues, ni la graine ou les tirages RNG cachés, ni les résultats futurs, ni les données privées sans rapport avec la composition de l'équipe. P1-11-B (scouting supplémentaire) reste à arbitrer. Cette différence d'information ne modifie jamais les règles de combat.
5. Le niveau tactique varie selon le dresseur et la rencontre. Les profils les plus avancés doivent pouvoir exploiter l'ensemble des mécanismes tactiques documentés dans Run & Bun, sans être limités artificiellement aux décisions élémentaires.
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

### 3.3 Modèle de notation tactique

L'évaluation doit être fondée sur un système de scores comparables attribués aux actions légales. Les scores peuvent intégrer plusieurs critères pondérés plutôt que reposer sur une règle unique. Le système doit notamment pouvoir valoriser : dégâts attendus, K.-O. probable, ordre d'action, risque de subir un K.-O., précision, priorité, effets secondaires, statuts, contrôle du terrain, protection, récupération, renforcement, synergies et conséquences des tours suivants.

Le système de Run & Bun 1.07 documente des valeurs de score distinctes pour les dégâts et les K.-O., avec un avantage supplémentaire lorsque le K.-O. peut être réalisé avant que la cible agisse. Ces valeurs constituent des exemples de référence à étudier et reproduire fonctionnellement ; elles ne sont pas transposées comme constantes définitives avant calibration avec le moteur Gen 9 de Sunset Arise.

L'IA doit évaluer l'impact attendu d'une attaque dans la situation réelle, pas seulement son type ou sa puissance nominale. Elle doit comparer les actions à l'échelle du tour et, lorsque le profil le permet, anticiper les conséquences immédiates du tour suivant.

### 3.4 Variété et égalité de scores

L'IA ne doit pas être obligée de choisir toujours la même attaque lorsque plusieurs options sont équivalentes. Une part de hasard peut départager des décisions de valeur comparable, selon le profil attribué.

Les poids numériques, seuils et probabilités de départage ne sont pas fixés dans cette spécification. Ils devront être définis et testés lors de la conception technique, sans modifier les règles normales des attaques.

### 3.5 Catalogue des décisions tactiques à évaluer

Le catalogue de référence Run & Bun doit être couvert par le système d'évaluation, sous réserve de la légalité et de l'existence des mécaniques dans la base de combat de Sunset Arise :

- **K.-O. et dégâts :** comparer les dégâts possibles sur chaque cible, le K.-O. garanti ou probable, la vitesse relative, les attaques prioritaires et le risque que l'adversaire agisse avant le K.-O.
- **Statuts et altérations :** évaluer paralysie, brûlure, poison, sommeil, gel, confusion et autres effets pertinents selon les immunités, les protections, les statuts déjà présents et le rôle des Pokémon.
- **Renforcement :** évaluer Danse Lames, Plénitude, Gonflette, Hâte et autres changements de statistiques, en tenant compte du risque d'être mis K.-O. avant d'en profiter, des plafonds de rangs et des réponses adverses.
- **Récupération :** estimer les PV restaurés, le risque de K.-O. avant la récupération, les dégâts résiduels, les statuts et la valeur de préserver le Pokémon.
- **Protection et temporisation :** considérer Abri et effets comparables, les dégâts résiduels, les effets de terrain, les tours de météo, les statuts et les usages consécutifs qui réduisent les chances de réussite.
- **Pièges et contrôle du terrain :** évaluer Pièges de Roc, Picots, Pics Toxik, Toile Gluante et leur utilité selon les Pokémon susceptibles d'entrer, les immunités, les résistances et la durée probable du combat.
- **Contrôle et perturbation :** évaluer Provoc, Encore, entrave, phazing, réduction de statistiques, clonage, Vampigraine et autres outils selon leur cible et leur effet concret.
- **Météo, terrains et vitesse :** estimer la valeur de poser ou prolonger une météo, un terrain, Vent Arrière ou Distorsion selon les équipes présentes et les tours restants.
- **Contreparties et risques :** intégrer recul, dégâts de contact, baisse de statistiques, recharge, verrouillage, perte de PV, précision faible et autres effets défavorables.

Les exemples nommés sont des familles de capacités à prendre en charge, pas une obligation d'ajouter des attaques qui n'existent pas dans la base de données retenue.

## 4. Comportement des Pokémon sauvages

- Un Pokémon sauvage utilise uniquement les attaques qu'il connaît et qui sont utilisables dans son état actuel.
- Son comportement de base reste plus simple que celui d'un dresseur tactique ; il n'est pas nécessaire de lui attribuer systématiquement une stratégie d'équipe élaborée.
- Une rencontre sauvage spéciale peut déclarer un comportement plus tactique si le contenu le justifie.
- Le Pokémon sauvage ne reçoit aucun objet de sac ou ressource de dresseur non déclarée dans la rencontre.
- Les décisions de fuite éventuelle d'un Pokémon sauvage doivent respecter les règles de rencontre et les conditions du combat. Elles ne remplacent pas les règles de fuite du joueur déjà documentées dans B2.
- La capture et les réactions à une tentative de capture relèvent des règles B6, pas de l'IA de choix des attaques.

Les Pokémon sauvages utilisent eux aussi une sélection parmi leurs attaques réellement disponibles. Le niveau d'évaluation peut être simple ou tactique selon la rencontre ; les profils avancés peuvent appliquer la notation des attaques, sans leur attribuer une connaissance ou des ressources non prévues par les données de rencontre. Le choix entre sélection aléatoire simple et évaluation complète est donc un paramètre de profil, et non une limitation générale du moteur.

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

### 5.1 Choix du remplaçant après un K.-O.

Le système doit évaluer chaque Pokémon de réserve légal et choisir le remplaçant le plus avantageux, en tenant compte de sa vitesse relative, de sa capacité à mettre K.-O. la cible, de sa capacité à survivre à une attaque, des dégâts qu'il peut infliger et recevoir, des types, talents, attaques, statuts et dangers d'entrée.

Run & Bun documente un système de scores de remplacement qui valorise notamment un remplaçant plus rapide capable de mettre K.-O., ou un remplaçant plus lent capable de mettre K.-O. sans être lui-même mis K.-O. Les valeurs exactes de ce barème sont une référence de conception à calibrer, pas des constantes imposées à tous les profils. En cas d'égalité parfaite, un ordre de sélection stable, tel que l'ordre de l'équipe, peut servir de départage déterministe.

### 5.2 Changement volontaire en cours de combat

L'IA avancée doit pouvoir envisager un changement volontaire lorsqu'elle ne dispose plus d'attaque utile, lorsqu'un autre Pokémon offre une entrée nettement plus favorable, ou lorsque le maintien du Pokémon actif expose l'équipe à un risque excessif. L'évaluation doit comparer le coût de céder un tour, les dégâts d'entrée, les pièges, les capacités de l'adversaire et l'avantage attendu du remplaçant.

Run & Bun 1.07 décrit une politique volontaire relativement restrictive, reposant notamment sur l'absence d'attaques utiles, une entrée suffisamment sûre, un seuil de PV du Pokémon actif et une probabilité de changement. Cette politique est conservée comme comportement de référence possible ; ses seuils et probabilités seront ajustés et testés dans Sunset Arise. L'IA ne doit pas changer de manière répétitive sans gain tactique.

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

### 7.1 Coordination des actions et synergies

L'IA double doit rechercher la meilleure combinaison d'actions de ses deux Pokémon, et pas seulement choisir séparément la meilleure attaque de chacun. Elle doit évaluer les couples action-cible possibles et leurs effets combinés, dans le respect de l'ordre réel de résolution.

Elle doit notamment :
- tenir compte des dégâts de zone et éviter de toucher inutilement son partenaire ;
- reconnaître les attaques qui touchent aussi les alliés et les synergies qui les rendent avantageuses ;
- coordonner les attaques avec Aide et les capacités dépendant de l'action du partenaire ;
- évaluer Coaching et les autres renforcements du partenaire selon ses statistiques et son rôle ;
- décider de poser Vent Arrière ou Distorsion selon les vitesses des deux équipes ;
- exploiter les protections, redirections, immunités, talents et interactions entre partenaires ;
- évaluer les effets qui touchent un côté entier ou plusieurs cibles et leur valeur nette pour les deux équipes.

Les exemples de Run & Bun (Séisme et partenaire, Aide, Coaching, Vent Arrière, Distorsion, Vampigraine et soutien) constituent des cas de test représentatifs. Le système doit pouvoir rechercher des synergies équivalentes avec les capacités disponibles dans Sunset Arise.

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

### 8.1 Méga-Évolution dans les décisions de l'IA

La Méga-Évolution adverse est une décision tactique distincte du choix de l'attaque. Les conditions d'éligibilité, le dispositif du Dresseur, la Méga-Gemme ou l'exception Rayquaza, la limite d'une activation par Dresseur et par combat, ainsi que l'ordre Méga-Évolution puis attaque sont exclusivement définis dans `GEN9_MEGA_EVOLUTION_FUNCTIONAL_SPECIFICATION.md` (B7).

Pour chaque décision, l'IA ne peut considérer cette option que si toutes les conditions B7 sont réunies et si les données de la rencontre autorisent la transformation. Si elle est retenue, le Pokémon sélectionne néanmoins son attaque normalement pour le même tour ; l'activation ne remplace pas l'attaque et ne donne pas une action supplémentaire.

L'évaluation tactique peut tenir compte :
- du changement immédiat de statistiques, de type et de talent ;
- de l'ordre d'action qui peut être modifié par la nouvelle Vitesse ;
- des effets de talent déclenchés par l'acquisition de la forme, notamment les météos spéciales ;
- de la cible et de l'attaque sélectionnées pour ce tour ;
- de la valeur de conserver l'unique activation du Dresseur pour un tour ultérieur ;
- des risques immédiats, des états du Pokémon et des restrictions de la rencontre.

L'IA ne doit jamais :
- Méga-évoluer un Pokémon non éligible ou sans le dispositif/objet requis ;
- dépasser la limite B7 ou réactiver la transformation après son utilisation ;
- traiter la Méga-Évolution comme un remplacement de l'attaque ;
- supposer que tous les dresseurs ou Pokémon sauvages disposent de cette option ;
- importer la jauge, la durée ou les réactivations de Pokémon Legends: Z-A : la règle Sunset Arise reste celle de B7.

Les seuils de décision et les pondérations restent des paramètres de profil à calibrer. Cette section relie le comportement fonctionnel de B5 à la règle déjà approuvée de B7 ; elle ne crée pas une nouvelle mécanique de transformation.

### 8.2 Informations connues par l'IA — P1-11-A décidée, P1-11-B ouverte

Par décision explicite du propriétaire du 22 décembre 2026, le profil « Run&Bun-1.07-Documented-Fidelity » connaît la composition complète de l'équipe du joueur dès le début du combat (espèces/Pokémon, statistiques, attaques et talents), même si ces éléments n'ont pas encore été révélés en combat. Cette autorisation est limitée à ce profil.

Le profil « Run&Bun-Inspired » ne bénéficie pas de cette connaissance préalable : il utilise uniquement l'état courant du combat et les informations effectivement révélées ou explicitement accessibles.

Pour les deux profils, restent interdits : commandes futures ou non résolues, graine RNG, tirages cachés, résultats futurs et données privées sans rapport avec la composition de l'équipe. La connaissance de l'équipe n'accorde aucun pouvoir sur le moteur et ne modifie ni dégâts, précision, PP, statistiques, priorités ou règles de combat.

**P1-11-B reste à arbitrer :** aucun scouting additionnel n'est implicite. Tout renseignement au-delà de la composition autorisée ci-dessus devra définir les champs précis, la source, le déclencheur, la portée et la durée de validité.

## 9. Hasard, reproductibilité et équité

- Le hasard peut intervenir pour départager plusieurs actions de valeur comparable et dans les comportements explicitement aléatoires.
- L'IA ne doit pas modifier secrètement les probabilités d'une attaque, d'un effet secondaire ou d'une capture.
- Les tirages aléatoires doivent passer par le système de hasard normal du jeu et pouvoir être reproduits dans les outils de test lorsque cela est nécessaire.
- Une égalité de décision ne doit pas conduire à une action illégale.
- Les règles de victoire, défaite, égalité et K.-O. simultané restent celles de B2.

La graine aléatoire, la méthode de départage et les éventuelles exigences de reproductibilité sont des détails d'implémentation à fixer avant les tests.

## 10. Équité, limites et éléments exclus

Cette spécification n'introduit pas :
- un menu global de difficulté facile / normal / difficile ;
- des bonus cachés de statistiques, de précision, de PP ou de dégâts pour l'IA ;
- des informations cachées sur les événements futurs, les tirages aléatoires ou les commandes non encore révélées du joueur ;
- des bonus cachés de statistiques, de précision, de PP ou de dégâts ;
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

## 12. Objectif de performance et validation

L'objectif de conception est une IA tactique redoutable, au moins comparable à celle de Pokémon Run & Bun 1.07 dans la qualité de ses décisions. Il s'agit d'une cible de performance à démontrer par des tests, et non d'une qualité déjà certifiée.

La validation devra inclure des scénarios de référence : choix entre attaque puissante et K.-O. prioritaire, gestion de la vitesse, attaque de statut utile ou inutile, renforcement sous menace, récupération au bon moment, pose de pièges, protection et temporisation, sélection de remplaçant, changement volontaire, gestion des dangers d'entrée, coordination des deux partenaires, choix des cibles en combat double et interactions entre météo, terrains, talents et effets.

Les tests devront comparer la décision choisie à des alternatives légales, vérifier que l'IA ne se bloque pas dans des cycles stériles et mesurer sa performance sur plusieurs compositions d'équipe. Les éventuelles limites ou erreurs de Run & Bun ne sont pas à reproduire : Sunset Arise doit reprendre les capacités tactiques, pas les bugs observés.

## 13. Points restant à compléter avant implémentation

- fixer les profils concrets et leurs paramètres numériques ;
- choisir et vérifier la méthode exacte de sélection des attaques des Pokémon sauvages ;
- fixer les seuils de soin et de changement des dresseurs ;
- établir les limites et règles d'utilisation des objets par type de dresseur ;
- définir les profils propres aux rivaux, champions, Primas l'Arena, dominants, boss et gardiens de temple lorsque leurs équipes et rencontres seront documentées ;
- tester l'IA en combat simple et double, y compris les interactions avec statuts, immunités, capacités, objets, météo, terrains et protections ;
- vérifier que chaque décision reste légale et que l'IA ne contourne aucune règle de combat.

Ces points relèvent de la configuration de contenu et de la validation technique. Ils ne bloquent pas la documentation des principes généraux de B5.

## 14. Sources de référence

- Décompilation documentée de Pokémon Noir 2 / Blanc 2, organisation des données des dresseurs et scripts d'IA : https://github.com/fuddlesworth/pokebw2/blob/main/docs/data.md
- Documentation des scripts de Noir 2 / Blanc 2 : https://github.com/fuddlesworth/pokebw2/blob/main/docs/scripts.md
- Exemple de scripts d'évaluation d'IA de Pokémon Platine, utilisé uniquement comme comparaison historique de l'architecture à scripts : https://github.com/pret/pokeplatinum/blob/main/src/battle/trainer_ai/script.s
- Présentation des différences entre Easy Mode et Challenge Mode de Noir 2 / Blanc 2 : https://www.serebii.net/black2white2/assistchallengemode.shtml
- Pokémon Run and Bun 1.07 — AI Document (Croven et contributeurs, avec Dekzeh) : https://www.scribd.com/document/904097426/AI-Document-for-RnB-1-07
- Barème de sélection des remplaçants après K.-O. de Run & Bun : https://docs.google.com/spreadsheets/d/12lf3HKbiAaMdpIK6caS2n3mA0CE4RJtOfMtpy7zpHgc/edit
- Présentation et version du fangame Pokémon Run & Bun : https://nuzlockeatlas.com/run-and-bun/

Les sources de décompilation décrivent l'organisation et le comportement du code étudié ; elles ne constituent pas une autorisation de recopier leur code dans Sunset Arise ni une certification de conformité à toutes les versions commerciales.


### 8.3 Contrat neutre de configuration des deux profils B5

Les deux profils demandés (inspiré Run & Bun et cible fidèle à la documentation Run & Bun 1.07) doivent être représentés par des configurations explicites, versionnées et auditables. Cette section définit les dimensions de configuration, pas leurs valeurs. Elle ne valide aucun coefficient ni aucun comportement encore soumis à arbitrage dans le brief P1.11.

Chaque configuration doit porter les champs suivants :

| Champ | Contenu requis | Règle de validation |
|---|---|---|
| `profile_id` | Identifiant stable du profil | Unique dans le catalogue ; ne pas utiliser un simple libellé de difficulté. |
| `profile_version` | Version immuable de configuration | Toute modification fonctionnelle crée une nouvelle version. |
| `profile_intent` | `INSPIRED_SUBSET` ou `DOCUMENTED_FIDELITY_TARGET` | Décrit l'intention, sans affirmer une fidélité runtime. |
| `source_manifest` | Références, versions, dates, sections et niveau de confiance des sources | Toute règle importée doit être traçable ; les sources secondaires restent identifiées comme telles. |
| `applicability_scope` | Génération, format, mécaniques et contenu supportés | Une branche hors périmètre est explicitement non applicable, pas approximée silencieusement. |
| `candidate_policy` | Filtres de légalité, d'utilité et motifs d'exclusion | Le filtre précède toujours le scoring ; l'autorité de combat revalide. |
| `offensive_scoring` | Familles de bonus, opérateurs, valeurs, probabilités et règles de cumul | Chaque composante porte un type (`BASE`, `ADDITIVE`, `TOTAL_OVERRIDE`, `EXCLUSION` ou `CONDITIONAL_UNKNOWN`) et une provenance. Valeur non approuvée = absente/non résolue, jamais zéro implicite. |
| `non_offensive_scoring` | Familles support, statut, soin, setup, hazards, protection et contrôle vitesse | Séparé du prédicat d'admissibilité et du filtre de soin. Les seuils inconnus restent non résolus. |
| `post_ko_policy` | Routine de remplacement, critères et départage | Sous-système distinct du scoring d'action et du switch volontaire. |
| `voluntary_switch_policy` | Filtre préalable, conditions, limites et exclusions | Ne pas confondre avec le choix Post-KO. |
| `double_battle_policy` | Évaluation conjointe des couples action-cible, partenaire et synergies | Applicabilité déclarée par format et contenu. |
| `information_policy_ref` | Référence vers la projection d'informations autorisées et les permissions de scouting | Par défaut, mêmes restrictions de confidentialité pour les deux profils ; aucune omniscience implicite. |
| `tie_break_policy` | Politique d'égalité et domaine RNG autoritatif | Le flux RNG de test est contrôlable par le banc, jamais exposé à l'agent. |
| `explanation_schema_version` | Version du format de trace explicable | La trace restitue faits, branches, composantes et provenance, jamais une chaîne de pensée privée. |
| `approval_record` | Décisions P1/propriétaire applicables, périmètre et date | Un champ sans décision explicite reste `PENDING_OWNER`; l'absence d'approbation bloque son activation. |

#### 8.3.1 Séparation des couches

Le traitement doit rester ordonné et observable : (1) projection de l'information autorisée ; (2) génération des actions candidates ; (3) filtrage de légalité et d'inutilité ; (4) calcul des dégâts et couples action-cible si applicable ; (5) évaluation des branches et composantes ; (6) classement et départage ; (7) soumission au moteur autoritatif ; (8) trace d'audit. Les routines Post-KO et switch volontaire sont appelées par leurs propres points d'entrée et ne sont pas absorbées dans le score d'action.

#### 8.3.2 États des paramètres

Chaque paramètre ou branche doit porter un statut parmi `APPROVED`, `APPROVED_WITH_SCOPE`, `PENDING_OWNER`, `SOURCE_UNRESOLVED`, `CONTENT_UNCONFIRMED`, `ENGINE_DEPENDENT` ou `NOT_APPLICABLE`. Une valeur numérique ne peut être activée que si son approbation et son domaine d'applicabilité sont traçables. Une valeur absente ne signifie ni zéro, ni désactivation : son comportement de repli doit être défini par une règle approuvée avant activation.

#### 8.3.3 Différentiel entre profils

Les deux profils partagent le même pipeline de légalité, la même autorité moteur, la même frontière de confidentialité et le même schéma de trace. Les différences autorisées sont exclusivement celles déclarées dans leurs configurations approuvées : familles de branches retenues, paramètres de scoring, politiques Post-KO/switch/doubles et départage. Le profil inspiré ne doit pas être défini par une simple réduction arbitraire des scores ; le profil fidèle ne doit pas être déclaré exact au runtime sans preuve d'exécution comparative.

#### 8.3.4 Gate d'activation

Une configuration ne peut être activée pour une rencontre que si sa version est publiée, toutes les décisions nécessaires sont approuvées, le contenu satisfait les préconditions, la projection d'informations est autorisée et les contrats moteur requis sont disponibles. À défaut, la rencontre conserve le comportement général déjà approuvé ; elle ne bascule pas silencieusement vers un profil incomplet.

**Statut :** contrat de configuration neutre/documentaire. Les champs sont définis, mais aucune valeur de profil, aucun coefficient, seuil, probabilité, politique de scouting ou résultat attendu n'est décidé par P2. Les arbitrages restent ceux du brief `P1_11_B5_RUN_AND_BUN_AI_PROFILE_DECISION_BRIEF.md`.


## 14. Matrice fonctionnelle Run & Bun 1.07 — P1

La couverture fonctionnelle move par move, les filtres d'éligibilité, les branches de score, les interactions simples/doubles, les ambiguïtés et les dépendances de contenu sont centralisés dans [B5_RUN_AND_BUN_FUNCTIONAL_COVERAGE_MATRIX.md](B5_RUN_AND_BUN_FUNCTIONAL_COVERAGE_MATRIX.md). Cette matrice P1 consomme les preuves et traces préparées par P2 sans modifier ses contrats ni ses fixtures. Les valeurs du guide restent documentaires jusqu'aux arbitrages B5-DEC-01..09 ; P1-11-A est décidé avec portée limitée au profil fidèle, P1-11-B reste ouvert.
