const assert = require('assert');
global.window = global;
global.ProjetX = {
  Constants: { TAGS: [], CAPACITIES: {} },
  Calculations: { evalCondition: () => true },
  State: { getCompliciteAbilities: () => ({ maxVerrous: 0 }) },
  MegaProfiles: {
    canActivate: (side, profileId) => !!(
      profileId && side.dresseur && side.dresseur.hasMegaItem &&
      !side.dresseur.usedMegaThisCombat && !side.usedMegaThisCombat
    )
  }
};
require('../battle/battle-actions.js');
const Actions = global.ProjetX.Actions;
const creature = { id: 'mega-creature', speciesId: 'emberling', megaProfileId: 'emberling-mega', programme: [] };
const side = {
  activeCreature: creature, team: [creature], activeIndex: 0,
  dresseur: { capacities: [], hasMegaItem: true, usedMegaThisCombat: false },
  elan: 3, tension: 0, soutienTag: null, ruptureFlag: false,
  verrousRemaining: 0, usedMegaThisCombat: false, isWild: false
};
const enemy = { isWild: false };
const state = { sides: [side, enemy] };
let options = Actions.buildPlayerOptions(side, state).options;
assert.ok(options.some(option => option.kind === 'Mega' && option.payload.profileId === 'emberling-mega'));
side.dresseur.usedMegaThisCombat = true;
options = Actions.buildPlayerOptions(side, state).options;
assert.ok(!options.some(option => option.kind === 'Mega'), 'la Méga ne doit plus être proposée après usage');
side.dresseur.usedMegaThisCombat = false;
side.dresseur.hasMegaItem = false;
options = Actions.buildPlayerOptions(side, state).options;
assert.ok(!options.some(option => option.kind === 'Mega'), 'sans objet Méga, l’action est absente');
console.log('Mega actions: 3 assertions passed');
