(function (root) {
  'use strict';

  var registry = Object.create(null);

  function register(item) {
    if (!item || typeof item.id !== 'string' || !item.id.trim()) {
      throw new TypeError('Un objet doit posséder un identifiant.');
    }
    registry[item.id] = item;
    return item;
  }

  function get(itemId) {
    return registry[itemId] || null;
  }

  function has(inventory, itemId, quantity) {
    var needed = quantity === undefined ? 1 : quantity;
    if (!Number.isInteger(needed) || needed <= 0) return false;
    if (Array.isArray(inventory)) {
      return inventory.filter(function (entry) {
        return entry === itemId || (entry && entry.itemId === itemId);
      }).length >= needed;
    }
    return !!inventory && Number(inventory[itemId] || 0) >= needed;
  }

  function consume(inventory, itemId, quantity) {
    var needed = quantity === undefined ? 1 : quantity;
    if (!Number.isInteger(needed) || needed <= 0 || !has(inventory, itemId, needed)) {
      return false;
    }
    if (Array.isArray(inventory)) {
      var remaining = needed;
      for (var i = inventory.length - 1; i >= 0 && remaining > 0; i--) {
        var entry = inventory[i];
        if (entry === itemId || (entry && entry.itemId === itemId)) {
          inventory.splice(i, 1);
          remaining -= 1;
        }
      }
      return true;
    }
    inventory[itemId] = Number(inventory[itemId] || 0) - needed;
    return true;
  }

  var api = { register: register, get: get, has: has, consume: consume };
  root.ProjetX = root.ProjetX || {};
  root.ProjetX.Items = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(typeof window !== 'undefined' ? window : (typeof global !== 'undefined' ? global : this));
