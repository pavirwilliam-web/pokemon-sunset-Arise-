# Arbres et végétation ligneuse — index vérifié visuellement

Les fichiers sources restent dans `assets/reunion-dx/library/Graphics/Characters/`. Ce document référence les originaux sans dupliquer les binaires.

## Arbres inspectés

| Fichier | Observation visuelle | Classement |
|---|---|---|
| `Object tree 1.png` | Planche de sprites d'arbre feuillu vert, avec plusieurs états/éléments de végétation | Arbre générique ; biome à déterminer selon les cartes |
| `Object tree 2.png` | Planche de petits arbres conifères verts | Candidat montagneux/tempéré ; pas assez spécifique pour être enneigé sans variante adaptée |
| `Water-Tree.png` | Arbre/îlot entouré d'eau | Aquatique ou côtier (biomes candidats non retenus actuellement) |
| `Water-Tree_transparent.png` | Même motif avec transparence | Aquatique ou côtier |
| `Water-Tree (1).png` | Variante à comparer avec les deux précédents | À vérifier ; ne pas supposer qu'il s'agit d'un doublon |

## Arbres à baies : 135 fichiers

Le dossier source contient 135 fichiers commençant par `berrytree` :
- 131 sprites de baies/arbustes fruitiers, déclinés par type de baie et par conventions de nommage avec ou sans underscore ;
- 4 états génériques : `berrytreedamp.png`, `berrytreedry.png`, `berrytreeplanted.png`, `berrytreewet.png`.

L'inspection d'échantillons (Aguav, Cheri, Figy, Pinap, Persim, Watmel, Kee, Maranga et Roseli) montre des petites plantes à baies et leurs états de croissance, pas 135 arbres de grande taille.

**Classement recommandé :** conserver cette famille dans la catégorie végétation / cultures à baies, comme décoration polyvalente. Ne pas l'affecter exclusivement à la jungle, au désert, à la neige ou à l'automne. Les 135 fichiers restent à contrôler pour repérer les variantes et doublons exacts.

## Affectation aux cinq biomes retenus

- Neige : rechercher des conifères enneigés ou des arbres à feuillage hivernal ; aucun n'est confirmé dans ce lot inspecté.
- Montagne : `Object tree 2.png` est un candidat conifère générique, à valider par contexte de carte.
- Automnal : aucun arbre automnal confirmé dans ce lot.
- Jungle : `Object tree 1.png` est trop générique pour être qualifié de tropical sans inspection plus large.
- Désert : aucun cactus ni arbre xérophyte confirmé dans ce lot.

Aucune ressource n'a été déplacée ou modifiée. Les chemins sources restent les références officielles de la bibliothèque.
