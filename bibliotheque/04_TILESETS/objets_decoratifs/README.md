# Objets décoratifs — index inspecté visuellement

Les fichiers sources sont conservés dans `assets/reunion-dx/library/Graphics/Characters/`. Ce dossier sert au classement documentaire sans duplication.

## Objets naturels inspectés

| Fichier | Apparence constatée | Classement |
|---|---|---|
| `Object rock.png` | Planche de petits rochers et variantes | Décoration rocheuse polyvalente ; montagne, grotte ou terrain rocailleux |
| `Object boulder.png` | Planche de gros blocs rocheux | Décoration/obstacle polyvalent ; montagne ou grotte selon le décor |
| `crystalsbig.png` | Grandes formations cristallines iridescentes | Environnement cristallin / grotte spéciale, thème candidat hors des cinq biomes actuels |
| `crystalslittle.png` | Petits cristaux iridescents en plusieurs tailles | Environnement cristallin / grotte spéciale |

## Objets de carte identifiés par nom, encore à inspecter

- `Object raid den.png` — antre
- `Object ball.png` — objet ramassable
- `Object chest.png` — coffre
- `Object_NinjaHide.png` — cachette
- `Object_Strength.png` — objet associé à une interaction de force
- `Object_heart.png` — rôle visuel à identifier
- `Object_prism.png` — rôle visuel à identifier

Ces objets interactifs ne sont pas tous des décorations naturelles. Ils doivent rester dans la catégorie objets de carte tant que leur fonction n'est pas déterminée.

## Règle de classement

Les rochers peuvent être référencés depuis plusieurs biomes sans dupliquer le binaire. Les cristaux ne sont pas classés automatiquement en montagne : ils sont identifiés comme un thème cristallin/souterrain candidat. Les antres, coffres et objets de gameplay restent séparés des éléments purement décoratifs.

Les originaux n'ont pas été déplacés, renommés ou modifiés.


## Inspection visuelle complémentaire

| Fichier | Apparence constatée | Catégorie |
|---|---|---|
| `Object raid den.png` | Structure circulaire de pierres avec colonne/énergie colorée animée | Objet spécial de carte / antre, pas une décoration naturelle |
| `Object ball.png` | Poké Balls au sol en plusieurs frames | Objet ramassable / événement |
| `Object_chest.png` | Coffre rouge en plusieurs états (fermé/ouvert) | Objet interactif de carte |
| `Object_NinjaHide.png` | Plusieurs petits éléments blancs/bruns/verts en formes de cachette ou d'effet | À identifier précisément ; pas classé comme biome |
| `Object_Strength.png` | Gros rocher gris en plusieurs frames | Obstacle interactif de type Force ; roche polyvalente |
| `Object_heart.png` | Cœurs rouges en plusieurs frames | Icône/effet, pas une décoration environnementale |
| `Object_prism.png` | Prismes verts et bleus en plusieurs frames | Objet/effet spécial, pas une décoration naturelle |

Le fichier `Object_chest.png` utilise bien un « c » minuscule ; le chemin `Object chest.png` n'existe pas à cet emplacement. `Object_NinjaHide.png` reste à documenter avec sa fonction exacte. Les objets interactifs sont référencés dans cette catégorie mais ne seront pas ventilés dans les cinq biomes naturels.
