# Corrections de classement — inventaire global des copies physiques

Date : 24 décembre 2026

Le fichier `INVENTAIRE_COPIES_PHYSIQUES.json` conserve le relevé global antérieur de 32 902 copies et son état de classement historique. Il n'a pas été réécrit en bloc lors du reclassement des environnements de combat.

Pour les **401 ressources de fonds/sols de combat**, ses anciens `library_path` sous `03_INTERFACE/fichiers/` sont supersédés par le manifeste complémentaire faisant foi :

- [Manifeste physique des environnements de combat](04_TILESETS/ENVIRONNEMENTS_COMBAT_IMPORT.json)
- [Point d'entrée de la collection](04_TILESETS/ENVIRONNEMENTS_COMBAT/README.md)

Le manifeste complémentaire donne les 401 chemins de bibliothèque actuels et les SHA Git des blobs importés. Vérification effectuée sur les cinq dossiers physiques :
- 401 entrées au manifeste ;
- 401 fichiers présents ;
- 0 fichier manquant ;
- 0 fichier supplémentaire ;
- 0 divergence de taille ;
- 0 divergence de SHA Git.

L'ancien relevé global comptait également `Test.gif` parmi les 402 entrées de Battlebacks. Ce GIF est un fichier de test conservé dans la source Re:Union DX ; il n'est pas copié dans la bibliothèque. Le nombre physique actuel est donc 401.

Cette note sert de couche de correction documentaire pour cette catégorie sans réécrire le grand instantané historique. Pour toute question sur les environnements de combat, utiliser le manifeste complémentaire plutôt que les anciens chemins `03_INTERFACE` du relevé global.
