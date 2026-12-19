# Audit des outils de données et de création de cartes

Date : 19 décembre 2026  
Statut : documentation officielle et dépôts publics consultés ; aucun test d'intégration dans un moteur ni test tactile iPhone.

## 1. PokéAPI

Liens : https://pokeapi.co/ ; documentation https://pokeapi.github.io/pokeapi.co/v2/

PokéAPI est une API REST communautaire décrivant une grande partie des données des jeux Pokémon : espèces, types, capacités, attaques, évolutions, objets et nombreuses autres ressources. La version V2 est en lecture seule (GET), ne demande pas de clé d'API et indique que le rate limiting a été retiré depuis le passage à l'hébergement statique en 2018. La politique d'utilisation demande néanmoins de mettre en cache localement les réponses et d'éviter les usages abusifs.

**Ce que cela apporte :**
- base de données structurée utile pour alimenter un Pokédex, les types, attaques, évolutions et données descriptives ;
- possibilité d'extraire les données à l'avance dans des fichiers JSON pour ne pas dépendre de l'API en temps réel ;
- aucun besoin de compte API pour les requêtes documentées.

**Ce que cela ne fournit pas :**
- moteur de combat complet prêt à intégrer ;
- logique de progression du jeu, quêtes, événements, sauvegardes ;
- garantie de sprites/sons/musiques libres de droits ;
- garantie que les mécaniques de toutes les générations sont homogènes ou utilisables sans adaptation.

**Décision :** ressource de données potentiellement utile en complément du moteur, pas moteur de jeu. Préférer une extraction statique versionnée et mise en cache plutôt que des appels API répétés pendant chaque partie. Les droits sur les noms, illustrations et assets Pokémon restent à examiner séparément.

## 2. Pokémon Showdown

Liens : https://github.com/smogon/pokemon-showdown ; documentation simulateur : https://github.com/smogon/pokemon-showdown/tree/master/sim

Pokémon Showdown est un simulateur de combats. Son README annonce la simulation des combats simples, doubles et triples des générations 1 à 9. Son code principal est sous licence MIT.

Une limite technique importante apparaît dans son propre guide d'API : le package Node.js du simulateur fonctionne actuellement dans Node, **pas directement dans les navigateurs**, même si une unification navigateur est indiquée comme travail en cours. Il peut donc servir de référence ou de composant côté serveur, mais pas être simplement importé tel quel dans le client d'un jeu mobile web.

**Ce que cela peut apporter :**
- référence de règles de combat sur plusieurs générations ;
- données de Pokédex et moteur de simulation côté Node ;
- possibilité d'un service serveur séparé si l'architecture du jeu le permet.

**Ce que cela n'apporte pas :**
- moteur d'aventure, cartes, PNJ, dialogues, histoire ou progression ;
- intégration client web prête à l'emploi sans adaptation ;
- sprites ou ressources visuelles Pokémon libres de droits.

**Décision :** référence technique majeure pour les combats, mais pas dépendance à choisir avant d'avoir testé les besoins exacts du moteur. Son API Node et ses interfaces internes doivent être versionnées ; la documentation avertit que les API non documentées peuvent changer.

## 3. PixLab Online Tilemap Editor

Lien : https://tilemap.pixlab.io/

L'outil est un éditeur orthogonal 2D dans le navigateur, sans compte. Il prend en charge les tilesets image, plusieurs calques, pinceau, remplissage, ligne, rectangle, gomme, annulation, sauvegarde automatique, cartes jusqu'à 500 × 500 tuiles, export PNG/JPG et export de jeu au format Tiled TMX/TMJ.

### Correction importante par rapport au registre initial
La version actuelle permet bien d'exporter un paquet Tiled avec fichiers TMX et TMJ, images de tilesets et CSV par calque. En revanche, PixLab n'importe pas les fichiers TMX/TMJ pour reprendre un projet ; il réimporte son propre fichier JSON de sauvegarde. Il faut donc conserver les deux types d'exports selon le besoin.

### Limites pratiques
- les projets et tilesets restent dans IndexedDB du navigateur, sans envoi serveur ;
- Safari peut effacer les données du site après 7 jours sans visite selon l'avertissement du produit ;
- il faut exporter régulièrement le JSON de sauvegarde et le conserver hors du navigateur ;
- l'outil est un éditeur de cartes, pas un éditeur de PNJ, scripts, quêtes ou événements Pokémon ;
- l'interface s'appuie sur des gestes/souris et des raccourcis clavier ; l'ergonomie sur iPhone n'a pas été testée.

**Décision :** outil complémentaire possible pour dessiner des cartes si le moteur final accepte le format Tiled et si les fichiers peuvent être importés depuis iPhone. Ne pas en faire le référentiel unique des cartes ; versionner les exports dans GitHub.

## 4. GenPKM / PKHeX Online

Lien : https://genpkm.com/pokecreator

L'outil est orienté création/édition de Pokémon pour des jeux compatibles et transferts associés, pas création de contenu d'un fangame. Il n'est pas nécessaire au pipeline de développement du moteur. À écarter comme outil central ; les données de Pokémon doivent être gérées dans la base de données du moteur choisi.

## 5. Bylo.ai et VEED.IO

Ces outils peuvent éventuellement aider à produire des concepts graphiques, illustrations ou médias promotionnels. Ils ne construisent pas les cartes jouables, le moteur, les événements ou la progression. Il faut vérifier les conditions d'utilisation, les droits commerciaux et la provenance des images générées avant toute utilisation.

**Décision :** outils artistiques optionnels, hors chemin critique de sélection du moteur.

## Conclusion

Les outils se répartissent ainsi :
- PokéAPI : source de données structurées ;
- Pokémon Showdown : moteur/référence de simulation de combat côté Node ;
- PixLab : création de cartes 2D et export Tiled ;
- GenPKM : édition de créatures pour jeux existants, non développement de fangame ;
- Bylo/VEED : création de médias.

Aucun de ces outils ne remplace un moteur d'aventure complet. Leur intérêt dépendra du moteur retenu et de ses formats d'import.
