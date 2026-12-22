# Contrôle visuel ciblé des candidats Pokémon Z

Date : 22 décembre 2026  
Branche : `main`  
Référence de comparaison : Galar / Montmoguri.  
Nature du contrôle : ouverture effective des fichiers image listés ci-dessous ; il ne s'agit pas d'une validation visuelle des 595 ressources dans leur totalité.

## Résultats du contrôle

| Fichier | Rôle visuel observé | Décision |
|---|---|---|
| `Pictures/EBS/battleBackButtons.png` | Trois boutons de retour, avec états orange/vert et contour rouge | Ne pas importer : composant isolé, style et états non raccordés à l'ensemble Galar |
| `Pictures/EBS/battleBagChoices.png` | Six grandes cases gris clair, avec sélection rouge | Ne pas importer : panneau de choix isolé ; palette et contour différents de la base Galar |
| `Pictures/EBS/battleBagLast.png` | Trois capsules horizontales gris clair, sélection rouge | Ne pas importer : doublon fonctionnel possible avec la navigation à concevoir, cohérence Galar non démontrée |
| `Pictures/EBS/battleItemConfirm.png` | Deux grands panneaux gris et deux variantes blanches à contour rouge | Ne pas importer : fragments de confirmation, états et usage exacts non intégrés |
| `Pictures/EBS/battleLastItem.png` | Petite barre horizontale gris/blanc | Ne pas importer : élément trop isolé pour justifier un ajout |
| `Pictures/partyPanelRect.png` | Panneau rectangulaire vert, contour vert foncé | Ne pas importer : composant d'équipe d'une autre identité visuelle |
| `Pictures/partyPanelRectSel.png` | Variante sélectionnée rouge/verte | Ne pas importer : confirme une famille graphique distincte de Galar |
| `Pictures/partyHP.png` | Barre PV très compacte, texte PS | Ne pas importer : fragment de jauge, aucune nécessité Galar démontrée |
| `Pictures/partybg.png` | Fond bleu quadrillé, plein écran | Ne pas importer : fond d'équipe alternatif ; Galar reste prioritaire |
| `Windowskins/Jess_Letreros/BW2.png` | Cadre sombre bleu nuit à motifs et icônes latérales | Candidat alternatif documenté, mais non retenu : identité BW2 distincte, Galar conserve les fenêtres |
| `Pictures/windowskin.png` | Petit cadre gris/violet sur fond transparent | Ne pas importer : élément isolé, style non aligné avec les fenêtres Galar |
| `Pictures/battleCommand.png` | Planche sombre avec panneau octogonal et petits éléments | Déjà présent dans la couche complémentaire ; conserver pour étude de composition combat, pas comme écran autonome |
| `Pictures/battleFight.png` | Planche sombre avec panneau de commande octogonal | Déjà présent dans la couche complémentaire ; conserver pour étude de composition combat |
| `Pictures/battlePlayerBoxS.png` | Panneau joueur sombre, jauge PS | Déjà présent dans la couche complémentaire ; candidat pour l'assemblage combat |
| `Pictures/battleFoeBoxS.png` | Panneau adversaire sombre, jauges HP/PS | Déjà présent dans la couche complémentaire ; candidat pour l'assemblage combat |
| `Transitions/Battle.png` | Effet de transition en niveaux de gris, rendu flou | Déjà présent ; conserver comme ressource candidate, compatibilité et rendu web à tester avant usage |
| `Transitions/vsBall.png` | Sprite de dresseur pixelisé, fond blanc/noir de planche | Déjà présent ; sprite visible, mais compatibilité stylistique avec les personnages retenus non validée |

## Décisions de sélection

1. Aucun nouveau fichier n'est ajouté à la couche Galar-first lors de ce contrôle.
2. Les cinq fichiers EBS de choix/confirmation d'objet sont écartés de la sélection actuelle : leur palette gris clair/rouge et leur forme de panneaux ne démontrent pas une meilleure couverture que l'assemblage à construire.
3. Les panneaux d'équipe verts et le fond bleu sont écartés afin de ne pas introduire une seconde identité graphique dans les écrans équipe/sac qui restent basés sur Galar.
4. Le Windowskin BW2 reste un candidat alternatif isolé, pas le cadre par défaut. Le cadre Galar reste prioritaire.
5. Les éléments de combat déjà copiés restent utiles comme pièces d'assemblage. Leur présence ne signifie pas que l'écran de combat est terminé ou fonctionnel.
6. Les deux transitions déjà copiées sont conservées en bibliothèque, mais ne sont pas déclarées prêtes à l'emploi sans test de rendu et de raccordement.

## Limites

- Ce contrôle porte sur 17 fichiers ouverts individuellement, pas sur l'ensemble des 595 ressources.
- Il ne teste pas les dimensions d'affichage, le redimensionnement, la transparence dans le navigateur, les animations ni les interactions.
- Aucun écran n'est déclaré terminé sur la base de ce contrôle.
- Les originaux Pokémon Z restent intacts ; aucune ressource Galar n'est remplacée.

## Suite recommandée

Poursuivre l'inspection visuelle ciblée des ressources de combat et des fenêtres uniquement lorsqu'un écran précis présente une lacune documentée. Priorité à la composition de l'écran de combat à partir des composants déjà sélectionnés ; ne pas élargir la copie par simple accumulation d'images.
