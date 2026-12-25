# Projet X — moteur de combat autonome

Ce dossier héberge le moteur de combat de Projet X. Il est volontairement indépendant de l'Overworld HTML5 et de `projet-x/web/game.js`.

## Organisation cible

```
combat-engine/
  shared/
    constants.js
    encounter-contract.js
    battle-result.js
  battle/
    battle-calculations.js
    battle-turn-manager.js
    battle-state.js
    battle-actions.js
    battle-engine.js
  tests/
    fixtures/
    contract-tests.js
    contract-tests-complets.js
    engine-tests.js
    integration-tests.js
    v2-tests.js
    run.js
  README.md
  IMPLEMENTATION-LOG.md
```

## Règles de réalisation

- Le moteur doit pouvoir être chargé sous Node.js sans DOM.
- Aucun module ne doit dépendre de `projet-x/web/game.js`.
- Le moteur ne modifie pas directement le monde : il retourne un résultat de combat structuré.
- Les entrées sont validées avant initialisation.
- Les actions invalides ne doivent pas corrompre l'état du combat.
- L'aléatoire doit être injecté/seedé pour rendre les tests reproductibles.
- Les tests V1 sont conservés sans modification dès que leurs sources originales sont disponibles.
- Les tests V2 sont ajoutés séparément.

## État initial du chantier

Le dépôt ne contenait pas les sources du moteur V1 ni ses fixtures/tests lorsque ce chantier a commencé. Le code V2 fourni décrit les changements, mais dépend de constantes, de calculs, du gestionnaire de tours et de résolutions V1 qui ne sont pas inclus dans ce lot. La V2 ne sera donc pas déclarée intégrée ou validée avant reconstruction et tests de ces dépendances.

Lancer les tests disponibles depuis ce dossier avec `node tests/run.js` ou `npm test`. Les 60 assertions actuelles vérifient les modules V2 isolés ; elles ne remplacent pas encore la suite complète V1/V2 du moteur intégré.\n\nVoir [IMPLEMENTATION-LOG.md](IMPLEMENTATION-LOG.md) pour le suivi factuel.
