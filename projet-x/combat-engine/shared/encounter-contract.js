(function (root) {
  'use strict';

  var MAX_TEAM_SIZE = 5;
  var MIN_PROGRAMME_SIZE = 1;
  var MAX_PROGRAMME_SIZE = 3;

  function isObject(value) {
    return !!value && typeof value === 'object' && !Array.isArray(value);
  }

  function validateSide(side, label, errors, requireTrainer) {
    if (!isObject(side)) {
      errors.push(label + ' doit être un objet.');
      return;
    }
    if (!Array.isArray(side.team)) {
      errors.push(label + '.team doit être un tableau.');
      return;
    }
    var team = side.team;
    if (team.length < 1) {
      errors.push(label + '.team doit contenir au moins une créature.');
    }
    if (team.length > MAX_TEAM_SIZE) {
      errors.push(label + '.team ne peut pas dépasser 5 créatures.');
    }
    team.forEach(function (creature, index) {
      var prefix = label + '.team[' + index + ']';
      if (!isObject(creature)) {
        errors.push(prefix + ' doit être un objet.');
        return;
      }
      if (typeof creature.speciesId !== 'string' || !creature.speciesId.trim()) {
        errors.push(prefix + '.speciesId est requis.');
      }
      if (!Array.isArray(creature.programme) ||
          creature.programme.length < MIN_PROGRAMME_SIZE ||
          creature.programme.length > MAX_PROGRAMME_SIZE) {
        errors.push(prefix + '.programme doit contenir de 1 à 3 capacités.');
      }
    });

    var activeIndex = side.activeIndex === undefined ? 0 : side.activeIndex;
    if (!Number.isInteger(activeIndex) || activeIndex < 0 || activeIndex >= team.length) {
      errors.push(label + '.activeIndex est invalide.');
    }

    if (requireTrainer) {
      if (!isObject(side.dresseur)) {
        errors.push(label + '.dresseur est requis pour un combat de dresseur.');
      } else if (!Array.isArray(side.dresseur.capacities)) {
        errors.push(label + '.dresseur.capacities doit être un tableau.');
      }
    }
  }

  function validate(payload) {
    var errors = [];
    if (!isObject(payload)) {
      return { valid: false, errors: ['Le payload de rencontre doit être un objet.'] };
    }
    if (payload.contractVersion !== 1) errors.push('contractVersion doit valoir 1.');
    if (typeof payload.encounterId !== 'string' || !payload.encounterId.trim()) {
      errors.push('encounterId est requis.');
    }
    if (payload.encounterType !== 'wild' && payload.encounterType !== 'trainer') {
      errors.push('encounterType doit être wild ou trainer.');
    }

    var isTrainer = payload.encounterType === 'trainer';
    validateSide(payload.player, 'player', errors, true);
    validateSide(payload.opponent, 'opponent', errors, isTrainer);

    if (!isObject(payload.context)) errors.push('context doit être un objet.');
    return { valid: errors.length === 0, errors: errors };
  }

  function assertValid(payload) {
    var result = validate(payload);
    if (!result.valid) {
      var error = new TypeError('Contrat de rencontre invalide : ' + result.errors.join(' '));
      error.validationErrors = result.errors;
      throw error;
    }
    return payload;
  }

  var api = { validate: validate, assertValid: assertValid };
  root.ProjetX = root.ProjetX || {};
  root.ProjetX.EncounterContract = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(typeof window !== 'undefined' ? window : (typeof global !== 'undefined' ? global : this));
