# Plan — comparaison ciblée de Pokémon Z avec les références Pokémon officielles

## Objectif

Établir ce qui manque réellement dans les données de Pokémon Z et dans la bibliothèque de Pokémon Sunset Arise par rapport aux contenus Pokémon officiels pertinents.

L'audit porte exclusivement sur trois volets distincts :
1. **CT et capacités associées** : identité et paramètres, effets réellement exécutés, liste des CT par jeu/version et compatibilité de chaque CT par Pokémon.
2. **Talents** : présence, attribution, effets réellement exécutés et conditions de déclenchement, en tenant compte des différences entre générations et jeux.
3. **Formes Pokémon** : comparaison directe, espèce par espèce et forme par forme, entre les formes officielles pertinentes et les ressources déjà présentes dans notre bibliothèque.

Ce plan ne prévoit **pas** d'audit général des apprentissages par niveau, œuf, tuteur ou autres méthodes. Il ne modifie ni les données sources Pokémon Z, ni les fichiers originaux de la bibliothèque, ni le scénario de Pokémon Sunset Arise.

## État de départ dans le dépôt

Les catalogues PBS déjà générés se trouvent dans `bibliotheque/09_DONNEES_ET_MECANIQUES/catalogues-pokemon-z/` :
- `TALENTS.json`
- `CAPACITES.json`
- `OBJETS.json`
- `CT_COMPATIBILITE.json`
- `RAPPORT_CONTROLES.json/.md`
- les rapports d'audit des apprentissages déjà produits (conservés comme historique, hors périmètre du présent audit).

Sources PBS Pokémon Z v2.19.0 dans `assets/pokemon-z/source-data/PBS/` :
- `moves.txt` : définitions PBS des capacités ;
- `tm.txt` : définitions et associations des CT ;
- `pokemon.txt` : fiches Pokémon, formes et compatibilités déclarées ;
- `abilities.txt` : définitions PBS des talents.

Les données PBS décrivent une partie de la configuration, mais ne suffisent pas à prouver le comportement effectif en jeu. Les champs tels que `FunctionCode` doivent être reliés au code runtime correspondant.

## Références et niveau de preuve

### Niveau A — références officielles

Privilégier les sources officielles Pokémon et les jeux officiels :
- Pokédex officiel : https://www.pokemon.com/us/pokedex/ — utile pour confirmer l'identité d'espèces/formes, les types et les talents publiquement affichés. Il ne constitue pas à lui seul une liste exhaustive de toutes les formes ou ressources graphiques requises.
- Pages officielles des jeux, notamment https://scarletviolet.pokemon.com/ et les pages des autres titres concernés, pour identifier précisément le jeu et la génération.
- Guides officiels, manuels, descriptions officielles en jeu et données officiellement publiées lorsqu'ils exposent les CT, paramètres ou effets concernés.
- Comportement vérifiable dans le jeu officiel ciblé lorsqu'une information n'est pas publiée sur une page web officielle.

Chaque preuve officielle doit être associée à un jeu/version et à une génération déterminés. Ne pas mélanger les CT de plusieurs jeux dans un référentiel non versionné.

### Niveau B — références techniques secondaires

PokéAPI (https://pokeapi.co/) et Pokémon Showdown (https://github.com/smogon/pokemon-showdown) peuvent aider à préparer les correspondances techniques ou repérer des écarts. Ce sont des sources communautaires/secondaires, **pas des références officielles**.

Toute donnée qui ne peut être corroborée par une preuve officielle doit rester étiquetée `SECONDARY_ONLY` ou `NOT_PUBLICLY_VERIFIABLE`. Une concordance entre sources secondaires ne devient pas une confirmation officielle.

### Preuves runtime Pokémon Z

Pour connaître les effets effectivement exécutés dans Pokémon Z, examiner le code du moteur et ses extensions :
- retrouver les gestionnaires runtime correspondant aux `FunctionCode` des capacités ;
- retrouver les gestionnaires d'effets des talents ;
- suivre les appels, conditions, effets secondaires, changements de statistiques, statuts, dégâts et interactions ;
- repérer les comportements hérités du moteur et les éventuels overrides propres à Pokémon Z.

Une description PBS ou un identifiant de fonction ne suffit pas à décrire l'effet réel. Chaque conclusion runtime doit être rattachée au fichier et à la portion de code examinés. Si le code nécessaire n'est pas disponible, le comportement reste non confirmé.

## Périmètre 1 — CT et capacités associées

### A. Inventaire des CT de Pokémon Z

À partir de `tm.txt`, `moves.txt` et des fiches Pokémon :
- relever chaque identifiant/numéro de CT utilisé par Pokémon Z ;
- associer chaque CT à la capacité correspondante ;
- relever les références de capacités inexistantes ou ambiguës ;
- relever les Pokémon/formes déclarés compatibles avec chaque CT ;
- conserver les associations et répétitions de sections des sources, puis produire une vue consolidée sans perdre la provenance.

### B. Référentiel officiel versionné

Comparer les CT avec un jeu officiel de référence précis, en commençant par la génération 9 lorsque les données officielles pertinentes sont vérifiables. Ne pas présumer que Pokémon Z utilise exactement la liste CT de Pokémon Écarlate/Violet.

Pour chaque jeu/version de référence, relever lorsque ces données sont officiellement vérifiables :
- numéro ou identifiant de la CT ;
- nom de la capacité ;
- type ;
- catégorie ;
- puissance ;
- précision ;
- PP ;
- effet documenté et éventuelles conditions ;
- disponibilité de la CT dans le jeu ciblé.

Les numéros de CT pouvant changer entre générations ou jeux, comparer les capacités par identité et garder les numéros dans le contexte de leur version. Une même capacité peut avoir des paramètres ou un effet différent selon la génération.

### C. Effets réels des capacités

Pour chaque capacité associée à une CT, documenter séparément :
- dégâts et formule ou particularités de dégâts lorsque vérifiables ;
- effets secondaires et leur probabilité ;
- altérations de statut ;
- modifications de statistiques ;
- conditions d'activation, cibles et restrictions ;
- effets dépendant du terrain, de la météo, de l'objet, du talent ou de l'état du combat ;
- différences entre le comportement officiel de la génération/version ciblée et le comportement runtime Pokémon Z.

Ne pas déduire l'effet réel du seul texte descriptif, du nom de la fonction PBS ou d'une source secondaire. Distinguer les données officielles, les constats runtime et les éléments non vérifiés.

### D. Compatibilité CT par Pokémon

Comparer la compatibilité Pokémon Z avec celle du jeu officiel/version ciblé, lorsque cette compatibilité est publiée ou vérifiable :
- Pokémon et forme concernés ;
- CT et capacité associée ;
- compatibilité officielle confirmée ;
- compatibilité déclarée dans Pokémon Z ;
- correspondance, ajout, retrait ou divergence ;
- preuve et version de référence.

Ne pas généraliser une compatibilité d'une forme à une autre sans preuve. Si la compatibilité officielle n'est pas publiquement vérifiable, utiliser `NOT_PUBLICLY_VERIFIABLE`, et non une supposition.

## Périmètre 2 — Talents et effets réels

Pour chacun des talents présents dans `abilities.txt` et attribués dans `pokemon.txt` :
- confirmer le nom et l'identité du talent ;
- relever les espèces/formes auxquelles il est attribué dans Pokémon Z ;
- déterminer si le talent existe dans le jeu officiel/version de référence ;
- documenter son effet officiel et ses conditions de déclenchement ;
- documenter son effet runtime effectif dans Pokémon Z ;
- identifier les différences de génération ou de jeu qui changent son fonctionnement ;
- relever les talents absents, supplémentaires, mal attribués ou dont l'effet diffère.

L'analyse runtime doit suivre le code qui déclenche et applique l'effet, pas seulement le texte de description ou la déclaration PBS. Un talent spécifique à une forme ne doit pas être attribué à la forme normale sans preuve.

Les 256 talents du catalogue constituent le point de départ de l'audit, pas une preuve que tous sont utilisés ou correctement implémentés.

## Périmètre 3 — Audit visuel des formes contre la bibliothèque

Cet audit est distinct des audits CT et talents. Il compare directement les formes officielles pertinentes aux ressources physiques déjà présentes dans `bibliotheque/01_POKEMON/`.

Pour chaque espèce et chaque forme à couvrir :
- identifier précisément l'espèce et la forme (forme normale, régionale, alternative, Méga-Évolution, Primo-Résurgence, Gigamax ou autre forme pertinente) ;
- retrouver les ressources correspondantes dans la bibliothèque et leurs chemins ;
- contrôler les sprites avant et arrière ;
- contrôler les variantes shiny correspondantes ;
- contrôler les animations et autres éléments visuels obligatoires prévus par le projet ;
- vérifier que chaque ressource représente bien la bonne forme et non une forme voisine ou une variante d'apparence différente ;
- conserver les variantes graphiques distinctes, même si elles ont des noms ou fonctions proches ;
- ne fusionner que les doublons binaires exacts, sans perdre les provenances ni les occurrences dans l'inventaire.

Une espèce n'est considérée comme complète que si **toutes ses formes officielles retenues comme nécessaires au projet** disposent de tous les éléments obligatoires. Si une seule forme requise est incomplète, l'espèce entière est classée incomplète.

Le Pokédex officiel sert à confirmer l'identité et l'existence des formes, mais ne remplace jamais l'inventaire physique de la bibliothèque et ne prouve pas qu'un sprite, une animation ou une variante shiny est présent.

Ne pas réimporter automatiquement de ressources et ne jamais écraser les originaux dans `assets/`.

## Statuts communs

Chaque ligne d'audit doit utiliser un statut explicite :
- `MATCH_OFFICIAL` : correspondance confirmée par une preuve officielle pour le jeu/version ciblé.
- `MISSING_IN_POKEMON_Z` : élément attendu dans la référence officielle ciblée mais absent des données Pokémon Z.
- `EXTRA_IN_POKEMON_Z` : élément présent dans Pokémon Z mais absent de la référence officielle ciblée.
- `MISMATCH` : élément présent des deux côtés, mais identité, forme, compatibilité, valeur ou effet diverge.
- `MISSING_IN_LIBRARY` : ressource visuelle obligatoire absente de la bibliothèque.
- `INCOMPLETE_IN_LIBRARY` : une partie des ressources obligatoires d'une forme est présente, mais la couverture est incomplète.
- `SECONDARY_ONLY` : constat appuyé uniquement par une source secondaire.
- `NOT_PUBLICLY_VERIFIABLE` : donnée non publiée ou non vérifiable dans les sources officielles consultées.
- `NOT_APPLICABLE` : élément non applicable à l'espèce, la forme ou la version.
- `REVIEW_REQUIRED` : ambiguïté de nom, forme, version, attribution ou preuve nécessitant une revue.

Ne jamais classer une information comme manquante uniquement parce qu'elle n'apparaît pas sur une page officielle qui ne publie pas cette donnée.

## Livrables

1. Référentiel des jeux/versions officiels retenus, sources, dates de consultation et limites.
2. Inventaire des CT Pokémon Z et correspondance CT-capacités.
3. Comparaison versionnée des CT, paramètres, effets et compatibilités par Pokémon.
4. Rapport des effets runtime des capacités Pokémon Z, avec fichiers et preuves de code.
5. Audit des talents : présence, attribution, effets officiels, conditions et comportement runtime.
6. Matrice visuelle espèce/forme × ressources obligatoires présentes dans la bibliothèque.
7. Liste des espèces complètes/incomplètes selon la règle de couverture de toutes les formes requises.
8. Rapports Markdown lisibles et fichiers JSON structurés, avec sources, versions, dates et statuts.

## Règles de sécurité documentaire

- Ne jamais modifier `assets/pokemon-z/source-data/` ni les fichiers originaux de la bibliothèque.
- Ne pas importer automatiquement des données ou ressources externes.
- Ne pas écraser les variantes graphiques distinctes.
- Conserver les chemins, identifiants, empreintes et provenances utiles.
- Ne jamais inventer une CT, une capacité, un talent, un effet, une compatibilité ou une forme.
- Séparer les preuves officielles, les constats runtime Pokémon Z et les sources secondaires.
- Signaler les écarts avant toute décision de correction.
- Ne pas modifier le scénario ni résoudre les incohérences qui relèvent de Lia numéro deux.

## Ordre d'exécution

1. Finaliser l'inventaire des CT Pokémon Z et construire le référentiel officiel versionné.
2. Auditer les paramètres et effets réels des capacités, en inspectant le code runtime.
3. Comparer les compatibilités CT par Pokémon et par forme.
4. Auditer séparément les talents, leurs attributions et leurs effets runtime.
5. Réaliser l'audit visuel des formes directement depuis la bibliothèque.
6. Générer les rapports et une synthèse des lacunes vérifiées.

L'audit des apprentissages par niveau, œuf, tuteur ou autres méthodes n'est pas inclus dans ce plan. Les rapports historiques correspondants sont conservés, mais ne doivent pas élargir le périmètre de ce travail.

## Limite actuelle des références officielles publiques pour les CT

Le contrôle des pages officielles disponibles confirme une limite documentaire importante :

- Le glossaire officiel Pokémon définit les notions de TM, Accuracy, PP et Ability, mais ne publie pas un catalogue exhaustif des CT d'un jeu donné, leurs paramètres complets ou la compatibilité CT de chaque Pokémon : https://www.pokemon.com/us/play-pokemon/about/video-game-glossary
- Le communiqué officiel de lancement de Pokémon Scarlet/Violet décrit la TM Machine, la fabrication des CT et leur disponibilité progressive, mais ne fournit pas la liste complète des CT, leurs numéros, leurs effets détaillés ni les compatibilités par espèce : https://press.pokemon.com/en/releases/NEW-POKEMON-PICNICS-AND-MORE-REVEALED-FOR-THE-POKEMON-SCARLET-AND-POKE

En conséquence, ces pages peuvent justifier les définitions générales et le fonctionnement global du système, mais **ne peuvent pas servir de preuve officielle pour chaque ligne du catalogue CT**. Les paramètres, effets ou compatibilités qui ne sont pas publiés officiellement doivent être marqués `NOT_PUBLICLY_VERIFIABLE` jusqu'à ce qu'une preuve officielle adaptée soit disponible (par exemple une vérification directe dans le jeu officiel ciblé ou un guide officiel pertinent). Les sources techniques communautaires peuvent être conservées comme références secondaires, clairement étiquetées, mais ne doivent jamais être présentées comme officielles.

