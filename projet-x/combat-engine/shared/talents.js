(function (root) {
  'use strict';

  var registry = {
    fermete: {
      id: 'fermete',
      name: 'Fermeté',
      hooks: ['beforeDamage']
    }
  };

  function get(talentId) {
    return registry[talentId] || null;
  }

  function register(talent) {
    if (!talent || typeof talent.id !== 'string' || !talent.id) {
      throw new TypeError('Un talent doit posséder un identifiant.');
    }
    registry[talent.id] = talent;
    return talent;
  }

  var api = { get: get, register: register, all: function () {
    return Object.keys(registry).map(function (id) { return registry[id]; });
  } };
  root.ProjetX = root.ProjetX || {};
  root.ProjetX.Talents = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(typeof window !== 'undefined' ? window : (typeof global !== 'undefined' ? global : this));
