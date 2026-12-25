(function (root) {
  'use strict';

  function evalCondition(condition, side, state) {
    if (!condition || condition.type === 'always') return true;
    if (condition.type === 'never') return false;
    if (condition.type === 'hpAbove') {
      return !!(side && side.activeCreature &&
        side.activeCreature.currentVitalite > Number(condition.value));
    }
    if (condition.type === 'hpBelow') {
      return !!(side && side.activeCreature &&
        side.activeCreature.currentVitalite < Number(condition.value));
    }
    if (condition.type === 'tensionAtLeast') {
      return !!(side && side.tension >= Number(condition.value));
    }
    if (condition.type === 'hasSupportTag') {
      return !!(side && side.soutienTag === condition.tag);
    }
    return false;
  }

  function applyDamage(target, rawDamage, context) {
    if (!target || !Number.isFinite(rawDamage)) {
      throw new TypeError('Cible ou dégâts invalides.');
    }
    var Hooks = root.ProjetX && root.ProjetX.Hooks;
    var damage = rawDamage;
    if (Hooks && typeof Hooks.beforeDamage === 'function') {
      damage = Hooks.beforeDamage(target, damage, context || {});
    }
    damage = Math.max(0, Math.floor(damage));
    target.currentVitalite = Math.max(0, target.currentVitalite - damage);
    return { damage: damage, remainingVitalite: target.currentVitalite };
  }

  var api = { evalCondition: evalCondition, applyDamage: applyDamage };
  root.ProjetX = root.ProjetX || {};
  root.ProjetX.Calculations = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(typeof window !== 'undefined' ? window : (typeof global !== 'undefined' ? global : this));
