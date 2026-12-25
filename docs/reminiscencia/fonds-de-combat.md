# Pokémon Réminiscence — fiche technique des fonds de combat

Contrôle établi à partir de l’inventaire de l’archive V2.3 (+DLC 1). Les 26 fichiers de `Graphics/Battlebacks/` sont conservés dans le périmètre de l’audit.

- Dimensions : 640 × 480 pour les 26 fichiers.
- Fichiers statiques : 9 PNG.
- Fichiers animés : 17 GIF.
- Nombre de frames GIF : de 8 à 88.
- Transparence : 24 fichiers avec alpha/transparence détectée, 2 sans.
- Cette fiche ne valide pas encore le rendu dans le moteur, le cadrage du sol, le point d’ancrage des combattants, la boucle d’animation ni la compatibilité mobile.

| Fichier | Format | Frames | Alpha | Taille |
|---|---:|---:|---|---:|
| battlebgBellTower.png | PNG | 1 | oui | 16 942 o |
| battlebgBellTowerTop.gif | GIF | 88 | oui | 2 511 292 o |
| battlebgBosqueAmarillo.png | PNG | 1 | oui | 19 512 o |
| battlebgBosqueNieve.png | PNG | 1 | oui | 18 951 o |
| battlebgBurnedTower0.gif | GIF | 8 | oui | 161 141 o |
| battlebgBurnedTower1.gif | GIF | 8 | oui | 166 315 o |
| battlebgBurnedTower2.gif | GIF | 8 | oui | 161 517 o |
| battlebgBurnedTowerAlt.gif | GIF | 14 | non | 45 153 o |
| battlebgCueva.png | PNG | 1 | oui | 16 083 o |
| battlebgEstelar.gif | GIF | 19 | oui | 252 840 o |
| battlebgFalls.gif | GIF | 8 | non | 26 952 o |
| battlebgForest.png | PNG | 1 | oui | 20 100 o |
| battlebgIndoorA.png | PNG | 1 | oui | 20 100 o |
| battlebgJusticia.gif | GIF | 8 | oui | 215 114 o |
| battlebgLagoAmarillo.png | PNG | 1 | oui | 13 771 o |
| battlebgLagoRojo.png | PNG | 1 | oui | 13 719 o |
| battlebgMarPetalos.gif | GIF | 18 | oui | 389 726 o |
| battlebgMina.png | PNG | 1 | oui | 19 329 o |
| battlebgPlaya.gif | GIF | 8 | oui | 128 122 o |
| battlebgPlayaNoche.gif | GIF | 8 | oui | 126 298 o |
| battlebgPrision.gif | GIF | 10 | oui | 312 954 o |
| battlebgTemplo.gif | GIF | 8 | oui | 201 027 o |
| battlebgTorre.gif | GIF | 8 | oui | 248 515 o |
| battlebgTorreExterior.gif | GIF | 8 | oui | 255 183 o |
| battlebgTrigo.gif | GIF | 17 | oui | 288 800 o |
| battlebgVolcan.gif | GIF | 16 | oui | 286 694 o |

## Points de vigilance

1. `battlebgBellTowerTop.gif` est le plus long (88 frames) et le plus lourd (environ 2,51 Mo) : vérifier sa durée de boucle et le coût du décodage.
2. `battlebgBurnedTower0/1/2.gif` partagent le même nombre de frames ; vérifier s’il s’agit de variantes d’une même scène ou de séquences distinctes.
3. Les deux GIF sans alpha (`battlebgBurnedTowerAlt.gif` et `battlebgFalls.gif`) doivent être contrôlés sur le fond réel pour éviter un rectangle opaque ou une composition incorrecte.
4. Les PNG transparents doivent être inspectés pour savoir si l’image est un fond complet ou un calque superposé.
5. Tous les fichiers ont la même taille de canevas, mais cela ne prouve pas que le moteur les affiche sans recadrage ni mise à l’échelle.

Aucun fichier image n’est inclus dans ce document ; il ne contient que les métadonnées de contrôle.
