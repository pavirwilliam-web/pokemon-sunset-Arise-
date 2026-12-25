const assert = require('assert');
global.window = global;
global.ProjetX = {};
require('../shared/talents.js');
require('../battle/battle-hooks.js');
require('../battle/battle-calculations.js');
const Hooks = global.ProjetX.Hooks;
const Calc = global.ProjetX.Calculations;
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
const applied = { id: 'applied', talentId: 'fermete', currentVitalite: 100, maxVitalite: 100 };
const damageResult = Calc.applyDamage(applied, 225, { log });
assert.strictEqual(damageResult.damage, 99, 'les dégâts passent par le hook Fermeté');
assert.strictEqual(applied.currentVitalite, 1, 'Fermeté laisse la cible à 1 Vitalité');
console.log('Talent hooks: 9 assertions passed');
