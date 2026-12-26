const test = require('node:test');
const assert = require('node:assert/strict');
const core = require('../exploration-core.js');
const environment = require('../environment.js');
const fs = require('node:fs');
const gameSource = fs.readFileSync(require.resolve('../game.js'), 'utf8');
const htmlSource = fs.readFileSync(require.resolve('../index.html'), 'utf8');
const styleSource = fs.readFileSync(require.resolve('../style.css'), 'utf8');

test('creates a default walking traversal state', () => {
  assert.deepEqual(core.createTraversalState(), { mode: 'walk', elevation: 0, bodyHeight: 1, verticalPixelsPerLevel: 32 });
});

test('rejects unknown modes and invalid elevation', () => {
  assert.throws(() => core.createTraversalState({ mode: 'teleport' }), RangeError);
  assert.throws(() => core.createTraversalState({ elevation: -1 }), RangeError);
});

test('projects logical elevation into screen space without changing ground coordinates', () => {
  assert.equal(core.getScreenY(240, 0), 240);
  assert.equal(core.getScreenY(240, 2), 176);
});

test('detects vertical overlap with ground obstacles', () => {
  assert.equal(core.overlapsHeight(0, 1, 0, 2), true);
  assert.equal(core.overlapsHeight(2, 1, 0, 2), false);
  assert.equal(core.obstacleBlocksTraversal(core.createTraversalState({ elevation: 2 }), { height: 2 }), false);
});

test('keeps zero-height obstacles non-blocking and honors non-solid obstacles', () => {
  const state = core.createTraversalState();
  assert.equal(core.obstacleBlocksTraversal(state, { height: 0 }), false);
  assert.equal(core.obstacleBlocksTraversal(state, { height: 2, solid: false }), false);
});

test('normalizes movement vectors and preserves short vectors', () => {
  assert.deepEqual(core.normalizeVector(3, 4), { x: 0.6, y: 0.8 });
  assert.deepEqual(core.normalizeVector(0.3, 0.4), { x: 0.3, y: 0.4 });
  assert.deepEqual(core.normalizeVector(0, 0), { x: 0, y: 0 });
});

test('detects entry into a horizontal narrow passage only when aligned', () => {
  const passage = { axis: 'horizontal', start: 100, end: 200, center: 50, width: 20, entryTolerance: 12 };
  assert.equal(core.findNarrowPassageEntry(101, 50, 1, 0, [passage]), passage);
  assert.equal(core.findNarrowPassageEntry(101, 50, 0, 1, [passage]), null);
  assert.equal(core.findNarrowPassageEntry(101, 80, 1, 0, [passage]), null);
});

test('constrains movement to the passage axis', () => {
  assert.deepEqual(core.constrainNarrowMovement(120, 88, { axis: 'horizontal', center: 50 }), { x: 120, y: 50 });
  assert.deepEqual(core.constrainNarrowMovement(88, 120, { axis: 'vertical', center: 70 }), { x: 70, y: 120 });
});

test('detects passage exits and restores normal collision radius', () => {
  const passage = { axis: 'horizontal', start: 100, end: 200, center: 50 };
  assert.equal(core.isPastNarrowPassageExit(209, 50, passage, 8), true);
  assert.equal(core.isPastNarrowPassageExit(190, 50, passage, 8), false);
  assert.equal(core.getEffectiveCollisionRadius({ mode: 'narrow', narrowRadius: 4 }, 10), 4);
  assert.equal(core.getEffectiveCollisionRadius({ mode: 'walk' }, 10), 10);
});

test('detects climbing entry only at the foot of a route and in its direction', () => {
  const route = { axis: 'vertical', start: 100, end: 0, center: 50, width: 30 };
  assert.equal(core.findClimbEntry(50, 101, 0, -1, [route]), route);
  assert.equal(core.findClimbEntry(50, 101, 0, 1, [route]), null);
  assert.equal(core.findClimbEntry(90, 101, 0, -1, [route]), null);
});

test('constrains climbing to its route and interpolates logical elevation', () => {
  const route = { axis: 'vertical', start: 100, end: 0, center: 50, startElevation: 0, endElevation: 2 };
  assert.deepEqual(core.constrainClimbMovement(70, 50, route), { x: 50, y: 50 });
  assert.equal(core.getClimbProgress(50, 50, route), 0.5);
  assert.equal(core.getClimbElevation(50, 50, route), 1);
  assert.equal(core.getClimbElevation(50, 0, route), 2);
});

test('detects reaching the upper end of a climb route', () => {
  const route = { axis: 'vertical', start: 100, end: 0, center: 50 };
  assert.equal(core.isPastClimbExit(50, 7, route, 8), true);
  assert.equal(core.isPastClimbExit(50, 20, route, 8), false);
});


test('detects water entry from the shoreline in the movement direction', () => {
  const pond = { x: 100, y: 100, rx: 40, ry: 20 };
  assert.equal(core.findSwimEntry(50, 100, 1, 0, [pond]), pond);
  assert.equal(core.findSwimEntry(50, 100, -1, 0, [pond]), null);
  assert.equal(core.findSwimEntry(50, 100, 0, 0, [pond]), null);
});

test('checks elliptical water boundaries and optional margins', () => {
  const pond = { x: 0, y: 0, rx: 40, ry: 20 };
  assert.equal(core.isInsideWater(20, 0, pond), true);
  assert.equal(core.isInsideWater(0, 21, pond), false);
  assert.equal(core.isInsideWater(0, 21, pond, 2), true);
});

test('rejects invalid water geometry', () => {
  assert.throws(() => core.isInsideWater(0, 0, { x: 0, y: 0, rx: 0, ry: 20 }), TypeError);
});


test('game loop can enter a climb route from walking mode', () => {
  assert.match(gameSource, /function activateContextAction\(\)[\s\S]*?player\.traversal\.mode=traversal\.MODES\.CLIMB/);
});

test('traversal entry does not cancel an active dash and dash overrides swim speed', () => {
  const transitionBlocks = [
    gameSource.match(/function updateNarrowPassage\(dx,dy\)\{([\s\S]*?)\n\}/)?.[1],
    gameSource.match(/function updateClimbing\(dx,dy\)\{([\s\S]*?)\n\}/)?.[1],
    gameSource.match(/function updateSwimming\(dx,dy\)\{([\s\S]*?)\n\}/)?.[1]
  ];
  assert.ok(transitionBlocks.every(Boolean));
  for (const block of transitionBlocks) assert.doesNotMatch(block, /stopDash\s*\(/);
  assert.match(gameSource, /speed=dashTimer>0\?285:220/);
  assert.ok(gameSource.includes('(player.traversal.mode===traversal.MODES.FLY||player.traversal.mode===traversal.MODES.GLIDE)?175:150'));
});

test('narrow passage entry cannot override swimming or climbing', () => {
  const block = gameSource.match(/function updateNarrowPassage\(dx,dy\)\{([\s\S]*?)\n\}/)?.[1];
  assert.ok(block);
  assert.match(block, /if\(player\.traversal\.mode!==traversal\.MODES\.WALK\)return;/);
});

test('flight elevation transitions progressively and validates landing', () => {
  assert.equal(core.getFlightElevation(0, 2, 0.5), 0.9);
  assert.equal(core.getFlightElevation(1.8, 0, 2), 0);
  const tree = { x: 10, y: 10, r: 20 };
  const pond = { x: 100, y: 100, rx: 30, ry: 20 };
  assert.equal(core.canLandAt(50, 50, [tree], [pond], 10), true);
  assert.equal(core.canLandAt(10, 10, [tree], [pond], 10), false);
  assert.equal(core.canLandAt(100, 100, [], [pond], 10), false);
});

test('day-night cycle returns a 24-hour clock and smooth daylight', () => {
  const dawn = environment.getDayCycle(0, 720);
  const noon = environment.getDayCycle(360, 720);
  const dusk = environment.getDayCycle(540, 720);
  assert.equal(dawn.hour, 0);
  assert.equal(noon.hour, 12);
  assert.equal(noon.daylight, 1);
  assert.ok(dusk.daylight < noon.daylight);
  assert.equal(environment.getDayCycle(720, 720).progress, 0);
});

test('weather changes on its configured segment and loops through known types', () => {
  assert.equal(environment.getWeather(0, 180).type, 'clear');
  assert.equal(environment.getWeather(180, 180).type, 'rain');
  assert.equal(environment.getWeather(360, 180).type, 'fog');
  assert.equal(environment.getWeather(720, 180).type, 'storm');
  assert.equal(environment.getWeather(900, 180).type, 'clear');
  assert.throws(() => environment.getWeather(0, 180, ['hail']), RangeError);
});

test('game integrates flight controls, environment cycles and screen-space effects', () => {
  assert.match(gameSource, /function updateFlight\(dt\)/);\n  assert.match(gameSource, /k==='f'.*MODES\.FLY/s);
  assert.match(gameSource, /function updateFlight\(dt\)/);
  assert.match(gameSource, /getDayCycle\(elapsedSeconds\)/);
  assert.match(gameSource, /getWeather\(elapsedSeconds,180,weatherSequence\)/);
  assert.match(gameSource, /drawWeatherOverlay\(weather\.type\)/);
  assert.match(gameSource, /player\.traversal\.mode===traversal\.MODES\.FLY/);
});



test('storm lightning is a brief pulse rather than a sustained half-second flash', () => {
  assert.match(gameSource, /const lightningPhase=elapsedSeconds%9\.5/);
  assert.match(gameSource, /weather==='storm'&&lightningPhase<0\.08/);
});

test('loads the environment module before game.js so the renderer can start', () => {
  const html = fs.readFileSync(require.resolve('../index.html'), 'utf8');
  const coreScript = html.indexOf('src="exploration-core.js"');
  const environmentScript = html.indexOf('src="environment.js"');
  const gameScript = html.indexOf('src="game.js"');
  assert.ok(coreScript >= 0 && environmentScript > coreScript && gameScript > environmentScript);
});

test('game canvas resizes from its actual layout box after viewport and orientation changes', () => {
  assert.match(gameSource, /gameRoot\.getBoundingClientRect\(\)/);
  assert.match(gameSource, /new ResizeObserver\(scheduleResize\)/);
  assert.match(gameSource, /addEventListener\('orientationchange'/);
  assert.match(gameSource, /visualViewport\.addEventListener\('resize'/);
  assert.match(gameSource, /ctx\.clearRect\(0,0,viewport\.width,viewport\.height\)/);
  assert.doesNotMatch(gameSource, /camera\.x-innerWidth\/2|camera\.y-innerHeight\/2/);
});

test('gliding is a distinct traversal mode and prevents swimming while airborne', () => {
  assert.equal(core.MODES.GLIDE, 'glide');
  assert.ok(gameSource.includes("mode!==traversal.MODES.FLY&&mode!==traversal.MODES.GLIDE"));
  assert.ok(gameSource.includes("if(player.traversal.mode!==traversal.MODES.WALK)return null"));
  assert.ok(gameSource.includes("endElevation:3"));
  assert.ok(gameSource.includes("gliding?0.8:1.8"));
  assert.ok(gameSource.includes("player.traversal.mode=traversal.MODES.GLIDE"));
  assert.match(gameSource, /const landingPlatform=traversal\.findLandingPlatform\(/);
  assert.match(gameSource, /message\('Atterrissage sur la plateforme\.'/);
  assert.ok(gameSource.includes("const airborne=player.traversal.mode===traversal.MODES.FLY||player.traversal.mode===traversal.MODES.GLIDE"));
  assert.ok(gameSource.includes("if(gliding&&player.traversal.elevation<=0.65"));
});

test('walking after climbing keeps the elevated platform height without treating it as flight', () => {
  assert.ok(gameSource.includes("player.traversal.elevation=route.endElevation??1;"));
  assert.ok(gameSource.includes("player.traversal.mode=traversal.MODES.WALK;"));
  assert.ok(gameSource.includes("const airborne=player.traversal.mode===traversal.MODES.FLY||player.traversal.mode===traversal.MODES.GLIDE;"));
  assert.ok(gameSource.includes("ctx.ellipse(x,shadowY,13*shadowScale,6*shadowScale,0,0,Math.PI*2)"));
  assert.ok(gameSource.includes("traversal.getShadowProjectionY(player.traversal.mode,elevation,playerY,groundY,8)"));
  assert.ok(gameSource.includes("playerY=traversal.getScreenY(groundY,elevation,player.traversal.verticalPixelsPerLevel)"));
});


test('keeps elevated walking inside a real upper platform and blocks its edges', () => {
  const platform = { x: 100, y: 100, width: 200, height: 120, elevation: 3 };
  assert.equal(core.isInsidePlatform(150, 150, platform, 10), true);
  assert.equal(core.isInsidePlatform(105, 150, platform, 10), false);
  assert.equal(core.isInsidePlatform(300, 150, platform, 10), false);
  assert.throws(() => core.isInsidePlatform(150, 150, { ...platform, width: 0 }), TypeError);
  assert.ok(gameSource.includes("const upperPlatforms=[{id:'Plateforme du promontoire',x:1130,y:350,width:260,height:140,elevation:3}]"));
  assert.ok(gameSource.includes("upperPlatforms.forEach(drawUpperPlatform)"));
  assert.ok(gameSource.includes("traversal.canWalkOnPlatform(x,y,player.traversal,upperPlatforms,player.r)"));
});


test('simulates climb exit, elevated platform walking, glide, water and obstacle height transitions', () => {
  const route = { axis: 'vertical', start: 690, end: 470, center: 1260, width: 38, entryTolerance: 20, startElevation: 0, endElevation: 3 };
  const platform = { x: 1130, y: 350, width: 260, height: 140, elevation: 3 };
  const pond = { x: 1260, y: 410, rx: 55, ry: 50 };
  const tree = { x: 1260, y: 410, r: 24, baseElevation: 0, height: 2 };
  const state = core.createTraversalState();

  assert.equal(core.findClimbEntry(1260, 690, 0, -1, [route]), route);
  state.mode = core.MODES.CLIMB;
  for (let y = 690; y >= 470; y -= 10) {
    assert.deepEqual(core.constrainClimbMovement(1280, y, route), { x: 1260, y });
    state.elevation = core.getClimbElevation(1260, y, route);
  }
  assert.equal(core.isPastClimbExit(1260, 470, route), true);
  state.elevation = route.endElevation;
  state.mode = core.MODES.WALK;
  assert.equal(state.elevation, 3);
  assert.equal(core.isInsidePlatform(1260, core.getScreenY(470, 3), platform, 10), true);
  assert.equal(core.isInsidePlatform(1260, core.getScreenY(600, 3), platform, 10), false);

  assert.equal(core.obstacleBlocksTraversal(state, tree), false);
  assert.equal(core.canLandAt(1260, 410, [tree], [pond], 10), false);
  assert.equal(core.canLandAt(1260, 470, [], [], 10), true);

  state.mode = core.MODES.GLIDE;
  for (let i = 0; i < 20; i++) state.elevation = core.getFlightElevation(state.elevation, 0, 0.2, 0.8);
  assert.equal(state.elevation, 0);
  assert.equal(core.obstacleBlocksTraversal(state, tree), true);
  assert.equal(core.findSwimEntry(1260, 470, 0, -1, [pond]), pond);
});


test('keeps dash acceleration and stamina drain available across every traversal mode', () => {
  const speedStart = gameSource.indexOf('let speed=');
  const speedEnd = gameSource.indexOf(';', speedStart);
  const baseSpeed = gameSource.slice(speedStart, speedEnd + 1);
  const dashStart = gameSource.indexOf('if(sprinting&&moving&&player.energy>0){');
  const dashEnd = gameSource.indexOf('}else player.energy', dashStart);
  const dashMovement = gameSource.slice(dashStart, dashEnd);
  assert.ok(speedStart >= 0 && dashStart >= 0 && dashEnd > dashStart);
  assert.ok(baseSpeed.includes('traversal.MODES.SWIM?105'));
  assert.ok(baseSpeed.includes('traversal.MODES.FLY||player.traversal.mode===traversal.MODES.GLIDE)?175:150'));
  assert.ok(dashMovement.includes('speed=dashTimer>0?285:220'));
  assert.ok(dashMovement.includes('dashTimer=Math.max(0,dashTimer-dt)'));
  assert.ok(dashMovement.includes('player.energy=Math.max(0,player.energy-38*dt)'));
  assert.ok(dashMovement.includes('if(player.energy===0){stopDash()'));

  const dashHandler = gameSource.match(/function dash\(\)\{([\s\S]*?)\n\}/)?.[1];
  const releaseHandler = gameSource.match(/function releaseStick\(\)\{([\s\S]*?)\n\}/)?.[1];
  const flightHandler = gameSource.match(/addEventListener\('keydown',e=>\{([\s\S]*?)\}\);/)?.[1];
  assert.ok(dashHandler && releaseHandler && flightHandler);
  assert.match(dashHandler, /sprinting=true/);
  assert.match(dashHandler, /dashTimer=\.22/);
  assert.match(releaseHandler, /input\.x=input\.y=0/);
  assert.match(releaseHandler, /stopDash\(\)/);
  assert.match(flightHandler, /k==='f'/);\n  assert.doesNotMatch(flightHandler, /stopDash\s*\(/);
  assert.match(gameSource, /else if\(sprinting\)stopDash\(\)/);
  assert.ok(gameSource.includes("dashBtn.addEventListener('pointerdown'"));
  assert.match(gameSource, /addEventListener\('lostpointercapture'/);
  assert.match(gameSource, /function releaseAllInput\(\)\{releaseStick\(\);for\(const key of Object\.keys\(keys\)\)keys\[key\]=false\}/);
  assert.match(gameSource, /window\.addEventListener\('blur',releaseAllInput\)/);
  assert.match(gameSource, /document\.addEventListener\('visibilitychange'/);
  assert.match(gameSource, /if\(document\.hidden\)releaseAllInput\(\)/);

  for (const mode of Object.values(core.MODES)) {
    const state = core.createTraversalState({ mode });
    assert.ok(Object.values(core.MODES).includes(state.mode));
  }
});

test('releases joystick and dash on every pointer termination path', () => {
  const release = gameSource.match(/function releaseStick\(\)\{([\s\S]*?)\n\}/)?.[1];
  assert.ok(release);
  assert.match(release, /joyPointer=null/);
  assert.match(release, /input\.x=input\.y=0/);
  assert.match(release, /stopDash\(\)/);
  assert.ok(gameSource.includes("zone.addEventListener('pointerup',e=>{if(e.pointerId===joyPointer)releaseStick()})"));
  assert.ok(gameSource.includes("zone.addEventListener('pointercancel',e=>{if(e.pointerId===joyPointer)releaseStick()})"));
  assert.ok(gameSource.includes("zone.addEventListener('lostpointercapture',e=>{if(e.pointerId===joyPointer)releaseStick()})"));
  assert.ok(gameSource.includes("zone.addEventListener('pointerdown'"));
  assert.ok(gameSource.includes("zone.addEventListener('pointermove'"));
});


test('pause menu releases movement, freezes simulation and supports resume', () => {
  assert.match(gameSource, /function togglePause\(force\)\{paused=typeof force==='boolean'\?force:!paused;if\(paused\)releaseAllInput\(\);pauseMenu\.hidden=!paused/);
  assert.ok(gameSource.includes("menuBtn.addEventListener('click',()=>togglePause())"));
  assert.ok(gameSource.includes("resumeBtn.addEventListener('click',()=>togglePause(false))"));
  assert.match(gameSource, /if\(k==='escape'&&!e\.repeat\)\{togglePause\(\);return\}/);
  assert.match(gameSource, /if\(!paused\)update\(dt\);render\(\)/);
  assert.match(htmlSource, /id="pause-menu" hidden[^>]*role="dialog"/);
  assert.match(htmlSource, /id="resume"/);
  assert.match(styleSource, /#pause-menu\[hidden\]\{display:none\}/);
});


test('pause dialog moves keyboard focus into the dialog and restores it on resume', () => {
  assert.match(gameSource, /if\(paused\)resumeBtn\.focus\(\);else\{last=performance\.now\(\);menuBtn\.focus\(\)\}/);
  assert.match(htmlSource, /id="pause-menu" hidden[^>]*aria-labelledby="pause-title"[^>]*aria-describedby="pause-description"[^>]*aria-modal="true"[^>]*role="dialog"/);
});


test('pause dialog traps Tab navigation between resume and fullscreen', () => {
  assert.ok(gameSource.includes("pauseMenu.addEventListener('keydown',e=>{if(e.key==='Tab'){e.preventDefault();if(document.activeElement===resumeBtn)fullscreenBtn.focus();else resumeBtn.focus()}})"));
});


test('platform collision separates ground, elevated walking, flight and landing levels', () => {
  const platform = { x: 100, y: 100, width: 200, height: 120, elevation: 3 };
  const platforms = [platform];
  const ground = core.createTraversalState();
  const elevated = core.createTraversalState({ elevation: 3 });
  const lowFlight = core.createTraversalState({ mode: core.MODES.FLY, elevation: 1 });
  const highFlight = core.createTraversalState({ mode: core.MODES.FLY, elevation: 3 });
  const glide = core.createTraversalState({ mode: core.MODES.GLIDE, elevation: 3.2 });
  let x = 80;
  let blockedAt = null;
  for (let step = 0; step < 20; step++) {
    const nextX = x + 2;
    if (!core.canWalkOnPlatform(nextX, 150, ground, platforms, 10)) {
      blockedAt = nextX;
      break;
    }
    x = nextX;
  }
  assert.equal(blockedAt, 92);
  assert.equal(core.canWalkOnPlatform(150, 246, elevated, platforms, 10), true);
  assert.equal(core.canWalkOnPlatform(150, 201, elevated, platforms, 10), false);
  assert.equal(core.canWalkOnPlatform(95, 246, elevated, platforms, 10), false);
  assert.equal(core.canWalkOnPlatform(150, 150, lowFlight, platforms, 10), false);
  assert.equal(core.canWalkOnPlatform(150, 150, highFlight, platforms, 10), true);
  assert.equal(core.findPlatformAt(150, 150, platforms, 10, 3), platform);
  assert.equal(core.findPlatformAt(95, 150, platforms, 10, 3), null);
  assert.equal(core.canWalkOnPlatform(150, 150, glide, platforms, 10), true);
  const climbing = core.createTraversalState({ mode: core.MODES.CLIMB, elevation: 2 });
  assert.equal(core.canWalkOnPlatform(150, 150, climbing, platforms, 10), true);
});

test('glide lands on an elevated platform only when descending through its surface inside its bounds', () => {
  const platform = { x: 100, y: 100, width: 200, height: 120, elevation: 3 };
  assert.equal(core.findLandingPlatform(150, 150, 3.2, 2.8, [platform], 10), platform);
  assert.equal(core.findLandingPlatform(95, 150, 3.2, 2.8, [platform], 10), null);
  assert.equal(core.findLandingPlatform(150, 150, 2.8, 2.4, [platform], 10), null);
  assert.equal(core.findLandingPlatform(150, 150, 3.2, 3.1, [platform], 10), null);
});

test('keeps the shadow on the current surface while climbing or walking on an elevated platform', () => {
  const climbPlayerY = core.getScreenY(500, 1.5);
  assert.equal(core.getShadowProjectionY(core.MODES.CLIMB, 1.5, climbPlayerY, 500), climbPlayerY + 8);
  assert.equal(core.getShadowProjectionY(core.MODES.WALK, 3, core.getScreenY(470, 3), 470), core.getScreenY(470, 3) + 8);
});

test('keeps flight and glide shadows projected onto the ground', () => {
  const playerY = core.getScreenY(500, 2);
  assert.equal(core.getShadowProjectionY(core.MODES.FLY, 2, playerY, 500), 508);
  assert.equal(core.getShadowProjectionY(core.MODES.GLIDE, 2, playerY, 500), 508);
});

test('blocks ground-level walking onto an elevated platform but allows climbing arrival and movement above', () => {
  const platform = { x: 100, y: 100, width: 200, height: 120, elevation: 3 };
  const platforms = [platform];
  const ground = core.createTraversalState();
  const elevated = core.createTraversalState({ elevation: 3 });
  const climbing = core.createTraversalState({ mode: core.MODES.CLIMB, elevation: 2 });
  assert.equal(core.canWalkOnPlatform(150, 150, ground, platforms, 10), false);
  assert.equal(core.canWalkOnPlatform(90, 150, ground, platforms, 10), true);
  assert.equal(core.canWalkOnPlatform(150, 246, elevated, platforms, 10), true);
  assert.equal(core.canWalkOnPlatform(90, 246, elevated, platforms, 10), false);
  assert.equal(core.canWalkOnPlatform(150, 150, climbing, platforms, 10), true);
});


test('uses the rendered elevated foot position for the actual promontory platform collision', () => {
  const platform = { x: 1130, y: 350, width: 260, height: 140, elevation: 3 };
  const route = { axis: 'vertical', start: 690, end: 470, center: 1260, width: 38, startElevation: 0, endElevation: 3 };
  const elevated = core.createTraversalState({ mode: core.MODES.WALK, elevation: 3 });
  const logicalYAtClimbExit = route.end;
  const renderedFootY = core.getScreenY(logicalYAtClimbExit, elevated.elevation, elevated.verticalPixelsPerLevel);
  assert.equal(renderedFootY, 374);
  assert.equal(core.isInsidePlatform(1260, renderedFootY, platform, 10), true);
  assert.equal(core.canWalkOnPlatform(1260, logicalYAtClimbExit, elevated, [platform], 10), true);
  // Moving beyond the visible upper edge must be blocked at the same pixel boundary.
  assert.equal(core.canWalkOnPlatform(1260, 435, elevated, [platform], 10), false);
  // Moving beyond the visible right edge must also be blocked.
  assert.equal(core.canWalkOnPlatform(1395, logicalYAtClimbExit, elevated, [platform], 10), false);
});

test('uses the projected flight position for platform obstruction and glide landing', () => {
  const platform = { x: 1130, y: 350, width: 260, height: 140, elevation: 3 };
  const lowFlight = core.createTraversalState({ mode: core.MODES.FLY, elevation: 2 });
  const highFlight = core.createTraversalState({ mode: core.MODES.FLY, elevation: 3 });
  const logicalY = 470;
  assert.equal(core.canWalkOnPlatform(1260, logicalY, lowFlight, [platform], 10), false);
  assert.equal(core.canWalkOnPlatform(1260, logicalY, highFlight, [platform], 10), true);
  assert.equal(core.findLandingPlatform(1260, core.getScreenY(logicalY, 3.2), 3.2, 2.8, [platform], 10), platform);
  assert.match(gameSource, /player\.x,traversal\.getScreenY\(player\.y,previousElevation,player\.traversal\.verticalPixelsPerLevel\),previousElevation,nextElevation,upperPlatforms,player\.r/);
});
