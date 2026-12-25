(function (root) {
  'use strict';

  // Base V1 contract and battle registry. Values not recovered from the
  // original V1 source are deliberately marked as provisional below.
  var CONST = {
    CONTRACT_VERSION: 1,
    MAX_ELAN: 3,
    MAX_TENSION: 10,
  };

  var TAGS = ['Feu', 'Eau', 'Vent', 'Ombre', 'Lien', 'Rupture'];

  // The V1 numerical damage matrix and full capacity definitions have not
  // been recovered. Keep registries explicit and fail closed for unknown IDs.
  var TAG_RELATIONS = {};
  var TAG_CONVERSIONS = {};
  var CAPACITIES = {};
  var MARK_REGISTRY = {
    Voile: { combatTag: 'Eau', duration: 1 },
    Surcharge: { combatTag: 'Rupture', duration: 1 },
    Echo: { combatTag: 'Lien', duration: 1 },
    Ancrage: { combatTag: 'Lien', duration: 1 }
  };
  var TERRAIN_REGISTRY = {
    Brume: { tag: 'Vent', duration: 1 }
  };

  var base = {
    CONST: CONST,
    TAGS: TAGS,
    TAG_RELATIONS: TAG_RELATIONS,
    TAG_CONVERSIONS: TAG_CONVERSIONS,
    CAPACITIES: CAPACITIES,
    MARK_REGISTRY: MARK_REGISTRY,
    TERRAIN_REGISTRY: TERRAIN_REGISTRY
  };
  var V2 = root.ProjetX && root.ProjetX.V2Rules;
  if (!V2 && typeof module !== 'undefined' && module.exports) {
    V2 = require('./constants-v2.js');
  }
  var merged = V2 && typeof V2.applyTo === 'function' ? V2.applyTo(base) : base;

  root.ProjetX = root.ProjetX || {};
  root.ProjetX.Constants = merged;
  if (typeof module !== 'undefined' && module.exports) module.exports = merged;
})(typeof window !== 'undefined' ? window : (typeof global !== 'undefined' ? global : this));
