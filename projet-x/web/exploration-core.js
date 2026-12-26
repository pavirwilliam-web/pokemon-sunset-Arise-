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
    GLIDE: 'glide',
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

  function findNarrowPassageEntry(x, y, dx, dy, passages) {
    for (const passage of passages || []) {
      const half = passage.width / 2;
      const tolerance = passage.entryTolerance ?? 12;
      if (passage.axis === 'horizontal') {
        const nearEnd = Math.min(Math.abs(x - passage.start), Math.abs(x - passage.end)) <= tolerance;
        if (nearEnd && Math.abs(y - passage.center) <= half + (passage.entryAlignmentPadding ?? passage.edgePadding ?? 8) && Math.abs(dx) > Math.abs(dy) && dx !== 0) return passage;
      } else if (passage.axis === 'vertical') {
        const nearEnd = Math.min(Math.abs(y - passage.start), Math.abs(y - passage.end)) <= tolerance;
        if (nearEnd && Math.abs(x - passage.center) <= half + (passage.entryAlignmentPadding ?? passage.edgePadding ?? 8) && Math.abs(dy) > Math.abs(dx) && dy !== 0) return passage;
      }
    }
    return null;
  }

  function constrainNarrowMovement(x, y, passage) {
    if (!passage) return { x, y };
    if (passage.axis === 'horizontal') return { x, y: passage.center };
    if (passage.axis === 'vertical') return { x: passage.center, y };
    throw new RangeError('Narrow passage axis must be horizontal or vertical.');
  }

  function isPastNarrowPassageExit(x, y, passage, margin = 8) {
    if (!passage) return false;
    if (passage.axis === 'horizontal') return x < passage.start - margin || x > passage.end + margin;
    if (passage.axis === 'vertical') return y < passage.start - margin || y > passage.end + margin;
    throw new RangeError('Narrow passage axis must be horizontal or vertical.');
  }

  function getEffectiveCollisionRadius(traversal, normalRadius) {
    if (!Number.isFinite(normalRadius) || normalRadius <= 0) throw new RangeError('Collision radius must be positive.');
    return traversal && traversal.mode === MODES.NARROW
      ? Math.min(normalRadius, traversal.narrowRadius ?? normalRadius * 0.45)
      : normalRadius;
  }

  function findClimbEntry(x, y, dx, dy, routes) {
    for (const route of routes || []) {
      const tolerance = route.entryTolerance ?? 16;
      const halfWidth = route.width / 2;
      if (route.axis === 'vertical') {
        const direction = Math.sign(route.end - route.start);
        const nearStart = Math.abs(y - route.start) <= tolerance;
        const aligned = Math.abs(x - route.center) <= halfWidth + (route.entryAlignmentPadding ?? 8);
        if (nearStart && aligned && dy * direction > 0 && Math.abs(dy) > Math.abs(dx)) return route;
      } else if (route.axis === 'horizontal') {
        const direction = Math.sign(route.end - route.start);
        const nearStart = Math.abs(x - route.start) <= tolerance;
        const aligned = Math.abs(y - route.center) <= halfWidth + (route.entryAlignmentPadding ?? 8);
        if (nearStart && aligned && dx * direction > 0 && Math.abs(dx) > Math.abs(dy)) return route;
      }
    }
    return null;
  }

  function constrainClimbMovement(x, y, route) {
    if (!route) return { x, y };
    if (route.axis === 'vertical') return { x: route.center, y };
    if (route.axis === 'horizontal') return { x, y: route.center };
    throw new RangeError('Climb route axis must be horizontal or vertical.');
  }

  function getClimbProgress(x, y, route) {
    if (!route || !['horizontal', 'vertical'].includes(route.axis)) throw new TypeError('A valid climb route is required.');
    const coordinate = route.axis === 'vertical' ? y : x;
    const progress = (coordinate - route.start) / (route.end - route.start);
    return Math.max(0, Math.min(1, progress));
  }

  function getClimbElevation(x, y, route) {
    const progress = getClimbProgress(x, y, route);
    const start = route.startElevation ?? 0;
    const end = route.endElevation ?? 1;
    if (![start, end].every(Number.isFinite) || start < 0 || end < 0) throw new RangeError('Climb elevations must be finite and non-negative.');
    return start + (end - start) * progress;
  }

  function isPastClimbExit(x, y, route, margin = 8) {
    if (!route) return false;
    const coordinate = route.axis === 'vertical' ? y : x;
    const direction = Math.sign(route.end - route.start);
    return (coordinate - route.end) * direction >= -margin;
  }


  function isInsideWater(x, y, water, margin = 0) {
    if (!water || ![x, y, water.x, water.y, water.rx, water.ry, margin].every(Number.isFinite) || water.rx <= 0 || water.ry <= 0) {
      throw new TypeError('Valid water coordinates, radii, and margin are required.');
    }
    const rx = water.rx + margin;
    const ry = water.ry + margin;
    if (rx <= 0 || ry <= 0) return false;
    const dx = (x - water.x) / rx;
    const dy = (y - water.y) / ry;
    return dx * dx + dy * dy <= 1;
  }

  function findSwimEntry(x, y, dx, dy, waters, lookAhead = 18) {
    if (![x, y, dx, dy, lookAhead].every(Number.isFinite) || lookAhead < 0) {
      throw new TypeError('Swim entry movement values must be finite and lookAhead non-negative.');
    }
    if (dx === 0 && dy === 0) return null;
    for (const water of waters || []) {
      if (isInsideWater(x + dx * lookAhead, y + dy * lookAhead, water)) return water;
    }
    return null;
  }

  function normalizeVector(x, y) {
    if (!Number.isFinite(x) || !Number.isFinite(y)) throw new TypeError('Vector values must be finite.');
    const length = Math.hypot(x, y);
    if (length === 0 || length <= 1) return { x, y };
    return { x: x / length, y: y / length };
  }


  function approach(value, target, amount) {
    if (![value, target, amount].every(Number.isFinite) || amount < 0) throw new TypeError('Approach values must be finite and amount non-negative.');
    return value < target ? Math.min(target, value + amount) : Math.max(target, value - amount);
  }

  function getFlightElevation(current, target, deltaSeconds, rate = 1.8) {
    if (![current, target, deltaSeconds, rate].every(Number.isFinite) || current < 0 || target < 0 || deltaSeconds < 0 || rate <= 0) {
      throw new RangeError('Flight elevation parameters are invalid.');
    }
    return approach(current, target, deltaSeconds * rate);
  }

  function isInsidePlatform(x, y, platform, radius = 0) {
    if (![x, y, radius, platform?.x, platform?.y, platform?.width, platform?.height].every(Number.isFinite) || radius < 0 || platform.width <= 0 || platform.height <= 0) {
      throw new TypeError('Platform bounds and collision radius must be valid.');
    }
    return x - radius >= platform.x && x + radius <= platform.x + platform.width &&
      y - radius >= platform.y && y + radius <= platform.y + platform.height;
  }

  function overlapsPlatform(x, y, platform, radius = 0) {
    if (![x, y, radius, platform?.x, platform?.y, platform?.width, platform?.height].every(Number.isFinite) || radius < 0 || platform.width <= 0 || platform.height <= 0) {
      throw new TypeError('Platform bounds and collision radius must be valid.');
    }
    const nearestX = Math.max(platform.x, Math.min(x, platform.x + platform.width));
    const nearestY = Math.max(platform.y, Math.min(y, platform.y + platform.height));
    return Math.hypot(x - nearestX, y - nearestY) < radius;
  }

  function getShadowProjectionY(mode, elevation, playerY, groundY, offset = 8) {
    if (![elevation, playerY, groundY, offset].every(Number.isFinite) || elevation < 0) {
      throw new TypeError('Shadow projection values must be finite and elevation non-negative.');
    }
    return mode === MODES.FLY || mode === MODES.GLIDE ? groundY + offset : playerY + offset;
  }

  function findPlatformAt(x, y, platforms, radius = 10, elevation = null) {
    if (![x, y, radius].every(Number.isFinite) || radius < 0 ||
        (elevation !== null && !Number.isFinite(elevation))) {
      throw new TypeError('Platform lookup coordinates, radius, and elevation must be valid.');
    }
    return (platforms || [])
      .filter(platform => (elevation === null || Math.abs((platform.elevation ?? 0) - elevation) <= 0.25) &&
        isInsidePlatform(x, y, platform, radius))
      .sort((a, b) => (b.elevation ?? 0) - (a.elevation ?? 0))[0] || null;
  }

  function findLandingPlatform(x, y, fromElevation, toElevation, platforms, radius = 10) {
    if (![x, y, fromElevation, toElevation, radius].every(Number.isFinite) ||
        fromElevation < 0 || toElevation < 0 || radius < 0) {
      throw new TypeError('Landing platform coordinates and elevations must be valid.');
    }
    return (platforms || [])
      .filter(platform => {
        const surface = platform.elevation ?? 0;
        return fromElevation >= surface && toElevation < surface &&
          isInsidePlatform(x, y, platform, radius);
      })
      .sort((a, b) => (b.elevation ?? 0) - (a.elevation ?? 0))[0] || null;
  }

  function canWalkOnPlatform(x, y, traversal, platforms, radius = 10) {
    if (!traversal || !Object.values(MODES).includes(traversal.mode) ||
        !Number.isFinite(traversal.elevation) || !Number.isFinite(traversal.bodyHeight)) {
      throw new TypeError('A valid traversal state is required.');
    }
    const list = platforms || [];
    if (traversal.mode === MODES.CLIMB || traversal.mode === MODES.NARROW || traversal.mode === MODES.SWIM) return true;
    // Platform bounds are authored and rendered in surface (screen-world) coordinates.
    // The player position is stored on the ground plane, so project it to the
    // current elevation before testing any platform footprint.
    const surfaceY = getScreenY(y, traversal.elevation, traversal.verticalPixelsPerLevel ?? 32);
    if (traversal.mode === MODES.WALK) {
      if (traversal.elevation <= 0.05) {
        return !list.some(platform => overlapsPlatform(x, surfaceY, platform, radius));
      }
      return Boolean(findPlatformAt(x, surfaceY, list, radius, traversal.elevation));
    }
    if (traversal.mode === MODES.FLY || traversal.mode === MODES.GLIDE) {
      return !list.some(platform => overlapsPlatform(x, surfaceY, platform, radius) &&
        traversal.elevation < (platform.elevation ?? 0) - 0.05);
    }
    return true;
  }

  function canLandAt(x, y, obstacles, waters, radius = 10) {
    if (![x, y, radius].every(Number.isFinite) || radius <= 0) throw new TypeError('Landing coordinates and radius must be valid.');
    if ((waters || []).some(water => isInsideWater(x, y, water, -radius * 0.35))) return false;
    for (const obstacle of obstacles || []) {
      const distance = Math.hypot(x - obstacle.x, y - obstacle.y);
      if (distance < radius + (obstacle.r ?? 0)) return false;
    }
    return true;
  }

  return Object.freeze({ MODES, createTraversalState, getScreenY, overlapsHeight, obstacleBlocksTraversal, findNarrowPassageEntry, constrainNarrowMovement, isPastNarrowPassageExit, getEffectiveCollisionRadius, findClimbEntry, constrainClimbMovement, getClimbProgress, getClimbElevation, isPastClimbExit, isInsideWater, findSwimEntry, normalizeVector, getFlightElevation, isInsidePlatform, overlapsPlatform, getShadowProjectionY, findPlatformAt, findLandingPlatform, canWalkOnPlatform, canLandAt });
});
