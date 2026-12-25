(function (root) {
  'use strict';

  var C = root.ProjetX.Constants;
  var Calc = root.ProjetX.Calculations;
  var StateMod = root.ProjetX.State;
  var MegaProfiles = root.ProjetX.MegaProfiles;

  function orderedSlots(creature) {
    return (creature.programme || []).map(function (slot, index) {
      return { slot: slot, index: index };
    }).sort(function (a, b) {
      return b.slot.priority - a.slot.priority || a.index - b.index;
    });
  }

  function validCapacity(slot, side, state) {
    var capacity = C.CAPACITIES[slot.capacityId];
    if (!capacity || capacity.cost > side.elan) return null;
    if (!Calc.evalCondition(slot.condition, side, state)) return null;
    if (!Calc.evalCondition(capacity.condition, side, state)) return null;
    return capacity;
  }

  function selectCapacity(side, state) {
    var creature = side.activeCreature;
    var complicite = StateMod.getCompliciteAbilities(creature);

    if (side.noAttackFlag) {
      side.noAttackFlag = false;
      side.skippedThisRound = true;
      side.usedCalmeThisRound = true;
      return null;
    }

    var slots;
    var i;
    if (side.soutienTag !== null && complicite.autoAlign) {
      slots = orderedSlots(creature);
      for (i = 0; i < slots.length; i++) {
        var aligned = validCapacity(slots[i].slot, side, state);
        if (aligned && aligned.tag === side.soutienTag) {
          return { capacity: aligned, resonnance: true, forcedTag: null, slotIndex: slots[i].index };
        }
      }
    }

    if (side.soutienTag !== null && complicite.confiance && !side.usedConfianceThisCombat) {
      slots = orderedSlots(creature);
      for (i = 0; i < slots.length; i++) {
        var trusted = validCapacity(slots[i].slot, side, state);
        if (trusted) {
          side.usedConfianceThisCombat = true;
          return {
            capacity: trusted,
            resonnance: true,
            forcedTag: side.soutienTag,
            slotIndex: slots[i].index
          };
        }
      }
    }

    slots = orderedSlots(creature);
    for (i = 0; i < slots.length; i++) {
      var capacity = validCapacity(slots[i].slot, side, state);
      if (capacity) return { capacity: capacity, resonnance: false, forcedTag: null, slotIndex: slots[i].index };
    }

    side.skippedThisRound = true;
    return null;
  }

  function peekNextCapacity(side, state) {
    var slots = orderedSlots(side.activeCreature);
    for (var i = 0; i < slots.length; i++) {
      var capacity = validCapacity(slots[i].slot, side, state);
      if (capacity) return capacity;
    }
    return null;
  }

  function chooseDresseurAction(side, state) {
    var opp = state.sides[0] === side ? state.sides[1] : state.sides[0];
    if (opp.soutienTag !== null && !opp.ruptureFlag) return { kind: 'Rupture' };

    var nextCapacity = peekNextCapacity(side, state);
    if (nextCapacity) return { kind: 'Soutien', tag: nextCapacity.tag };
    if (side.tension >= 7) return { kind: 'Calme' };

    var capacities = side.dresseur ? side.dresseur.capacities : [];
    for (var i = 0; i < capacities.length; i++) {
      var capacity = C.CAPACITIES[capacities[i]];
      if (capacity && capacity.cost <= side.elan && Calc.evalCondition(capacity.condition, side, state)) {
        return { kind: 'Frappe', capacityId: capacities[i], target: 'creature' };
      }
    }
    return { kind: 'Calme' };
  }

  function buildPlayerOptions(side, state) {
    var options = [];
    var opp = state.sides[0] === side ? state.sides[1] : state.sides[0];
    var complicite = StateMod.getCompliciteAbilities(side.activeCreature);
    var capacities = side.dresseur ? side.dresseur.capacities : [];

    for (var i = 0; i < capacities.length; i++) {
      var id = capacities[i];
      var capacity = C.CAPACITIES[id];
      if (capacity && capacity.cost <= side.elan) {
        options.push({
          kind: 'Frappe',
          label: 'Frapper : ' + capacity.name,
          payload: { kind: 'Frappe', capacityId: id, target: 'creature' }
        });
      }
    }

    for (var t = 0; t < C.TAGS.length; t++) {
      options.push({ kind: 'Soutien', label: 'Soutien ' + C.TAGS[t], payload: { kind: 'Soutien', tag: C.TAGS[t] } });
    }
    if (!side.ruptureFlag) options.push({ kind: 'Rupture', label: 'Rupture', payload: { kind: 'Rupture' } });
    options.push({ kind: 'Calme', label: 'Calme', payload: { kind: 'Calme' } });

    if (side.team.length > 1) {
      for (var r = 0; r < side.team.length; r++) {
        if (r === side.activeIndex || side.team[r].currentVitalite <= 0) continue;
        options.push({
          kind: 'Relais',
          label: 'Relais → ' + side.team[r].speciesId,
          payload: { kind: 'Relais', newCreatureIndex: r }
        });
      }
    }

    if (complicite.maxVerrous > 0 && side.verrousRemaining > 0) {
      for (var s = 0; s < side.activeCreature.programme.length; s++) {
        if (side.activeCreature.programme[s].priority === 2) continue;
        options.push({
          kind: 'Directive',
          label: 'Directive : slot ' + (s + 1) + ' → priorité haute',
          payload: { kind: 'Directive', slotIndex: s, newPriority: 2 }
        });
      }
    }

    var megaProfileId = side.activeCreature.megaProfileId || side.activeCreature.megaId;
    if (megaProfileId && MegaProfiles && MegaProfiles.canActivate(side, megaProfileId)) {
      options.push({
        kind: 'Mega',
        label: 'Méga-évolution',
        payload: { kind: 'Mega', profileId: megaProfileId }
      });
    }

    if (opp.isWild) {
      options.push({ kind: 'Capture', label: 'Capturer', payload: { kind: 'Capture' } });
      options.push({ kind: 'Escape', label: 'Fuir', payload: { kind: 'Escape' } });
    }
    return { kind: 'player_action', options: options };
  }

  root.ProjetX.Actions = {
    selectCapacity: selectCapacity,
    peekNextCapacity: peekNextCapacity,
    chooseDresseurAction: chooseDresseurAction,
    buildPlayerOptions: buildPlayerOptions
  };
})(typeof window !== 'undefined' ? window : (typeof global !== 'undefined' ? global : this));
