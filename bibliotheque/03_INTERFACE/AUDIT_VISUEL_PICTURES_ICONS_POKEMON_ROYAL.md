# Audit visuel des Pictures et Icons Pokémon Royal — 23 décembre 2026

## Résultat du contrôle technique

Workflow : https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/51414423652

Artifact : `pokemon-royal-ui-visual-audit` (run 51414423652).

- 128 fichiers `Graphics/Pictures` inspectés visuellement.
- 16 fichiers `Graphics/Icons` inspectés visuellement.
- Le workflow a terminé avec succès.
- Les fichiers sont marqués OK dans les planches : les tailles et empreintes SHA-256 concordent avec le manifeste.
- Aucun fichier source ni ressource active n'a été modifié.

## Sélection préliminaire — Pictures

### Candidats à étudier pour l'interface

- `fondo_poke_bug.png`, `fondo_poke_dark.png`, `fondo_poke_dragon.png`, `fondo_poke_electric.png`, `fondo_poke_fairy.png`, `fondo_poke_fighting.png`, `fondo_poke_fire.png`, `fondo_poke_flying.png`, `fondo_poke_ghost.png`, `fondo_poke_grass.png`, `fondo_poke_ground.png`, `fondo_poke_ice.png`, `fondo_poke_normal.png`, `fondo_poke_poison.png`, `fondo_poke_psychic.png`, `fondo_poke_rock.png`, `fondo_poke_steel.png`, `fondo_poke_water.png` : fonds colorés par type, potentiellement utiles aux fiches et écrans d'information. À intégrer uniquement après contrôle du cadrage, des dimensions et du rendu avec le code de l'interface.
- `FrameViento*.png) : éléments de cadre/ornement. Les variantes visibles sont des traits décoratifs fins, pas des fenêtres complètes ; utilisation possible comme décoration seulement après test.
- `Banda negra.png`, `Blanco.png`, `Blanco2.png`, `Negro.png`, `blackscreen.png`, `grayscreen.png) : fonds utilitaires/masques, pas des composants de menu autonomes.
- `Buscanodos.PNG`, `Fondo minar.png`, `helpadventurebg.png) : écrans ou éléments propres à des fonctionnalités particulières ; ne pas substituer aux menus globaux sans correspondance fonctionnelle démontrée.

### À exclure de la migration générale

- `Intro gym 1.png` à `Intro gym 8.png), `Titulo.PNG), `InicioVideo.PNG) : présentations et identité Pokémon Royal.
- `Medallas*.png) : progression/médailles de ce jeu.
- `Leyenda Galar*.png), `Waorldgible.png) : visuels de scène ou de présentation spécifiques.
- `impact*.png), `Fuegos artificiales*.PNG), `Viento*.gif), `VientoPrueba.gif), `LE.png), `keyitembg.png) : effets et éléments contextuels, pas des remplacements de menus génériques.
- `ball_*.png) : icônes/séquences de Poké Balls. Ressources candidates pour l'inventaire uniquement si le format de spritesheet et le système d'icônes cible sont compatibles ; elles ne remplacent pas les icônes d'objets générales.

## Sélection préliminaire — Icons

Les huit fichiers `bagPocket1.png` à `bagPocket8.png` sont des icônes de poches de sac (24×32, sauf `bagPocket7.png` en 32×32). Ce sont les candidats les plus directement liés à l'interface du sac.

Les huit fichiers `east.png`, `north.png`, `northeast.png`, `northwest.png`, `south.png`, `southeast.png`, `southwest.png`, `west.png` sont des flèches directionnelles (22×32). Elles ne doivent pas être confondues avec les icônes de navigation des menus sans vérifier leur usage dans le code.

## Décision de migration

Aucune copie/remplacement automatique n'est autorisé à ce stade. Les candidats sont identifiés visuellement, mais il reste à :

1. relier chaque candidat à un composant d'interface actif précis ;
2. vérifier les dimensions, le découpage, la transparence, le format et le mode de chargement attendu ;
3. vérifier que le style reste cohérent avec la direction artistique de Sunset Arise ;
4. préparer une migration réversible avec sauvegarde et possibilité de retour arrière.

Le lot Royal ne constitue pas une interface complète prête à remplacer Galar/Montmoguri ou les compléments Pokémon Z. Il apporte des composants ciblés, notamment des fonds de type et des icônes de poches de sac.

## Liens utiles

- Audit comparatif : https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/blob/main/bibliotheque/03_INTERFACE/AUDIT_COMPARATIF_POKEMON_ROYAL_VS_INTERFACE_ACTIVE.md
- Préparation migration : https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/blob/main/bibliotheque/03_INTERFACE/PREPARATION_MIGRATION_INTERFACE_POKEMON_ROYAL.md
- Workflow visuel : https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/51414423652
