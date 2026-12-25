# Journal d'implémentation — moteur de combat

## État de départ vérifié

- Branche de travail : `projet-x/combat-engine-v2`.
- Le prototype navigateur est dans `projet-x/web/`.
- Aucun dossier `shared/`, `battle/` ou `tests/` du moteur n'existe à la racine de `projet-x/`.
- Aucun fichier V1 correspondant aux modules référencés par la Phase 3 n'a été trouvé dans le dépôt.
- Les sources du prototype navigateur sont hors périmètre et ne doivent pas être modifiées.

## Dépendances V1 à reconstruire avant d'intégrer V2

1. Contrat d'entrée d'une rencontre et validation stricte des équipes.
2. Registre des constantes, tags, capacités, marques et terrains.
3. Calculs de dégâts, conditions, effets et vitesses.
4. Ordonnancement des entités et résolution des tours.
5. État du combat, actions du dresseur et moteur déterministe.
6. Construction du résultat final et tests V1.

## Points V2 déjà repérés dans le code fourni

- `COMPLICITE_PAR_VICTOIRE` est consommé par `finalize()`, mais sa valeur n'est pas incluse dans les ajouts proposés aux constantes.
- La marque `Echo` est utilisée par la résonance Lien, mais son entrée de registre doit être définie explicitement, comme Brume.
- `forcedTag` doit être propagé jusqu'au tag effectif réellement utilisé par la capacité et par la séquence.
- La Complicité et les points de progression doivent rester attachés à l'identifiant de chaque créature, même après Relais ou auto-switch.
- Le changement d'actif après KO doit être cohérent avec la file d'entités du tour : une créature appelée en remplacement ne doit pas obtenir implicitement une seconde action.
- Les actions Relais et Directive doivent être validées côté moteur, pas seulement masquées/affichées par l'interface.
- Les cas de victoire doivent être évalués après chaque action, sans permettre à une équipe entièrement KO de continuer à agir.

## Critères de validation

- Les tests V1 d'origine passent inchangés.
- Les tests V2 couvrent réellement les assertions annoncées (en particulier Séquence, Confiance, auto-switch et non-régression).
- Des tests supplémentaires couvrent les entrées invalides, les limites d'équipe, le Relais vers un KO, les verrous épuisés, les marques à durée 1 et les deux équipes éliminées.
- `node tests/run.js` passe depuis ce dossier.
- Aucun changement à `projet-x/web/game.js` n'est nécessaire pour tester le moteur.
