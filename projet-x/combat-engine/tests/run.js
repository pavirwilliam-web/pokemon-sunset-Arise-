const path = require('path');
const childProcess = require('child_process');

const suites = [
  'contract-tests.js',
  'battle-result.test.js',
  'items-mega.test.js',
  'mega-actions.test.js',
  'talents-hooks.test.js',
  'constants-v2.test.js',
  'battle-state.test.js',
  'battle-actions.test.js',
  'battle-v2.test.js',
  'turn-manager.test.js',
  'engine-lifecycle.test.js',
  'engine-v1-reconstruction.test.js'
];

suites.forEach(function (suite) {
  childProcess.execFileSync(process.execPath, [path.join(__dirname, suite)], {
    stdio: 'inherit'
  });
});

console.log('Toutes les suites actuellement présentes sont terminées.');
