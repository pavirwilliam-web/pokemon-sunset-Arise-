(function (root) {
  'use strict';

  var Talents = root.ProjetX && root.ProjetX.Talents;

  function beforeDamage(target, damage, context) {
    if (!target || !Number.isFinite(damage) || damage <= 0) return Math.max(0, damage || 0);
    var talentId = target.talentId;
    var talent = Talents && Talents.get(talentId);
    if (talentId === 'fermete' && talent) {
      var hp = Number(target.currentVitalite) || 0;
      var maxHp = Number(target.maxVitalite) || 0;
      if (!target._fermeteUsed && hp > 0 && hp === maxHp && damage >= hp) {
        target._fermeteUsed = true;
        if (context && Array.isArray(context.log)) {
          context.log.push({
            type: 'fermete',
            targetId: target.id || null,
            message: 'Fermeté permet de tenir à 1 Vitalité.'
          });
        }
        return hp - 1;
      }
    }
    return damage;
  }

  var api = { beforeDamage: beforeDamage };
  root.ProjetX = root.ProjetX || {};
  root.ProjetX.Hooks = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(typeof window !== 'undefined' ? window : (typeof global !== 'undefined' ? global : this));
