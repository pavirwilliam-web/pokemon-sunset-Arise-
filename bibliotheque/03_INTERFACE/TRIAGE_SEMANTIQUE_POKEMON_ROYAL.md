# Triage sémantique initial — interface Pokémon Royal

Date : 23 décembre 2026  
Dépôt : `pavirwilliam-web/pokemon-sunset-Arise-`  
Statut : inventaire structurel effectué ; classement visuel détaillé encore requis avant toute promotion Phaser.

## Périmètre et règle de prudence

Ce triage porte sur les **1 141 entrées** actuellement classées `interface_candidate` dans le manifeste des copies physiques. Il s'agit d'un triage par arborescence et noms de fichiers, pas d'une validation visuelle de chaque image.

Aucun fichier source n'a été supprimé, déplacé ou modifié dans `assets/ui/pokemon-royal/extracted-staging/`. Aucune ressource n'est promue dans l'interface active du jeu par ce document. Les copies physiques restent dans leur classement actuel. Les 32 ressources de combat et les 2 visuels titre/démarrage déjà exclus restent archivés séparément.

## Répartition exacte des 1 141 candidats

| Famille | Fichiers | Première lecture |
|---|---:|---|
| `Graphics/Animations` | 704 | Mélange d'effets de capacités/combat, d'effets d'environnement et d'animations de terrain ; ne pas assimiler à de l'UI. |
| `Graphics/Transitions` | 165 | Masques de transition, compositions VS, présentations de Ligue et effets de badges. |
| `Graphics/Pictures` | 126 | Mélange d'éléments d'interface, icônes illustrées, fonds de type, effets et illustrations de jeu. |
| `Graphics/Windowskins` | 111 | Cadres de fenêtres, dialogues, choix et variantes de style ; famille UI prioritaire. |
| `Graphics/Icons` | 16 | Icônes de poches du sac et directions ; famille UI prioritaire. |
| `Fonts` | 17 | Polices candidates ; vérifier rendu, couverture des caractères et conditions d'utilisation avant intégration. |
| Manifeste et README | 2 | Métadonnées de staging, pas des ressources graphiques. |
| **Total** | **1 141** | |

## Images — 126 fichiers dans Graphics/Pictures

Le nom et le chemin permettent les regroupements suivants :

- **28 icônes de Poké Balls** : `Graphics/Pictures/Balls/`.
- **18 fonds de types** : `Graphics/Pictures/FondosTipos/`, un par type.
- **9 visuels de médailles** : `Medallas0.png` à `Medallas8.png`.
- **22 images de trames de vent** : `FrameViento1.png` à `FrameViento22.png`.
- **16 autres ressources à dominante effet/transition** : écrans blanc/noir/gris, flash, soleil, turbo, vent et impacts.
- **33 ressources diverses à inspecter** : comprennent notamment des flèches, `expicon.png`, `keyitembg.png`, `objeto_nuevo*.png`, des fonds d'aide, des visuels d'introduction d'arène, des illustrations de légende Galar, des feux d'artifice et des éléments de pas/vélo.

Ces groupes sont un premier tri par chemin/nom ; l'aspect et l'usage réel doivent être confirmés par aperçu. Les illustrations Galar et les images de décor/effet ne doivent pas être prises automatiquement pour des panneaux UI.

## Animations — 704 fichiers dans Graphics/Animations

Le nom permet d'isoler **13 candidats d'animation de terrain/overworld** à examiner en premier :

- `Follower_ComeInOut.png`
- `Follower_Emote1.png`, `Follower_Emote2.png`, `Follower_Emote3.png`
- `Pokemon-Follow.png`
- `Overworld dust and grass.png`, `Overworld dust and grass azul.png`, `Overworld dust and grass yellow.png`
- `Overworld exclaim.png`
- `OBJ_arbol_corte_anim.png`
- `OBJ_golpe_roca_anim.png`
- `megaevo_OW.png`, `megaevo_OW_blanco.png`

Les **691 autres animations** ne sont pas automatiquement des éléments d'interface. Les noms comprennent de très nombreuses capacités, attaques, effets de statut et animations de combat. Elles restent candidates dans le manifeste pour ne rien perdre, mais doivent être triées visuellement et fonctionnellement entre effets de combat, effets d'environnement, retours visuels UI et ressources indéterminées. Une animation de capacité n'est pas un panneau UI simplement parce qu'elle s'affiche pendant un combat.

## Transitions — 165 fichiers dans Graphics/Transitions

Les noms indiquent plusieurs sous-familles, avec chevauchements entre les regroupements :

- **46 noms de famille Ligue** (`League_*`) : fonds et logos de présentation de Ligue. À considérer comme présentation d'écran/transition, pas comme fonds ou sols de combat.
- **75 noms liés aux compositions VS/champion** : éléments de composition d'affrontement, portraits/fonds/barres/éclats ; ce total inclut une partie des ressources `League_*`.
- **13 noms liés aux badges** : effets et séquences d'obtention de badge.
- **22 noms correspondant à des masques ou transitions génériques** : formes noires, variantes normales, Battle/Image et volets ; certains noms recoupent d'autres sous-familles.
- **15 autres noms** : éléments de transition ou de présentation à examiner.

Ces ressources restent dans le périmètre d'interface Royal décidé par le propriétaire, à l'exception des véritables fonds/sols/plateformes de combat déjà écartés. Les compositions VS et les présentations de Ligue sont des écrans de présentation ; ne pas les exclure comme battlegrounds.

## Familles UI prioritaires

1. **Windowskins (111)** : examiner les cadres, dialogues, choix et variantes ; regrouper les doublons visuels sans supprimer les originaux.
2. **Icons (16)** : vérifier les huit icônes de poche et les huit directions ; noter leur usage réel.
3. **Fonts (17)** : identifier les polices réellement utilisées par l'interface et tester les caractères français avant conversion/intégration.
4. **Pictures (126)** : distinguer les éléments de menu/service (flèches, exp, nouvel objet, fond d'aide, fonds de type, balles) des illustrations, effets et visuels de présentation.
5. **Transitions (165)** : séparer masques génériques, transitions de présentation VS/Ligue et éléments d'effets de badges.
6. **Animations (704)** : traiter séparément les 13 candidats overworld et les effets de combat/environnement/UI restants.

## Prochaine opération technique

Créer des planches-contact par famille (Windowskins, Icons, Pictures, Transitions, puis Animations par lots) et établir un registre visuel avec les champs :

- chemin source et SHA-256 ;
- aperçu/description observée ;
- rôle fonctionnel confirmé ;
- catégorie : UI / présentation VS-Ligue / effet combat / overworld / environnement / illustration / inconnu ;
- candidat Phaser : oui / adaptation nécessaire / non ;
- éventuel doublon et ressource de remplacement ;
- statut de vérification des droits et crédits.

**Ne pas modifier le script de synchronisation pour déplacer les 691 animations restantes à ce stade.** Leur présence dans le staging ne vaut pas validation UI, et leur déplacement prématuré risquerait de masquer des ressources utiles. Les décisions de classement physique viendront après inspection visuelle, avec copies et SHA-256 contrôlés.
