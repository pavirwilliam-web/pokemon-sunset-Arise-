# Décision de migration — interface Pokémon Royal

Date : 23 décembre 2026  
Dépôt : `pavirwilliam-web/pokemon-sunset-Arise-`  
Statut au 24 décembre 2026 : extraction RGSSAD disponible et ressources Royal classées dans la bibliothèque ; la conception et l'analyse technique détaillée sont reportées.

## Décision utilisateur

Pokémon Royal devient la source principale de **toutes les interfaces utilisateur** de Pokémon Sunset Arise, à l'exception stricte de :

1. l'écran titre / écran de démarrage ;
2. les battlegrounds : fonds de combat ;
3. les sols / plateformes de combat.

Les battlegrounds et sols continueront d'être fournis par les ressources déjà inventoriées de **Pokémon Réunion (Re:Union DX)** et **Pokémon Z**. Ils ne doivent pas être importés depuis Pokémon Royal dans la sélection UI active.

Tout le reste de l'interface de Pokémon Royal doit être récupéré si la source le contient : menu en jeu et pause, sac et poches, équipe, résumé Pokémon et toutes ses pages, PC/boîtes/stockage, Pokédex, commandes et panneaux de combat, choix des capacités, PV/EXP/statuts/messages, dialogues, fenêtres, choix, notifications, carte/profil, sauvegarde/chargement, options, boutiques, centres, échanges, journal/quête, navigation, icônes, polices, transitions et autres écrans de service.

Cette liste définit le périmètre de recherche ; elle ne prétend pas que chaque écran ou variante existe dans l'archive.

## État réel de l'extraction disponible

Le staging actuel `assets/ui/pokemon-royal/extracted-staging/` contient 1 173 fichiers répartis ainsi :
- 712 Graphics/Animations
- 189 Graphics/Transitions
- 128 Graphics/Pictures
- 111 Graphics/Windowskins
- 16 Graphics/Icons
- 17 Fonts

Cette extraction est insuffisante pour certifier la récupération de tous les écrans. Le manifeste et l'ancien workflow ont limité la recherche aux familles graphiques visibles après extraction. La source principale est le conteneur chiffré `Game.rgssad` de l'archive Pokémon Royal v0.1.14.

La dernière URL MediaFire enregistrée a expiré/renvoyé du HTML au lieu du ZIP. Il faut relancer le workflow avec un lien de téléchargement valide de l'archive avant de prétendre récupérer les écrans/scripts encore absents.

## Règles de promotion / remplacement

- Ne jamais remplacer les ressources de battlegrounds ou de sols par Royal.
- Ne jamais importer l'écran titre Royal.
- Pour toutes les autres familles UI, inventorier les ressources Royal, les identifier et les comparer à l'interface active.
- Remplacer dans la sélection active les composants Galar/Montmoguri ou Pokémon Z correspondants par les versions Royal lorsqu'elles existent et sont validées.
- Conserver les anciens fichiers et leurs chemins dans les archives/staging ; pas de suppression destructive.
- Les éléments absents de Royal ne sont pas inventés : ils restent explicitement marqués comme manquants et peuvent être complétés par les ressources existantes approuvées.
- Phaser recevra ensuite des copies/adaptations (atlas, spritesheets, découpe, manifests, échelle et ancres) ; les originaux sont préservés.

## Prochaine action obligatoire

Obtenir une URL ZIP Pokémon Royal v0.1.14 encore valide, relancer l'extraction complète de `Game.rgssad`, puis auditer les écrans et ressources de toutes les familles hors exclusions. Mettre à jour le manifeste et le registre de remplacement avant de modifier les sélections actives.


## 10. Règle de classement physique Royal — correction bibliothèque

Le staging d'origine contient aussi des ressources techniques qui ne doivent pas entrer dans la sélection d'interface active. Le mapping central de bibliothèque les classe désormais séparément :

- **Candidats d'interface** : conservés sous `bibliotheque/03_INTERFACE/fichiers/pokemon-royal/extracted-staging/`.
- **Ressources de fonds/sols/plateformes de combat exclues** : archivées sous `bibliotheque/03_INTERFACE/archives/pokemon-royal-exclus-combat/extracted-staging/`.
- Les originaux et le manifeste de staging restent dans `assets/ui/pokemon-royal/extracted-staging/`.

Le filtre porte sur les noms explicites de battlebacks/battlegrounds, les bases joueur/adversaire (`playerbase` / `enemybase`), ainsi que les fonds de Ligue et fonds personnalisés de combat. Il ne supprime pas les animations d'attaques ou les effets de capacités simplement parce qu'ils sont utilisés pendant un combat : l'interface de combat reste dans le périmètre Royal.

Le workflow central recalcule le manifeste des copies physiques et lance ensuite l'audit SHA-256. Les copies déplacées dans l'archive d'exclusion restent inventoriées et vérifiables, mais ne sont pas des candidates d'interface actives.


## 11. Extension de l'exclusion titre / démarrage

Le classement physique exclut également `Titulo.PNG` (visuel de titre) et `InicioVideo.PNG` (visuel d'introduction au démarrage). Ces fichiers sont archivés sous `bibliotheque/03_INTERFACE/archives/pokemon-royal-exclus-titre/` et ne sont pas des candidates UI actives. Le staging original sous `assets/` reste intact.


## 12. Triage sémantique initial des candidats

Un premier triage structurel des 1 141 candidats Royal a été réalisé et consigné dans `TRIAGE_SEMANTIQUE_POKEMON_ROYAL.md`. Il distingue les familles UI prioritaires des effets de combat, animations overworld, présentations VS/Ligue et illustrations diverses.

Ce triage repose sur les chemins et noms de fichiers ; il ne constitue pas encore une validation visuelle individuelle. Aucun déplacement supplémentaire ni aucune suppression n'a été effectué. Les ressources restent conservées avec leurs originaux et empreintes SHA-256. La prochaine étape est la création de planches-contact et d'un registre de validation visuelle avant toute promotion/adaptation Phaser.


## 13. Mise à jour bibliothèque du 24 décembre 2026

Le staging extrait de `Game.rgssad` est disponible sous `assets/ui/pokemon-royal/extracted-staging-rgssad/`, avec copie miroir sous `bibliotheque/03_INTERFACE/fichiers/pokemon-royal/extracted-staging-rgssad/`. Le manifeste RGSSAD déclare 1 173 fichiers (712 Animations, 189 Transitions, 128 Pictures, 111 Windowskins, 16 Icons et 17 Fonts).

Le point d'entrée de bibliothèque a été remis à jour :
- `README.md` désigne Royal comme source UI principale.
- `INVENTAIRE_POKEMON_ROYAL.md` enregistre les familles et emplacements.
- L'ancien inventaire Galar/Z est conservé comme document historique et réserve, non comme sélection active.
- Les ressources titre et fonds/sols de combat restent dans leurs archives dédiées.

Aucun fichier source n'a été supprimé. Cette mise à jour est un classement documentaire et physique des ressources ; elle ne lance ni conception d'écran, ni conversion, ni intégration moteur. La bibliothèque sera reprise dossier par dossier lorsqu'elle sera suffisamment complète.
