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
  // Keyboard controls are verified in a desktop browser context, separately
  // from the touch-emulated context used by the rest of this mobile suite.
  const desktopPage = await browser.newPage({ viewport: { width: 1280, height: 800 } });
  try {
    await desktopPage.goto(`${baseUrl}/?e2e=1`);
    await desktopPage.waitForFunction(() => Boolean(window.__PROJET_X_E2E__));
    await desktopPage.bringToFront();
    const before = await desktopPage.evaluate(() => window.__PROJET_X_E2E__.snapshot());
    await desktopPage.keyboard.down('ArrowRight');
    await desktopPage.waitForTimeout(180);
    await desktopPage.keyboard.up('ArrowRight');
    const after = await desktopPage.evaluate(() => window.__PROJET_X_E2E__.snapshot());
    assert.ok(after.x > before.x, `expected x to increase from ${before.x}, got ${after.x}`);
  } finally {
    await desktopPage.close();
  }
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
  assert.equal(await page.locator('#resume').evaluate(element => element === document.activeElement), true);
  await page.locator('#resume').click();
  await page.evaluate(() => window.__PROJET_X_E2E__.step(0.5));
  const resumed = await page.evaluate(() => window.__PROJET_X_E2E__.snapshot());
  assert.ok(resumed.elapsedSeconds > during.elapsedSeconds);
});

test('enters narrow passage, climbing route and swimming mode', async () => {
  await page.evaluate(() => {
    const e2e = window.__PROJET_X_E2E__;
    e2e.setPosition(1440, 950);
    e2e.setInput(1, 0);
    e2e.step(0.04);
  });
  assert.equal((await page.evaluate(() => window.__PROJET_X_E2E__.snapshot())).mode, 'narrow');

  await page.evaluate(() => {
    const e2e = window.__PROJET_X_E2E__;
    e2e.setInput(0, 0);
    e2e.setPosition(1260, 690);
    e2e.setInput(0, -1);
    e2e.step(0.04);
  });
  assert.equal((await page.evaluate(() => window.__PROJET_X_E2E__.snapshot())).mode, 'climb');

  await page.evaluate(() => {
    const e2e = window.__PROJET_X_E2E__;
    e2e.setInput(0, 0);
    e2e.setPosition(420, 390);
    e2e.setInput(1, 0);
    e2e.step(0.04);
  });
  assert.equal((await page.evaluate(() => window.__PROJET_X_E2E__.snapshot())).mode, 'swim');
});

test('flight control and dash button affect traversal and stamina', async () => {
  await page.evaluate(() => window.__PROJET_X_E2E__.setPosition(1000, 1000));
  await page.locator('#flight').click();
  assert.equal((await page.evaluate(() => window.__PROJET_X_E2E__.snapshot())).mode, 'fly');
  await page.evaluate(() => window.__PROJET_X_E2E__.step(1));
  await page.locator('#flight').click();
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

  await page.locator('#flight').click();
  await page.evaluate(() => window.__PROJET_X_E2E__.step(0.6));
  const airborne = await page.evaluate(() => window.__PROJET_X_E2E__.snapshot());
  assert.ok(airborne.elevation > 0);
  assert.ok(airborne.playerScreenY < airborne.shadowScreenY - 8,
    'the airborne sprite must be visibly above its ground shadow');
  assert.equal(airborne.y, grounded.y, 'takeoff must not fake height by changing world Y');

  await page.locator('#flight').click();
  await page.evaluate(() => window.__PROJET_X_E2E__.step(0.5));
  const gliding = await page.evaluate(() => window.__PROJET_X_E2E__.snapshot());
  assert.ok(gliding.elevation < airborne.elevation, 'glide must descend on the elevation axis');
  assert.ok(gliding.playerScreenY > airborne.playerScreenY, 'the sprite must move down toward the ground projection');
  assert.ok(gliding.playerScreenY < gliding.shadowScreenY - 8, 'the sprite must remain above its shadow while gliding');
  assert.equal(gliding.y, airborne.y, 'glide height must not be simulated by changing world Y');
});
