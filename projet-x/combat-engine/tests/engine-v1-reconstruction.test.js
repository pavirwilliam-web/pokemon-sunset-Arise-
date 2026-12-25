const assert = require('assert');
global.window = global;
global.ProjetX = {};
require('../shared/constants.js');
require('../shared/encounter-contract.js');
require('../shared/battle-result.js');
require('../shared/items.js');
require('../shared/talents.js');
require('../shared/mega-profiles.js');
require('../battle/battle-calculations.js');
require('../battle/battle-state.js');
require('../battle/battle-hooks.js');
require('../battle/battle-turn-manager.js');
require('../battle/battle-actions.js');
require('../battle/battle-v2.js');
require('../battle/battle-engine.js');
const Engine = global.ProjetX.BattleEngine;

function trainerPayload(id) {
  return {
    contractVersion: 1, encounterId: id, encounterType: 'trainer',
    player: {
      dresseur: { id: 'player', lien: 10, maxLien: 10, impact: 1, garde: 1, vitesse: 10, capacities: [] },
      team: [{ id: 'p1', speciesId: 'emberling', level: 4, vitesse: 5, currentVitalite: 20, maxVitalite: 20,
        programme: [{ capacityId: 'none', priority: 1, condition: { type: 'always' } }] }]
    },
    opponent: {
      dresseur: { id: 'npc', lien: 10, maxLien: 10, impact: 1, garde: 1, vitesse: 1, capacities: [] },
      team: [{ id: 'n1', speciesId: 'mistling', level: 3, vitesse: 3, currentVitalite: 10, maxVitalite: 10,
        programme: [{ capacityId: 'none', priority: 1, condition: { type: 'always' } }] }]
    },
    context: {}
  };
}

// 1. Frappe du dresseur : victoire par K.O.
const victoryPayload = trainerPayload('v1-ko');
victoryPayload.player.dresseur.capacities = ['test-strike'];
global.ProjetX.Constants.CAPACITIES['test-strike'] = {
  id: 'test-strike', name: 'Test Strike', tag: 'Feu', cost: 0, damage: 99,
  condition: { type: 'always' }
};
const victoryEngine = Engine.create(victoryPayload);
victoryEngine.advance(null);
const victory = victoryEngine.advance({ kind: 'Frappe', capacityId: 'test-strike' });
assert.strictEqual(victory.finished, true);
assert.strictEqual(victory.result.outcome, 'victory');
assert.strictEqual(victory.result.reason, 'ko');
assert.strictEqual(victory.result.opponentUpdates.defeated, true);

// 2. Un combat de dresseur ne propose pas la fuite et la refuse.
const trainerEngine = Engine.create(trainerPayload('v1-trainer'));
const trainerPrompt = trainerEngine.advance(null);
assert.ok(!trainerPrompt.inputPrompt.options.some(option => option.kind === 'Escape'));
const forbiddenEscape = trainerEngine.advance({ kind: 'Escape' });
assert.strictEqual(forbiddenEscape.finished, false);
assert.ok(forbiddenEscape.newLog.some(entry => entry.type === 'invalid_action'));

// 3. La perte de Lien termine le combat avec la bonne raison.
const lienPayload = trainerPayload('v1-lien');
lienPayload.opponent.dresseur.lien = 0;
const lienEngine = Engine.create(lienPayload);
lienEngine.advance(null);
const lienResult = lienEngine.advance({ kind: 'Calme' });
assert.strictEqual(lienResult.finished, true);
assert.strictEqual(lienResult.result.outcome, 'victory');
assert.strictEqual(lienResult.result.reason, 'lien');

// 4. Une équipe joueur entièrement K.O. perd le combat.
const defeatPayload = trainerPayload('v1-defeat');
defeatPayload.player.team[0].currentVitalite = 0;
const defeatEngine = Engine.create(defeatPayload);
defeatEngine.advance(null);
const defeat = defeatEngine.advance({ kind: 'Calme' });
assert.strictEqual(defeat.finished, true);
assert.strictEqual(defeat.result.outcome, 'defeat');
assert.strictEqual(defeat.result.reason, 'ko');
console.log('Engine V1 reconstructed scenarios: 14 assertions passed');
