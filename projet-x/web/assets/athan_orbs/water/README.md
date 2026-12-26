# Water — Orbe Aquatique d'Athan

**Projet :** Projet X (prototype web Top-Down)  
**Statut :** spécification reçue ; fichiers graphiques à déposer et vérifier.  
**Dossier cible :** `projet-x/web/assets/athan_orbs/water/`

## 1. Direction artistique

Orbe à identité aquatique, distincte de l'orbe d'escalade :
- Bleu profond pour les contours.
- Turquoise pour le corps liquide.
- Cyan lumineux pour le noyau.
- Blanc bleuté pour les reflets.

**Comportement essentiel :** l'orbe flotte et glisse SUR la surface de l'eau. Elle ne nage pas sous l'eau et ne doit jamais être représentée comme immergée.

Style pixel art net, sans texte, interface, décor ou fond opaque. PNG RGBA avec transparence réelle.

- Corps : cellule cible 32×32 px.
- Effets indépendants : cellule cible 64×64 px.
- Ancrage centré : (16,16) pour 32×32 ; (32,32) pour 64×64.
- Cadence conseillée : 10 à 12 FPS (80 à 100 ms/frame).
- Lecture : gauche à droite, puis haut en bas.

## 2. Fichiers attendus

| Fichier | Grille | Cellule | Dimensions totales | Frames |
|---|---:|---:|---:|---:|
| `orb.png` | 2 colonnes × 2 lignes | 32×32 | 64×64 | 4 |
| `activation.png` | 3 × 3 | 32×32 | 96×96 | 9 |
| `movement.png` | 4 × 4 | 32×32 | 128×128 | 16 |
| `effects.png` | 2 × 2 | 64×64 | 128×128 | 4 cases d'effet |
| `deactivation.png` | 3 × 3 | 32×32 | 96×96 | 9 |

Ces dimensions sont les dimensions cibles à contrôler sur les fichiers reçus. Ne pas redimensionner silencieusement une image qui ne correspond pas : signaler l'écart et demander validation. Si une correction est autorisée, utiliser nearest-neighbor et préserver la transparence.

## 3. Détail des animations

### `orb.png` — idle / pulsation sur l'eau
4 frames. Orbe stabilisée avec mouvement interne liquide, reflets cyan et gouttes en orbite. La sensation doit être celle d'une sphère flottant à la surface.

### `activation.png` — transformation Athan → orbe aquatique
9 frames :
1–2. Vague autour d'Athan et dissolution en éclaboussures.
3–5. Tourbillon d'eau lumineux formant la sphère.
6–8. Stabilisation des gouttes autour du corps liquide.
9. Orbe stabilisée à la surface avec ondulations.

### `movement.png` — déplacement dynamique sur l'eau
16 frames en boucle. Glisse rapide avec :
- Déformation élastique (squash & stretch).
- Inclinaison vers l'avant.
- Vague frontale qui fend l'eau.
- Traînée d'écume.
- Tourbillon interne.
- Gouttelettes projetées vers l'arrière.

Le retournement horizontal (flip X) peut être utilisé pour gauche/droite si les reflets, la vague et les projections restent cohérents. Ne pas retourner l'animation si cela place les éclaboussures du mauvais côté ou rend la vague incohérente. Vérifier le rendu réel.

### `effects.png` — effets indépendants superposables
Grille 2×2 ; chaque case est un effet indépendant :
- Case 1 (haut gauche) : petites éclaboussures et gouttelettes.
- Case 2 (haut droite) : ondulations circulaires concentriques sous l'orbe.
- Case 3 (bas gauche) : bulles et petite vague frontale.
- Case 4 (bas droite) : effet de surface lumineuse / reflets d'eau.

**Important :** les quatre cases sont quatre images d'effet indépendantes, pas quatre animations complètes. Si un effet doit être animé, demander ou produire une spritesheet dédiée avec sa propre grille documentée.

### `deactivation.png` — retour orbe → Athan
9 frames :
1–3. L'orbe ralentit et éclate en gerbe de gouttelettes retombant sur l'eau.
4–6. Les particules d'eau lumineuses remontent en spirale et dessinent la silhouette d'Athan.
7–9. Matérialisation progressive et stabilisation d'Athan au même emplacement.

La silhouette finale doit correspondre au véritable sprite d'Athan, pas à un personnage générique. Le moteur peut réafficher le sprite réel pendant la transition si nécessaire.

## 4. Ordre de superposition

1. Sous l'orbe : case 2 (ondulations) et case 4 (surface lumineuse / reflets).
2. Corps : une seule animation à la fois parmi `orb.png`, `activation.png`, `movement.png` et `deactivation.png`.
3. Premier plan : case 1 (éclaboussures) et case 3 (vague frontale / bulles).

Les effets doivent être activables séparément et ne doivent pas rester tous visibles en permanence.

## 5. Contrat d'intégration

Pendant l'état `water`, remplacer uniquement le rendu visuel d'Athan par l'orbe aquatique et ses effets.

Ne pas modifier :
- la position logique du joueur ;
- sa direction ;
- les commandes clavier ou tactiles ;
- la caméra ;
- la logique générale du personnage.

La mécanique déterminera séparément les conditions d'entrée dans l'eau, les surfaces navigables, les collisions et les limites de déplacement. Les sprites ne doivent contenir ni eau de décor ni environnement : ils représentent uniquement l'orbe et ses effets superposables.

L'orbe doit être dessinée comme flottant sur la surface, avec les ondulations sous elle et les éclaboussures au-dessus. Préserver le point d'ancrage pour éviter tout saut visuel lors de la substitution.

## 6. Vérifications à effectuer à réception

- [ ] Les cinq fichiers PNG existent dans ce dossier.
- [ ] Dimensions totales et grilles conformes au tableau.
- [ ] Chaque cellule a la taille attendue.
- [ ] PNG RGBA avec transparence réelle (pas de damier intégré).
- [ ] Aucun texte, décor ou interface incrusté.
- [ ] Aucun frame coupé aux bords.
- [ ] Boucle de déplacement fluide sur 16 frames.
- [ ] L'orbe semble flotter SUR l'eau, jamais sous la surface.
- [ ] Flip X vérifié pour gauche/droite avant utilisation.
- [ ] Effets indépendants correctement cadrés.
- [ ] La désactivation retrouve le véritable Athan au même emplacement.
- [ ] Test de chargement dans le prototype web effectué avant de déclarer l'intégration terminée.

## 7. Dépôt des ressources

Déposer ici les fichiers binaires :
- `orb.png`
- `activation.png`
- `movement.png`
- `effects.png`
- `deactivation.png`

Un aperçu GIF peut être ajouté sous `preview.gif`. Ajouter toute variante directionnelle avec un nom explicite et documenter sa grille.

Ce README constitue le contrat de référence pour l'audit et l'intégration. Ne pas le remplacer par une simple image de présentation.
