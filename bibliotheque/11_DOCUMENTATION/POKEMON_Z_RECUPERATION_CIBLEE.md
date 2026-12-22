# Pokémon Z — plan de récupération ciblée

## Source identifiée
- Jeu : Pokémon Z, créé par EricLostie.
- Version de référence : v2.19.0.
- Moteur : RPG Maker XP / Pokémon Essentials.
- Archive officielle annoncée : 873,5 MB.
- Page officielle : https://lostiefangames.com/juegos/pokemon-z/
- La page officielle indique 507 cartes, un système de craft, des sprites animés et un DexNav.

## Périmètre de récupération

### Ressources visuelles à intégrer
1. Tilesets et autotiles.
2. Interface : menus, fenêtres, sac, craft, icônes, raccourcis et éléments de combat.
3. Icônes et images d'objets / matériaux de craft.
4. Graphismes de combat liés aux raccourcis de Poké Balls et aux commandes.

Les images sont intégrées dans assets/pokemon-z/, en conservant leur chemin relatif et leur provenance dans les manifestes.

### Informations à extraire et documenter
- Catalogue complet des matériaux et objets.
- Recettes : objet produit, ingrédients, quantités, conditions et déblocage.
- Effets exacts des objets craftés et ressources nécessaires.
- Sources d'obtention des matériaux.
- Fonctionnement des raccourcis Poké Balls : attribution, sélection, activation, consommation et retour visuel.
- Autres mécaniques visibles directement pertinentes pour Sunset Arise : DexNav, suivi du Pokémon partenaire, reconstruction de village et interactions de collecte.

### Exclusions
- Aucun exécutable, script/plugin, musique ou code source du jeu ne sera intégré.
- Les fichiers de données non graphiques seront analysés séparément pour documenter les mécaniques, sans être copiés dans les assets du jeu.
- Les images ne seront pas renommées ni recomposées pendant l'import initial.

## État initial
- La documentation publique de craft recense 48 emplacements de recettes pour 50 objets craftables, avec plusieurs emplacements contenant plusieurs produits.
- Les quantités exactes d'ingrédients et les effets complets doivent être vérifiés dans l'archive du jeu et dans le guide maître, pas déduits de la liste publique.
- Le workflow d'import est préparé pour être lancé manuellement avec le lien MEGA officiel complet (identifiant + clé).
