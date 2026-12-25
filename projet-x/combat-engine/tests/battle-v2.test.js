const assert = require('assert');
global.window = global;
global.ProjetX = {
  Constants: {
    RELAIS_TENSION_DROP: 2,
    SEQUENCE_BONUS: require('../shared/constants-v2.js').rules.SEQUENCE_BONUS,
    MARK_REGISTRY: Object.assign({ Voile: { combatTag: 'Eau', duration: 1 }, Surcharge: { combatTag: 'Rupture', duration: 1 } }, require('../shared/constants-v2.js').rules.MARKS)
  },
  State: {
    updateMaxElan: side => { side.maxElan = 3 + ((side.activeCreature.complicite || 0) >= 7 ? 1 : 0); side.elan = Math.min(side.elan, side.maxElan); },
    addComplicitePoints: (side, n) => { const id = side.activeCreature.id; side.creatureComplicitePoints[id] = (side.creatureComplicitePoints[id] || 0) + n; }
  }
};
require('../battle/battle-v2.js');
const V2 = global.ProjetX.BattleV2;
function side(ids) {
  const team = ids.map((id, i) => ({ id, speciesId: id, currentVitalite: i ? 20 : 10, complicite: i ? 0 : 7, activeMarks: [], programme: [{ priority: 1 }] }));
  return { isWild: false, team, activeIndex: 0, activeCreature: team[0], tension: 5, maxTension: 10, elan: 3, maxElan: 4, verrousRemaining: 3, lastExecutedCapacityTag: 'Feu', changedCreatureThisTurn: false, creatureComplicitePoints: {}, dresseur: { lien: 10 } };
}
const p = side(['p1', 'p2']), e = side(['e1']);
const log = [];
assert.strictEqual(V2.applyRelais(p, { newCreatureIndex: 1 }, log, 'player'), true);
assert.strictEqual(p.activeCreature.id, 'p2');
assert.strictEqual(p.tension, 3);
assert.strictEqual(p.lastExecutedCapacityTag, null);
assert.strictEqual(p.changedCreatureThisTurn, true);
assert.strictEqual(V2.applyRelais(p, { newCreatureIndex: 0 }, log, 'player'), false);
assert.strictEqual(V2.applyDirective(p, { slotIndex: 0, newPriority: 2 }, log, 'player'), true);
assert.strictEqual(p.verrousRemaining, 2);
assert.strictEqual(V2.applyDirective(p, { slotIndex: 99, newPriority: 1 }, log, 'player'), false);
const state = { sides: [p, e], result: null, lastBurnoutTrigger: null };
assert.strictEqual(V2.checkVictory(state), 'ongoing');
e.team[0].currentVitalite = 0;
assert.strictEqual(V2.checkVictory(state), 'side0Wins');
assert.strictEqual(V2.victoryReason(state, 'side0Wins'), 'ko');
e.team[0].currentVitalite = 20;
assert.strictEqual(V2.triggerSequenceResonance(state, p, 'Vent', e.activeCreature, null, log), true);
assert.strictEqual(e.activeCreature.activeMarks[0].id, 'Brume');
assert.strictEqual(p.creatureComplicitePoints.p2, 3);
assert.strictEqual(V2.triggerSequenceResonance(state, p, 'Lien', null, null, log), true);
assert.ok(p.activeCreature.activeMarks.some(m => m.id === 'Echo'));
p.tension = 10;
assert.strictEqual(V2.triggerSequenceResonance(state, p, 'Feu', null, null, log), true);
assert.strictEqual(p.tension, 11);
assert.strictEqual(state.lastBurnoutTrigger, 'side0');
console.log('Battle V2 helpers: 17 assertions passed');
