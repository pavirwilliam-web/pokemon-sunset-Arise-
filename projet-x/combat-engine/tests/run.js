require('../shared/constants.js');
require('../shared/encounter-contract.js');
require('../shared/battle-result.js');
require('../shared/items.js');
require('../shared/talents.js');
require('../shared/mega-profiles.js');

require('../battle/battle-calculations.js');
require('../battle/battle-state.js');
require('../battle/battle-hooks.js');
require('../battle/battle-actions.js');
require('../battle/battle-v2.js');

require('./contract-tests.js');
require('./battle-result.test.js');
require('./items-mega.test.js');
require('./talents-hooks.test.js');
require('./constants-v2.test.js');
require('./battle-state.test.js');
require('./battle-actions.test.js');
require('./battle-v2.test.js');

console.log('Toutes les suites présentes dans ce runner sont terminées.');
