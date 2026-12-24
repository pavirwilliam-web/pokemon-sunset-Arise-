# J3 — BattleSession et contrôles mobiles

## Portée
- Encapsuler les flux de `@pkmn/sim` dans `BattleSession`.
- Exposer des commandes explicites pour démarrer un combat, envoyer un choix joueur et lire des événements de protocole typés.
- Ajouter un contrôleur commun tactile/clavier : D-pad, boutons A/B, maintien directionnel, relâchement et adaptation au redimensionnement.
- Garder les boutons dans la zone sûre du canvas et au moins 44 px de diamètre.
- Ne pas créer encore la scène de combat complète, les déplacements du personnage, les rencontres ou la progression : ces éléments appartiennent aux jalons suivants.

## Contrat BattleSession
- Entrée : format et deux équipes déjà préparées au format packed Showdown.
- Sortie : événements typés pour tour, demande de choix, victoire, égalité, erreur et lignes de protocole génériques.
- Un seul démarrage et un seul lecteur d'événements par session.
- Les choix sont envoyés au flux du joueur concerné.
- La couche UI ne manipule pas directement les flux du simulateur.

## Contrat contrôles
- Événements `direction-down`, `direction-up` et `action`.
- Tactile : quatre directions + A/B.
- Clavier : flèches ou WASD, Entrée/Espace/Z pour A, Échap/Retour arrière/X pour B.
- Les contrôles sont un socle d'entrée ; les scènes de jeu futures décideront des actions déclenchées.

## Vérifications
- `npm run build` (inclut le typecheck strict).
- Test manuel Chrome iPhone : affichage des six commandes, zone tactile exploitable, resize/orientation, aucune commande sous les zones système.
- Test clavier sur ordinateur.
- Test réel de protocole de combat et intégration d'une scène de combat complète restent des validations ultérieures.

## Limites connues
- J3 ne publie aucun nouvel asset Pokémon, musique ou son.
- Les équipes et formats sont fournis par les systèmes de données du jeu ; aucune équipe ni règle de scénario n'est inventée.
- Les commandes tactiles émettent des événements mais ne déplacent pas encore de personnage, car la scène d'exploration est prévue dans un jalon ultérieur.
