# Ressources de texte et chiffres — Interface Galar

Ressources sources : `assets/ui/galar/montmoguri/graphics/fonts/` (5 PNG).

Éléments repérés : chiffres de différentes largeurs et flèches de continuation.

**Limite :** ce lot ne constitue pas une police complète. Il faudra contrôler les glyphes disponibles, les caractères accentués français, la lisibilité et le rendu à différentes tailles. Une police de texte compatible navigateur/mobile reste à définir ou à intégrer séparément.

## Inspection visuelle des cinq PNG

Les cinq fichiers du dossier ont été récupérés en base64 depuis le dépôt, décodés et ouverts individuellement :

| Fichier | Observation visuelle vérifiée |
|---|---|
| `down_arrow.png` | Petite planche verticale de trois chevrons/triangles orientés vers le bas. |
| `down_arrow_alt.png` | Variante visuelle de la planche de flèches descendantes ; les différences d'état ou d'usage ne sont pas encore établies. |
| `latin_frlg_nums.png` | Atlas de glyphes pixelisés comprenant lettres latines, chiffres, ponctuation et symboles ; plusieurs caractères accentués sont visibles. |
| `latin_frlg_nums_narrow.png` | Variante plus étroite de l'atlas, destinée à un rendu typographique plus compact selon le nom du fichier et son apparence. |
| `latin_frlg_nums_narrower.png` | Deuxième variante étroite, visiblement plus condensée ; son emploi précis reste à mesurer dans les écrans. |

Les trois atlas partagent une organisation en cellules/glyphes. L'inspection confirme la présence de caractères latins et de caractères accentués visibles, mais **ne constitue pas encore une validation exhaustive du jeu de glyphes** : il reste à relever chaque caractère, sa largeur, sa hauteur, son espacement, son index et les règles de rendu.

Les deux planches de flèches sont conservées comme variantes candidates. Leur séquence apparente ne suffit pas à conclure qu'il s'agit d'une animation ni à déterminer quand chaque variante doit être utilisée.

## Exigences de compatibilité navigateur / Android

- Ne pas traiter directement les PNG comme une police système : il faut un atlas indexé avec une table de correspondance glyphes/coordonnées ou une conversion vers un format de police exploitable.
- Vérifier explicitement les caractères français nécessaires : accents majuscules/minuscules, œ/Œ, ç/Ç, apostrophes, guillemets, ponctuation et symboles.
- Mesurer les trois variantes de largeur sur des libellés réels (noms, objets, capacités, descriptions) avant d'en choisir une par écran.
- Préserver le pixel art sans interpolation floue ; prévoir un repli lisible si un caractère manque.
- Identifier séparément la fonction des flèches avant de les animer ou de les associer à une action.

**Statut :** 5 PNG inspectés visuellement ; rôle général des atlas confirmé ; table de glyphes, métriques, couverture française exhaustive et intégration web/Android non validées.
