(function (root) {
  'use strict';

  function getActiveEntities(state) {
    if (!state || !Array.isArray(state.sides) || state.sides.length !== 2) {
      throw new TypeError('État de combat invalide pour ordonner les entités.');
    }
    var entities = [];
    state.sides.forEach(function (side, sideIndex) {
      if (side.dresseur) {
        entities.push({
          kind: 'dresseur',
          sideIndex: sideIndex,
          side: side,
          entity: side.dresseur,
          speed: Number(side.dresseur.vitesse) || 0
        });
      }
      if (side.activeCreature && side.activeCreature.currentVitalite > 0) {
        entities.push({
          kind: 'creature',
          sideIndex: sideIndex,
          side: side,
          entity: side.activeCreature,
          speed: Number(side.activeCreature.vitesse) || 0
        });
      }
    });
    return entities;
  }

  function orderEntities(entities) {
    return entities.slice().sort(function (a, b) {
      if (b.speed !== a.speed) return b.speed - a.speed;
      if (a.sideIndex !== b.sideIndex) return a.sideIndex - b.sideIndex;
      if (a.kind === b.kind) return 0;
      return a.kind === 'dresseur' ? -1 : 1;
    });
  }

  function buildTurnOrder(state) {
    return orderEntities(getActiveEntities(state));
  }

  var api = {
    getActiveEntities: getActiveEntities,
    orderEntities: orderEntities,
    buildTurnOrder: buildTurnOrder
  };
  root.ProjetX = root.ProjetX || {};
  root.ProjetX.TurnManager = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(typeof window !== 'undefined' ? window : (typeof global !== 'undefined' ? global : this));
