# Pokémon Royal — extraction des interfaces depuis Game.rgssad

Date : 23 décembre 2026 — workflow de déchiffrement corrigé; sortie temporaire créée par l'outil

## Constat

L'archive Pokémon Royal v0.1.14 contient 6 780 entrées ZIP et le conteneur chiffré `JUEGO/Game.rgssad` (504 201 369 octets). Le premier workflow ne cherchait que des répertoires graphiques déjà extraits ; il n'a donc récupéré que trois polices de l'outil de mise à jour.

## Correction

Le workflow `.github/workflows/stage-pokemon-royal-interface.yml` extrait maintenant `Game.rgssad` avec RPG Maker Decrypter (uuksu/RPGMakerDecrypter, version 3.0.4, licence MIT), puis recherche les familles graphiques :
- Graphics/Pictures
- Graphics/Windowskins
- Graphics/Transitions
- Graphics/Icons
- Graphics/Animations
- Fonts

L'écran titre est exclu. Les fichiers extraits sont déposés dans un nouveau staging et copiés en miroir dans la bibliothèque avec vérification SHA-256.

## Sécurité de la migration

Cette extraction ne remplace ni ne supprime les interfaces Galar/Montmoguri ni les compléments Pokémon Z. Le remplacement ne sera fait qu'après inventaire et contrôle des ressources effectivement extraites, afin de ne pas remplacer une bibliothèque existante par un staging incomplet.

## Contrôle des évolutions

Le manifeste recense les ressources dont les noms évoquent les évolutions, les changements de forme, les Méga-Évolutions ou le Dynamax. Ce repérage par nom ne suffit pas à certifier une animation : les spritesheets et ressources de données devront être examinés séparément.
