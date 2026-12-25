# Projet X — moteur de combat autonome

Ce dossier héberge le moteur de combat de **Projet X**, indépendant de l'Overworld HTML5 et de `projet-x/web/game.js`.

## État de l'implémentation

La branche `projet-x/combat-engine-v2` contient actuellement :

- un registre V1 provisoire et explicitement incomplet dans `shared/constants.js` ;
- un validateur de contrat de rencontre dans `shared/encounter-contract.js` ;
- un constructeur de résultat structuré dans `shared/battle-result.js`, avec distinction capture/victoire ;
- les modules V2 isolés d'état, d'actions et de règles ;
- des tests ciblés pour le contrat, les résultats, l'état, les actions et les helpers V2.

**Ce n'est pas encore un moteur de combat complet.** Les modules V1 de calcul, d'ordonnancement et de résolution (`battle-calculations.js`, `battle-turn-manager.js`, `battle-engine.js`) ne sont pas encore reconstruits. Les registres chiffrés de dégâts, les capacités V1 et les formules XP originales ne sont pas récupérés ; ils ne doivent pas être remplacés par des valeurs inventées.

## Lancer les tests actuellement présents

Depuis ce dossier :

```bash
node tests/run.js
```

Le runner charge les modules de contrat et de résultat, puis exécute les suites présentes. Les suites actuelles ne représentent pas les six suites annoncées dans le paquet V3 : les tests V1 d'intégration et les 16 scénarios V3 ne sont pas encore dans cette branche.

## Ordre de reconstruction

1. Récupérer ou reconstruire précisément les constantes et capacités V1.
2. Finaliser les contrats basiques et complets et les fixtures wild/trainer.
3. Implémenter les calculs, effets, marques et terrains.
4. Implémenter l'ordonnanceur et le moteur de combat.
5. Brancher les systèmes V2 dans le cycle réel.
6. Ajouter items, talents et profils Méga, puis les 16 scénarios V3.
7. Exécuter l'ensemble via Node.js et GitHub Actions avant toute intégration à l'Overworld.

## Règles de réalisation

- Le moteur doit fonctionner sous Node.js sans DOM.
- Aucun module ne dépend de `projet-x/web/game.js`.
- Le moteur retourne un résultat structuré et ne modifie pas directement le monde.
- Les entrées sont validées avant initialisation.
- Les actions invalides ne doivent pas corrompre l'état.
- L'aléatoire doit être injecté pour rendre les tests reproductibles.
- Les tests originaux ne seront pas présentés comme inchangés s'ils sont reconstruits.
- Aucun code incomplet n'est fusionné dans `main`.
