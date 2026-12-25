(function (root) {
  'use strict';

  var C = root.ProjetX && root.ProjetX.Constants;

  function cloneCreature(source) {
    if (!source || typeof source !== 'object' || Array.isArray(source)) {
      throw new TypeError('Chaque créature doit être un objet.');
    }
    return JSON.parse(JSON.stringify(source));
  }

  function makeCreatureSnapshot(source) {
    var creature = cloneCreature(source);
    creature.activeMarks = [];
    creature.tempStatModifiers = [];
    creature.complicite = Number.isInteger(creature.complicite)
      ? Math.max(0, Math.min(9, creature.complicite))
      : 0;
    creature.compliciteXp = Number.isFinite(creature.compliciteXp)
      ? Math.max(0, creature.compliciteXp)
      : 0;
    return creature;
  }

  function getCompliciteAbilities(creature) {
    var level = creature && Number.isInteger(creature.complicite)
      ? Math.max(0, Math.min(9, creature.complicite))
      : 0;
    var table = C && C.COMPLICITE_ABILITIES;
    return (table && table[level]) || {
      autoAlign: false, maxVerrous: 0, confiance: false, synchro: false, elanBonus: 0
    };
  }

  function makeSide(setup, isWild) {
    if (!C || !C.CONST) throw new Error('ProjetX.Constants doit être chargé avant State.');
    if (!setup || !Array.isArray(setup.team) || setup.team.length === 0) {
      throw new TypeError('Une équipe doit contenir au moins une créature.');
    }
    if (setup.team.length > 5) throw new RangeError('Une équipe ne peut pas dépasser 5 créatures.');

    var team = setup.team.map(makeCreatureSnapshot);
    var activeIndex = setup.activeIndex === undefined ? 0 : setup.activeIndex;
    if (!Number.isInteger(activeIndex) || activeIndex < 0 || activeIndex >= team.length) {
      throw new RangeError('activeIndex ne désigne pas une créature de l’équipe.');
    }
    var active = team[activeIndex];
    var complicite = getCompliciteAbilities(active);

    var trainer = null;
    if (!isWild) {
      if (!setup.dresseur || !Array.isArray(setup.dresseur.capacities)) {
        throw new TypeError('Le dresseur est requis pour un combat non sauvage.');
      }
      trainer = {
        id: setup.dresseur.id,
        lien: setup.dresseur.lien,
        maxLien: setup.dresseur.maxLien,
        impact: setup.dresseur.impact,
        garde: setup.dresseur.garde,
        vitesse: setup.dresseur.vitesse,
        capacities: setup.dresseur.capacities.slice(),
        hasMegaItem: !!setup.dresseur.hasMegaItem,
        usedMegaThisCombat: false
      };
    }

    return {
      isWild: !!isWild,
      dresseur: trainer,
      team: team,
      activeIndex: activeIndex,
      activeCreature: active,
      elan: 1,
      maxElan: C.CONST.MAX_ELAN + complicite.elanBonus,
      tension: 0,
      maxTension: C.CONST.MAX_TENSION,
      soutienTag: null,
      ruptureFlag: false,
      noAttackFlag: false,
      skippedThisRound: false,
      usedCalmeThisRound: false,
      lastExecutedCapacityTag: null,
      changedCreatureThisTurn: false,
      firstCapUsedThisCombat: false,
      usedConfianceThisCombat: false,
      verrousRemaining: complicite.maxVerrous,
      creatureComplicitePoints: {},
      _lockedCapacityId: null,
      usedMegaThisCombat: false
    };
  }

  function updateMaxElan(side) {
    if (!side || !side.activeCreature) throw new TypeError('Côté de combat invalide.');
    var complicite = getCompliciteAbilities(side.activeCreature);
    side.maxElan = C.CONST.MAX_ELAN + complicite.elanBonus;
    if (side.elan > side.maxElan) side.elan = side.maxElan;
    return side.maxElan;
  }

  function addComplicitePoints(side, points, creatureId) {
    if (!side || !Array.isArray(side.team)) throw new TypeError('Côté de combat invalide.');
    if (!Number.isFinite(points) || points <= 0) throw new RangeError('Les points de Complicité doivent être positifs.');
    var id = creatureId || (side.activeCreature && side.activeCreature.id);
    if (!id || !side.team.some(function (creature) { return creature.id === id; })) {
      throw new Error('Créature cible des points de Complicité introuvable.');
    }
    side.creatureComplicitePoints[id] = (side.creatureComplicitePoints[id] || 0) + points;
    return side.creatureComplicitePoints[id];
  }

  root.ProjetX = root.ProjetX || {};
  root.ProjetX.State = {
    makeSide: makeSide,
    makeCreatureSnapshot: makeCreatureSnapshot,
    getCompliciteAbilities: getCompliciteAbilities,
    updateMaxElan: updateMaxElan,
    addComplicitePoints: addComplicitePoints
  };
})(typeof window !== 'undefined' ? window : (typeof global !== 'undefined' ? global : this));
