// Additive V2 rules. Does not replace or mutate the V1 constants object.
(function (root) {
  'use strict';

  var COMPLICITE_ABILITIES = {
    0: { autoAlign: false, maxVerrous: 0, confiance: false, synchro: false, elanBonus: 0 },
    1: { autoAlign: false, maxVerrous: 1, confiance: false, synchro: false, elanBonus: 0 },
    2: { autoAlign: false, maxVerrous: 2, confiance: false, synchro: false, elanBonus: 0 },
    3: { autoAlign: true, maxVerrous: 2, confiance: false, synchro: false, elanBonus: 0 },
    4: { autoAlign: true, maxVerrous: 3, confiance: false, synchro: false, elanBonus: 0 },
    5: { autoAlign: true, maxVerrous: 3, confiance: true, synchro: false, elanBonus: 0 },
    6: { autoAlign: true, maxVerrous: 4, confiance: true, synchro: false, elanBonus: 0 },
    7: { autoAlign: true, maxVerrous: 4, confiance: true, synchro: false, elanBonus: 1 },
    8: { autoAlign: true, maxVerrous: 4, confiance: true, synchro: true, elanBonus: 1 },
    9: { autoAlign: true, maxVerrous: 4, confiance: true, synchro: true, elanBonus: 1 }
  };

  var SEQUENCE_BONUS = {
    Feu: { kind: 'tension', target: 'self', amount: 1 },
    Eau: { kind: 'mark', id: 'Voile' },
    Vent: { kind: 'mark', id: 'Brume' },
    Ombre: { kind: 'elan', target: 'self', amount: 1 },
    Lien: { kind: 'echo' },
    Rupture: { kind: 'mark', id: 'Surcharge' }
  };

  var V2 = {
    RELAIS_TENSION_DROP: 2,
    COMPLICITE_THRESHOLDS: [5, 8, 11, 14, 17, 20, 23, 26, 29],
    COMPLICITE_PAR_VICTOIRE: 1,
    COMPLICITE_ABILITIES: COMPLICITE_ABILITIES,
    SEQUENCE_BONUS: SEQUENCE_BONUS,
    MARKS: {
      Brume: { combatTag: 'Vent', duration: 1 },
      Echo: { combatTag: 'Lien', duration: 1 }
    }
  };

  function applyTo(constants) {
    if (!constants || typeof constants !== 'object') {
      throw new TypeError('Un registre de constantes V1 est requis.');
    }
    var next = Object.assign({}, constants);
    next.RELAIS_TENSION_DROP = V2.RELAIS_TENSION_DROP;
    next.COMPLICITE_THRESHOLDS = V2.COMPLICITE_THRESHOLDS.slice();
    next.COMPLICITE_PAR_VICTOIRE = V2.COMPLICITE_PAR_VICTOIRE;
    next.COMPLICITE_ABILITIES = V2.COMPLICITE_ABILITIES;
    next.SEQUENCE_BONUS = V2.SEQUENCE_BONUS;
    next.MARK_REGISTRY = Object.assign({}, constants.MARK_REGISTRY || {}, V2.MARKS);
    return next;
  }

  var api = { rules: V2, applyTo: applyTo };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  root.ProjetX = root.ProjetX || {};
  root.ProjetX.V2Rules = api;
})(typeof window !== 'undefined' ? window : (typeof global !== 'undefined' ? global : this));
