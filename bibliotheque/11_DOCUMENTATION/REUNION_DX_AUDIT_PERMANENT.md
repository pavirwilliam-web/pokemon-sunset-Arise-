# Audit Pokémon Re:Union DX — état permanent

Date de l'audit source : 21 décembre 2026  
Dépôt cible : `pavirwilliam-web/pokemon-sunset-Arise-`  
Source analysée : dossier MEGA partagé, archive `Pokémon Reunion Trilogie.zip`.

## Résultats vérifiés

- Archive téléchargée pendant le workflow : 3 656 694 992 octets.
- Archive ZIP inspectée : 28 878 fichiers extraits, 3 816 780 037 octets décompressés.
- Inventaire total : 28 879 entrées (archive incluse).
- Indices techniques : RPG Maker XP/RGSS détectés ; indices Pokémon Essentials non détectés ; présence de ressources web ; indices Unity non détectés.
- Extensions relevées : 20 908 PNG, 2 201 OGG, 1 911 WAV, 955 RXDATA, 312 RB, 79 MP3, ainsi que des exécutables et bibliothèques.
- Audit Mega-Évolution : 112 candidats repérés, dont 68 images/sprites, 27 fichiers de données/scripts, 15 fichiers audio et 2 éléments binaires/packés. 22 fichiers texte contiennent des indices mécaniques.

## Limites importantes

1. La classification automatique de l'inventaire général présente des faux positifs : des chemins audio ont été classés dans des catégories sprites/personnages. Les totaux par catégorie ne sont donc pas une validation d'utilité.
2. Les 112 candidats Mega ne sont pas tous des ressources Mega spécifiques. Le repérage par nom/mot-clé donne des candidats, pas une preuve de fonction.
3. Les formats RPG Maker XP/RGSS ne sont pas directement compatibles avec l'architecture navigateur de Sunset Arise. Toute conversion doit être testée individuellement.
4. Aucun exécutable, plugin ou script n'a été lancé. Aucun mécanisme de DRM ou de protection n'a été contourné.
5. Le propriétaire du projet a confirmé avoir obtenu l'autorisation de republier les ressources originales sélectionnées de Re:Union DX dans le dépôt public Sunset Arise. Cette déclaration est consignée dans le manifeste `assets/reunion-dx/staging/IMPORT_MANIFEST.json`. Conserver les crédits et avis de provenance. Cette autorisation ne justifie pas l'import automatique de l'ensemble de l'archive.
6. Depuis cet audit initial, 19 171 ressources raster sélectionnées (286 866 084 octets) ont été enregistrées dans `assets/reunion-dx/staging/`. Elles restent en attente de validation individuelle et ne sont pas encore toutes approuvées pour le jeu.

## Candidats Mega intéressants à examiner en priorité

Les chemins identifiés incluent notamment :
- `Graphics/EBDX/Battlers/Front/` et `Graphics/EBDX/Battlers/Back/` : sprites de combat et variantes.
- `Graphics/EBDX/Animations/Moves/` : éléments d'animations.
- `Graphics/EBDX/Pictures/Evolution/` : fonds et effets d'évolution.
- `Graphics/EBDX/Pictures/UI/` : éléments d'interface Mega.
- `Graphics/Items/KEYSTONE.png` et `Graphics/Items/MEGARING.png` : icônes d'objets.
- `Data/Scripts/014_Pokemon/002_Pokemon_MegaEvolution.rb` et `Data/Scripts/011_Battle/005_AI/004_AI_MegaEvolve.rb` : pistes de logique Mega à étudier comme références conceptuelles, sans copier le code.

Les images repérées comprennent notamment des éléments nommés MEGANIUM, YANMEGA, Mega Rayquaza et Mega Blastoise. Certaines dimensions sont des bandes spritesheets très larges ; elles nécessitent un parseur adapté avant toute conversion.

## Décision pour Sunset Arise

- Conserver l'audit et sa provenance dans la documentation du dépôt.
- Ne pas importer en bloc les 28 878 fichiers.
- Ne pas copier les scripts Ruby/RXDATA, exécutables, bibliothèques ou musiques.
- Ne sélectionner des images/sons pour intégration qu'après vérification individuelle de la compatibilité, des doublons et d'une autorisation couvrant explicitement la modification et la republication dans un dépôt public.
- Les règles de Méga-Évolution de Sunset Arise restent celles définies dans sa propre documentation ; cet audit ne les remplace pas.

## Runs GitHub Actions d'origine

- Inventaire général : run [50891967812](https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/50891967812), commit `41704a650357985a7fa340ad84c360dcb17bfbbf`.
- Audit Mega : run [50898750547](https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/50898750547), commit `4c5c265b2d619687f18c67f83011ee255314a541`.

Les artifacts de ces runs étaient temporaires et soumis à expiration. Ce document est destiné à préserver durablement les conclusions essentielles, pas les fichiers source.
