(function (root) {
  'use strict';

  var registry = Object.create(null);

  function register(profile) {
    if (!profile || typeof profile.id !== 'string' || !profile.id.trim()) {
      throw new TypeError('Un profil Méga doit posséder un identifiant.');
    }
    registry[profile.id] = profile;
    return profile;
  }

  function get(profileId) {
    return registry[profileId] || null;
  }

  function canActivate(side, profileId) {
    var profile = get(profileId);
    return !!(profile && side && side.dresseur &&
      side.dresseur.hasMegaItem === true &&
      side.dresseur.usedMegaThisCombat !== true &&
      side.usedMegaThisCombat !== true);
  }

  function activate(side, profileId) {
    if (!canActivate(side, profileId)) return null;
    var profile = get(profileId);
    side.dresseur.usedMegaThisCombat = true;
    side.usedMegaThisCombat = true;
    return profile;
  }

  var api = { register: register, get: get, canActivate: canActivate, activate: activate };
  root.ProjetX = root.ProjetX || {};
  root.ProjetX.MegaProfiles = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(typeof window !== 'undefined' ? window : (typeof global !== 'undefined' ? global : this));
