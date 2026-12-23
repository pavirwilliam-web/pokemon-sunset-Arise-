# Référentiel général de l’interface — Pokémon Sunset Arise

Date du contrôle : 22 décembre 2026  
Branche contrôlée : `main`  
Référence visuelle principale décidée le 23 décembre 2026 : Pokémon Royal, hors écran titre et battlegrounds/sols.  
Sources conservées pour les décors de combat : Pokémon Réunion (Re:Union DX) et Pokémon Z v2.19.

## Décision de référence

Pokémon Royal remplace Galar/Montmoguri comme source principale de l'interface utilisateur : tous les écrans et composants UI disponibles doivent être récupérés, sauf l'écran titre/démarrage et les battlegrounds/sols de combat. Pokémon Réunion et Pokémon Z restent les sources des fonds et sols de combat. Galar/Montmoguri et les composants UI Pokémon Z ne servent plus que de compléments lorsqu'un élément UI requis est absent de Royal. La récupération Royal est incomplète à ce jour ; voir DECISION_MIGRATION_INTERFACE_POKEMON_ROYAL.md.

Les ressources binaires restent dans leurs dossiers `assets/` respectifs afin d’éviter les duplications. Ce document est le point d’entrée de la bibliothèque Interface.

> **Mise à jour du 24 décembre 2026 :** Pokémon Royal est la source principale de l'interface utilisateur. Galar/Montblanc et les composants UI Pokémon Z ne sont plus les références principales : ils restent uniquement des réserves pour les éléments UI absents de Royal. L'inventaire courant est [INVENTAIRE_POKEMON_ROYAL.md](INVENTAIRE_POKEMON_ROYAL.md) et le point d'entrée à jour est [README.md](README.md). Les sections historiques ci-dessous décrivent l'ancien état Galar/Z et ne doivent pas être lues comme la sélection active.

## Décision de référence — état actuel

- **Interface utilisateur : Pokémon Royal**, sauf écran titre/démarrage et fonds, bases, sols ou plateformes de combat.
- **Fonds et sols de combat :** ressources séparées de Pokémon Réunion (Re:Union DX) et Pokémon Z, documentées dans `ENVIRONNEMENTS_COMBAT/`.
- **Galar/Montblanc et Pokémon Z UI :** sources secondaires conservées, à utiliser uniquement si un élément UI nécessaire est absent de Royal.
- Les animations d'attaques et effets de combat ne sont pas exclus automatiquement ; seuls les fonds/sols/bases de combat sont archivés hors de la sélection UI Royal.
- Aucun binaire historique n'est supprimé.
- La conception des écrans, les conversions et l'intégration moteur sont reportées jusqu'à la constitution complète de la bibliothèque et la reprise dossier par dossier.

## Ancien audit Galar/Montblanc — contexte historique

## 1. Audit Galar/Montmoguri : présence confirmée

Le contrôle du dépôt confirme que `assets/ui/galar/montmoguri/` est toujours présent avec **122 fichiers** :
- 71 PNG ;
- 48 BIN ;
- 3 PAL.

L’inventaire de référence est `bibliotheque/03_INTERFACE/INVENTAIRE_INTERFACE_GALAR.md`. Le contrôle détaillé est `CONTROLE_INTERFACE_GALAR_MONTBLANC.md`.

| Famille Galar | Ressources repérées | État / limite |
|---|---:|---|
| Sac | 13 | Composants présents ; écran et interactions à reconstruire |
| Chiffres et flèches | 5 | Présents ; couverture typographique complète à vérifier |
| Interface commune | 6 | Curseur, catégories, statuts, quantité |
| Popup de carte | 1 | Présente ; composition complète non fournie |
| Équipe | 13 | Composants présents ; écran complet à reconstruire |
| PC / stockage | 56 | Composants et fonds présents ; écran complet à reconstruire |
| Résumé Pokémon | 23 | Composants présents ; éléments Dynamax/Téra/concours écartés selon les décisions du projet |
| Fenêtres de texte | 4 | Cadres présents ; logique de dialogue à construire |
| Types | 1 | Icônes de types présentes |
| **Total** | **122** | |

### Absences ou limites Galar déjà relevées

- Aucun HUD d’exploration dédié et complet n’a été identifié.
- Aucun écran de combat Galar complet n’est confirmé dans le pack importé.
- Aucun écran complet de Pokédex n’est confirmé.
- Les écrans titre, sauvegarde/chargement, paramètres, multijoueur et échanges ne sont pas couverts par l’inventaire Galar identifié.
- Les ressources sont surtout des fragments, planches, tuiles et composants ; elles ne constituent pas des écrans web prêts à l’emploi.
- Les fichiers BIN/PAL proviennent du moteur GBA et ne doivent pas être chargés directement dans le client web/Android.
- Les éléments liés à la Téracristallisation sont exclus. La présence de ressources Dynamax/Gigamax ou concours ne vaut pas adoption de ces mécaniques.

## 2. Audit Pokémon Z : ressources déjà présentes dans le dépôt

Le manifeste `assets/pokemon-z/IMPORT_MANIFEST.json` contient **10 120 entrées** :
- 6 282 classées historiquement dans le compartiment `interface` ;
- 3 628 dans `items` ;
- 210 dans `world`.

Attention : le compartiment historique `interface` contient aussi des ressources qui ne sont pas des composants d’interface utilisateur. Le détail des 6 282 entrées est :

| Famille source Pokémon Z | Fichiers | Classement fonctionnel |
|---|---:|---|
| Battlers | 5 659 | Sprites Pokémon de combat ; à classer dans les ressources Pokémon/combat, pas dans l’interface UI |
| Battlebacks | 149 | Fonds et bases de combat ; ressources de présentation du combat |
| Pictures | 322 | Composants d’écrans et images UI ; à examiner et sélectionner par écran |
| Windowskins | 118 | Cadres de fenêtres, dialogues et variantes |
| Animations | 12 | Animations/effets ; ressources de combat, pas des composants UI génériques |
| Characters | 16 | Sprites de personnages ; à classer dans personnages/overworld |
| Transitions | 6 | Transitions visuelles d’écran/combat |
| **Total compartiment historique** | **6 282** | Classification à affiner ; ne pas assimiler ce total à 6 282 composants UI |

Les ressources Pokémon Z sont présentes sous `assets/pokemon-z/interface/`, les objets sous `assets/pokemon-z/items/` et les éléments de monde sous `assets/pokemon-z/world/`. Le manifeste conserve les chemins source et les dimensions.

## 3. Complément des manques Galar avec Pokémon Z

Le dépôt contient déjà des familles Pokémon Z utiles pour compléter les absences repérées dans Galar :

| Besoin identifié dans l’audit Galar | Ressources Pokémon Z disponibles | Décision de couverture |
|---|---|---|
| HUD / indicateurs et composants d’exploration | Images de `Pictures/` à examiner ; aucune couverture HUD complète ne peut être affirmée par le seul nom des fichiers | Complément candidat ; valider visuellement les éléments de HUD et leurs états |
| Interface de combat | `Pictures/` contient notamment des éléments de commandes, boutons, panneaux et messages de combat ; `Battlebacks/` contient fonds et bases | Complément graphique important ; assembler et contrôler les écrans et variantes |
| Pokédex | Ressources de menu Pokédex présentes dans `Pictures/` | Candidat présent ; vérifier les pages, listes, détails, formes et navigation |
| Écran titre / menus | Menus, curseurs, images et transitions dans `Pictures/`, `Windowskins/` et `Transitions/` | Candidats présents ; inventorier les écrans complets et adapter |
| Sac | Série de ressources `bag`, fonds, sélections et curseurs dans `Pictures/` | Complément candidat au sac Galar ; ne remplacer aucun composant Galar sans comparaison |
| Équipe / sélection Pokémon | Fonds, panneaux, barres PV et états de sélection dans `Pictures/` | Complément candidat à l’équipe Galar |
| PC / stockage | Ressources de boîtes et de sélection dans `Pictures/` | Complément candidat ; comparer avec le PC Galar déjà richement doté |
| Dialogues / fenêtres | `Windowskins/` fournit plusieurs cadres et variantes | Complément de cadres ; choisir une famille cohérente et éviter le mélange arbitraire |
| Sauvegarde, paramètres, multijoueur, échanges | Des images génériques peuvent exister, mais aucun écran fonctionnel complet n’est certifié par le manifeste seul | À confirmer par inspection visuelle des images ; ne pas déclarer ces écrans couverts sans preuve |
| Fonds et transitions de combat | `Battlebacks/` et `Transitions/` | Ressources présentes ; sélection esthétique et compatibilité à faire |

### Règles de sélection

1. Galar/Montmoguri conserve la priorité visuelle pour le sac, l’équipe, le PC, le résumé, les fenêtres et les éléments communs déjà validés.
2. Pokémon Z complète les familles absentes et fournit des composants supplémentaires lorsque Galar est incomplet.
3. Ne pas remplacer un écran Galar complet ou un composant validé par un élément Pokémon Z sans comparaison visuelle.
4. Ne pas importer les 5 659 battlers, les 16 sprites Characters ou les 12 animations comme éléments d’interface : leur catégorie fonctionnelle est différente.
5. Ne pas adopter la Téracristallisation. Ne pas activer Dynamax/Gigamax par simple présence de fichiers.
6. Conserver les crédits et les conditions de chaque source.
7. Les images restent des ressources sources ; la composition, la navigation, les interactions, les données dynamiques, les états tactiles et le responsive seront implémentés séparément.

## 4. Répartition de la bibliothèque et chemins de référence

- Galar/Montmoguri : `assets/ui/galar/montmoguri/`
- Pokémon Z — images historiquement classées interface : `assets/pokemon-z/interface/`
- Pokémon Z — objets : `assets/pokemon-z/items/`
- Pokémon Z — monde : `assets/pokemon-z/world/`
- Inventaire Galar : `bibliotheque/03_INTERFACE/INVENTAIRE_INTERFACE_GALAR.md`
- Contrôle Galar : `bibliotheque/03_INTERFACE/CONTROLE_INTERFACE_GALAR_MONTBLANC.md`
- Manifeste Pokémon Z : `assets/pokemon-z/IMPORT_MANIFEST.json`
- Documentation Pokémon Z : `bibliotheque/03_INTERFACE/pokemon-z/README.md`

Aucun fichier binaire n’est dupliqué dans la bibliothèque documentaire. Ce référentiel rassemble les deux audits et indique les chemins canoniques des ressources.

## 5. Statut réel

- Audit Galar existant : **retrouvé et toujours présent** ; ses 122 fichiers sont encore dans le dépôt.
- Import Pokémon Z : **10 120 ressources répertoriées** dans son manifeste, dont 6 282 dans le compartiment historique interface.
- Complément graphique : **ressources candidates présentes**, particulièrement pour le combat, les fenêtres, les menus, les transitions, le sac, l’équipe et le Pokédex.
- Audit visuel exhaustif de chaque composant Pokémon Z : **pas encore certifié**. Le manifeste prouve la présence des fichiers et leurs chemins, pas leur rôle exact ni leur qualité.
- Interface finale Sunset Arise : **pas encore assemblée ni raccordée au moteur**. Ce document fixe la référence et le plan de sélection ; il ne prétend pas que les écrans fonctionnels sont terminés.

## Audit fonctionnel écran par écran

Le comparatif détaillé entre les familles Galar/Montmoguri et les ressources Pokémon Z est désormais consigné dans `AUDIT_FONCTIONNEL_GALAR_VS_POKEMON_Z.md`. Il distingue les composants réellement présents, les candidats Z, les écrans encore incomplets et les fonctions qui devront être conçues. Les 45 fichiers copiés restent un premier lot de compléments, pas une couverture complète.

## 6. Prochaine étape technique

Effectuer l’inspection visuelle systématique des 322 images `Pictures/`, des 118 `Windowskins/`, des 6 transitions et des 149 fonds de combat. Produire une liste fichier par fichier des composants réellement utiles, puis corriger le classement des catégories mal étiquetées dans l’import Pokémon Z. Ensuite, sélectionner les compléments manquants et préparer les compositions d’écran de Sunset Arise sans dupliquer les binaires sources.


## Analyse exhaustive des ressources Pokémon Z

L'ensemble des 595 ressources classées interface (322 Pictures, 118 Windowskins, 149 Battlebacks et 6 Transitions) a été trié par famille et par rôle présumé dans `ANALYSE_EXHAUSTIVE_RESSOURCES_POKEMON_Z.md`. Ce document recense tous les chemins et distingue la sélection actuelle, les alternatives Galar, les mini-jeux hors périmètre et les fonds de combat. Le tri par nom/dossier n'est pas présenté comme une validation visuelle exhaustive.

Le cahier des écrans à créer ou compléter est dans `CAHIER_ECRANS_MANQUANTS_ET_ASSEMBLAGE.md`.

## Contrôle visuel ciblé des candidats Pokémon Z

Le contrôle visuel individuel de 17 candidats (éléments EBS, panneaux d'équipe, fenêtres, panneaux de combat et transitions) est consigné dans `CONTROLE_VISUEL_CANDIDATS_POKEMON_Z.md`. Aucun nouvel élément n'a été ajouté : les candidats EBS et équipe observés introduisent une identité graphique distincte de Galar, tandis que les panneaux de combat déjà copiés restent des pièces à assembler et non un écran terminé. Ce contrôle est ciblé et ne vaut pas inspection visuelle des 595 ressources.
