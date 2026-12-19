# Audit technique approfondi — DreamMist

Date : 19 décembre 2026  
Statut : audit documentaire et inspection statique du dépôt ; **aucun test d'exécution ni test physique iPhone effectué**.  
Dépôt audité : https://github.com/MihirJaiswal/dream-mist  
Site public : https://dreammist.games/  
Guide agent : https://dreammist.games/agents.md

## 1. Verdict provisoire

DreamMist est actuellement le candidat le plus directement adapté au flux « création depuis un navigateur + jeu jouable dans le navigateur + génération de contenu par IA ». Il fournit déjà une bonne partie des systèmes nécessaires à une aventure Pokémon de style GBA.

Il n'est toutefois pas encore validé comme moteur définitif pour Pokémon Sunset Arise. Les limites majeures sont :
- 40 cartes au total par jeu, extérieurs et intérieurs confondus ;
- règles de combat de génération III, même si les données de 1 025 espèces sont annoncées ;
- absence de preuve d'un système natif Elite Four / Champion / Ligue ;
- ergonomie iPhone plausible et documentée, mais non testée sur appareil réel ;
- sauvegarde cloud dépendante de Supabase et sauvegarde locale vulnérable à l'effacement des données du navigateur ;
- ressources graphiques et sonores Pokémon/Emerald non couvertes par la licence AGPL du code.

## 2. Architecture et workflow

Le README décrit :
- Next.js App Router et React pour le site et l'éditeur ;
- PixiJS pour le rendu de carte ;
- moteur de jeu TypeScript dans `src/game` ;
- Supabase pour comptes, base de données, uploads et salons collaboratifs ;
- tests avec Vitest.

Le projet peut être lancé en développement avec Node.js 22 ou plus. Le README indique qu'en l'absence de configuration Supabase, les fonctions locales restent utilisables, mais que la connexion, Explore, publication, liens courts, salles live et uploads nécessitent un projet Supabase. Le site public dreammist.games est accessible lors de l'audit. Le détail de la configuration du service hébergé et des quotas du compte public n'a pas été vérifié.

Le flux IA est un avantage concret : le jeu est représenté par un fichier `.city.json`. Le guide `public/agents.md` demande à l'agent de planifier les cartes, étapes d'histoire, PNJ, rencontres et courbe de niveaux, puis de générer le JSON avec un script Node. L'utilisateur importe ensuite le fichier dans « Your cities → Import file ». Le guide inclut un test automatisé qui vérifie qu'un exemple généré s'importe sans problème.

**Conséquence :** le contenu du jeu pourrait être produit et maintenu par IA sous forme de fichiers structurés, sans demander au porteur d'écrire du code à la main. Il reste à vérifier le confort de l'import et de la correction sur iPhone.

## 3. Cartes et région

Le format documenté permet :
- une carte extérieure principale ;
- des cartes extérieures additionnelles (routes et villes) jointes par leurs bords ;
- des intérieurs (maisons, centres Pokémon, boutiques, arènes, grottes, etc.) reliés par des portes ;
- trois couches graphiques (sol, objets, au-dessus du joueur) ;
- collisions, zones de rencontres, portes, points d'apparition et météo/heure ;
- cartes de 6 à 128 tuiles de côté.

**Limite confirmée : 40 cartes intérieures ET extérieures additionnelles au total**, dans le tableau `interiors` du format du guide. La carte extérieure principale est séparée de ce tableau. La page d'accueil affiche également « Maps in one game: 40 ».

Ce plafond peut être trop faible pour une aventure de grande ampleur comportant beaucoup de villes, routes, maisons, grottes et bâtiments. Il faudra établir le nombre de lieux du scénario et décider si les cartes peuvent être regroupées intelligemment sans nuire au gameplay. Ne pas supposer qu'un jeu complet peut être découpé en plusieurs villes indépendantes : l'état du joueur partagé entre villes et la continuité de campagne demanderaient une vérification distincte.

Les cartes sont en tuiles 16×16 dans le modèle par défaut ; les tilesets personnalisés acceptent plusieurs tailles. Les ressources personnalisées sont intégrées dans le fichier ou téléversées selon la connexion et les limites documentées.

## 4. Histoire, quêtes et événements

### Histoire et progression
Le moteur possède une chaîne d'étapes principales et des quêtes secondaires. Les étapes peuvent :
- afficher un objectif dans le Journal ;
- bloquer un passage par un mur invisible, un objet ou une personne ;
- faire apparaître ou disparaître des PNJ ;
- être déclenchées par interaction avec un PNJ, combat ou script ;
- donner des récompenses.

Les quêtes secondaires peuvent être verrouillées jusqu'à une étape de l'histoire principale ou d'une autre quête.

### Actions de scripts confirmées dans `src/game/scripts.ts` et `src/game/data.ts`
- dialogue/narration ;
- déplacement et orientation de PNJ ou du joueur ;
- approche d'un PNJ et attente ;
- combat contre un dresseur ou Pokémon sauvage placé sur la carte ;
- don d'objet, de Pokémon, d'argent ou soin ;
- choix du starter ;
- validation d'une étape d'histoire ;
- téléportation vers une carte et une position ;
- question oui/non avec branches ;
- conditions portant sur objet, étape, argent, espèce présente dans l'équipe et nombre de badges ;
- retrait d'objets.

Les triggers de carte peuvent lancer des scripts lorsqu'on entre dans une zone, avec conditions d'étape et déclenchement unique.

### Limites
La liste d'actions n'expose pas de commande générale de code, de variables libres ou d'interrupteurs arbitraires. Le système de conditions est précis mais borné aux types déclarés. Cela peut suffire à de nombreux événements Pokémon classiques, mais des séquences complexes devront être modélisées avec les étapes et scripts disponibles.

## 5. Pokémon, combats et progression

Le guide annonce :
- 1 025 espèces et données de type, statistiques, genre et attaques apprises par niveau ;
- combats au tour par tour selon les règles de génération III ;
- combats simples et doubles ;
- capture en combat sauvage ;
- expérience, évolution, états, objets, météo, capacités et natures ;
- PC/stockage, équipe, inventaire, soins et Pokémon suiveur ;
- dresseurs avec équipes de 1 à 6 Pokémon ;
- combats de dresseurs et récompenses de badge pour les chefs d'arène.

La page de combat indique explicitement que toutes les capacités n'ont pas encore d'effet mécanique : plusieurs capacités sont affichées mais ne modifient pas encore les combats. Cela doit être distingué de la simple présence de leurs noms dans les données.

**Conséquence :** DreamMist peut fournir un système Pokémon jouable déjà conséquent, mais il ne faut pas le présenter comme une implémentation complète de toutes les générations ou de toutes les mécaniques des 1 025 espèces.

## 6. Arènes, Ligue et fin de campagne

Les arènes et badges sont documentés et un guide « first game » construit une mini-aventure avec rival, arène, badge et route qui s'ouvre ensuite.

Les fichiers de données donnent à un dresseur un booléen `gym` et un nom de badge. Les actions de scripts permettent de lancer des combats et d'enchaîner des étapes.

En revanche, l'audit n'a pas identifié de système de Ligue Pokémon natif, d'Elite Four ou de Champion final avec progression spécialisée. Il semble possible de représenter une suite de combats finaux par plusieurs dresseurs, des étapes d'histoire, des portes et des scripts. **Cette possibilité est une hypothèse de conception, pas un fonctionnement testé.**

À vérifier dans un prototype :
1. quatre combats successifs sans perte de progression ;
2. portes/gates qui ne s'ouvrent qu'après chaque victoire ;
3. guérison autorisée ou interdite entre les combats selon le scénario ;
4. combat du Champion final ;
5. déclenchement d'une scène de victoire et d'une fin de jeu ;
6. sauvegarde du statut de campagne terminée et reprise après fermeture.

## 7. Sauvegardes et publication

Le code `src/game/cloud.ts` montre deux niveaux :
- sans configuration Supabase : sauvegarde dans le navigateur ;
- avec Supabase configuré : comptes Google, sauvegarde des villes, sauvegarde de la progression du dresseur, partage, publication, Explore, likes, forks, uploads et salles collaboratives.

La documentation de sauvegarde avertit que les sauvegardes uniquement locales disparaissent si les données du navigateur sont effacées ou si une fenêtre privée est utilisée. La version en compte conserve un historique de versions (les 20 dernières copies, au plus une toutes les 30 minutes, selon la documentation consultée).

Le site public est accessible, mais ce rapport ne confirme pas par un compte de test que toutes les fonctions cloud sont activées sur l'instance hébergée, ni les quotas, règles de rétention, limites de taille ou conditions de service.

**Point à ne pas négliger :** pour une longue aventure, la sauvegarde de la progression du joueur est aussi importante que la sauvegarde du contenu créé. Le test doit inclure fermeture complète du navigateur, reconnexion et reprise de partie.

## 8. Téléphone et ergonomie tactile

La documentation de jeu dit que les téléphones et tablettes affichent une croix directionnelle, un bouton A et un bouton START. L'éditeur documente le déplacement de la carte à deux doigts et le zoom par pincement.

C'est un signe positif pour un usage mobile. Cependant :
- aucune session physique sur iPhone n'a été réalisée dans cet audit ;
- l'éditeur contient de nombreux panneaux, calques et outils qui peuvent être difficiles à manipuler sur un écran étroit ;
- certaines actions et raccourcis restent présentés pour clavier ;
- la facilité d'import/export de fichiers sur iOS reste à éprouver.

**Statut : interface mobile annoncée/documentée, ergonomie iPhone réelle À TESTER.**

## 9. Licence et ressources

Le code DreamMist est sous GNU AGPL v3. La licence AGPL implique des obligations de mise à disposition du code source correspondant lorsqu'une version modifiée est utilisée comme service réseau.

Le README et `NOTICE.md` précisent que les assets ne sont pas couverts par cette licence : sprites Pokémon, tilesets Emerald, arrière-plans de combat, musiques, sons et données/ressources PokeAPI restent soumis aux droits de leurs titulaires et auteurs respectifs. Le projet se présente comme un fan project non commercial, non affilié et non approuvé par les ayants droit.

**Conséquence :** la licence libre du moteur ne donne pas le droit de redistribuer librement les ressources Pokémon. Un choix de distribution publique doit être évalué séparément.

## 10. État des preuves

| Sujet | Statut | Preuve |
|---|---|---|
| Site web accessible | OBSERVÉ | https://dreammist.games/ |
| Architecture Next.js/PixiJS/Supabase | CONFIRMÉ DOCUMENTAIREMENT | README.md, package.json |
| Import de jeu `.city.json` | CONFIRMÉ DOCUMENTAIREMENT | public/agents.md |
| 40 cartes au total dans le tableau de cartes additionnelles | CONFIRMÉ DOCUMENTAIREMENT | public/agents.md ; page d'accueil |
| Histoire et quêtes | CONFIRMÉ DANS LE CODE | src/game/story.ts, src/game/data.ts |
| Actions d'événements | CONFIRMÉ DANS LE CODE | src/game/scripts.ts, src/game/data.ts |
| Combats Gen III et capture | CONFIRMÉ DOCUMENTAIREMENT / CODE DE COMBAT PRÉSENT | content/docs/battles.mdx, src/game/battle.ts |
| Arènes et badges | CONFIRMÉ DOCUMENTAIREMENT / STRUCTURE DANS LE CODE | content/docs/first-game.mdx, src/game/data.ts |
| Elite Four et Ligue native | NON DÉMONTRÉ | aucun système spécialisé trouvé dans les fichiers examinés |
| Sauvegarde cloud | CODE PRÉSENT, CONFIGURATION DU SERVICE PUBLIC À TESTER | src/game/cloud.ts, content/docs/saving.mdx |
| Contrôles tactiles | DOCUMENTÉS | content/docs/playing.mdx |
| Utilisation confortable sur iPhone | À TESTER | aucun test physique |
| Grande campagne avec fin | À TESTER | pas de prototype de campagne complète |

## 11. Recommandation provisoire

Conserver DreamMist comme **candidat prioritaire pour un prototype de validation**, sans l'adopter définitivement.

Le prototype minimal à préparer après autorisation devra tester le chemin critique :
- début de partie et starter ;
- ville et plusieurs cartes connectées ;
- dialogue et scène scriptée ;
- route, rencontre, capture ;
- dresseur, combat et récompense ;
- quête secondaire et portes conditionnelles ;
- arène et badge ;
- séquence de plusieurs combats simulant la Ligue ;
- sauvegarde, fermeture, reconnexion et reprise ;
- import, édition et jeu sur Safari iPhone.

Le test devra aussi mesurer le nombre de cartes nécessaire à un extrait réaliste du scénario. Si le plafond de 40 cartes est trop contraignant, DreamMist ne peut pas être retenu sans solution démontrée.

Aucune estimation de calendrier n'est justifiée avant ce prototype.


## 12. Vérifications complémentaires — cartes, scripts, badges et sauvegardes (19 décembre 2026)

Cette passe s'appuie sur les pages de documentation du dépôt et sur l'inspection statique de modules sources. Elle ne remplace pas un test dans l'éditeur hébergé.

### Correction importante : limite de cartes

La page officielle `content/docs/limits.mdx` indique **40 intérieurs par ville**. La page « Routes and the region » décrit séparément des cartes extérieures additionnelles (routes et autres villes) placées sur une carte de région, tandis que la carte extérieure principale est distincte. Les structures regroupent techniquement les cartes secondaires dans `city.interiors`, avec un indicateur `outdoor` pour les cartes extérieures.

Il faut donc éviter l'affirmation trop catégorique « 40 cartes au total extérieurs et intérieurs confondus » : la documentation de limites libelle la valeur comme « Interiors per city: 40 » et n'explicite pas clairement si les routes/villes extérieures consomment le même quota. **Le plafond réel applicable aux cartes extérieures reste à confirmer dans l'interface ou le code de validation.** La page annonce aussi des cartes de 6 à 128 tuiles de largeur et hauteur, et jusqu'à 50 villes par compte.

### Arènes, badges, histoire et événements

`content/docs/trainers.mdx` confirme qu'un dresseur peut être marqué « Gym leader » et remettre un badge à sa défaite. Le nom du badge est personnalisable. Les badges sont visibles sur la carte du dresseur et les scripts peuvent vérifier le nombre de badges de la ville. Aucun système dédié à huit badges ou à la Ligue n'est documenté.

`content/docs/story.mdx` confirme plusieurs chaînes d'étapes, des quêtes secondaires avec condition de démarrage, un journal d'objectifs, des personnages conditionnels, des gates et des récompenses. `src/game/story.ts` confirme le calcul de progression de la trame principale et des quêtes secondaires.

`content/docs/events.mdx` confirme les zones de déclenchement par entrée, scripts joués une fois ou de manière répétée, conditions de début/fin, dialogues, questions oui/non, conditions, déplacements, orientation, attente, combat, don/retrait d'objets, don de Pokémon, choix du starter, argent, soin, validation d'étape et téléportation. Les conditions natives sont bornées : objet, étape d'histoire, argent, espèce présente dans l'équipe et nombre de badges de la ville. Aucun système général de variables/flags libres n'est démontré dans cette documentation.

### Sauvegardes et publication : distinction locale/cloud

`content/docs/saving.mdx` confirme :
- sans compte : villes et progression dans le navigateur uniquement ; liens de partage contenant la ville ; pas de publication, likes ou forks ;
- avec compte : villes et progression en ligne et accessibles sur plusieurs appareils ; liens courts ; publication, likes, forks et salles live ;
- connexion via Google ; jusqu'à 50 villes par compte ;
- historique des villes en ligne : une copie au plus toutes les 30 minutes et conservation des 20 dernières ;
- export complet d'une ville en JSON et import depuis un fichier JSON.

Le code `src/game/cloud.ts` confirme les appels Supabase pour comptes, données du dresseur, villes, publication, récupération et fork. Leur présence dans le code ne prouve pas les quotas ni la disponibilité effective de toutes les fonctions sur l'instance hébergée.

### Conclusion mise à jour

DreamMist reste le candidat prioritaire pour un prototype de validation. Les systèmes de progression, scripts, arènes, badges, routes et quêtes sont bien documentés. Deux points restent non négociables avant adoption : (1) déterminer le vrai plafond de cartes secondaires, en distinguant intérieurs et cartes extérieures ; (2) construire et tester un parcours de Ligue jusqu'au Champion et à une scène de fin. L'ergonomie iPhone et la sauvegarde cloud réelle doivent également être testées en pratique.

Sources principales :
- https://github.com/MihirJaiswal/dream-mist/blob/main/content/docs/limits.mdx
- https://github.com/MihirJaiswal/dream-mist/blob/main/content/docs/routes.mdx
- https://github.com/MihirJaiswal/dream-mist/blob/main/content/docs/trainers.mdx
- https://github.com/MihirJaiswal/dream-mist/blob/main/content/docs/story.mdx
- https://github.com/MihirJaiswal/dream-mist/blob/main/content/docs/events.mdx
- https://github.com/MihirJaiswal/dream-mist/blob/main/content/docs/saving.mdx
- https://github.com/MihirJaiswal/dream-mist/blob/main/src/game/story.ts
- https://github.com/MihirJaiswal/dream-mist/blob/main/src/game/cloud.ts
