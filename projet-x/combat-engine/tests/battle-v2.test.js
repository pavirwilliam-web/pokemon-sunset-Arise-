const assert = require('assert');
global.window = global;
global.ProjetX = {
  Constants: {
    RELAIS_TENSION_DROP: 2,
    SEQUENCE_BONUS: require('../shared/constants-v2.js').rules.SEQUENCE_BONUS,
    MARK_REGISTRY: Object.assign(
      { Voile: { combatTag: 'Eau', duration: 1 }, Surcharge: { combatTag: 'Rupture', duration: 1 } },
      require('../shared/constants-v2.js').rules.MARKS
    )
  },
  State: {
    updateMaxElan: s => { s.maxElan = 3 + ((s.activeCreature.complicite || 0) >= 7 ? 1 : 0); s.elan = Math.min(s.elan, s.maxElan); },
    addComplicitePoints: (s, n) => { const id = s.activeCreature.id; s.creatureComplicitePoints[id] = (s.creatureComplicitePoints[id] || 0) + n; }
  }
};
require('../battle/battle-v2.js');
const V = global.ProjetX.BattleV2;
function side(ids) {
  const team = ids.map((id, i) => ({ id, speciesId: id, currentVitalite: i ? 20 : 10, complicite: i ? 0 : 7, activeMarks: [], programme: [{ priority: 1 }] }));
  return { isWild: false, team, activeIndex: 0, activeCreature: team[0], tension: 5, maxTension: 10, elan: 3, maxElan: 4, verrousRemaining: 3, lastExecutedCapacityTag: 'Feu', changedCreatureThisTurn: false, creatureComplicitePoints: {}, dresseur: { lien: 10 } };
}
const p = side(['p1', 'p2']), e = side(['e1']), log = [];
assert.strictEqual(V.applyRelais(p, { newCreatureIndex: 1 }, log, 'player'), true);
assert.strictEqual(p.activeCreature.id, 'p2');
assert.strictEqual(p.tension, 3);
assert.strictEqual(p.lastExecutedCapacityTag, null);
assert.strictEqual(p.changedCreatureThisTurn, true);
assert.strictEqual(V.applyRelais(p, { newCreatureIndex: 1 }, log, 'player'), false);
assert.strictEqual(V.applyDirective(p, { slotIndex: 0, newPriority: 2 }, log, 'player'), true);
assert.strictEqual(p.verrousRemaining, 2);
assert.strictEqual(V.applyDirective(p, { slotIndex: 99, newPriority: 1 }, log, 'player'), false);
const state = { sides: [p, e], result: null, lastBurnoutTrigger: null };
assert.strictEqual(V.checkVictory(state), 'ongoing');
e.team[0].currentVitalite = 0;
assert.strictEqual(V.checkVictory(state), 'side0Wins');
assert.strictEqual(V.victoryReason(state, 'side0Wins'), 'ko');
e.team[0].currentVitalite = 20;
assert.strictEqual(V.triggerSequenceResonance(state, p, 'Vent', e.activeCreature, null, log), true);
assert.strictEqual(e.activeCreature.activeMarks[0].id, 'Brume');
assert.strictEqual(p.creatureComplicitePoints.p2, 3);
assert.strictEqual(V.triggerSequenceResonance(state, p, 'Lien', null, null, log), true);
assert.ok(p.activeCreature.activeMarks.some(m => m.id === 'Echo'));
p.tension = 10;
assert.strictEqual(V.triggerSequenceResonance(state, p, 'Feu', null, null, log), true);
assert.strictEqual(p.tension, 11);
assert.strictEqual(state.lastBurnoutTrigger, 'side0');
const sw = side(['s1', 's2']), switchLog = [];
sw.activeCreature.currentVitalite = 0;
assert.strictEqual(V.autoSwitchIfNeeded(sw, switchLog), true);
assert.strictEqual(sw.activeCreature.id, 's2');
assert.strictEqual(sw.lastExecutedCapacityTag, null);
sw.team[1].currentVitalite = 0;
assert.strictEqual(V.autoSwitchIfNeeded(sw, switchLog), false);

const capturedState = { sides: [p, e], result: 'side0Wins', resultReason: 'capture' };
assert.strictEqual(V.checkVictory(capturedState), 'side0Wins', 'une capture est terminale et ne peut être écrasée');
assert.strictEqual(V.victoryReason(capturedState, 'side0Wins'), 'capture', 'la raison capture est préservée');
console.log('Battle V2 helpers: 26 assertions passed');
