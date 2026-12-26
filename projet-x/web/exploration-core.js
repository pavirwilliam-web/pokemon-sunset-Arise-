(function (root, factory) {
  const api = factory();
  if (root) root.ExplorationCore = api;
  if (typeof module === 'object' && module.exports) module.exports = api;
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  'use strict';

  const MODES = Object.freeze({
    WALK: 'walk',
    SWIM: 'swim',
    CLIMB: 'climb',
    FLY: 'fly',
    NARROW: 'narrow'
  });

  function createTraversalState(overrides = {}) {
    const state = {
      mode: MODES.WALK,
      elevation: 0,
      bodyHeight: 1,
      verticalPixelsPerLevel: 32,
      ...overrides
    };
    if (!Object.values(MODES).includes(state.mode)) throw new RangeError(`Unknown traversal mode: ${state.mode}`);
    if (!Number.isFinite(state.elevation) || state.elevation < 0) throw new RangeError('Elevation must be a finite, non-negative number.');
    if (!Number.isFinite(state.bodyHeight) || state.bodyHeight <= 0) throw new RangeError('Body height must be a positive finite number.');
    if (!Number.isFinite(state.verticalPixelsPerLevel) || state.verticalPixelsPerLevel <= 0) throw new RangeError('Vertical pixels per level must be a positive finite number.');
    return state;
  }

  function getScreenY(groundY, elevation, pixelsPerLevel = 32) {
    if (![groundY, elevation, pixelsPerLevel].every(Number.isFinite) || elevation < 0 || pixelsPerLevel <= 0) throw new TypeError('Invalid ground position or elevation parameters.');
    return groundY - elevation * pixelsPerLevel;
  }

  function overlapsHeight(playerElevation, playerHeight, obstacleBase, obstacleHeight) {
    if (![playerElevation, playerHeight, obstacleBase, obstacleHeight].every(Number.isFinite)) throw new TypeError('Height values must be finite numbers.');
    if (playerHeight <= 0 || obstacleHeight < 0) throw new RangeError('Heights must be positive (obstacle height may be zero).');
    return playerElevation < obstacleBase + obstacleHeight && playerElevation + playerHeight > obstacleBase;
  }

  function obstacleBlocksTraversal(traversal, obstacle) {
    if (!traversal || !obstacle) throw new TypeError('Traversal and obstacle are required.');
    return obstacle.solid !== false && overlapsHeight(
      traversal.elevation, traversal.bodyHeight,
      obstacle.baseElevation ?? 0, obstacle.height ?? 1
    );
  }

  function normalizeVector(x, y) {
    if (!Number.isFinite(x) || !Number.isFinite(y)) throw new TypeError('Vector values must be finite.');
    const length = Math.hypot(x, y);
    if (length === 0 || length <= 1) return { x, y };
    return { x: x / length, y: y / length };
  }

  return Object.freeze({ MODES, createTraversalState, getScreenY, overlapsHeight, obstacleBlocksTraversal, normalizeVector });
});
