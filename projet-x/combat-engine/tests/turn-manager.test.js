const assert = require('assert');
global.window = global;
global.ProjetX = {};
const TurnManager = require('../battle/battle-turn-manager.js');
const playerCreature = { id: 'p', currentVitalite: 10, vitesse: 7 };
const enemyCreature = { id: 'e', currentVitalite: 10, vitesse: 9 };
const state = {
  sides: [
    { dresseur: { id: 'player', vitesse: 5 }, activeCreature: playerCreature },
    { dresseur: null, activeCreature: enemyCreature }
  ]
};
const entities = TurnManager.getActiveEntities(state);
assert.strictEqual(entities.length, 3, 'dresseur joueur et deux créatures actives');
const order = TurnManager.buildTurnOrder(state);
assert.deepStrictEqual(order.map(x => x.entity.id), ['e', 'p', 'player']);
const tie = TurnManager.orderEntities([
  { kind: 'creature', sideIndex: 1, speed: 5, entity: { id: 'enemy' } },
  { kind: 'creature', sideIndex: 0, speed: 5, entity: { id: 'player' } }
]);
assert.strictEqual(tie[0].entity.id, 'player');
assert.throws(() => TurnManager.getActiveEntities({ sides: [] }), /invalide/);
console.log('Turn manager: 4 assertions passed');
