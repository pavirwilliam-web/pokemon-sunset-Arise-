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

## État au 23 décembre 2026 — blocage de la source

- Le téléchargement initial du ZIP v0.1.14 a réussi (814,1 Mio) et l'archive interne `Game.rgssad` a été isolée (504 201 369 octets).
- Le workflow a été corrigé pour employer l'option CLI `--reconstruct-project` et ne plus précréer le dossier de sortie.
- Lors de la dernière relance, l'ancienne URL MediaFire directe a renvoyé une page HTML de 33 202 octets au lieu du ZIP : lien direct expiré/invalide.
- Le workflow est désormais manuel et exige une URL MediaFire de page de téléchargement encore valide ou une URL directe vers le ZIP.
- Aucun remplacement des interfaces actives n'a été effectué. Les trois polices de l'ancien staging restent identifiées comme ressources de l'outil de mise à jour, pas comme interface graphique du jeu.
