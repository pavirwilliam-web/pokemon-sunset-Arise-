# Pokémon Réminiscence V2.3 + DLC 1 — personnages de Projet X

## Objectif de cet audit

Pour Projet X, seuls **Athan, Kyle et Lucius** doivent être évalués comme personnages principaux contrôlables, capables de remplacer le protagoniste sur la carte.

Tous les autres personnages de Réminiscence sont considérés comme des **personnages secondaires**. Ils pourront servir de PNJ, adversaires, personnages de scène ou portraits selon les ressources disponibles, mais cet audit ne cherche pas à vérifier s'ils peuvent remplacer le protagoniste.

## Provenance

- Source : Pokémon Réminiscence V2.3 + DLC 1.
- Workflow : `.github/workflows/projet-x-reminiscencia-audit.yml`.
- Exécution : GitHub Actions Run 17, réussie.
- Commit du correctif du workflow : `bcea5ff16586d71a9be7aff770f84749d51f9637`.
- Archive analysée : 16 346 fichiers, environ 408 MiB extraits.
- L'index de contrôle contient 1 551 entrées candidates réparties sur 78 planches. Il s'agit d'un lot mixte, pas d'une liste de personnages.
- Le rapport d'audit a été récupéré ; les assets source ne sont pas copiés dans le dépôt.

## Les trois personnages principaux à vérifier

| Personnage | Fichiers de carte repérés | Éléments constatés | Conclusion actuelle |
|---|---|---|---|
| **Athan** | `Graphics/Characters/Athan.png`, `Graphics/Characters/athan_run.png` | Feuilles de personnage distinctes pour le déplacement et la course ; variantes shiny disponibles dans `AthanShiny/`. | **Candidat compatible** pour remplacer le protagoniste. La grille exacte, les directions et le branchement dans le moteur restent à valider. |
| **Kyle** | `Graphics/Characters/Kyle_run.png`, `Graphics/Characters/KyleJoven.png` | Feuille de course et ressource de personnage associée ; autres poses (assis/réveil) disponibles. | **Candidat compatible** pour remplacer le protagoniste. La grille exacte, les directions et le branchement dans le moteur restent à valider. |
| **Lucius** | `Graphics/Characters/Lucius.png`, `Graphics/Characters/LuciusRun.png` | Feuilles de personnage distinctes pour le déplacement et la course ; variantes shiny disponibles dans `LuciusShiny/`. | **Candidat compatible** pour remplacer le protagoniste. La grille exacte, les directions et le branchement dans le moteur restent à valider. |

### Dimensions relevées dans l'index

- Athan : `Athan.png` 512×384 ; `athan_run.png` 512×384.
- Kyle : `Kyle_run.png` 768×384 ; `KyleJoven.png` 512×384.
- Lucius : `Lucius.png` 512×384 ; `LuciusRun.png` 512×384.

La présence de feuilles de déplacement/course permet de retenir les trois comme candidats pour le rôle de protagoniste. Elle ne suffit toutefois pas à certifier une intégration immédiate : il faudra contrôler le découpage des frames, les quatre directions, les animations de marche/course, l'échelle et le système d'affichage du moteur de Projet X.

## Tous les autres personnages

Tous les autres personnages humains identifiés dans Réminiscence sont classés **secondaires** dans Projet X. Cela inclut les personnages nommés, les séries de PNJ génériques et les ressources de dresseurs. Leurs portraits, poses et sprites pourront être réutilisés selon les besoins du jeu.

Aucune vérification de leur aptitude à remplacer le protagoniste n'est nécessaire. Leur inventaire détaillé pourra être limité aux ressources réellement utiles lors de la création des PNJ et des scènes.

## Suite de l'audit

1. Terminer uniquement la vérification technique de compatibilité d'Athan, Kyle et Lucius comme personnages principaux.
2. Une fois ce point établi, passer à l'inventaire des interfaces de Réminiscence et à leur adaptation pour Projet X.
3. Traiter ensuite les effets sonores.
4. Attendre que l'utilisateur indique la prochaine source avant de rechercher les musiques.

## Références de l'audit

- Workflow : `.github/workflows/projet-x-reminiscencia-audit.yml`.
- Run 17 : `51848846357`.
- Commit du correctif : `bcea5ff16586d71a9be7aff770f84749d51f9637`.
- Artefact : `reminiscencia-audit-report`, comprenant notamment l'index des candidats et les 78 planches de contact.
