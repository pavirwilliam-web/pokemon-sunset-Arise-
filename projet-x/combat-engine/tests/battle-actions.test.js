const assert = require('assert');
global.window = global;
global.ProjetX = {
  Constants: {
    TAGS: ['Feu', 'Eau'],
    CAPACITIES: {
      fire: { id: 'fire', name: 'Flamme', tag: 'Feu', cost: 1, condition: { type: 'always' } },
      water: { id: 'water', name: 'Jet', tag: 'Eau', cost: 1, condition: { type: 'always' } },
      heavy: { id: 'heavy', name: 'Impact', tag: 'Ombre', cost: 2, condition: { type: 'always' } }
    }
  },
  Calculations: { evalCondition: c => !c || c.type === 'always' },
  State: { getCompliciteAbilities: c => require('../shared/constants-v2.js').rules.COMPLICITE_ABILITIES[c.complicite || 0] }
};
require('../battle/battle-actions.js');
const A = global.ProjetX.Actions;
function side(level) {
  return {
    activeCreature: { id: 'c1', speciesId: 'test', complicite: level, programme: [
      { capacityId: 'water', priority: 1, condition: { type: 'always' } },
      { capacityId: 'fire', priority: 2, condition: { type: 'always' } }
    ] },
    team: [{ id: 'c1', speciesId: 'test', currentVitalite: 10 }, { id: 'c2', speciesId: 'reserve', currentVitalite: 8 }],
    activeIndex: 0, elan: 2, tension: 0, soutienTag: 'Feu', usedConfianceThisCombat: false,
    noAttackFlag: false, skippedThisRound: false, usedCalmeThisRound: false, verrousRemaining: 3,
    ruptureFlag: false, dresseur: { capacities: ['fire'] }
  };
}
const state = { sides: [] };
const player = side(3), enemy = side(0);
enemy.isWild = true;
state.sides = [player, enemy];
const aligned = A.selectCapacity(player, state);
assert.strictEqual(aligned.capacity.id, 'fire');
assert.strictEqual(aligned.resonnance, true);
assert.strictEqual(aligned.forcedTag, null);
const trust = side(5);
trust.activeCreature.programme = [{ capacityId: 'water', priority: 1, condition: { type: 'always' } }];
const trusted = A.selectCapacity(trust, state);
assert.strictEqual(trusted.capacity.id, 'water');
assert.strictEqual(trusted.forcedTag, 'Feu');
assert.strictEqual(trust.usedConfianceThisCombat, true);
const calm = side(0);
calm.noAttackFlag = true;
assert.strictEqual(A.selectCapacity(calm, state), null);
assert.strictEqual(calm.skippedThisRound, true);
player.activeCreature.complicite = 5;
const options = A.buildPlayerOptions(player, state).options;
assert.ok(options.some(x => x.kind === 'Relais' && x.payload.newCreatureIndex === 1));
assert.ok(options.some(x => x.kind === 'Directive'));
assert.ok(options.some(x => x.kind === 'Escape'));
console.log('Battle actions: 11 assertions passed');
