const assert = require('assert');
global.window = global;
global.ProjetX = global.ProjetX || {};
const Contract = require('../shared/encounter-contract.js');

const wild = {
  contractVersion: 1, encounterId: 'wild-001', encounterType: 'wild',
  player: { activeIndex: 0, dresseur: { id: 'player', lien: 10, capacities: [] },
    team: [{ id: 'p1', speciesId: 'emberling', programme: [{ capacityId: 'flamme' }] }] },
  opponent: { activeIndex: 0,
    team: [{ id: 'w1', speciesId: 'mistling', programme: [{ capacityId: 'brume' }] }] },
  context: {}
};
const trainer = JSON.parse(JSON.stringify(wild));
trainer.encounterId = 'trainer-001';
trainer.encounterType = 'trainer';
trainer.opponent.dresseur = { id: 'npc', lien: 10, capacities: [] };

assert.strictEqual(Contract.validate(wild).valid, true);
assert.strictEqual(Contract.validate(trainer).valid, true);
assert.strictEqual(Contract.assertValid(wild), wild);
const badVersion = Object.assign({}, wild, { contractVersion: 9 });
assert.strictEqual(Contract.validate(badVersion).valid, false);
assert.throws(() => Contract.assertValid(badVersion), /contractVersion/);
const noId = Object.assign({}, wild, { encounterId: '' });
assert.strictEqual(Contract.validate(noId).valid, false);
const badType = Object.assign({}, wild, { encounterType: 'boss' });
assert.strictEqual(Contract.validate(badType).valid, false);
const noContext = Object.assign({}, wild, { context: null });
assert.strictEqual(Contract.validate(noContext).valid, false);
const noPlayer = Object.assign({}, wild, { player: null });
assert.strictEqual(Contract.validate(noPlayer).valid, false);
const noTeam = JSON.parse(JSON.stringify(wild));
delete noTeam.player.team;
assert.strictEqual(Contract.validate(noTeam).valid, false);
const nonArrayTeam = JSON.parse(JSON.stringify(wild));
nonArrayTeam.player.team = {};
assert.strictEqual(Contract.validate(nonArrayTeam).valid, false);
const noEnemyTeam = JSON.parse(JSON.stringify(wild));
noEnemyTeam.opponent.team = [];
assert.strictEqual(Contract.validate(noEnemyTeam).valid, false);
const tooMany = JSON.parse(JSON.stringify(wild));
tooMany.player.team = new Array(6).fill(wild.player.team[0]);
assert.strictEqual(Contract.validate(tooMany).valid, false);
const noSpecies = JSON.parse(JSON.stringify(wild));
noSpecies.player.team[0].speciesId = '';
assert.strictEqual(Contract.validate(noSpecies).valid, false);
const noProgram = JSON.parse(JSON.stringify(wild));
noProgram.player.team[0].programme = [];
assert.strictEqual(Contract.validate(noProgram).valid, false);
const tooManyMoves = JSON.parse(JSON.stringify(wild));
tooManyMoves.player.team[0].programme = [1, 2, 3, 4];
assert.strictEqual(Contract.validate(tooManyMoves).valid, false);
const invalidIndex = JSON.parse(JSON.stringify(wild));
invalidIndex.player.activeIndex = 2;
assert.strictEqual(Contract.validate(invalidIndex).valid, false);
const trainerNoTrainer = JSON.parse(JSON.stringify(trainer));
delete trainerNoTrainer.opponent.dresseur;
assert.strictEqual(Contract.validate(trainerNoTrainer).valid, false);
assert.strictEqual(Contract.validate(null).valid, false);
console.log('Contract tests: 19 assertions passed');
