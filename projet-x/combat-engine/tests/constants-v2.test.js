const assert = require('assert');
const V2 = require('../shared/constants-v2.js');
const BaseConstants = require('../shared/constants.js');

assert.deepStrictEqual(V2.rules.COMPLICITE_THRESHOLDS, [5, 8, 11, 14, 17, 20, 23, 26, 29]);
assert.strictEqual(V2.rules.COMPLICITE_ABILITIES[3].autoAlign, true);
assert.strictEqual(V2.rules.COMPLICITE_ABILITIES[5].confiance, true);
assert.strictEqual(V2.rules.COMPLICITE_ABILITIES[7].elanBonus, 1);
assert.strictEqual(V2.rules.COMPLICITE_ABILITIES[8].synchro, true);
assert.strictEqual(V2.rules.SEQUENCE_BONUS.Vent.id, 'Brume');
assert.strictEqual(V2.rules.MARKS.Brume.combatTag, 'Vent');
assert.strictEqual(V2.rules.MARKS.Echo.combatTag, 'Lien');

const v1 = { CONST: { MAX_ELAN: 3 }, MARK_REGISTRY: { Voile: { combatTag: 'Eau', duration: 1 } } };
const merged = V2.applyTo(v1);
assert.strictEqual(v1.RELAIS_TENSION_DROP, undefined, 'V1 source object must remain untouched');
assert.strictEqual(merged.RELAIS_TENSION_DROP, 2);
assert.strictEqual(merged.MARK_REGISTRY.Voile.duration, 1);
assert.strictEqual(merged.MARK_REGISTRY.Brume.duration, 1);
assert.strictEqual(merged.MARK_REGISTRY.Echo.duration, 1);
assert.strictEqual(BaseConstants.RELAIS_TENSION_DROP, 2, 'le point d’entrée constants charge V2');
assert.strictEqual(BaseConstants.COMPLICITE_ABILITIES[5].confiance, true);
assert.strictEqual(BaseConstants.MARK_REGISTRY.Brume.duration, 1);
console.log('V2 rules: 13 assertions passed');
