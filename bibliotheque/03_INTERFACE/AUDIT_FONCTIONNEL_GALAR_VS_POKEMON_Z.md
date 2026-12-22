# Audit fonctionnel — couverture Galar / Pokémon Z

Date : 22 décembre 2026  
Projet : Pokémon Sunset Arise  
Référence visuelle : Galar / Montmoguri en priorité  
Complément : ressources graphiques Pokémon Z déjà importées

## 1. Objet et méthode

Cet audit compare les fonctions d'interface attendues avec les familles réellement inventoriées dans le dépôt. Il distingue :
- **Ressource présente** : fichier ou famille constaté dans le dépôt.
- **Couverture graphique partielle** : éléments graphiques disponibles, mais écran complet non démontré.
- **Candidat Z** : ressource Pokémon Z dont le nom, le chemin et/ou l'aperçu indiquent un usage possible.
- **Non couvert** : aucun ensemble graphique suffisant n'a été identifié.
- **Fonctionnel non fourni** : logique, données, navigation, sauvegarde, réseau et adaptation tactile ne sont pas apportés par les images.

L'audit ne confond pas un nom de fichier avec une validation visuelle complète. Les images Z indiquées « candidat » ne sont pas déclarées intégrées à l'interface finale.

## 2. Comparaison écran par écran

| Écran / fonction | Galar/Montmoguri | Ressources Pokémon Z repérées | Décision pour Sunset Arise |
|---|---|---|---|
| HUD d'exploration permanent | Aucun dossier HUD dédié identifié | Aucun ensemble HUD complet identifiable dans les 322 Pictures | **Manquant.** À concevoir ; ne pas prétendre que Z le fournit. |
| Menu Pause / menu principal en jeu | Pas de famille dédiée dans les 122 fichiers | 19 images DP Pause Menu déjà copiées : fonds haut/milieu/bas, sélecteur et entrées Pokémon, Pokédex, sauvegarde, options, carte dresseur, sortie, contrôles | **Couverture graphique partielle.** Candidat de structure, mais esthétique Diamant/Perle différente de Galar ; ne pas le considérer comme reproduction Galar validée. |
| Sac | 13 ressources Galar | Famille Z Bag avec fonds, sacs, poches, curseurs, sélecteurs et glissière | **Galar conservé comme base.** Z est une réserve de pièces alternatives, pas une raison de remplacer le sac Galar. |
| Équipe Pokémon | 13 ressources Galar | Fond d'équipe, panneaux, états sélection/échange, barres PV, marqueurs Poké Ball | **Galar conservé comme base.** Pièces Z supplémentaires à comparer seulement si un composant Galar précis manque. |
| PC / stockage | 56 ressources Galar, dont fonds de boîtes, curseurs, marqueurs et informations | Pas de famille Z PC/stockage clairement identifiée dans l'inventaire Pictures | **Couverture graphique Galar partielle mais riche.** Pas de remplacement Z retenu. |
| Résumé Pokémon | 23 ressources Galar ; certains éléments Téra/Dynamax/concours explicitement exclus | Petites ressources Z de Poké Ball de résumé, sans ensemble de pages identifié | **Galar conservé.** Les pages, données et interactions restent à assembler ; aucune page Z complète validée. |
| Pokédex | Pas de famille Galar identifiée | Fond de menu Pokédex et deux icônes d'entrée dans le menu Pause | **Manquant en grande partie.** Le fond ne constitue ni la liste, ni la fiche espèce, ni les filtres, ni la navigation. |
| Combat — commandes et panneaux | Aucun écran de combat Galar complet confirmé | 21 ressources Z sélectionnées : commandes, boutons, panneaux joueur/adversaire, message, statuts, lineup et marqueurs Mega/Primo | **Complément graphique partiel.** Les composants existent, mais l'écran complet et ses variantes doivent être composés et contrôlés. |
| Combat — fonds et plateformes | Aucun fonds de combat inclus dans les 122 fichiers Galar | 149 Battlebacks Z : fonds, plateformes joueur et adversaire ; aperçu G8 contrôlé | **Réserve de fonds disponible.** Les aperçus G8 examinés sont rendus dans un style 3D/HD qui ne correspond pas directement au pixel art retenu ; ne pas les copier automatiquement dans la couche Galar. |
| Dialogues et choix | 4 ressources Galar de fenêtres de texte | 118 Windowskins Z, dont variantes BW/BW2/HGSS/DPP et séries de fenêtres | **Galar reste la base.** BW2 est un candidat de repli ; les 118 skins ne sont pas 118 écrans ni 118 besoins distincts. |
| Popup de carte / lieu | 1 popup Galar | Curseur de carte Z ; pas d'écran de carte complet identifié | **Galar conservé.** Interface cartographique complète non couverte. |
| Écran titre / démarrage | Aucun ensemble identifié | Aucun ensemble titre complet identifié dans les Pictures répertoriées | **Manquant.** À concevoir séparément. |
| Sauvegarde / chargement | Aucun écran dédié identifié | Entrées graphiques « save » du menu Pause uniquement | **Manquant.** L'icône/entrée de menu ne fournit pas l'écran, les emplacements, ni la logique de sauvegarde. |
| Paramètres / options | Aucun écran dédié identifié | Entrée graphique « options » du menu Pause uniquement | **Manquant.** Menus de réglages, valeurs, contrôles et persistance à créer. |
| Carte dresseur / profil | Aucun écran dédié identifié | Entrées graphiques trainer card du menu Pause uniquement | **Manquant.** Pas de carte complète validée. |
| Boutique / inventaire de magasin | Le sac Galar fournit des éléments réutilisables, pas un écran boutique | Pas d'écran boutique complet confirmé | **Non couvert.** À construire avec composants communs et données d'articles. |
| Échanges Pokémon | Aucun écran dédié identifié | Aucun ensemble échange complet identifié | **Non couvert.** À concevoir, notamment pour les échanges en ligne. |
| Multijoueur / lobby / combats en ligne | Aucun écran dédié identifié | Aucun ensemble réseau ou lobby identifié | **Non couvert.** À concevoir ; aucune image seule ne fournit le réseau. |
| Notifications, objectifs et journal de quêtes | Aucun HUD/journal complet identifié | Quelques icônes/entrées diverses, sans ensemble fonctionnel validé | **Non couvert.** Besoin à préciser dans la conception de l'interface. |

## 3. Vérifications visuelles ponctuelles sur Pokémon Z

Aperçus ouverts dans le dépôt :
- `Pictures/Bag/bag.png` et `Pictures/Bag/bag_1.PNG` : illustrations de sac, utilisables comme pièces graphiques, mais non nécessaires pour remplacer le sac Galar.
- `Pictures/Bag/bg.png` : fond/planche de composition ; transparence et découpage à traiter avant toute utilisation.
- `Pictures/partybg.png` : fond quadrillé bleu.
- `Pictures/partyPanelRound.png` : panneau vert d'équipe.
- `Pictures/pokedexMenubg.png` : fond rouge/noir portant le titre Pokédex ; c'est un fond de menu, pas un Pokédex complet.
- `Pictures/battleCommand.png` et `Pictures/battlePlayerBoxS.png` : fragments de commandes/panneau de combat.
- `Pictures/DP Pause Menu/pokemonA.png` et `pokedexA.png` : icônes de menu, pas des écrans.
- `Windowskins/Jess_Letreros/BW2.png` : skin de fenêtre de style Noir 2/Blanc 2.
- `Battlebacks/battlebgG8.png`, `playerbaseG8.png`, `enemybaseG8.png` : fond et plateformes de combat ; le fond G8 aperçu est de rendu HD/3D, à ne pas mélanger automatiquement à l'interface pixel art.

Ces aperçus sont des contrôles ciblés, pas une inspection exhaustive des 322 Pictures, 118 Windowskins ou 149 Battlebacks.

## 4. Ce que signifient les 45 fichiers déjà copiés

Les 45 fichiers restent un premier lot réel de compléments :
- 21 combat ;
- 19 menu Pause ;
- 1 fond de menu Pokédex ;
- 2 fenêtres/skins de dialogue ;
- 2 transitions.

Ils ne constituent pas 45 écrans. Ils ne prouvent pas que toutes les lacunes de Galar sont comblées. Plusieurs sont des fragments ou des entrées de menu.

## 5. Ressources à ne pas intégrer automatiquement

- Éléments de Téracristallisation : exclus du projet.
- Éléments Dynamax/Gigamax : non adoptés par simple présence dans un pack.
- Éléments de concours : ne pas activer de système de concours par simple présence d'images.
- Ressources d'autres mini-jeux (mines, Voltorb Flip, puzzles, artisanat, etc.) : hors périmètre tant que ces fonctionnalités ne sont pas retenues.
- Fonds Z au rendu 3D/HD : conserver comme référence/option tant qu'une cohérence avec le rendu pixel art n'est pas démontrée.

## 6. Bilan de couverture

- **Galar réutilisable comme base** : sac, équipe, PC, résumé, fenêtres de dialogue, types, popup de carte et composants communs.
- **Complément Z déjà copié** : commandes et panneaux de combat, fragments du menu Pause, fond Pokédex, skins de dialogue et transitions.
- **Lacunes toujours ouvertes** : HUD exploration, Pokédex complet, écran titre, écrans de sauvegarde/chargement et options, carte dresseur, boutique, échanges, lobby/multijoueur, interface de carte complète.
- **À assembler et tester** : écrans de combat, menu Pause, sac, équipe, PC, résumé et dialogues.
- **À concevoir spécifiquement** : composants absents sans ressource Z suffisamment compatible.

## 7. Suite requise avant de déclarer la bibliothèque d'interface complète

1. Faire l'inspection visuelle exhaustive des familles Z qui restent pertinentes, en priorisant les Pictures de combat, Pokédex, menus et les fenêtres.
2. Évaluer chaque ressource retenue contre la direction Galar/pixel art et la lisibilité mobile ; écarter les doublons et les styles incompatibles.
3. Produire une sélection complémentaire finale avec un rôle précis par fichier, pas un simple inventaire par nom.
4. Préparer des compositions de référence écran par écran et documenter les ressources manquantes à créer.
5. Vérifier les fichiers copiés et les chemins dans le dépôt après le workflow.
6. Ne déclarer l'interface complète qu'après contrôle visuel, composition de tous les écrans prévus et tests de rendu web/mobile. L'intégration fonctionnelle au moteur restera une étape distincte.

## 8. Références internes

- `INVENTAIRE_INTERFACE_GALAR.md`
- `CONTROLE_INTERFACE_GALAR_MONTBLANC.md`
- `REFERENTIEL_GENERAL_INTERFACE_SUNSET_ARISE.md`
- `COMPLEMENTS_POKEMON_Z_CATALOGUE.md`
- `ASSEMBLAGE_COMPLEMENTS_POKEMON_Z.md`
