const assert = require('assert');
global.window = global;
global.ProjetX = { Constants: { CONST: { CONTRACT_VERSION: 1 } } };
const Result = require('../shared/battle-result.js');
const state = {
  encounterId: 'capture-001', turn: 2, resultReason: 'capture',
  sides: [
    { team: [{ id: 'p1', speciesId: 'emberling', level: 4, currentVitalite: 12, maxVitalite: 20 }], dresseur: { lien: 8 } },
    { team: [{ id: 'w1', speciesId: 'mistling', level: 3, currentVitalite: 1, maxVitalite: 15 }], dresseur: null }
  ]
};
const captured = Result.build(state, 'victory', 'capture');
assert.strictEqual(captured.outcome, 'victory');
assert.strictEqual(captured.reason, 'capture');
assert.strictEqual(captured.opponentUpdates.captured, true);
assert.strictEqual(captured.opponentUpdates.defeated, false);
assert.strictEqual(captured.encounterId, 'capture-001');
assert.strictEqual(captured.turns, 2);
const defeated = Result.build(state, 'victory', 'ko');
assert.strictEqual(defeated.opponentUpdates.captured, false);
assert.strictEqual(defeated.opponentUpdates.defeated, true);
const escaped = Result.build(state, 'escape', 'escape_success');
assert.strictEqual(escaped.opponentUpdates.captured, false);
assert.strictEqual(escaped.opponentUpdates.defeated, false);
console.log('Battle result: 9 assertions passed');
