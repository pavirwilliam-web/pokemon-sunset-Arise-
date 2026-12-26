'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const http = require('node:http');
const path = require('node:path');
const { after, afterEach, before, beforeEach, test } = require('node:test');
const { chromium } = require('playwright');

const webRoot = path.resolve(__dirname, '..');
let server;
let browser;
let baseUrl;
let page;

const mimeTypes = {
  '.css': 'text/css',
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.json': 'application/json',
  '.png': 'image/png',
  '.webmanifest': 'application/manifest+json'
};

before(async () => {
  server = http.createServer((request, response) => {
    const pathname = decodeURIComponent(new URL(request.url, 'http://127.0.0.1').pathname);
    const filePath = path.resolve(webRoot, pathname.replace(/^\/+/, '') || 'index.html');
    if (filePath !== webRoot && !filePath.startsWith(webRoot + path.sep)) {
      response.writeHead(403).end('Forbidden');
      return;
    }
    fs.readFile(filePath, (error, content) => {
      if (error) {
        response.writeHead(404).end('Not found');
        return;
      }
      response.writeHead(200, { 'content-type': mimeTypes[path.extname(filePath)] || 'application/octet-stream' });
      response.end(content);
    });
  });
  await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
  baseUrl = `http://127.0.0.1:${server.address().port}`;
  browser = await chromium.launch({ headless: true });
});

after(async () => {
  if (browser) await browser.close();
  if (server) await new Promise(resolve => server.close(resolve));
});

beforeEach(async () => {
  page = await browser.newPage({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
  await page.goto(`${baseUrl}/?e2e=1`);
  await page.waitForFunction(() => Boolean(window.__PROJET_X_E2E__));
});

afterEach(async () => {
  if (page) await page.close();
});


test('landscape touch controls use equal-sized ABXY buttons and a separate contextual action', async () => {
  await page.setViewportSize({ width: 844, height: 390 });
  const bounds = await page.evaluate(() => {
    const rect = id => {
      const { x, y, width, height } = document.querySelector(id).getBoundingClientRect();
      return { x, y, width, height, cx: x + width / 2, cy: y + height / 2 };
    };
    return {
      y: rect('#attack-right'), x: rect('#attack-left'), b: rect('#dash'), a: rect('#action'),
      context: rect('#context-action'), menu: rect('#menu'), hud: rect('#readouts')
    };
  });
  for (const control of [bounds.y, bounds.x, bounds.b, bounds.a, bounds.menu]) {
    assert.equal(control.width, bounds.a.width, 'all touch controls must share the same width');
    assert.equal(control.height, bounds.a.height, 'all touch controls must share the same height');
  }
  assert.ok(bounds.y.cy < bounds.x.cy, 'Y must be above X');
  assert.ok(bounds.a.cy > bounds.x.cy, 'A must be below X');
  assert.ok(bounds.x.cx < bounds.b.cx, 'X must be left of B');
  assert.ok(Math.abs(bounds.y.cx - (bounds.x.cx + bounds.b.cx) / 2) < 2);
  assert.ok(bounds.menu.y >= bounds.hud.y + bounds.hud.height, 'menu must sit below the HUD');
  assert.equal(await page.locator('#context-action').isHidden(), true, 'context action starts hidden');
  assert.equal(await page.locator('#attack-right').innerText(), 'Y');
  assert.equal(await page.locator('#attack-left').innerText(), 'X');
  assert.equal(await page.locator('#dash').innerText(), 'B');
  assert.equal(await page.locator('#action').innerText(), 'A');
  assert.equal(await page.locator('#flight').count(), 0, 'the permanent VOL button must be removed');
  assert.equal(await page.locator('#fullscreen').count(), 1);
});

test('renders the game canvas and French environment HUD', async () => {
  await page.locator('#world').waitFor({ state: 'visible' });
  assert.match(await page.locator('#environment').innerText(), /jour|nuit|matin|soir/);
  assert.equal(await page.locator('#pause-menu').isHidden(), true);
});


test('daylight and weather HUD follow the configured environment cycle', async () => {
  await page.evaluate(() => window.__PROJET_X_E2E__.setElapsedSeconds(0));
  assert.match(await page.locator('#environment').innerText(), /Dégagé/);
  await page.evaluate(() => window.__PROJET_X_E2E__.setElapsedSeconds(180));
  assert.match(await page.locator('#environment').innerText(), /Pluie/);
  await page.evaluate(() => window.__PROJET_X_E2E__.setElapsedSeconds(360));
  assert.match(await page.locator('#environment').innerText(), /Brouillard/);
  await page.evaluate(() => window.__PROJET_X_E2E__.setElapsedSeconds(720));
  assert.match(await page.locator('#environment').innerText(), /nuit|soir/i);
});

test('keyboard movement changes the player position', async () => {
  const before = await page.evaluate(() => window.__PROJET_X_E2E__.snapshot());
  await page.evaluate(() => window.dispatchEvent(new KeyboardEvent('keydown', {
    key: 'ArrowRight',
    bubbles: true,
    cancelable: true
  })));
  await page.evaluate(() => window.__PROJET_X_E2E__.step(0.18));
  await page.evaluate(() => window.dispatchEvent(new KeyboardEvent('keyup', {
    key: 'ArrowRight',
    bubbles: true
  })));
  const after = await page.evaluate(() => window.__PROJET_X_E2E__.snapshot());
  assert.ok(after.x > before.x, `expected x to increase from ${before.x}, got ${after.x}`);
});
test('pause freezes simulation and resume restores it', async () => {
  await page.locator('#menu').click();
  await page.getByRole('dialog', { name: 'Pause' }).waitFor({ state: 'visible' });
  assert.equal(await page.locator('#resume').evaluate(element => element === document.activeElement), true);
  const before = await page.evaluate(() => window.__PROJET_X_E2E__.snapshot());
  await page.evaluate(() => window.__PROJET_X_E2E__.step(1));
  const during = await page.evaluate(() => window.__PROJET_X_E2E__.snapshot());
  assert.equal(during.elapsedSeconds, before.elapsedSeconds);
  await page.keyboard.press('Tab');
  assert.equal(await page.locator('#fullscreen').evaluate(element => element === document.activeElement), true);
  await page.keyboard.press('Shift+Tab');
  assert.equal(await page.locator('#resume').evaluate(element => element === document.activeElement), true);
  await page.locator('#resume').click();
  await page.evaluate(() => window.__PROJET_X_E2E__.step(0.5));
  const resumed = await page.evaluate(() => window.__PROJET_X_E2E__.snapshot());
  assert.ok(resumed.elapsedSeconds > during.elapsedSeconds);
});

test('contextual action must be pressed to start passage, climbing and swimming', async () => {
  await page.evaluate(() => {
    const e2e = window.__PROJET_X_E2E__;
    e2e.setPosition(1440, 950);
    e2e.setInput(1, 0);
    e2e.step(0.04);
  });
  assert.equal((await page.evaluate(() => window.__PROJET_X_E2E__.snapshot())).mode, 'walk');
  assert.equal(await page.locator('#context-action').innerText(), 'PASSER');
  await page.locator('#context-action').click();
  assert.equal((await page.evaluate(() => window.__PROJET_X_E2E__.snapshot())).mode, 'narrow');

  await page.evaluate(() => {
    const e2e = window.__PROJET_X_E2E__;
    e2e.setInput(0, 0);
    e2e.setPosition(1260, 690);
    e2e.setInput(0, -1);
    e2e.step(0.04);
  });
  assert.equal((await page.evaluate(() => window.__PROJET_X_E2E__.snapshot())).mode, 'walk');
  assert.equal(await page.locator('#context-action').innerText(), 'GRIMPER');
  await page.locator('#context-action').click();
  assert.equal((await page.evaluate(() => window.__PROJET_X_E2E__.snapshot())).mode, 'climb');
  await page.evaluate(() => {
    const e2e = window.__PROJET_X_E2E__;
    e2e.setInput(0, -1);
    for (let i = 0; i < 60; i += 1) {
      e2e.step(0.04);
      if (e2e.snapshot().mode === 'walk') break;
    }
    e2e.setInput(0, 0);
  });
  const topState = await page.evaluate(() => window.__PROJET_X_E2E__.snapshot());
  assert.equal(topState.mode, 'walk', 'climbing should finish on the platform');
  assert.ok(topState.elevation >= 2.9, 'the player should remain at platform height');
  assert.equal(topState.y, 470, 'the player should snap to the visible upper endpoint of the climb route');
  assert.equal(topState.playerScreenY, 374, 'the elevated player projection should line up with the projected route endpoint');
  await page.evaluate(() => {
    const e2e = window.__PROJET_X_E2E__;
    e2e.setInput(0, 1);
    e2e.step(0.04);
  });
  assert.equal(await page.locator('#context-action').innerText(), 'DESCENDRE',
    'the same climb route must offer a reverse action from the platform');
  await page.locator('#context-action').click();
  assert.equal((await page.evaluate(() => window.__PROJET_X_E2E__.snapshot())).mode, 'climb');
  await page.evaluate(() => {
    const e2e = window.__PROJET_X_E2E__;
    e2e.setInput(0, 1);
    for (let i = 0; i < 60; i += 1) {
      e2e.step(0.04);
      if (e2e.snapshot().mode === 'walk') break;
    }
    e2e.setInput(0, 0);
  });
  const bottomState = await page.evaluate(() => window.__PROJET_X_E2E__.snapshot());
  assert.equal(bottomState.mode, 'walk', 'descending should return to normal ground movement');
  assert.ok(bottomState.elevation <= 0.05, 'descending should return to ground level');
  assert.equal(bottomState.y, 690, 'descending should snap to the visible lower endpoint of the climb route');

  await page.evaluate(() => {
    const e2e = window.__PROJET_X_E2E__;
    e2e.setInput(0, 0);
    e2e.setPosition(270, 390);
    e2e.setInput(1, 0);
    e2e.step(0.04);
  });
  assert.equal((await page.evaluate(() => window.__PROJET_X_E2E__.snapshot())).mode, 'walk');
  assert.equal(await page.locator('#context-action').innerText(), 'NAGER');
  const contextualSize = await page.locator('#context-action').evaluate(element => ({ width: element.getBoundingClientRect().width, height: element.getBoundingClientRect().height }));
  const mainSize = await page.locator('#action').evaluate(element => ({ width: element.getBoundingClientRect().width, height: element.getBoundingClientRect().height }));
  assert.deepEqual(contextualSize, mainSize, 'contextual button must match the other touch controls');
  await page.locator('#context-action').click();
  assert.equal((await page.evaluate(() => window.__PROJET_X_E2E__.snapshot())).mode, 'swim');
});

test('narrow passage can be traversed completely in both directions without extending collision beyond its visible ends', async () => {
  await page.evaluate(() => {
    const e2e = window.__PROJET_X_E2E__;
    e2e.setPosition(1440, 950);
    e2e.setInput(1, 0);
    e2e.step(0.04);
  });
  assert.equal(await page.locator('#context-action').innerText(), 'PASSER');
  await page.locator('#context-action').click();
  await page.evaluate(() => { window.__PROJET_X_E2E__.setInput(1, 0); window.__PROJET_X_E2E__.step(2.8); });
  let state = await page.evaluate(() => window.__PROJET_X_E2E__.snapshot());
  assert.equal(state.mode, 'walk', 'the player should leave narrow mode immediately after clearing the visible end cap');
  assert.ok(state.x > 1775, `expected to clear the passage end, got x=${state.x}`);

  await page.evaluate(() => {
    const e2e = window.__PROJET_X_E2E__;
    e2e.setPosition(1780, 950);
    e2e.setInput(-1, 0);
    e2e.step(0.04);
  });
  assert.equal(await page.locator('#context-action').innerText(), 'PASSER', 'the passage must also be enterable from the opposite end');
  await page.locator('#context-action').click();
  await page.evaluate(() => { window.__PROJET_X_E2E__.setInput(-1, 0); window.__PROJET_X_E2E__.step(2.8); });
  state = await page.evaluate(() => window.__PROJET_X_E2E__.snapshot());
  assert.equal(state.mode, 'walk', 'reverse traversal should also exit narrow mode');
  assert.ok(state.x < 1450, `expected to clear the passage start, got x=${state.x}`);
});

test('flight control and dash button affect traversal and stamina', async () => {
  await page.evaluate(() => window.__PROJET_X_E2E__.setPosition(1000, 1000));
  await page.keyboard.press('f');
  assert.equal((await page.evaluate(() => window.__PROJET_X_E2E__.snapshot())).mode, 'fly');
  await page.evaluate(() => window.__PROJET_X_E2E__.step(1));
  await page.keyboard.press('f');
  assert.equal((await page.evaluate(() => window.__PROJET_X_E2E__.snapshot())).mode, 'glide');

  await page.evaluate(() => {
    const e2e = window.__PROJET_X_E2E__;
    e2e.setPosition(1100, 750);
    e2e.setInput(1, 0);
  });
  await page.locator('#dash').dispatchEvent('pointerdown', { pointerId: 1, pointerType: 'touch', isPrimary: true });
  await page.evaluate(() => window.__PROJET_X_E2E__.step(0.2));
  const state = await page.evaluate(() => window.__PROJET_X_E2E__.snapshot());
  assert.ok(state.energy < 100, `expected stamina to drain, got ${state.energy}`);
  assert.ok(state.x > 1100, `expected dash movement, got x=${state.x}`);
});

test('flight lifts the player above a ground-projected shadow and glide closes the height gap', async () => {
  await page.evaluate(() => window.__PROJET_X_E2E__.setPosition(1000, 1000));
  const grounded = await page.evaluate(() => window.__PROJET_X_E2E__.snapshot());
  assert.equal(grounded.playerScreenY, grounded.shadowScreenY - 8);

  await page.keyboard.press('f');
  await page.evaluate(() => window.__PROJET_X_E2E__.step(0.6));
  const airborne = await page.evaluate(() => window.__PROJET_X_E2E__.snapshot());
  assert.ok(airborne.elevation > 0);
  assert.ok(airborne.playerScreenY < airborne.shadowScreenY - 8,
    'the airborne sprite must be visibly above its ground shadow');
  assert.equal(airborne.y, grounded.y, 'takeoff must not fake height by changing world Y');

  await page.keyboard.press('f');
  await page.evaluate(() => window.__PROJET_X_E2E__.step(0.5));
  const gliding = await page.evaluate(() => window.__PROJET_X_E2E__.snapshot());
  assert.ok(gliding.elevation < airborne.elevation, 'glide must descend on the elevation axis');
  assert.ok(gliding.playerScreenY > airborne.playerScreenY, 'the sprite must move down toward the ground projection');
  assert.ok(gliding.playerScreenY < gliding.shadowScreenY - 8, 'the sprite must remain above its shadow while gliding');
  assert.equal(gliding.y, airborne.y, 'glide height must not be simulated by changing world Y');
});
