# Climbing — Orbe d'Escalade d'Athan

**Projet :** Projet X (prototype web Top-Down)  
**Statut :** spécification reçue ; fichiers graphiques à déposer et vérifier.  
**Dossier cible :** `projet-x/web/assets/athan_orbs/climbing/`

## 1. Direction artistique

Orbe à identité Terre/Roche, et non feu : marron, terre cuite, ocre, éclats minéraux et cœur ambré lumineux. Elle doit évoquer l'accroche à une paroi, la roche et une énergie concentrée.

- Pixel art net, contours lisibles à petite échelle.
- Aucun texte, aucune UI, aucun décor.
- Fond transparent RGBA strict.
- Pas de flou photographique.
- Le corps de l'orbe reste cohérent avec Athan (32×48 px par frame) : cellule cible 32×32 px.
- Effets indépendants : cellule cible 64×64 px.
- Ancrage centré : (16,16) pour les cellules 32×32 ; (32,32) pour les cellules 64×64.
- Cadence conseillée : 10 à 12 FPS (80 à 100 ms/frame).
- Lecture de toutes les grilles : gauche à droite, puis haut en bas.

## 2. Fichiers attendus

| Fichier | Grille | Cellule | Dimensions totales | Frames |
|---|---:|---:|---:|---:|
| `orb.png` | 2 colonnes × 2 lignes | 32×32 | 64×64 | 4 |
| `activation.png` | 3 × 3 | 32×32 | 96×96 | 9 |
| `movement.png` | 4 × 2 | 32×32 | 128×64 | 8 |
| `effects.png` | 2 × 2 | 64×64 | 128×128 | 4 cases d'effet |
| `deactivation.png` | 3 × 3 | 32×32 | 96×96 | 9 |

Ces dimensions sont les dimensions cibles à contrôler sur les fichiers reçus. Ne pas redimensionner silencieusement une image qui ne correspond pas : signaler l'écart et demander validation. Si une correction est autorisée, utiliser nearest-neighbor et conserver la transparence.

## 3. Détail des animations

### `orb.png` — idle / pulsation
4 frames. Orbe stabilisée ; légère pulsation du cœur ambré entre les plaques de roche. Boucle douce.

### `activation.png` — transformation Athan → orbe
9 frames :
1–2. Étincelle / énergie au sol.
3–4. Dissolution d'Athan et tourbillon de fragments rocheux et poussière.
5–7. Convergence vers le cœur ambré et formation de la sphère minérale.
8–9. Stabilisation complète puis impulsion lumineuse d'accroche.

### `movement.png` — déplacement vertical sur paroi
8 frames en boucle : pulsation du cœur, légère rotation des éclats de pierre et traînée de poussière vers le bas. La séquence peut être inversée ou adaptée pour la descente si le résultat reste visuellement correct.

**Point à vérifier :** cette planche décrit un mouvement vertical. Elle ne prouve pas à elle seule que les déplacements vers le haut, le bas, la gauche et la droite sont correctement représentés. Inspecter les frames et décider si une rotation, un retournement ou des variantes directionnelles sont nécessaires. Ne pas simuler une direction si cela rend la poussière, les éclats ou l'accroche incohérents.

### `effects.png` — effets indépendants superposables
Grille 2×2 ; chaque case est un effet indépendant :
- Case 1 (haut gauche) : étincelles et éclats d'impact / accroche.
- Case 2 (haut droite) : fumée / poussière légère de paroi.
- Case 3 (bas gauche) : gravillons et poussière tombant pendant l'ascension.
- Case 4 (bas droite) : anneaux d'impulsion énergétique (démarrage / changement de direction).

**Important :** les quatre cases sont quatre images d'effet indépendantes, pas quatre animations complètes. Si un effet doit être animé, demander ou produire une spritesheet dédiée avec sa propre grille documentée.

### `deactivation.png` — retour orbe → Athan
9 frames :
1–2. Ralentissement et maintien de l'orbe.
3–5. Séparation des fragments rocheux vers l'extérieur et dilution du cœur ambré en poussière.
6–8. Reconstitution progressive de la silhouette d'Athan dans la spirale de particules.
9. Dissipation finale des dernières étincelles.

**Point à vérifier :** la silhouette d'Athan doit être rendue par le moteur ou par une ressource compatible avec le sprite réel d'Athan. Ne pas inventer une silhouette différente qui ne correspondrait pas au personnage.

## 4. Ordre de superposition

1. Arrière-plan : case 2 (fumée) et case 3 (poussière tombante), si actives.
2. Corps : une seule animation à la fois parmi `orb.png`, `activation.png`, `movement.png` et `deactivation.png`.
3. Premier plan : case 1 (étincelles) et case 4 (anneaux d'impulsion), si actives.

Les effets doivent pouvoir être activés séparément. Ne pas afficher les quatre effets en permanence.

## 5. Contrat d'intégration

Pendant l'état `climbing`, remplacer uniquement le rendu visuel d'Athan par l'orbe et ses effets.

Ne pas remplacer ni réinitialiser :
- la position logique du joueur ;
- sa direction ;
- les commandes clavier ou tactiles ;
- la caméra ;
- l'état général du déplacement ;
- les autres systèmes du prototype.

La mécanique d'escalade déterminera séparément les surfaces autorisées, les collisions et les règles de déplacement. Les sprites ne doivent contenir aucun mur, sol ou décor et ne doivent pas piloter la physique.

Conserver le point d'ancrage cohérent afin d'éviter les sauts visuels lors de la substitution. La transition de retour doit réafficher Athan à la même position logique.

## 6. Vérifications à effectuer à réception

- [ ] Les cinq fichiers PNG existent dans ce dossier.
- [ ] Dimensions totales et grilles conformes au tableau.
- [ ] Chaque cellule a la taille attendue.
- [ ] PNG en RGBA avec transparence réelle (pas de damier intégré).
- [ ] Aucun texte, décor ou interface incrusté.
- [ ] Pas de frames coupées aux bords.
- [ ] Boucles et transitions visuellement cohérentes.
- [ ] Mouvement directionnel contrôlé, notamment gauche/droite.
- [ ] Les effets sont bien indépendants et correctement cadrés.
- [ ] L'animation de désactivation retrouve le véritable Athan.
- [ ] Test de chargement dans le prototype web effectué avant de déclarer l'intégration terminée.

## 7. Dépôt des ressources

Déposer ici les fichiers binaires :
- `orb.png`
- `activation.png`
- `movement.png`
- `effects.png`
- `deactivation.png`

Un aperçu GIF peut être ajouté sous `preview.gif`. Ajouter toute variante directionnelle dans ce même dossier avec un nom explicite et documenter sa grille.

Ne pas remplacer ce README par une simple image de présentation : il constitue le contrat de référence pour l'audit et l'intégration.
