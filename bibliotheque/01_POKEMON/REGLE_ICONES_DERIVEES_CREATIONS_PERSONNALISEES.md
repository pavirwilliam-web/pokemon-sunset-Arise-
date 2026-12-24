# Règle — icônes PC/équipe dérivées des sprites de face

Date d'adoption : 24 décembre 2026

## Principe

Toute création personnalisée destinée à pouvoir être capturée, placée dans l'équipe ou stockée dans le PC doit disposer d'une icône normale PC/équipe. Si aucune icône source adaptée n'existe, la bibliothèque peut produire une icône dérivée depuis le sprite de combat **de face normal** de la même forme.

Cette règle s'applique aux créations inédites Pokémon Z et Re:Union DX, ainsi qu'aux autres créations personnalisées intégrées ultérieurement.

## Fabrication de l'icône dérivée

1. Utiliser le battler de face normal correspondant exactement à l'espèce et à sa forme.
2. Préserver le dessin, la transparence alpha et les couleurs de la source.
3. Réduire le sprite avec un redimensionnement pixel-art **nearest-neighbor** (voisin le plus proche), sans interpolation floue.
4. Préserver les proportions du Pokémon ; le centrer sur le canevas et dans le format attendus par les icônes natives de la même famille de ressources.
5. Adapter le cadrage à la lisibilité en petite taille, sans couper une partie importante du Pokémon.
6. Enregistrer le résultat comme ressource dérivée distincte, sans écraser ni modifier le battler source.
7. Consigner le chemin source, le chemin produit, les dimensions, le format, la transparence et les empreintes SHA-256 dans le manifeste d'import.

Les dimensions exactes du canevas doivent être reprises du pack d'icônes de référence utilisé par la famille concernée. Ne pas supposer qu'un format unique convient automatiquement à Pokémon Z et Re:Union DX.

## Variantes shiny

- Si un sprite de face shiny correspondant existe, une icône shiny dérivée peut être créée de la même manière.
- Si aucun sprite shiny source n'existe, ne pas inventer de recoloration et ne pas déclarer d'icône shiny disponible.
- L'absence d'icône shiny n'empêche pas la disponibilité de l'icône normale.

## Séparation stricte des usages

- Une icône PC/équipe dérivée sert uniquement à l'interface et à l'affichage miniature.
- Elle ne remplace jamais le sprite de combat de face ni celui de dos.
- Ne jamais agrandir une icône pour en faire un battler.
- Les battlers face/dos originaux restent conservés à leur résolution et dans leur format source.

## Exceptions et état des ressources au 24 décembre 2026

- **Génome-de-fer** et **Assaut-de-fer** peuvent rester des adversaires/non-capturables selon la décision de l'utilisateur. Leurs battlers face/dos normaux suffisent ; aucune icône PC/équipe, shiny ou suiveur n'est exigé tant que ce statut est maintenu.
- Pour les 17 créations Pokémon Z, les 17 icônes PC normales sources sont déjà présentes et validées (33 fichiers au total, normales et shiny). Il ne faut pas les remplacer par des icônes dérivées. Les icônes shiny absentes ne doivent pas être inventées.
- Pour les autres créations Re:Union DX, vérifier d'abord les icônes source déjà copiées. Ne dériver que les icônes normales réellement absentes pour les espèces destinées à être capturables/utilisables par le joueur.

## Statut

Cette règle définit la méthode de production documentaire. Elle ne signifie pas que des PNG dérivés ont déjà été générés, validés visuellement ou intégrés au moteur. Chaque création effective devra être réalisée, vérifiée et inscrite séparément dans son manifeste.
