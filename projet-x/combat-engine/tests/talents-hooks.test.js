const assert = require('assert');
global.window = global;
global.ProjetX = {};
require('../shared/talents.js');
require('../battle/battle-hooks.js');
const Hooks = global.ProjetX.Hooks;
const creature = {
  id: 'tank', talentId: 'fermete', currentVitalite: 100,
  maxVitalite: 100, _fermeteUsed: false
};
const log = [];
assert.strictEqual(Hooks.beforeDamage(creature, 225, { log }), 99);
assert.strictEqual(creature.currentVitalite, 100, 'le hook calcule les dégâts sans modifier directement les PV');
assert.strictEqual(creature._fermeteUsed, true);
assert.strictEqual(log[0].type, 'fermete');
assert.strictEqual(Hooks.beforeDamage(creature, 225, { log }), 225, 'Fermeté ne s’active qu’une fois');
const injured = {
  id: 'injured', talentId: 'fermete', currentVitalite: 90,
  maxVitalite: 100, _fermeteUsed: false
};
assert.strictEqual(Hooks.beforeDamage(injured, 225, { log }), 225, 'Fermeté exige les PV maximum');
const noTalent = {
  id: 'plain', currentVitalite: 100, maxVitalite: 100
};
assert.strictEqual(Hooks.beforeDamage(noTalent, 225, { log }), 225);
console.log('Talent hooks: 8 assertions passed');
