# Clôture rapide de la sélection d'interface Galar

Date : 22 décembre 2026  
Projet : Pokémon Sunset Arise  
Base : `assets/ui/galar/montmoguri/`

## Décision

La phase de sélection visuelle de l'interface est clôturée sur la base existante Montmoguri / Montblanc, validée par le propriétaire du projet. On ne remplace pas ce pack et on ne relance pas une recherche générale de ressources.

Les captures de Pokémon Épée / Bouclier déjà répertoriées dans `README.md` et `CONTROLE_INTERFACE_GALAR_MONTBLANC.md` servent de références de composition et de hiérarchie visuelle. Elles ne sont pas copiées dans les assets du jeu.

## Ressources retenues comme base

- Sac : composants PNG déjà inspectés ; conserver les candidats utiles (tuiles, sélection, argent, navigation des poches, défilement). L'élément HM reste conditionnel ; les cœurs de concours sont hors sélection de base.
- Équipe : composants PNG déjà inspectés (tuiles, cadres de sélection, types, objets tenus, fenêtre d'information).
- PC : conserver les composants PNG et fonds recensés ; les fonds restent décoratifs.
- Résumé : conserver les composants utiles aux pages, capacités, statistiques et indicateurs ; exclure Téracristallisation. Ne pas activer Dynamax/Gigamax ou concours par simple présence dans le pack.
- Menus communs et dialogues : conserver les cadres, curseurs, icônes et éléments PNG recensés comme matière première.
- Types, chiffres, flèches et icônes PokéSprite : conserver dans leurs emplacements existants, sans duplication.

Les ressources originales restent inchangées dans `assets/`. Les BIN/PAL ne sont pas chargés directement dans le client web/Android : leur conversion relève d'une étape technique ultérieure, distincte de la sélection visuelle.

## Améliorations à appliquer lors de la reconstruction des écrans

Les captures Sword/Shield servent à guider les améliorations suivantes, sans reconstruire l'interface depuis zéro :

1. Reprendre la hiérarchie et la composition Galar : zones de liste, panneau de détails, titres, catégories et aides contextuelles.
2. Rendre la sélection/focus immédiatement visible, y compris sans survol souris.
3. Adapter les commandes au tactile : zones d'appui confortables, navigation simple et commandes persistantes lorsque nécessaire.
4. Préserver un pixel art net lors du redimensionnement ; éviter le flou et les étirements.
5. Garder les données (noms, niveaux, PV, capacités, objets, statistiques) dynamiques et séparées des images.
6. Garder les écrans cohérents entre sac, équipe, PC, résumé, menus et dialogues.

## Éléments non fournis par le pack

- Aucun HUD d'exploration complet dédié n'a été identifié.
- Aucun écran de combat Galar complet n'est confirmé dans les familles importées.
- Les PNG sont des composants/planches et non des écrans autonomes.
- Les polices graphiques recensées ne constituent pas une police française complète.

Ces absences ne bloquent pas la clôture de la sélection du pack : elles seront traitées lors de la conception des écrans correspondants, en cohérence avec Montmoguri.

## Limite et statut de clôture

Cette clôture valide la **base visuelle et la sélection de référence**, pas un portage fonctionnel terminé, ni une comparaison pixel par pixel de chaque écran. Les inspections et observations déjà consignées dans `CONTROLE_INTERFACE_GALAR_MONTBLANC.md` restent la trace détaillée ; ce document les synthétise sans les recommencer.

**STATUT : SÉLECTION VISUELLE DE BASE CLÔTURÉE.** Les travaux ultérieurs sur l'interface seront limités à la reconstruction/adaptation et aux manques identifiés, sans rouvrir la sélection générale sauf découverte d'un problème concret.
