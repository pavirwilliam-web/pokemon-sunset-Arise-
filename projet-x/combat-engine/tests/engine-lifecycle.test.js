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

function payload(id) {
  return {
    contractVersion: 1,
    encounterId: id,
    encounterType: 'wild',
    player: {
      dresseur: { id: 'player', lien: 10, maxLien: 10, impact: 1, garde: 1, vitesse: 5, capacities: [] },
      team: [{ id: 'p1', speciesId: 'emberling', level: 4, vitesse: 5, currentVitalite: 20, maxVitalite: 20, programme: [{ capacityId: 'unregistered', priority: 1, condition: { type: 'always' } }] }]
    },
    opponent: {
      team: [{ id: 'w1', speciesId: 'mistling', level: 3, vitesse: 3, currentVitalite: 10, maxVitalite: 10, programme: [{ capacityId: 'unregistered', priority: 1, condition: { type: 'always' } }] }]
    },
    context: {}
  };
}

const captureEngine = Engine.create(payload('capture-engine'));
const prompt = captureEngine.advance(null);
assert.strictEqual(prompt.awaitingInput, true);
assert.strictEqual(prompt.finished, false);
assert.ok(prompt.inputPrompt.options.some(option => option.kind === 'Capture'));
assert.ok(prompt.inputPrompt.options.some(option => option.kind === 'Escape'));
const paused = captureEngine.pause();
assert.strictEqual(paused.paused, true);
assert.strictEqual(paused.awaitingInput, false);
const stillPaused = captureEngine.advance({ kind: 'Capture' });
assert.strictEqual(stillPaused.paused, true);
const resumed = captureEngine.resume();
assert.strictEqual(resumed.awaitingInput, true);
const captured = captureEngine.advance({ kind: 'Capture' });
assert.strictEqual(captured.finished, true);
assert.strictEqual(captured.result.reason, 'capture');
assert.strictEqual(captured.result.opponentUpdates.captured, true);
assert.strictEqual(captured.result.opponentUpdates.defeated, false);


const delayedCapturePayload = payload('delayed-capture');
delayedCapturePayload.player.dresseur.vitesse = 1;
delayedCapturePayload.player.team[0].vitesse = 0;
delayedCapturePayload.opponent.team[0].vitesse = 10;
delayedCapturePayload.opponent.team[0].programme = [
  { capacityId: 'test-tap', priority: 1, condition: { type: 'always' } }
];
global.ProjetX.Constants.CAPACITIES['test-tap'] = {
  id: 'test-tap', name: 'Tap', tag: 'Feu', cost: 0, damage: 1,
  condition: { type: 'always' }
};
const delayedCaptureEngine = Engine.create(delayedCapturePayload);
delayedCaptureEngine.advance(null);
const delayedCapture = delayedCaptureEngine.advance({ kind: 'Capture' });
assert.strictEqual(delayedCapture.result.reason, 'capture', 'le résultat capture survit aux actions ennemies précédentes');
assert.strictEqual(delayedCaptureEngine.getState().sides[0].activeCreature.currentVitalite, 19);

const escapeEngine = Engine.create(payload('escape-engine'), { escapeResolver: () => true });
escapeEngine.advance(null);
const escaped = escapeEngine.advance({ kind: 'Escape' });
assert.strictEqual(escaped.finished, true);
assert.strictEqual(escaped.result.outcome, 'escape');

const failedEscapeEngine = Engine.create(payload('failed-escape'), { escapeResolver: () => false });
failedEscapeEngine.advance(null);
const failedEscape = failedEscapeEngine.advance({ kind: 'Escape' });
assert.strictEqual(failedEscape.finished, false);
assert.ok(failedEscape.newLog.some(entry => entry.type === 'escape_failed'));


const megaPayload = payload('mega-engine');
megaPayload.player.dresseur.hasMegaItem = true;
megaPayload.player.team[0].megaProfileId = 'emberling-mega';
global.ProjetX.MegaProfiles.register({
  id: 'emberling-mega', speciesId: 'emberling', formId: 'emberling-mega-form'
});
const megaEngine = Engine.create(megaPayload);
const megaPrompt = megaEngine.advance(null);
assert.ok(megaPrompt.inputPrompt.options.some(option => option.kind === 'Mega'));
const megaStep = megaEngine.advance({ kind: 'Mega', profileId: 'emberling-mega' });
assert.strictEqual(megaEngine.getState().sides[0].activeCreature.speciesId, 'emberling-mega-form');
assert.strictEqual(megaEngine.getState().sides[0].dresseur.usedMegaThisCombat, true);
assert.ok(!megaStep.inputPrompt.options.some(option => option.kind === 'Mega'));


const calmEngine = Engine.create(payload('calm-engine'));
calmEngine.advance(null);
calmEngine.advance({ kind: 'Calme' });
assert.strictEqual(calmEngine.getState().sides[0].noAttackFlag, false, 'Calme ne déborde pas sur le tour suivant');
assert.strictEqual(calmEngine.getState().sides[0].usedCalmeThisRound, false);


const markPayload = payload('mark-engine');
markPayload.player.dresseur.vitesse = 10;
markPayload.player.team[0].vitesse = 5;
markPayload.player.team[0].programme = [
  { capacityId: 'water-sequence', priority: 1, condition: { type: 'always' } }
];
markPayload.opponent.team[0].vitesse = 1;
global.ProjetX.Constants.CAPACITIES['water-sequence'] = {
  id: 'water-sequence', name: 'Water sequence', tag: 'Eau', cost: 0,
  damage: 0, condition: { type: 'always' }
};
const markEngine = Engine.create(markPayload);
markEngine.getState().sides[0].lastExecutedCapacityTag = 'Eau';
markEngine.advance(null);
markEngine.advance({ kind: 'Soutien', tag: 'Eau' });
const veil = markEngine.getState().sides[1].activeCreature.activeMarks.find(mark => mark.id === 'Voile');
assert.ok(veil, 'la marque créée pendant le round doit survivre à ce round');
assert.strictEqual(veil.duration, 1);
assert.strictEqual(markEngine.getState().sides[0].creatureComplicitePoints.p1, 3);
assert.strictEqual(markEngine.getState().turn, 1);

const abortEngine = Engine.create(payload('abort-engine'));
abortEngine.advance(null);
const aborted = abortEngine.abort();
assert.strictEqual(aborted.finished, true);
assert.strictEqual(aborted.aborted, true);
assert.strictEqual(aborted.result, null);

const invalidEngine = Engine.create(payload('invalid-engine'));
invalidEngine.advance(null);
const invalid = invalidEngine.advance({ kind: 'not-an-action' });
assert.strictEqual(invalid.finished, false);
assert.ok(invalid.newLog.some(entry => entry.type === 'invalid_action'));
console.log('Engine lifecycle: 33 assertions passed');
