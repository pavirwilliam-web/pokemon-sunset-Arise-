# Inventaire audio — Pokémon Sunset Arise

Dernière vérification : 22 décembre 2026  
Branche : `main`

Ce document suit les ressources audio déjà présentes et les besoins restants. Il ne constitue pas une validation d'intégration dans le moteur : aucune écoute comparative ni aucun test de lecture navigateur/mobile n'a été effectué dans cet inventaire.

## 1. Cris Pokémon — déjà récupérés, hors de cette famille

- Emplacement actuel : `assets/audio/pokemon-cries/pokeapi/pokemon/`
- Source : [PokeAPI/cries](https://github.com/PokeAPI/cries), commit épinglé `b3a9044bb839b5e3152aaa536c7b463a0fcf0140`.
- Fichiers OGG déclarés : `latest=1351`, `legacy=673`, soit **2 024 cris**.
- Provenance, licence amont, autorisation rapportée par le propriétaire et SHA-256 conservés dans `assets/audio/pokemon-cries/pokeapi/`.
- L'autorisation est consignée comme déclaration du propriétaire ; le présent document ne prétend pas constituer une vérification juridique indépendante.

**Classement :** ces cris relèvent de `bibliotheque/01_POKEMON/cris/` selon la règle de la bibliothèque. Ne pas les recopier dans `07_AUDIO`.

## 2. Bruitages de combat — présents

Emplacement actuel : `assets/audio/sfx/`

| Fichier | Usage | Provenance documentée |
|---|---|---|
| `sfx-attack.ogg` | Attaque | Kenney Impact Sounds — CC0 |
| `sfx-block.ogg` | Blocage | Kenney Impact Sounds — CC0 |
| `sfx-damage.ogg` | Dégâts | Kenney Impact Sounds — CC0 |
| `sfx-command.ogg` | Commande | Kenney Interface Sounds — CC0 |
| `sfx-turn-end.ogg` | Fin de tour | Kenney Interface Sounds — CC0 |
| `sfx-charge.ogg` | Charge | Pack Level Up, Power Up, Coin Get — CC0 |

Sources et attribution consignées dans le dépôt source épinglé :
- `https://kenney.nl/assets/impact-sounds`
- `https://kenney.nl/assets/interface-sounds`
- `https://opengameart.org/content/level-up-power-up-coin-get-13-sounds`

Le workflow d'import conserve les six fichiers et génère `SHA256SUMS.txt`. La provenance CC0 est documentée dans le README audio et le fichier de licences des assets du dépôt source, au commit `6dc06266c3263e93d8b8efd3d7e9a31b7db141f8`.

## 3. Effets originaux de retour de jeu — présents, contrôle à poursuivre

Toujours dans `assets/audio/sfx/` :

| Fichier | Durée | Format produit | Usage |
|---|---:|---|---|
| `shiny-discovery.wav` | 1,15 s | WAV mono, PCM 16 bits, 48 kHz | Découverte shiny |
| `super-effective.wav` | 0,72 s | WAV mono, PCM 16 bits, 48 kHz | Super-efficacité |
| `critical-hit.wav` | 0,58 s | WAV mono, PCM 16 bits, 48 kHz | Coup critique |

Ces trois sons sont synthétisés par `scripts/generate_shiny_sfx.py`, sans échantillon audio tiers. Ils ne doivent pas être étiquetés CC0 : leur statut de licence et leur politique de redistribution restent à consigner séparément.

## 4. Musiques — volontairement en attente

Aucune musique ne doit être récupérée depuis Re:Union DX ou une autre source à ce stade. Le propriétaire prévoit de fournir les musiques depuis sa ROM légalement obtenue. Prévoir ensuite un inventaire par lieu, situation, combat et séquence, sans lancer d'import avant réception des fichiers et vérification de leur provenance.

## 5. Ambiances et sons d'interface — à compléter

Éléments encore à rechercher et classer :
- ambiances extérieures et intérieures, eau, vent, pluie, neige et autres météos ;
- déplacements et interactions : pas, portes, objets, panneaux, transitions ;
- interface : navigation, validation, retour, ouverture/fermeture de menus, changement d'onglet et notifications ;
- objets et actions : Poké Balls, capture, soin, évolution, Méga-Évolution et objets importants ;
- retours de combat complémentaires : changements de statistiques, statuts, faiblesse/résistance et K.-O.

Priorité immédiate : rechercher des bruitages CC0 ou des ressources explicitement autorisées, vérifier chaque source et conserver les crédits. Ne pas importer de musique.

## 6. Source candidate repérée — interface audio Kenney

- **Pack :** Kenney — UI Audio (version 1.0).
- **Page officielle :** https://kenney.nl/assets/ui-audio
- **Contenu annoncé :** 50 fichiers audio.
- **Licence annoncée sur la page officielle :** Creative Commons CC0.
- **Usages décrits par la source :** boutons, switches et clics d'interface.
- **Statut bibliothèque :** source repérée et référencée uniquement. Les fichiers du pack ne sont pas encore récupérés ni copiés dans le dépôt ; aucune ressource n'est donc déclarée rangée ou prête à l'emploi.
- **Classement prévu si récupération :** `bibliotheque/07_AUDIO/fichiers/sfx/`, avec conservation de l'archive originale, de son fichier de licence et d'un manifeste des fichiers extraits.

Source officielle consultée : https://kenney.nl/assets/ui-audio (50 fichiers, licence CC0 affichée sur la page).

## 7. État technique et règle de rangement

- Les fichiers audio actifs restent actuellement sous `assets/audio/`, car les workflows du dépôt utilisent ces chemins.
- La présente fiche référence ces fichiers sans les dupliquer dans `bibliotheque/07_AUDIO/`.
- Une migration vers un emplacement canonique de bibliothèque devra être faite en une opération coordonnée avec la mise à jour et le test des workflows concernés.
- Les formats, durées, niveaux sonores, boucles, éventuelles coupures et compatibilités navigateur/mobile restent à vérifier par une passe technique dédiée.
- Aucun fichier de voix de Re:Union DX n'est autorisé par la seule présence dans l'archive ; ne pas extraire ni réutiliser ces voix.
