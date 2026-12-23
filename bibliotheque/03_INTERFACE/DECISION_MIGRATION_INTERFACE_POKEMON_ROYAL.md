# Décision de migration — interface Pokémon Royal

Date : 23 décembre 2026  
Dépôt : `pavirwilliam-web/pokemon-sunset-Arise-`  
Statut : périmètre confirmé ; récupération complète bloquée par l'archive source à réextraire.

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
