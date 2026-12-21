# Audit des animations de combat et des bruitages — Pokémon Sunset Arise

**Date :** 21 décembre 2026  
**État :** critères corrigés selon les précisions du propriétaire ; recherche des sources en cours.

## 1. Critères de référence validés

Les animations visuelles et les bruitages d'attaques suivent deux règles différentes.

### Animations visuelles des attaques
- Objectif : couvrir les attaques des générations 1 à 9.
- Priorité aux animations issues des jeux Pokémon ou fidèlement adaptées en pixel art / style DS, y compris lorsqu'une animation de génération récente a été recréée dans ce style.
- Si aucune adaptation pixel art convenable n'existe pour une attaque, utiliser comme référence l'animation des jeux jusqu'à la génération 5.
- Ne pas substituer automatiquement une animation 3D récente à une animation pixel art recherchée.
- Cataloguer par ID d'attaque, avec variantes et exceptions, et non par espèce.

### Bruitages propres aux attaques
- Référence sonore : génération 9 (Écarlate/Violet).
- Chercher un son distinct pour chaque attaque lorsque le jeu en possède un ; consigner les sons partagés, absents ou contextuels.
- Les bruitages des générations 1 à 7 trouvés dans des packs communautaires sont des références secondaires, pas le choix final demandé.

### Sac et navigation
- Référence demandée : jeux Pokémon sur Wii U.
- Cela concerne ouverture/fermeture, navigation, déplacement du curseur, changement de catégorie ou d'objet, sélection, validation, annulation et transitions.
- **Jeu Wii U exact à confirmer** : les jeux Pokémon Wii U ne proposent pas tous un sac d'objets comparable à celui des RPG principaux. Ne pas remplacer cette référence par la Gen9 ni supposer qu'il s'agit d'un jeu Wii/3DS.

## 2. Ressources déjà présentes dans le dépôt

Le dépôt contient :
- les données Gen9 des attaques, capacités, objets et effets dans `data/battle/gen9_battle_database.json` ;
- les comportements de combat documentés et les sources de simulation Pokémon Showdown épinglées ;
- six bruitages génériques de combat sous `assets/audio/sfx/` ;
- trois cues originaux : découverte shiny, super efficace et coup critique ;
- les cris Pokémon Gen1–9 sous `assets/audio/pokemon-cries/pokeapi/`.

Cela ne constitue pas une bibliothèque d'animations visuelles par attaque ni de sons Gen9 individuels. Les sprites animés de Pokémon ne sont pas des animations d'attaques.

## 3. Premières sources candidates identifiées — non importées

| Source candidate | Couverture annoncée | Évaluation par rapport au besoin |
|---|---|---|
| Gen 9 Move Animation Project (Pokémon Essentials) | Animations de mouvements Gen1–9, héritage de Reborn/Gen8 et contributions communautaires | À examiner pour réutiliser ou adapter en pixel art ; ce n'est pas une reproduction officielle garantie des animations DS. |
| EBDX move & common animation pack | Environ 95 % des mouvements standards dans le format Pokémon Essentials/EBDX | Candidate pour étudier les animations communes et les effets, mais vérifier style, versions, licence et autorisation de redistribution. |
| Gen 3 Move Animation Pack | Plus de 100 animations annoncées, dont 89 mouvements Gen1–3 et effets communs | Bonne référence pixel art rétro ; couverture partielle seulement. |
| Gen 9 Move Animations Pack V22 | Projet en cours visant plus de 900 mouvements, style de base Gen4 Essentials | Peut aider à combler les mouvements récents en style rétro, mais couverture incomplète et statut/licence à vérifier. |
| BellBlitzKing — Pokémon SFX Gen1–7 | Collection annoncée de sons d'attaques de plusieurs générations | Ne correspond pas à la priorité sonore Gen9 ; utile uniquement comme référence de comparaison si nécessaire. |
| Pokémon Showdown client | Animations de combat web et effets visuels programmés | Pas une banque d'animations pixel art officielles DS ; examiner le code, les médias, la licence et la faisabilité d'adaptation séparément. |

Aucune de ces sources n'est déclarée importée. Les pages communautaires décrivent des ressources de fan games et ne prouvent pas à elles seules un droit de redistribution dans Sunset Arise. Les licences, crédits, conditions d'usage et formats doivent être vérifiés avant toute copie.

## 4. Autres familles à acquérir

### Talents
- Animation / signal visuel d'activation et bruitage associé.
- Déclenchements successifs, effets persistants et conditions spéciales.

### Poké Balls et cycle du Pokémon
- Lancer, ouverture, sortie du Pokémon, rappel et retour dans la Ball.
- Capture : absorption, fermeture, secousses, échec et réussite.
- Envoi d'un Pokémon après changement volontaire ou K.-O.
- Pour chaque étape, séparer animation et son.

### Statistiques et états
- Hausse et baisse de chaque statistique, changements multiples.
- Statuts majeurs, protections, immunités, précision/esquive et effets volatils.
- Son associé lorsqu'il existe dans la référence retenue.

### Objets en combat
- Animation du dresseur/de l'objet, application sur le Pokémon et son correspondant.
- Distinguer soins, soins de statut, réanimation, boosts, Balls et objets tenus.

## 5. Registre par attaque et contrôle qualité

Pour chaque attaque retenue dans la base Gen9, enregistrer :
- ID stable, nom FR/EN et génération d'introduction ;
- animation : jeu/génération de référence, style, format, dimensions, durée et cadence ;
- son : référence Gen9, format, durée et éventuel son partagé ;
- synchronisation : départ, projectile, impact, dégâts et fin ;
- variantes : lanceur, cible, allié/adversaire, cible simple/multiple, terrain, météo et formes ;
- source, auteur, commit/version, licence ou autorisation déclarée, crédits et checksum ;
- statut : à rechercher, trouvé, droits à vérifier, importé, contrôlé, intégré.

## 6. Méthode d'acquisition

1. Établir la liste exacte des attaques depuis la base Gen9 existante.
2. Chercher les animations pixel art DS/rétro pour les attaques Gen1–9 ; pour les mouvements sans adaptation appropriée, retenir les références de jeux jusqu'à Gen5.
3. Chercher séparément les bruitages Gen9 par ID d'attaque.
4. Étudier les ressources communautaires candidates, sans confondre compatibilité Pokémon Essentials et compatibilité avec notre moteur navigateur/Android.
5. Vérifier la provenance, les droits, les crédits et les conditions de redistribution avant import.
6. Importer les lots validés avec versions épinglées, manifestes, checksums et contrôles de doublons.
7. Documenter les conversions ; ne pas prétendre que les fichiers sont joués par le moteur avant intégration et tests.

Pour les ressources extraites des jeux Pokémon, toute autorisation rapportée par le propriétaire doit être consignée avec son périmètre exact ; la licence d'un outil d'extraction ne couvre pas automatiquement les fichiers extraits.

## 7. Ressources audio existantes — portée réelle

| Ressource | Portée |
|---|---|
| `sfx-attack.ogg`, `sfx-block.ogg`, `sfx-damage.ogg`, `sfx-command.ogg`, `sfx-turn-end.ogg`, `sfx-charge.ogg` | Six effets génériques, pas un son par attaque |
| `shiny-discovery.wav`, `super-effective.wav`, `critical-hit.wav` | Trois cues originaux |
| `assets/audio/pokemon-cries/pokeapi/` | Cris de Pokémon, pas sons d'attaques |

La provenance des six effets génériques et des trois cues originaux est dans `docs/third-party/community-battle-sfx/PROVENANCE.md`.

## 8. Statut

- Les données/règles de combat sont présentes ; elles ne constituent pas les animations.
- Aucun pack d'animations d'attaques ou de sons individuels Gen9 n'est marqué comme importé par cet audit.
- Les candidats listés ci-dessus sont des pistes de recherche, pas des acquisitions validées.
- La référence Wii U pour le sac/navigation reste à préciser par le titre exact du jeu.
- Aucun branchement au moteur audio/animation n'est revendiqué.
