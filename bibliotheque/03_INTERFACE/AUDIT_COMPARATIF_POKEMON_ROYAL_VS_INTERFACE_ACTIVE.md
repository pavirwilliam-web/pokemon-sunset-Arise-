# Audit comparatif — migration de l'interface Pokémon Royal

Date : 23 décembre 2026  
Branche : `main`  
Source : Pokémon Royal v0.1.14, archive SHA-256 `451817369816245566e28c84ad078ca8781a863e2711048f49583c56fbd3ba62`  
Run d'extraction : [51400695520](https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/51400695520) — succès, toutes les étapes terminées.

## 1. Conclusion opérationnelle

**L'extraction Royal est réussie, mais le lot ne constitue pas un remplacement complet et direct de l'interface active.** Le manifeste contient 1 173 fichiers, dont une grande partie ne sont pas des écrans ou composants de menu : animations d'attaques, transitions de combat, écrans VS, éléments de ligue, fenêtres de dialogue de plusieurs générations, polices et ressources décoratives.

Aucun fichier actif n'a été écrasé. Le staging et sa copie bibliothèque sont conservés. Il serait incorrect de remplacer en bloc les 122 fichiers Galar/Montmoguri ou les compléments Pokémon Z par les 1 173 fichiers Royal.

## 2. Workflows d'interface retrouvés

| Workflow | Rôle | Constat |
|---|---|---|
| `.github/workflows/import-galar-ui-and-pokesprite.yml` | Import Montmoguri/Galar + PokéSprite | Présent ; importe les ressources dans `assets/ui/galar/montmoguri/` et les items dans leurs dossiers dédiés. |
| `.github/workflows/assemble-galar-first-interface.yml` | Catalogue/assemblage des compléments Pokémon Z | Présent ; classe les compléments dans `assets/ui/sunset-arise/complements/pokemon-z/`. |
| `.github/workflows/stage-pokemon-royal-interface.yml` | Extraction du projet Royal | Run 51400695520 vérifié : succès. Staging seulement, aucun remplacement. |

Les deux premiers workflows ne doivent pas être relancés aveuglément : ils reconstruisent leurs dossiers d'import et peuvent supprimer puis recréer leurs propres dossiers cibles. Le workflow Royal, lui, refuse un staging déjà présent.

## 3. Inventaire Royal vérifié dans le manifeste

| Famille | Fichiers | Interprétation |
|---|---:|---|
| `Graphics/Pictures` | 128 | Images de présentation et composants divers ; pas un ensemble d'écrans complets de menu. |
| `Graphics/Windowskins` | 111 | Cadres de dialogue/choix et variantes de plusieurs générations. |
| `Graphics/Transitions` | 189 | Transitions de combat, VS, ligue, badges et effets de passage. |
| `Graphics/Icons` | 16 | 8 icônes de poches du sac + 8 directions de boussole. |
| `Graphics/Animations` | 712 | Principalement planches d'animations d'attaques/effets ; ne pas les classer comme menus UI par défaut. |
| `Fonts` | 17 | Polices du jeu et fichiers de documentation/outils présents dans le paquet ; chaque police doit être identifiée avant usage runtime. |
| **Total** | **1 173** | 1 154 PNG, 2 GIF et 17 TTF. |

### Ce que les noms confirment déjà

- Les 16 icônes sont des icônes de poche et de direction ; elles ne remplacent pas les ensembles de boutons, états et catégories de l'interface Galar.
- Les 111 fenêtres contiennent notamment `Window.png`, `Windowskin.png`, des variantes `choice`, `speech dp`, `speech hgss`, `speech pl`, ainsi que des cadres de panneaux. Ce sont des candidats de remplacement pour les cadres de dialogue, mais il faut choisir une famille cohérente et vérifier les dimensions/coins avant de remplacer les cadres existants.
- Les 189 transitions incluent `Battle.png`, `battle1.png` à `battle4.png`, des masques de transition, et de nombreux éléments `vs` / `League_*`. Ils peuvent remplacer/compléter les transitions Pokémon Z, mais ne remplacent ni le sac, ni l'équipe, ni le PC.
- Les 128 Pictures contiennent les icônes de Poké Balls, fonds par type, médailles, éléments de présentation Galar, séquences d'introduction de gym, overlays et ressources diverses. Les noms inspectés ne démontrent pas une série complète de fonds et panneaux pour sac, équipe, stockage et résumé.
- Les 712 animations sont à traiter comme ressources d'animation de combat/effets jusqu'à preuve contraire ; elles ne sont pas à copier dans les dossiers de menus.

## 4. Comparaison avec l'interface active

### Galar/Montmoguri — 122 fichiers

Chemin runtime : `assets/ui/galar/montmoguri/`

Familles existantes : sac, équipe, stockage/PC, résumé Pokémon, fenêtres de texte, icônes de types, popup de carte, éléments communs et polices/chiffres.

- Plusieurs éléments Galar sont en formats `.bin` / `.pal` issus de l'environnement source ; un PNG Royal ne peut pas les remplacer en place sans adaptation de format et de code.
- La famille Galar couvre les composants de sac, équipe, PC et résumé les plus importants. Les noms du lot Royal ne fournissent pas de remplaçant direct confirmé pour ces quatre familles.
- Le résumé Galar contient des éléments Téra/Dynamax ; les éléments Téra sont exclus du jeu et les éléments Dynamax/Gigamax ne sont pas adoptés. Les retirer ou les remplacer doit faire partie d'une adaptation ciblée, pas d'une copie aveugle.

### Compléments Pokémon Z — 45 fichiers sélectionnés

Chemin runtime : `assets/ui/sunset-arise/complements/pokemon-z/`

Ils couvrent surtout des fragments de combat, menu Pause, fond de Pokédex, fenêtres et transitions. Royal possède des candidats pertinents pour certaines transitions et fenêtres, mais aucune correspondance automatique de remplacement n'est prouvée par le nom seul.

### Correspondances directes

Aucun remplacement 1:1 ne doit être fait sur la seule égalité de nom. Les trois recouvrements de noms précédemment repérés ne constituent pas une preuve d'équivalence de rôle, de dimensions ou de rendu. Une correspondance doit être établie par fonction et vérification visuelle.

## 5. Matrice de décision provisoire

| Zone actuelle | Candidats Royal | Décision |
|---|---|---|
| Sac Galar | Icônes de poches `bagPocket1..8`, quelques images génériques | Complément possible seulement ; aucun remplacement complet du sac. |
| Équipe / party menu Galar | Aucun écran complet équivalent identifié dans Pictures | Conserver Galar. |
| PC / stockage Galar | Aucun ensemble complet de boîtes/stockage identifié | Conserver Galar. |
| Résumé Pokémon Galar | Fonds par type et composants isolés possibles | Conserver Galar ; examiner les images individuellement et exclure Téra. |
| Fenêtres / dialogues | 111 Windowskins | Candidats de remplacement prioritaires ; choisir une famille et vérifier chaque skin. |
| Transitions Pokémon Z | 189 transitions Royal | Candidats de remplacement/complément prioritaires après contrôle visuel et exclusion des éléments propres aux personnages/ligues non retenus. |
| Combat Pokémon Z | Animations et transitions Royal, mais les animations de mouvements ne sont pas des panneaux UI | Conserver les panneaux Z ; sélectionner séparément les effets/animations Royal si utiles. |
| Types / Pokédex / HUD | Fonds par type, quelques images génériques | Couverture partielle seulement ; pas d'écran complet certifié. |
| Polices | 17 TTF | Identifier les polices de jeu réellement utilisées ; ne pas importer les polices de documentation/outils. |

## 6. Règles de migration

1. Le dossier source Royal reste immuable dans `assets/ui/pokemon-royal/extracted-staging/` et sa copie miroir dans la bibliothèque.
2. Les fichiers Galar et Pokémon Z actuels restent intacts jusqu'à validation de chaque famille.
3. La future promotion se fera dans un dossier runtime Royal dédié, puis les références de l'application seront basculées après adaptation ; pas d'écrasement de fichiers binaires Galar par des PNG.
4. Conserver pour chaque ressource promue : chemin source, rôle fonctionnel, SHA-256, dimension, décision (retenue/rejetée/à vérifier) et référence de crédit.
5. Exclure les éléments Téracristallisation ; ne pas adopter automatiquement Dynamax/Gigamax, concours ou mini-jeux.
6. Ne pas confondre les 712 animations de mouvements avec des éléments de menu.
7. Avant toute bascule globale, vérifier le rendu web et mobile et conserver un rollback simple vers Galar/Pokémon Z.

## 7. Prochaine action concrète

Commencer par un contrôle visuel ciblé des **Windowskins Royal** et des **Transitions Royal**, car ce sont les deux familles où un remplacement fonctionnel paraît le plus plausible. Établir une sélection de fichiers précise avec dimensions et SHA-256. Ensuite, examiner les 128 Pictures pour identifier les vrais éléments de menu/HUD/sac/équipe/PC/résumé. Ne promouvoir les ressources qu'après ce tri.

**Statut :** extraction terminée ; comparaison structurelle faite ; remplacement non effectué ; anciennes interfaces préservées.


## 8. Préparation du contrôle visuel des Windowskins et Transitions — 23 décembre 2026

Un script et un workflow dédiés ont été ajoutés :

- Script : `scripts/interface/build_pokemon_royal_ui_visual_audit.py`
- Workflow : `.github/workflows/pokemon-royal-ui-visual-audit.yml`
- Run : [51413374066](https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/51413374066)

Le script doit générer des planches de contact pour les 111 Windowskins et 189 Transitions, avec transparence sur damier, nom de fichier, dimensions et comparaison SHA-256 / taille contre le manifeste. Les images sources sont lues uniquement et ne sont jamais modifiées.

**État au moment de cette mise à jour :** le workflow a démarré, mais le job est encore à l'étape Checkout. Aucun artifact de planches n'est encore disponible. L'examen visuel humain des 300 fichiers n'est donc pas déclaré terminé et aucune ressource n'est approuvée au remplacement à ce stade.

Le remplacement global reste interdit tant que les planches ne sont pas générées, examinées et reliées à une matrice de compatibilité par fonction.
