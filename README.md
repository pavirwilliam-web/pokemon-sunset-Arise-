# Pokémon Sunset Arise

Projet de fangame Pokémon indépendant. **Ce dépôt est actuellement une bibliothèque de ressources et de données en conservation ; ce n'est pas encore un projet RPG Maker / Pokémon Essentials directement jouable.**

## Reprendre le projet

Si tu récupères ce dépôt sur un nouvel ordinateur, commence ici :

1. [Passation humaine](docs/PASSATION_HUMAINE.md) — comment sauvegarder, cloner et reprendre le dépôt.
2. [État des bibliothèques et travaux restants](docs/ETAT_BIBLIOTHEQUES_ET_TRAVAUX_RESTANTS.md) — contenu de Re:Union DX (XDRP), Pokémon Z et des autres bibliothèques.
3. [Vision cible et décisions de jeu](docs/VISION_CIBLE_ET_DECISIONS_DE_JEU.md) — apparence attendue, systèmes et décisions de conception.

## État réel sur `main`

- La branche `main` conserve principalement les ressources sous `assets/` et 67 workflows GitHub sous `.github/workflows/`.
- Elle ne contient actuellement ni projet RPG Maker XP, ni projet Pokémon Essentials/PSDK prêt à ouvrir, ni moteur de jeu configuré.
- Les prototypes navigateur J1–J4 sont dans des branches et PR distinctes. Ils ne constituent pas une version finale validée.
- Aucun moteur définitif n'est choisi. Le choix entre RPG Maker XP + Pokémon Essentials, Pokémon SDK/PSDK ou une autre solution est à faire sur un futur ordinateur, après un test d'import.
- Les ressources brutes et leurs manifestes doivent être préservés. Ne pas déplacer, renommer ou supprimer les bibliothèques avant d'avoir compris les dépendances.

## Contenu principal

- `assets/reunion-dx/` — données brutes et grande bibliothèque graphique Re:Union DX.
- `assets/pokemon-z/` — ressources graphiques et données source Pokémon Z.
- `assets/pokemon/` — sprites de combat, boîte, overworld, empreintes et ressources candidates.
- `assets/characters/` — personnages et sprites d'overworld.
- `assets/items/` — icônes d'objets.
- `assets/audio/` — musiques, ambiances, cris et effets sonores.

## Attention

La présence d'un fichier ne garantit ni sa compatibilité avec un futur moteur, ni les droits de redistribution. Les manifestes indiquent les sources et l'intégrité quand ces informations sont disponibles ; les autorisations doivent être vérifiées pack par pack. Les succès de workflows ou de déploiements ne signifient pas que le jeu est jouable.

Le propriétaire du projet conserve les décisions créatives, le choix du moteur et les décisions de conversion ou de suppression.
