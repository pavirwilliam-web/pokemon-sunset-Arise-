# Audit — correspondance des hooks Gen9 avec les sources

Date de génération : 2026-12-20

## Objet

Relier les propriétés `behaviorHooks` de la base statique Gen9 aux définitions TypeScript conservées dans le snapshot Showdown épinglé. Le fichier JSON de correspondance contient, pour chaque entrée avec hooks, les fichiers candidats, la ligne de définition et les lignes des callbacks trouvés.

Source Showdown : `fffbaec21d70695badea6bdf6b6c2d2747c56954`.

## Résumé

- Fichiers TypeScript parcourus sous `snapshot/data/` : 361
- Entrées de la base possédant au moins un hook : 799
- Entrées dont tous les hooks ont une correspondance source textuelle : 780
- Entrées ayant au moins un hook non résolu automatiquement : 19
- Références de hooks inspectées : 1517

| Collection | Entrées avec hooks | Entrées entièrement résolues | Hooks non résolus | Références de hooks |
|---|---:|---:|---:|---:|
| pokemon | 22 | 3 | 19 | 22 |
| moves | 284 | 284 | 0 | 591 |
| abilities | 297 | 297 | 0 | 499 |
| items | 162 | 162 | 0 | 292 |
| conditions | 34 | 34 | 0 | 113 |

## Limites importantes

Cette analyse établit une correspondance statique entre les noms de hooks du Dex et les fonctions présentes dans les objets de données TypeScript. Elle ne prouve pas à elle seule le comportement complet en jeu : certaines fonctions peuvent être référencées par nom, héritées, fusionnées par les mods ou déléguées à `sim/`. Une absence de correspondance textuelle n'est donc pas la preuve d'une absence de comportement.

Les lignes source permettent de retrouver rapidement les définitions. Les méthodes appelées par ces callbacks et leur ordre d'exécution dans `sim/` devront être examinés dans une analyse fonctionnelle distincte.

Aucun code de moteur n'a été copié dans le runtime de Sunset Arise et aucun combat n'a été exécuté par cette étape.