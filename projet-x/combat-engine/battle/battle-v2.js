(function (root) {
  'use strict';

  var C = root.ProjetX.Constants;
  var State = root.ProjetX.State;

  function autoSwitchIfNeeded(side, log) {
    if (!side || !Array.isArray(side.team) || !side.activeCreature) return false;
    if (side.activeCreature.currentVitalite > 0) return true;
    for (var i = 0; i < side.team.length; i++) {
      if (side.team[i].currentVitalite > 0) {
        side.activeIndex = i;
        side.activeCreature = side.team[i];
        State.updateMaxElan(side);
        side.lastExecutedCapacityTag = null;
        log.push({
          type: 'info',
          message: side.isWild ? 'La créature sauvage continue !' : 'Relais forcé : ' + side.activeCreature.speciesId
        });
        return true;
      }
    }
    return false;
  }

  function checkVictory(state) {
    if (state && state.result && state.result !== 'ongoing') return state.result;
    var s0 = state.sides[0], s1 = state.sides[1];
    if (state.result === 'escape') return 'escape';
    var s0Over = s0.tension > s0.maxTension;
    var s1Over = s1.tension > s1.maxTension;
    if (s0Over && s1Over) {
      if (state.lastBurnoutTrigger === 'side0') return 'side1Wins';
      if (state.lastBurnoutTrigger === 'side1') return 'side0Wins';
      return 'draw';
    }
    if (s0Over) return 'side1Wins';
    if (s1Over) return 'side0Wins';
    var s0AllKO = s0.team.every(function (creature) { return creature.currentVitalite <= 0; });
    var s1AllKO = s1.team.every(function (creature) { return creature.currentVitalite <= 0; });
    if (s0AllKO) return 'side1Wins';
    if (s1AllKO) return 'side0Wins';
    if (s0.dresseur && s0.dresseur.lien <= 0) return 'side1Wins';
    if (s1.dresseur && s1.dresseur.lien <= 0) return 'side0Wins';
    return 'ongoing';
  }

  function victoryReason(state, victory) {
    if (state && state.resultReason === 'capture') return 'capture';
    if (victory === 'escape') return 'escape_success';
    if (victory === 'draw') return 'turn_limit';
    var loser = victory === 'side0Wins' ? state.sides[1] : state.sides[0];
    if (loser.tension > loser.maxTension) return 'burnout';
    if (loser.team.every(function (creature) { return creature.currentVitalite <= 0; })) return 'ko';
    if (loser.dresseur && loser.dresseur.lien <= 0) return 'lien';
    return 'unknown';
  }

  function applyRelais(side, action, log, sideName) {
    if (!side || side.team.length <= 1) return false;
    var index = action && action.newCreatureIndex;
    if (!Number.isInteger(index) || index < 0 || index >= side.team.length || index === side.activeIndex) return false;
    var next = side.team[index];
    if (!next || next.currentVitalite <= 0) return false;
    side.activeIndex = index;
    side.activeCreature = next;
    side.tension = Math.max(0, side.tension - C.RELAIS_TENSION_DROP);
    side.lastExecutedCapacityTag = null;
    side.changedCreatureThisTurn = true;
    State.updateMaxElan(side);
    log.push({ type: 'relais', side: sideName, to: next.speciesId });
    return true;
  }

  function applyDirective(side, action, log, sideName) {
    if (!side || side.verrousRemaining <= 0 || !side.activeCreature) return false;
    var index = action && action.slotIndex;
    var priority = action && action.newPriority;
    var programme = side.activeCreature.programme || [];
    if (!Number.isInteger(index) || index < 0 || index >= programme.length) return false;
    if (priority !== 0 && priority !== 1 && priority !== 2) return false;
    if (programme[index].priority === priority) return false;
    programme[index].priority = priority;
    side.verrousRemaining -= 1;
    log.push({ type: 'directive', side: sideName, slotIndex: index, newPriority: priority });
    return true;
  }

  function putMark(target, markId) {
    var registry = C.MARK_REGISTRY && C.MARK_REGISTRY[markId];
    if (!registry || !target) return false;
    target.activeMarks = target.activeMarks || [];
    var mark = { id: markId, combatTag: registry.combatTag, duration: registry.duration };
    var existing = target.activeMarks.findIndex(function (entry) { return entry.id === markId; });
    if (existing >= 0) target.activeMarks[existing] = mark;
    else target.activeMarks.push(mark);
    return true;
  }

  function triggerSequenceResonance(state, side, effectiveTag, target, rng, log) {
    var bonus = C.SEQUENCE_BONUS && C.SEQUENCE_BONUS[effectiveTag];
    if (!bonus) return false;
    var sideIndex = state.sides.indexOf(side);
    if (bonus.kind === 'tension' && bonus.target === 'self') {
      side.tension = Math.min(side.tension + bonus.amount, side.maxTension + 1);
      log.push({ type: 'sequence', message: 'Résonance de Séquence ' + effectiveTag + ' : Tension +' + bonus.amount });
    } else if (bonus.kind === 'elan' && bonus.target === 'self') {
      side.elan = Math.min(side.elan + bonus.amount, side.maxElan);
      log.push({ type: 'sequence', message: 'Résonance de Séquence ' + effectiveTag + ' : Élan +' + bonus.amount });
    } else if (bonus.kind === 'mark' && target) {
      if (!putMark(target, bonus.id)) return false;
      if (bonus.id === 'Surcharge') {
        for (var s = 0; s < state.sides.length; s++) {
          var current = state.sides[s];
          current.tension = Math.min(current.tension + 1, current.maxTension + 1);
        }
      }
      log.push({ type: 'sequence', message: 'Résonance de Séquence ' + effectiveTag + ' : ' + bonus.id + ' posée' });
    } else if (bonus.kind === 'echo') {
      if (!putMark(side.activeCreature, 'Echo')) return false;
      log.push({ type: 'sequence', message: 'Résonance de Séquence Lien : Écho posé sur soi' });
    } else {
      return false;
    }
    State.addComplicitePoints(side, 3);
    if (side.tension > side.maxTension) state.lastBurnoutTrigger = 'side' + sideIndex;
    return true;
  }

  root.ProjetX.BattleV2 = {
    autoSwitchIfNeeded: autoSwitchIfNeeded,
    checkVictory: checkVictory,
    victoryReason: victoryReason,
    applyRelais: applyRelais,
    applyDirective: applyDirective,
    triggerSequenceResonance: triggerSequenceResonance
  };
})(typeof window !== 'undefined' ? window : (typeof global !== 'undefined' ? global : this));
