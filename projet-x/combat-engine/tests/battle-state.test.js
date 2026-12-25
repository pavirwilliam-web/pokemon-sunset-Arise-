const assert = require('assert');
global.window = global;
global.ProjetX = {
  Constants: {
    CONST: { MAX_ELAN: 3, MAX_TENSION: 10 },
    COMPLICITE_ABILITIES: require('../shared/constants-v2.js').rules.COMPLICITE_ABILITIES
  }
};
require('../battle/battle-state.js');
const State = global.ProjetX.State;

const team = [
  { id: 'a', speciesId: 'flamme', currentVitalite: 10, complicite: 7, programme: [] },
  { id: 'b', speciesId: 'onde', currentVitalite: 9, complicite: 5, programme: [] }
];
const side = State.makeSide({ team, dresseur: { id: 'd', capacities: [], hasMegaItem: true } }, false);
assert.strictEqual(side.activeCreature.id, 'a');
assert.strictEqual(side.dresseur.hasMegaItem, true, 'le dresseur conserve son objet Méga');
assert.strictEqual(side.dresseur.usedMegaThisCombat, false, 'la Méga n’est pas considérée utilisée au départ');
assert.strictEqual(side._lockedCapacityId, null, 'aucune capacité ne doit être verrouillée au départ');
assert.strictEqual(side.usedMegaThisCombat, false, 'la Méga du côté est disponible au départ');
assert.strictEqual(side.maxElan, 4);
assert.strictEqual(side.verrousRemaining, 4);
assert.notStrictEqual(side.team, team);
assert.notStrictEqual(side.team[0], team[0]);
assert.deepStrictEqual(side.team[0].activeMarks, []);
assert.strictEqual(State.addComplicitePoints(side, 2), 2);
side.activeIndex = 1;
side.activeCreature = side.team[1];
assert.strictEqual(State.addComplicitePoints(side, 3, 'a'), 5, 'les points peuvent cibler la créature concernée même après un Relais');
assert.strictEqual(State.updateMaxElan(side), 3);
assert.throws(() => State.makeSide({ team: [] }, true), /au moins une créature/);
assert.throws(() => State.makeSide({ team: new Array(6).fill(team[0]) }, true), /5 créatures/);
assert.throws(() => State.makeSide({ team, activeIndex: 4 }, true), /activeIndex/);
assert.throws(() => State.addComplicitePoints(side, -1), /positifs/);
console.log('Battle state: 17 assertions passed');
