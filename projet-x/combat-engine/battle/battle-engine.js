(function (root) {
  'use strict';

  var P = root.ProjetX || {};
  var C = P.Constants;
  var Contract = P.EncounterContract;
  var State = P.State;
  var Actions = P.Actions;
  var TurnManager = P.TurnManager;
  var V2 = P.BattleV2;
  var Result = P.BattleResult;
  var Calc = P.Calculations;
  var Mega = P.MegaProfiles;

  function clone(value) {
    return JSON.parse(JSON.stringify(value));
  }

  function speedOf(side) {
    var creatureSpeed = side.activeCreature ? Number(side.activeCreature.vitesse) || 0 : 0;
    var trainerSpeed = side.dresseur ? Number(side.dresseur.vitesse) || 0 : 0;
    return Math.max(creatureSpeed, trainerSpeed);
  }

  function makeStep(state, newLog, extra) {
    var finished = !!state.finished;
    var step = {
      awaitingInput: !finished && !state.paused && !state.aborted,
      inputPrompt: !finished && !state.paused && !state.aborted
        ? Actions.buildPlayerOptions(state.sides[0], state)
        : null,
      finished: finished,
      result: state.finalResult || null,
      paused: !!state.paused,
      aborted: !!state.aborted,
      newLog: newLog || []
    };
    if (extra) Object.keys(extra).forEach(function (key) { step[key] = extra[key]; });
    return step;
  }

  function finalize(state) {
    if (state.finished) return state.finalResult;
    state.finished = true;
    if (state.aborted) {
      state.finalResult = null;
      return null;
    }
    var outcome = 'defeat';
    if (state.result === 'side0Wins') outcome = 'victory';
    else if (state.result === 'escape') outcome = 'escape';
    else if (state.result === 'draw') outcome = 'draw';
    state.finalResult = Result.build(state, outcome, state.resultReason || 'unknown');
    return state.finalResult;
  }

  function checkVictory(state) {
    if (state.result !== 'ongoing') return state.result;
    return V2.checkVictory(state);
  }

  function registerTerminalResult(state, result) {
    if (result === 'ongoing') return false;
    if (state.result === 'ongoing') {
      state.result = result;
      state.resultReason = V2.victoryReason(state, result);
    }
    return true;
  }

  function targetFor(state, sideIndex) {
    return state.sides[sideIndex === 0 ? 1 : 0].activeCreature;
  }

  function applyCapacity(state, side, sideIndex, capacity, forcedTag, log) {
    if (!capacity) return false;
    if (Number.isFinite(capacity.cost)) side.elan = Math.max(0, side.elan - capacity.cost);
    var effectiveTag = forcedTag || capacity.tag || null;
    var target = targetFor(state, sideIndex);
    if (target && Number.isFinite(capacity.damage)) {
      Calc.applyDamage(target, capacity.damage, { state: state, side: side, log: log });
      log.push({ type: 'damage', side: sideIndex, amount: capacity.damage, targetId: target.id || null });
      V2.autoSwitchIfNeeded(state.sides[sideIndex === 0 ? 1 : 0], log);
    }
    if (effectiveTag && side.lastExecutedCapacityTag === effectiveTag) {
      V2.triggerSequenceResonance(state, side, effectiveTag, target, null, log);
    }
    side.lastExecutedCapacityTag = effectiveTag;
    return true;
  }

  function resolveTrainerAction(state, sideIndex, action, log, options) {
    var side = state.sides[sideIndex];
    var opponent = state.sides[sideIndex === 0 ? 1 : 0];
    if (!action || typeof action.kind !== 'string') return false;

    if (action.kind === 'Calme') {
      side.noAttackFlag = true;
      log.push({ type: 'calme', side: sideIndex });
      return true;
    }
    if (action.kind === 'Soutien') {
      if (C.TAGS.indexOf(action.tag) < 0) return false;
      side.soutienTag = action.tag;
      side.ruptureFlag = false;
      log.push({ type: 'soutien', side: sideIndex, tag: action.tag });
      return true;
    }
    if (action.kind === 'Rupture') {
      opponent.soutienTag = null;
      side.ruptureFlag = true;
      log.push({ type: 'rupture', side: sideIndex });
      return true;
    }
    if (action.kind === 'Relais') return V2.applyRelais(side, action, log, 'side' + sideIndex);
    if (action.kind === 'Directive') return V2.applyDirective(side, action, log, 'side' + sideIndex);

    if (action.kind === 'Mega') {
      if (!Mega) return false;
      var profile = Mega.activate(side, action.profileId);
      if (!profile) return false;
      side.activeCreature.baseSpeciesId = side.activeCreature.baseSpeciesId || side.activeCreature.speciesId;
      side.activeCreature.speciesId = profile.formId || side.activeCreature.speciesId;
      side.activeCreature.megaProfileId = profile.id;
      log.push({ type: 'mega', side: sideIndex, profileId: profile.id });
      return true;
    }

    if (action.kind === 'Frappe') {
      var capacity = C.CAPACITIES[action.capacityId];
      if (!capacity || !side.dresseur || side.dresseur.capacities.indexOf(action.capacityId) < 0) return false;
      if (Number.isFinite(capacity.damage)) {
        var target = opponent.activeCreature;
        Calc.applyDamage(target, capacity.damage, { state: state, side: side, log: log });
        log.push({ type: 'frappe', side: sideIndex, capacityId: action.capacityId, damage: capacity.damage });
        V2.autoSwitchIfNeeded(opponent, log);
      } else {
        log.push({ type: 'info', message: 'La capacité ne définit pas encore de valeur de dégâts.' });
      }
      return true;
    }

    if (action.kind === 'Escape') {
      if (!side.isWild && !opponent.isWild) return false;
      var escaped;
      if (typeof options.escapeResolver === 'function') {
        escaped = !!options.escapeResolver(state, sideIndex, options.rng);
      } else if (Number.isFinite(state.context.escapeChance)) {
        escaped = options.rng() < Math.max(0, Math.min(1, state.context.escapeChance));
      } else {
        // Fallback provisoire : la formule exacte de fuite V1 reste à rétablir.
        var playerSpeed = speedOf(side);
        var enemySpeed = speedOf(opponent);
        var chance = playerSpeed + enemySpeed > 0 ? playerSpeed / (playerSpeed + enemySpeed) : 0.5;
        escaped = options.rng() < chance;
      }
      if (escaped) {
        state.result = 'escape';
        state.resultReason = 'escape_success';
      } else {
        log.push({ type: 'escape_failed', side: sideIndex });
      }
      return true;
    }

    if (action.kind === 'Capture') {
      if (!opponent.isWild) return false;
      state.result = 'side0Wins';
      state.resultReason = 'capture';
      log.push({ type: 'capture', side: sideIndex, targetId: opponent.activeCreature.id || null });
      return true;
    }
    return false;
  }

  function resolveCreatureTurn(state, sideIndex, log) {
    var side = state.sides[sideIndex];
    if (!side.activeCreature || side.activeCreature.currentVitalite <= 0) return;
    var selected = Actions.selectCapacity(side, state);
    if (!selected || !selected.capacity) return;
    applyCapacity(state, side, sideIndex, selected.capacity, selected.forcedTag, log);
  }

  function executeRound(state, playerAction, options, log) {
    var marksAtStart = [];
    state.sides.forEach(function (side) {
      side.team.forEach(function (creature) {
        (creature.activeMarks || []).forEach(function (mark) {
          marksAtStart.push({ creature: creature, mark: mark });
        });
      });
    });
    var order = TurnManager.buildTurnOrder(state);
    for (var i = 0; i < order.length; i++) {
      var entity = order[i];
      if (registerTerminalResult(state, checkVictory(state))) return;

      if (entity.kind === 'dresseur' && entity.sideIndex === 0) {
        resolveTrainerAction(state, 0, playerAction, log, options);
      } else if (entity.kind === 'dresseur') {
        var aiAction = Actions.chooseDresseurAction(entity.side, state);
        resolveTrainerAction(state, entity.sideIndex, aiAction, log, options);
      } else {
        resolveCreatureTurn(state, entity.sideIndex, log);
      }

      var victory = checkVictory(state);
      if (victory !== 'ongoing') {
        if (state.result === 'ongoing') {
          state.result = victory;
          state.resultReason = V2.victoryReason(state, victory);
        }
        return;
      }
    }

    state.turn += 1;
    marksAtStart.forEach(function (entry) {
      var creature = entry.creature;
      if (!Array.isArray(creature.activeMarks)) return;
      var markIndex = creature.activeMarks.indexOf(entry.mark);
      if (markIndex >= 0) entry.mark.duration -= 1;
      creature.activeMarks = creature.activeMarks.filter(function (mark) { return mark.duration > 0; });
    });
    state.sides.forEach(function (side) {
      side.changedCreatureThisTurn = false;
      side.skippedThisRound = false;
      side.usedCalmeThisRound = false;
      side.noAttackFlag = false;
      side.ruptureFlag = false;
    });
  }

  function create(payload, suppliedOptions) {
    if (!Contract || !State || !Actions || !TurnManager || !V2 || !Result || !Calc) {
      throw new Error('Tous les modules du moteur doivent être chargés avant BattleEngine.');
    }
    Contract.assertValid(payload);
    var options = suppliedOptions || {};
    var rng = typeof options.rng === 'function' ? options.rng : Math.random;
    var state = {
      encounterId: payload.encounterId,
      encounterType: payload.encounterType,
      context: clone(payload.context || {}),
      sides: [
        State.makeSide(payload.player, false),
        State.makeSide(payload.opponent, payload.encounterType === 'wild')
      ],
      turn: 0,
      result: 'ongoing',
      resultReason: null,
      lastBurnoutTrigger: null,
      log: [],
      paused: false,
      aborted: false,
      finished: false,
      finalResult: null
    };

    var engineOptions = {
      rng: rng,
      escapeResolver: options.escapeResolver
    };

    function advance(action) {
      var start = state.log.length;
      if (state.aborted || state.finished) return makeStep(state, []);
      if (state.paused) return makeStep(state, [], { awaitingInput: false });
      if (state.result !== 'ongoing') {
        finalize(state);
        return makeStep(state, state.log.slice(start));
      }
      if (action === null || action === undefined) return makeStep(state, []);
      var chosen = action.payload && typeof action.payload === 'object' ? action.payload : action;
      if (!resolveTrainerActionPreview(state, chosen)) {
        state.log.push({ type: 'invalid_action', message: 'Action de combat invalide.' });
        return makeStep(state, state.log.slice(start));
      }
      executeRound(state, chosen, engineOptions, state.log);
      if (state.result !== 'ongoing') finalize(state);
      return makeStep(state, state.log.slice(start));
    }

    function resolveTrainerActionPreview(currentState, action) {
      if (!action || typeof action.kind !== 'string') return false;
      var optionsList = Actions.buildPlayerOptions(currentState.sides[0], currentState).options;
      return optionsList.some(function (option) {
        return option.payload && option.payload.kind === action.kind &&
          (action.kind !== 'Frappe' || option.payload.capacityId === action.capacityId) &&
          (action.kind !== 'Soutien' || option.payload.tag === action.tag) &&
          (action.kind !== 'Relais' || option.payload.newCreatureIndex === action.newCreatureIndex) &&
          (action.kind !== 'Directive' || option.payload.slotIndex === action.slotIndex) &&
          (action.kind !== 'Mega' || option.payload.profileId === action.profileId);
      });
    }

    function pause() {
      if (!state.finished && !state.aborted) state.paused = true;
      return makeStep(state, []);
    }

    function resume() {
      if (!state.finished && !state.aborted) state.paused = false;
      return makeStep(state, []);
    }

    function abort() {
      if (!state.finished) {
        state.aborted = true;
        state.finished = true;
        state.finalResult = null;
      }
      return makeStep(state, []);
    }

    function getState() {
      return state;
    }

    return {
      advance: advance,
      pause: pause,
      resume: resume,
      abort: abort,
      getState: getState
    };
  }

  var api = { create: create, checkVictory: checkVictory, executeRound: executeRound };
  root.ProjetX = root.ProjetX || {};
  root.ProjetX.BattleEngine = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(typeof window !== 'undefined' ? window : (typeof global !== 'undefined' ? global : this));
