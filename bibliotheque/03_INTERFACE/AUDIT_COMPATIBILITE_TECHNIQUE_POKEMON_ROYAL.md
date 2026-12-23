# Audit de compatibilité technique — migration interface Pokémon Royal

Date : 23 décembre 2026  
Dépôt : `pavirwilliam-web/pokemon-sunset-Arise-`  
Branche : `main`

## 1. Périmètre inspecté

Dossiers examinés :
- `assets/ui/galar/montmoguri/graphics/`
- `assets/ui/sunset-arise/complements/pokemon-z/`
- `assets/ui/pokemon-royal/extracted-staging/Graphics/`

Les ressources actives Galar sont organisées en familles : `bag`, `fonts`, `interface`, `map_popup`, `party_menu`, `pokemon_storage`, `summary_screen`, `text_window`, `types`. Les compléments Pokémon Z contiennent notamment des images de combat, des éléments de pause/menu, des transitions et des Windowskins.

## 2. Constat bloquant : correspondance runtime non démontrable

Dans l'arborescence racine actuellement visible, le dépôt contient notamment `assets/`, `bibliotheque/`, `data/`, `docs/`, `incoming/`, `scripts/`, `third_party/` et `tools/`. Aucun répertoire évident de code applicatif/runtime (par exemple `src/`, `app/` ou `engine/`) n'est présent à la racine.

Le seul script du dossier `scripts/interface/` est le générateur de planches d'audit visuel. Il ne constitue pas un chargeur de ressources UI.

En conséquence, je ne peux pas établir à ce stade :
- quels noms de fichiers le moteur demande réellement ;
- si les images sont chargées comme spritesheets, fonds, fenêtres découpées en neuf-patch, icônes isolées ou atlas ;
- les règles de découpage, marges, ancrages, échelle et transparence attendues ;
- si les fichiers `.bin` et `.pal` Galar sont consommés directement ou convertis par un pipeline ;
- si les ressources Royal peuvent remplacer une ressource active sans changer le code.

Ce n'est pas une incompatibilité démontrée des images : c'est une absence de preuve sur le code consommateur.

## 3. Compatibilité par famille — état actuel

| Famille | Candidat Royal | État technique |
|---|---|---|
| Sac | `Graphics/Icons/bagPocket1.png` à `bagPocket8.png` | Icônes de poches identifiées. Pas de chargeur de sac dans le dépôt pour vérifier l'ordre, le nom ou la taille attendue. |
| Fonds de types | `Graphics/Pictures/FondosTipos/` | Candidats visuels. Aucun lien vérifié vers le système Galar `types/swsh` ni vers le résumé Pokémon Z. |
| Fenêtres/dialogues | `Graphics/Windowskins/` | Plusieurs thèmes DP/HGSS/Platine et génériques. Le format et les dimensions ne prouvent pas qu'ils suivent le découpage attendu par le moteur cible. |
| Transitions | `Graphics/Transitions/` | Masques et transitions spécifiques. Pas de pipeline de transition runtime identifié. |
| Images de menu | `Graphics/Pictures/` | Ressources contextuelles et fonds. Pas de correspondance de composant démontrée. |
| Navigation | icônes directionnelles `east/north/etc.` | Identifiées comme flèches directionnelles ; leur usage dans les menus n'est pas démontré. |
| Fonts | `Fonts/` | 17 fichiers extraits, mais aucun manifeste d'utilisation runtime ou configuration de police identifiée. |

## 4. Décision de sécurité

- Ne pas écraser les ressources Galar ou Pokémon Z.
- Ne pas renommer les fichiers Royal pour imiter les noms Galar sans connaître le contrat du chargeur.
- Conserver l'extraction Royal en staging.
- Ne pas déclarer de compatibilité fonctionnelle sur la seule base des dimensions ou de la ressemblance visuelle.

## 5. Ce qu'il faut obtenir pour lever le blocage

La prochaine étape est de retrouver ou d'ajouter au dépôt le code applicatif qui affichera les interfaces, ou au minimum un contrat de ressources précis contenant :
1. les chemins réellement chargés par chaque écran ;
2. les formats acceptés et les règles de découpage ;
3. les dimensions/échelles et zones transparentes attendues ;
4. les composants concernés (sac, équipe, PC, résumé, dialogues, menus, combat) ;
5. les tests visuels ou captures de référence.

Une fois ce contrat disponible, créer un mapping explicite `composant actif -> ressource Royal candidate -> conversion éventuelle -> test -> rollback`. La migration pourra alors être faite dans un dossier parallèle et activée par configuration, sans écraser les originaux.

## 6. Conclusion — mise à jour après l'audit visuel étendu

Les planches-contact des familles Windowskins, Icons, Pictures, Transitions, Fonts et Animations ont été générées et inspectées au niveau de la couverture visuelle générale. Le run `51453829765` est terminé avec succès ; les 1 173 entrées du manifeste ont passé le contrôle de taille et SHA-256.

La revue des 712 animations a confirmé leur caractère majoritairement lié aux capacités, effets de combat, statuts, météo et terrains, avec un petit sous-ensemble de candidats overworld/followers. Cette revue reste un classement de couverture : elle ne valide pas individuellement les 712 fichiers, ni leurs grilles, cadences, offsets et déclencheurs.

**L'audit de compatibilité runtime reste bloqué** par l'absence de code consommateur identifiable dans le dépôt actuel. Le staging visible contient les familles graphiques extraites, mais pas les scripts du projet Royal permettant de relier les images aux écrans et aux appels réels. Les ressources candidates sont documentées ; aucune migration fonctionnelle ou conversion Phaser n'est encore justifiée.

Prochaine condition pour lever ce blocage : disposer des scripts/données du projet Royal extraits de `Game.rgssad` (ou d'une documentation de référence équivalente), puis établir les appels de ressources, les règles de découpage et les comportements d'affichage. En attendant, conserver les originaux et les copies en staging, sans remplacement de l'interface active.