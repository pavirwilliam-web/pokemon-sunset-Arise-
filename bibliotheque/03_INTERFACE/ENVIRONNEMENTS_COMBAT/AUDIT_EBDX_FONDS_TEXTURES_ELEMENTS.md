# Audit EBDX — fonds, textures et éléments

Date : 23 décembre 2026  
Projet : Pokémon Sunset Arise  
Statut : inventaire et échantillonnage visuel ; aucune ressource n'est promue comme décor actif.

## 1. Dossier `Battlebacks/base/` — 4 textures

| Fichier | Observation visuelle | Rôle candidat | Décision actuelle |
|---|---|---|---|
| `Concrete.png` | Surface grise, texture de sol en perspective | Sol béton / intérieur / arène | Candidat à adapter, rendu lissé à harmoniser |
| `Dirt.png` | Surface ocre, texture de terre en perspective | Sol terre / terrain sec | Candidat à adapter |
| `Puddle.png` | Surface d'eau avec bordure irrégulière | Eau peu profonde / flaque | Candidat à tester en couche ou sol |
| `Water.png` | Surface d'eau bleue avec bordure d'horizon | Eau / surface aquatique | Candidat à tester en couche ou sol |

Ces quatre fichiers sont des textures de surface, pas des fonds de scène autonomes. Les essais Phaser devront vérifier le raccord des bords, le tiling, l'échelle et l'absence de couture.

## 2. Dossier `Battlebacks/battlebg/` — 24 fonds PNG

Les aperçus des 24 fonds PNG montrent majoritairement des scènes complètes en perspective, avec un rendu lissé/3D. Ils ne correspondent pas directement à la direction pixel-art Rouge/Bleu du projet. Ils restent des références/candidats, pas des choix actifs.

| Fichier | Famille visuelle observée | Orientation de classement |
|---|---|---|
| `Area0.png` | Prairie avec arbres et cristaux décoratifs | Extérieur spécial / scène événementielle ; effets cristallins à dissocier si besoin |
| `Cave.png` | Grotte brune éclairée | Grotte standard |
| `CaveDark.png` | Grotte sombre bleutée | Grotte nocturne/sombre |
| `Cavern0.png` | Grotte bleutée avec cristaux | Grotte spéciale / référence visuelle cristalline |
| `Champion.png` | Arène claire aux tons chauds | Arène / combat majeur |
| `City.png` | Sol urbain avec silhouette de ville | Ville / extérieur urbain |
| `DanceFloor.png` | Sol sombre de salle | Salle / scène spéciale |
| `Darkness.png` | Fond bleu-noir abstrait | Scène obscure / transition spéciale |
| `Field.png` | Prairie ouverte et horizon | Extérieur / plaine |
| `Forest.png` | Sol de forêt sombre | Forêt |
| `IndoorA.png` | Sol intérieur clair | Intérieur A |
| `IndoorB.png` | Sol intérieur gris quadrillé | Intérieur B |
| `IndoorC.png` | Sol intérieur rouge clair | Intérieur C |
| `Mountain.png` | Sol de montagne/terre ocre | Montagne / terrain rocheux |
| `Net.png` | Arène numérique turquoise | Arène technologique |
| `Pitchblack.png` | Image noire unie | Fond de noir absolu ; usage spécifique à confirmer |
| `Rocket.png` | Sol rouge sombre | Scène spéciale / équipe Rocket selon provenance |
| `Sand.png` | Désert sableux | Désert |
| `Sapphire.png` | Arène bleue froide | Arène aquatique / scène spéciale |
| `Sky.png` | Horizon ciel et plaine | Ciel / hauteur / scène aérienne |
| `Snow.png` | Plaine enneigée | Neige |
| `Space.png` | Champ d'étoiles | Espace / scène cosmique |
| `Underwater.png` | Fond sous-marin profond | Sous-marin |
| `Water.png` | Surface d'eau et rochers | Eau / côte ou zone aquatique |

`Teracristal.png` est conservé hors de ce lot des 24 fonds actifs : il reste une référence spéciale pour les futurs antres de Méga Férox. `Test.gif` reste `review_only` et n'est pas compté parmi les 24 PNG.

## 3. Dossier `Battlebacks/elements/` — 69 fichiers

Les noms ci-dessous sont classés par fonction probable. Les rôles marqués « à confirmer » reposent sur le nom ou un aperçu partiel ; il faudra contrôler le contenu, l'alpha, l'animation et le contexte du moteur source avant réutilisation.

### Couches de ciel, atmosphère et lumière

| Fichiers | Rôle probable |
|---|---|
| `skyDawn.png`, `skyDay.png`, `skyNight.png` | Ciels selon le moment de la journée |
| `cloud1.png`, `cloud2.png` | Nuages / couches atmosphériques |
| `fog.png`, `darkFog.png` | Brume et brume sombre |
| `dark001.png` à `dark006.png` | Variantes d'obscurcissement / ambiance sombre |
| `lightA.png`, `lightB.png`, `lightC1.png` à `lightC3.png`, `lightDecor.png` | Faisceaux, lueurs et décor lumineux |
| `shade.png`, `forestShade.png` | Ombres / ombrage de forêt |
| `sun.png`, `star.png`, `starfield-39.png`, `Space-3.png` | Soleil, étoiles et effets cosmiques |

### Décors naturels et éléments de terrain

| Fichiers | Rôle probable |
|---|---|
| `mountain.png`, `mountainB.png`, `mountainC.png` | Silhouettes ou couches de montagne |
| `tree.png`, `treeB.png`, `treeC.png`, `treePine.png` | Arbres et variantes |
| `rocks.png`, `pillars.png`, `pillars001.png`, `pillars002.png` | Rochers et piliers |
| `tallGrass.png`, `snow.png` | Herbes hautes et neige |
| `seaWeed.png`, `water0.png`, `water1.png` | Végétation sous-marine et couches d'eau |

### Décors, effets et animations divers

| Fichiers | Rôle probable |
|---|---|
| `decor.png`, `decor001.png` à `decor009.png`, `decor003a.png`, `decor003d.png` | Décors génériques / variantes ; contenu exact à contrôler individuellement |
| `bubble.png`, `bubbleDark.png`, `bubbleRed.png`, `bubblerainbow.png` | Bulles et effets de bulles |
| `cluster.png` | Groupe d'éléments / effet groupé, rôle exact à confirmer |
| `crowd.png`, `crowd_d.png` | Silhouettes de foule / public |
| `discoBg.png` | Décor ou effet de salle disco |
| `netfloor.png`, `netfloor2.png` | Sols/couches d'arène numérique |
| `bat1mini.png` | Petit élément graphique, rôle à confirmer |
| `deltarune.png` | Élément de crossover/référence externe ; ne pas intégrer sans décision spécifique |
| `matrix-27.png` | Grande texture/effet matriciel ; inspecter poids et usage avant toute sélection |
| `base001.png`, `base001a.png`, `base001c.png` | Variantes de grandes couches de base/effet ; rôle exact à confirmer |

### Contrôle visuel effectué sur échantillons

Les aperçus ont confirmé notamment : les trois `base001*` sont des couches larges d'effet, les `cloud1`/`crowd` sont des éléments séparés, `darkFog` est une texture atmosphérique sombre, `forestShade` est un masque/ombrage, `lightA` un faisceau lumineux, `mountain` une couche de relief, `pillars` un décor vertical, `seaWeed` un élément sous-marin et `skyDay` une couche de ciel. Les éléments blancs ou très transparents doivent être examinés sur fond contrasté pour lire correctement leur alpha.

Les fichiers `matrix-27.png` et `starfield-39.png` sont particulièrement volumineux (plusieurs mégaoctets). Leur taille et leur intérêt visuel devront être évalués avant conversion ou chargement simultané.

## 4. Compatibilité avec Sunset Arise

- Les fonds EBDX sont globalement lissés/3D, en décalage avec la référence principale pixel-art Rouge/Bleu. Ne pas les activer tels quels sans décision artistique.
- Les textures `base/` et les éléments `elements/` peuvent fournir des références de matière, de météo, de lumière et de décor ; une adaptation pixel-art sur copies peut être étudiée.
- Les éléments doivent être séparés par fonction et non empilés automatiquement : décor, météo, lumière, ombre, premier plan, animation et interface restent des couches distinctes.
- Les ressources spéciales `Teracristal.png`, `Test.gif`, `deltarune.png` et les grandes textures d'effet ne sont pas des choix actifs de décor de combat.

## 5. Prochaine étape technique

1. Lire les scripts/configurations EBDX d'origine pour identifier les dépendances exactes de chaque fond et de chaque élément.
2. Vérifier les dimensions, modes couleur, transparence et éventuelles animations des 69 éléments.
3. Créer une planche de contact complète avec fond contrasté pour tous les éléments transparents.
4. Proposer quelques compositions candidates (plaine, forêt, grotte, neige, eau, intérieur) en séparant fond, sol, plateformes et décor.
5. Comparer ces compositions aux ressources Pokémon Z et Re:Union DX Essentials avant de choisir une direction visuelle.

Les originaux restent intacts. Aucun fichier de ce dossier n'est encore déclaré prêt à être chargé dans le jeu.


## 6. Dépendances du moteur source : limite documentaire

Le dossier importé `assets/reunion-dx/library/` ne contient volontairement que des ressources graphiques. Son `README.md` confirme que scripts, plugins, exécutables, audio et fichiers runtime propriétaires n'ont pas été importés. Il n'est donc pas possible, à partir de cette bibliothèque seule, de confirmer les appels EBDX d'origine, les noms de paramètres, les coordonnées, les animations, les conditions météo ou les associations exactes entre chaque fond et ses éléments. Les catégories de ce document restent des classifications visuelles/probables, et non une reproduction certifiée du système EBDX.

Répartition des 69 éléments par familles de classement utilisées dans cet audit :
- 25 couches d'atmosphère, ciel, obscurité, lumière et effets cosmiques ;
- 16 éléments de terrain et de décor naturel ;
- 28 éléments divers, décoratifs, animés ou à rôle encore incertain.

Avant de reproduire le comportement du moteur source, il faudra s'appuyer sur une documentation EBDX autorisée ou sur des informations techniques fournies par le propriétaire. À défaut, le jeu implémentera ses propres manifests Phaser à partir des observations visuelles, sans prétendre reproduire les scripts d'origine.
