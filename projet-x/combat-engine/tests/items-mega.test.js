const assert = require('assert');
global.window = global;
global.ProjetX = {};
const Items = require('../shared/items.js');
const Mega = require('../shared/mega-profiles.js');

Items.register({ id: 'capture-device', kind: 'capture' });
assert.strictEqual(Items.get('capture-device').kind, 'capture');
const inventory = { 'capture-device': 2, potion: 1 };
assert.strictEqual(Items.has(inventory, 'capture-device', 2), true);
assert.strictEqual(Items.consume(inventory, 'capture-device'), true);
assert.strictEqual(inventory['capture-device'], 1);
assert.strictEqual(Items.consume(inventory, 'missing'), false);
const listInventory = ['potion', { itemId: 'capture-device' }];
assert.strictEqual(Items.has(listInventory, 'capture-device'), true);
assert.strictEqual(Items.consume(listInventory, 'capture-device'), true);
assert.strictEqual(listInventory.length, 1);

Mega.register({ id: 'test-mega', speciesId: 'emberling', formId: 'emberling-mega' });
const side = {
  dresseur: { hasMegaItem: true, usedMegaThisCombat: false },
  usedMegaThisCombat: false
};
assert.strictEqual(Mega.canActivate(side, 'test-mega'), true);
assert.strictEqual(Mega.activate(side, 'test-mega').formId, 'emberling-mega');
assert.strictEqual(Mega.canActivate(side, 'test-mega'), false, 'une Méga ne peut être activée qu’une fois');
const noItem = { dresseur: { hasMegaItem: false }, usedMegaThisCombat: false };
assert.strictEqual(Mega.canActivate(noItem, 'test-mega'), false);
assert.strictEqual(Mega.activate(noItem, 'test-mega'), null);
console.log('Items and Mega profiles: 13 assertions passed');
