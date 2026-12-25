(function (root) {
  'use strict';

  var C = root.ProjetX && root.ProjetX.Constants;

  function build(state, outcome, reason) {
    if (!state || !Array.isArray(state.sides) || state.sides.length !== 2) {
      throw new TypeError('État de combat invalide pour construire le résultat.');
    }
    var playerSide = state.sides[0];
    var enemySide = state.sides[1];
    var isCapture = reason === 'capture' || state.resultReason === 'capture';
    var team = playerSide.team.map(function (creature) {
      return {
        id: creature.id,
        speciesId: creature.speciesId,
        level: creature.level,
        currentVitalite: creature.currentVitalite,
        maxVitalite: creature.maxVitalite,
        xpGained: 0,
        compliciteXpGained: 0
      };
    });

    return {
      contractVersion: C && C.CONST ? C.CONST.CONTRACT_VERSION : 1,
      encounterId: state.encounterId,
      outcome: outcome,
      reason: reason || 'unknown',
      playerUpdates: {
        team: team,
        inventoryChanges: [],
        dresseurLien: playerSide.dresseur ? playerSide.dresseur.lien : 0,
        experienceGained: []
      },
      opponentUpdates: {
        defeated: outcome === 'victory' && !isCapture,
        captured: isCapture,
        itemsDropped: []
      },
      worldEffects: [],
      turns: state.turn || 0
    };
  }

  var api = { build: build };
  root.ProjetX = root.ProjetX || {};
  root.ProjetX.BattleResult = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(typeof window !== 'undefined' ? window : (typeof global !== 'undefined' ? global : this));
