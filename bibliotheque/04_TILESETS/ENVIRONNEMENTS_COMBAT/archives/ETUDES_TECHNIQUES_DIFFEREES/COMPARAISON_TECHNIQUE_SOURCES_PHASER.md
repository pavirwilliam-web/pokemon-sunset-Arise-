> **Statut : étude différée.** Ce document est conservé comme référence historique. Il ne constitue pas une étape active de conception ou d'intégration. La priorité actuelle reste le remplissage et le classement de la bibliothèque.

# Comparaison technique des sources de battlebacks

## Périmètre
Comparer les 149 fichiers Pokémon Z, les 154 fichiers Re:Union DX et les 99 fichiers EBDX déjà audités. Ce document décrit les propriétés vérifiées et les règles d'assemblage ; il ne sélectionne pas encore les ressources définitives.

## Mesures
Pokémon Z et Re:Union DX : dimensions, format, mode couleur, transparence effective, frames, poids et SHA-256 dans AUDIT_TECHNIQUE_Z_REUNION_IMAGES.csv/json. EBDX : mêmes mesures dans AUDIT_TECHNIQUE_EBDX_IMAGES.csv/json.

## Modèle de composition Phaser
1. Fond lointain.
2. Décor intermédiaire et atmosphère.
3. Plateforme arrière.
4. Pokémon distant/adversaire.
5. Plateforme avant.
6. Pokémon proche/joueur.
7. Effets de terrain et particules.
8. Interface de combat.

Cet ordre est un modèle de travail, pas une affirmation sur l'ordre d'origine d'Essentials/EBDX.

## Normalisation
- Préserver les dimensions et proportions source dans les archives.
- Définir une résolution logique de combat commune côté Phaser, puis calculer un facteur d'échelle par ressource.
- Stocker ancres, offsets, zones de sécurité et facteurs d'échelle dans des métadonnées par composition.
- Ne jamais étirer toutes les images vers une taille commune.
- Tester l'affichage mobile en conservant les zones de lisibilité des Pokémon et de l'interface.
- Générer les variantes optimisées dans un dossier de build distinct ; ne pas écraser les sources.

## Décisions interdites à ce stade
- Aucun choix définitif d'une source unique.
- Aucun mapping automatique de base0/base1 en joueur/adversaire sans validation visuelle.
- Aucun remplacement artificiel de enemybaseMolino.png.
- Aucun usage de Teracristal.png comme fond de combat actif.
- Aucun import des ressources du dossier unused.

## Prochaine validation
Comparer des scènes représentatives (plaine, forêt, grotte, eau, intérieur, neige) avec les planches EBDX. Ensuite, définir une première scène de test Phaser sans activer de ressources globalement.
