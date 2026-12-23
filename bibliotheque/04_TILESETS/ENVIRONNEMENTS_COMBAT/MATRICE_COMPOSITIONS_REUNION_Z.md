# Matrice des compositions — fonds et plateformes de combat

Date du relevé : 23 décembre 2026  
Sources : Pokémon Re:Union DX et Pokémon Z, copies canoniques dans `assets/`.  
Statut : cartographie de noms et présence de fichiers ; les rôles spatiaux et les assemblages restent à valider visuellement.

## Re:Union DX — couches Essentials

Le dossier racine contient 154 fichiers : 36 fonds `*_bg.png`, 47 couches `*_base0.png`, 47 couches `*_base1.png` et 24 panneaux `*_message.png`. Le regroupement par préfixe révèle 32 ensembles avec fond + base0 + base1, et 19 groupes partiels.

**Important :** cette matrice conserve les noms `base0` et `base1` sans leur attribuer définitivement joueur/adversaire. L'ordre et le rôle doivent être confirmés sur les aperçus et les règles du moteur source.

### Ensembles avec fond et deux bases (32)

| Famille/variante | Fond | Base 0 | Base 1 | Message |
|---|---|---|---|---|
| cave1 | cave1_bg.png | cave1_base0.png | cave1_base1.png | cave1_message.png |
| cave2 | cave2_bg.png | cave2_base0.png | cave2_base1.png | cave2_message.png |
| cave3 | cave3_bg.png | cave3_base0.png | cave3_base1.png | cave3_message.png |
| champion1 | champion1_bg.png | champion1_base0.png | champion1_base1.png | champion1_message.png |
| champion2 | champion2_bg.png | champion2_base0.png | champion2_base1.png | champion2_message.png |
| city | city_bg.png | city_base0.png | city_base1.png | city_message.png |
| distortion | distortion_bg.png | distortion_base0.png | distortion_base1.png | distortion_message.png |
| elite1 | elite1_bg.png | elite1_base0.png | elite1_base1.png | elite1_message.png |
| elite2 | elite2_bg.png | elite2_base0.png | elite2_base1.png | elite2_message.png |
| elite3 | elite3_bg.png | elite3_base0.png | elite3_base1.png | elite3_message.png |
| elite4 | elite4_bg.png | elite4_base0.png | elite4_base1.png | elite4_message.png |
| elite5 | elite5_bg.png | elite5_base0.png | elite5_base1.png | elite5_message.png |
| elite6 | elite6_bg.png | elite6_base0.png | elite6_base1.png | elite6_message.png |
| elite7 | elite7_bg.png | elite7_base0.png | elite7_base1.png | elite7_message.png |
| elite8 | elite8_bg.png | elite8_base0.png | elite8_base1.png | elite8_message.png |
| field | field_bg.png | field_base0.png | field_base1.png | field_message.png |
| field_eve | field_eve_bg.png | field_eve_base0.png | field_eve_base1.png | — |
| field_night | field_night_bg.png | field_night_base0.png | field_night_base1.png | — |
| forest | forest_bg.png | forest_base0.png | forest_base1.png | forest_message.png |
| indoor1 | indoor1_bg.png | indoor1_base0.png | indoor1_base1.png | indoor1_message.png |
| indoor2 | indoor2_bg.png | indoor2_base0.png | indoor2_base1.png | indoor2_message.png |
| indoor3 | indoor3_bg.png | indoor3_base0.png | indoor3_base1.png | indoor3_message.png |
| rocky | rocky_bg.png | rocky_base0.png | rocky_base1.png | rocky_message.png |
| rocky_eve | rocky_eve_bg.png | rocky_eve_base0.png | rocky_eve_base1.png | — |
| rocky_night | rocky_night_bg.png | rocky_night_base0.png | rocky_night_base1.png | — |
| snow | snow_bg.png | snow_base0.png | snow_base1.png | snow_message.png |
| snow_eve | snow_eve_bg.png | snow_eve_base0.png | snow_eve_base1.png | — |
| snow_night | snow_night_bg.png | snow_night_base0.png | snow_night_base1.png | — |
| underwater | underwater_bg.png | underwater_base0.png | underwater_base1.png | underwater_message.png |
| water | water_bg.png | water_base0.png | water_base1.png | water_message.png |
| water_eve | water_eve_bg.png | water_eve_base0.png | water_eve_base1.png | — |
| water_night | water_night_bg.png | water_night_base0.png | water_night_base1.png | — |

### Groupes partiels (19)

| Famille/variante | Fichiers présents | Nature du groupe |
|---|---|---|
| cave1_ice | cave1_ice_base0.png, cave1_ice_base1.png | couches seules |
| cave1_water | cave1_water_base0.png, cave1_water_base1.png | couches seules |
| cave2_ice | cave2_ice_base0.png, cave2_ice_base1.png | couches seules |
| cave2_water | cave2_water_base0.png, cave2_water_base1.png | couches seules |
| cave3_ice | cave3_ice_base0.png, cave3_ice_base1.png | couches seules |
| cave3_water | cave3_water_base0.png, cave3_water_base1.png | couches seules |
| city_eve | city_eve_bg.png | fond seul |
| city_night | city_night_bg.png | fond seul |
| forest_eve | forest_eve_bg.png | fond seul |
| forest_night | forest_night_bg.png | fond seul |
| grass | grass_base0.png, grass_base1.png | couches seules |
| grass_eve | grass_eve_base0.png, grass_eve_base1.png | couches seules |
| grass_night | grass_night_base0.png, grass_night_base1.png | couches seules |
| ice | ice_base0.png, ice_base1.png | couches seules |
| ice_eve | ice_eve_base0.png, ice_eve_base1.png | couches seules |
| ice_night | ice_night_base0.png, ice_night_base1.png | couches seules |
| sand | sand_base0.png, sand_base1.png | couches seules |
| sand_eve | sand_eve_base0.png, sand_eve_base1.png | couches seules |
| sand_night | sand_night_base0.png, sand_night_base1.png | couches seules |

Les groupes partiels ne sont pas considérés comme incomplets au sens d'une erreur : certains peuvent être des variantes de fond réutilisant une base commune, ou des couches de sol autonomes associées à une autre scène. Aucun fichier manquant ne doit être fabriqué avant vérification du système d'origine.

## Pokémon Z — associations par suffixe

Le dossier contient 149 fichiers organisés en 50 clés de terrain : 50 fonds `battlebg*`, 49 plateformes `enemybase*` et 50 plateformes `playerbase*`. La seule clé incomplète repérée par correspondance stricte de suffixe est `Molino`.

| Clé | Fond | Plateforme adversaire | Plateforme joueur | État |
|---|---|---|---|---|
| Agua | battlebgAgua.png | enemybaseAgua.png | playerbaseAgua.png | 3/3 |
| AM1 | battlebgAM1.png | enemybaseAM1.png | playerbaseAM1.png | 3/3 |
| AM2 | battlebgAM2.png | enemybaseAM2.png | playerbaseAM2.png | 3/3 |
| AM3 | battlebgAM3.png | enemybaseAM3.png | playerbaseAM3.png | 3/3 |
| AM4 | battlebgAM4.png | enemybaseAM4.png | playerbaseAM4.png | 3/3 |
| Arma | battlebgArma.png | enemybaseArma.png | playerbaseArma.png | 3/3 |
| Atardecer | battlebgAtardecer.png | enemybaseAtardecer.png | playerbaseAtardecer.png | 3/3 |
| Blaine | battlebgBlaine.png | enemybaseBlaine.png | playerbaseBlaine.png | 3/3 |
| Bosque | battlebgBosque.png | enemybaseBosque.png | playerbaseBosque.png | 3/3 |
| BosqueAnge | battlebgBosqueAnge.png | enemybaseBosqueAnge.png | playerbaseBosqueAnge.png | 3/3 |
| BosqueLila | battlebgBosqueLila.png | enemybaseBosqueLila.png | playerbaseBosqueLila.png | 3/3 |
| Cielo | battlebgCielo.png | enemybaseCielo.png | playerbaseCielo.png | 3/3 |
| CorazonArma | battlebgCorazonArma.png | enemybaseCorazonArma.png | playerbaseCorazonArma.png | 3/3 |
| Cueva | battlebgCueva.png | enemybaseCueva.png | playerbaseCueva.png | 3/3 |
| CuevaAmarilla | battlebgCuevaAmarilla.png | enemybaseCuevaAmarilla.png | playerbaseCuevaAmarilla.png | 3/3 |
| CuevaAzul | battlebgCuevaAzul.png | enemybaseCuevaAzul.png | playerbaseCuevaAzul.png | 3/3 |
| CuevaRoja | battlebgCuevaRoja.png | enemybaseCuevaRoja.png | playerbaseCuevaRoja.png | 3/3 |
| Desierto | battlebgDesierto.png | enemybaseDesierto.png | playerbaseDesierto.png | 3/3 |
| Flare | battlebgFlare.png | enemybaseFlare.png | playerbaseFlare.png | 3/3 |
| Flores1 | battlebgFlores1.png | enemybaseFlores1.png | playerbaseFlores1.png | 3/3 |
| Flores2 | battlebgFlores2.png | enemybaseFlores2.png | playerbaseFlores2.png | 3/3 |
| G5 | battlebgG5.png | enemybaseG5.png | playerbaseG5.png | 3/3 |
| G8 | battlebgG8.png | enemybaseG8.png | playerbaseG8.png | 3/3 |
| Helado | battlebgHelado.png | enemybaseHelado.png | playerbaseHelado.png | 3/3 |
| Interior | battlebgInterior.png | enemybaseInterior.png | playerbaseInterior.png | 3/3 |
| InteriorMarron | battlebgInteriorMarron.png | enemybaseInteriorMarron.png | playerbaseInteriorMarron.png | 3/3 |
| InteriorOscuro | battlebgInteriorOscuro.png | enemybaseInteriorOscuro.png | playerbaseInteriorOscuro.png | 3/3 |
| InteriorRojo | battlebgInteriorRojo.png | enemybaseInteriorRojo.png | playerbaseInteriorRojo.png | 3/3 |
| Madriguera | battlebgMadriguera.png | enemybaseMadriguera.png | playerbaseMadriguera.png | 3/3 |
| Mansion | battlebgMansion.png | enemybaseMansion.png | playerbaseMansion.png | 3/3 |
| MansionBW | battlebgMansionBW.png | enemybaseMansionBW.png | playerbaseMansionBW.png | 3/3 |
| Mente | battlebgMente.png | enemybaseMente.png | playerbaseMente.png | 3/3 |
| Mirra | battlebgMirra.png | enemybaseMirra.png | playerbaseMirra.png | 3/3 |
| Molino | battlebgMolino.png | — | playerbaseMolino.png | 2/3 — incomplet |
| Monte | battlebgMonte.png | enemybaseMonte.png | playerbaseMonte.png | 3/3 |
| MonteRojo | battlebgMonteRojo.png | enemybaseMonteRojo.png | playerbaseMonteRojo.png | 3/3 |
| Nocturno | battlebgNocturno.png | enemybaseNocturno.png | playerbaseNocturno.png | 3/3 |
| Otono | battlebgOtono.png | enemybaseOtono.png | playerbaseOtono.png | 3/3 |
| Pantano | battlebgPantano.png | enemybasePantano.png | playerbasePantano.png | 3/3 |
| Playa | battlebgPlaya.png | enemybasePlaya.png | playerbasePlaya.png | 3/3 |
| Playa2 | battlebgPlaya2.png | enemybasePlaya2.png | playerbasePlaya2.png | 3/3 |
| Pradera | battlebgPradera.png | enemybasePradera.png | playerbasePradera.png | 3/3 |
| Pradera3 | battlebgPradera3.png | enemybasePradera3.png | playerbasePradera3.png | 3/3 |
| Prisma1 | battlebgPrisma1.png | enemybasePrisma1.png | playerbasePrisma1.png | 3/3 |
| Pueblo | battlebgPueblo.png | enemybasePueblo.png | playerbasePueblo.png | 3/3 |
| Reflexion | battlebgReflexion.png | enemybaseReflexion.png | playerbaseReflexion.png | 3/3 |
| Snow | battlebgSnow.png | enemybaseSnow.png | playerbaseSnow.png | 3/3 |
| Sub | battlebgSub.png | enemybaseSub.png | playerbaseSub.png | 3/3 |
| Vanitas | battlebgVanitas.png | enemybaseVanitas.png | playerbaseVanitas.png | 3/3 |
| Xerneas | battlebgXerneas.png | enemybaseXerneas.png | playerbaseXerneas.png | 3/3 |

Pour `Molino`, `battlebgMolino.png` et `playerbaseMolino.png` existent, mais `enemybaseMolino.png` n'est pas présent. Ne pas remplacer par une plateforme d'un autre terrain sans essai visuel.

## Proposition de structure de scène Phaser

Pour chaque composition validée, créer un manifeste séparé qui référence les sources sans les modifier :

1. `background` : image de fond.
2. `farPlatform` : rôle à confirmer pour `base0` ou `enemybase`.
3. `nearPlatform` : rôle à confirmer pour `base1` ou `playerbase`.
4. `environmentLayers` : éléments décoratifs séparés, optionnels.
5. `battleUi` : panneaux de message et interface, hors composition du décor.

Les ancres, échelles, profondeurs et positions doivent être stockées dans le manifeste de scène. Les ressources adaptées seront des copies de build ; les originaux resteront intacts.

## Priorités de validation

1. Confirmer l'orientation réelle des deux bases Re:Union DX sur plusieurs exemples (cave1, field, forest, indoor1).
2. Vérifier si les fonds de variantes (`city_eve`, `city_night`, `forest_eve`, `forest_night`) réutilisent les bases de leur famille principale.
3. Vérifier comment les couches `*_ice` et `*_water` de grottes s'associent aux fonds cave1/cave2/cave3.
4. Résoudre l'unique clé Pokémon Z incomplète `Molino` sans créer de ressource artificielle.
5. Évaluer séparément les 4 textures EBDX `base/`, les 24 fonds PNG EBDX, et les 69 éléments EBDX avant d'établir des compositions actives.

Cette matrice ne constitue pas encore une sélection finale de fonds : elle décrit les correspondances de fichiers réellement présentes et les vérifications restantes.


## Observation visuelle comparative de base0/base1

Les aperçus de quatre paires (`cave1`, `field`, `forest`, `indoor1`) montrent une différence cohérente : `base0` présente généralement une forme plus haute/profonde ou une bordure arrière plus marquée, tandis que `base1` présente une plateforme plus basse/plus aplatie au premier plan. Cela suggère un ordre **arrière/lointain (`base0`) puis avant/proche (`base1`)** pour la composition visuelle. Cette observation ne suffit toutefois pas à affirmer que `base0` = adversaire et `base1` = joueur dans le moteur d'origine. Le mapping de gameplay reste donc neutre jusqu'à vérification des règles EBDX/Essentials ou d'une scène de combat source.
