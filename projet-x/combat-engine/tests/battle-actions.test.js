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
  Calculations: { evalCondition: function (condition) { return !condition || condition.type === 'always'; } },
  State: {
    getCompliciteAbilities: function (creature) {
      return require('../shared/constants-v2.js').rules.COMPLICITE_ABILITIES[creature.complicite || 0];
    }
  }
};
require('../battle/battle-actions.js');
const Actions = global.ProjetX.Actions;
function makeSide(level) {
  return {
    activeCreature: {
      id: 'c1', speciesId: 'test', complicite: level,
      programme: [
        { capacityId: 'water', priority: 1, condition: { type: 'always' } },
        { capacityId: 'fire', priority: 2, condition: { type: 'always' } }
      ]
    },
    team: [{ id: 'c1', speciesId: 'test', currentVitalite: 10 }, { id: 'c2', speciesId: 'reserve', currentVitalite: 8 }],
    activeIndex: 0, elan: 2, tension: 0, soutienTag: 'Feu', usedConfianceThisCombat: false,
    noAttackFlag: false, skippedThisRound: false, usedCalmeThisRound: false,
    verrousRemaining: 3, ruptureFlag: false, dresseur: { capacities: ['fire'] }
  };
}
const state = { sides: [] };
const s0 = makeSide(3), s1 = makeSide(0); s1.isWild = true; state.sides = [s0, s1];
const aligned = Actions.selectCapacity(s0, state);
assert.strictEqual(aligned.capacity.id, 'fire');
assert.strictEqual(aligned.resonnance, true);
assert.strictEqual(aligned.forcedTag, null);
const trust = makeSide(5);
trust.activeCreature.programme = [{ capacityId: 'water', priority: 1, condition: { type: 'always' } }];
const trusted = Actions.selectCapacity(trust, state);
assert.strictEqual(trusted.capacity.id, 'water');
assert.strictEqual(trusted.forcedTag, 'Feu');
assert.strictEqual(trust.usedConfianceThisCombat, true);
const noAttack = makeSide(0); noAttack.noAttackFlag = true;
assert.strictEqual(Actions.selectCapacity(noAttack, state), null);
assert.strictEqual(noAttack.skippedThisRound, true);
const opts = Actions.buildPlayerOptions(makeSide(5), state).options;
assert.ok(opts.some(x => x.kind === 'Relais' && x.payload.newCreatureIndex === 1));
assert.ok(opts.some(x => x.kind === 'Directive'));
assert.ok(opts.some(x => x.kind === 'Escape'));
console.log('Battle actions: 10 assertions passed');
