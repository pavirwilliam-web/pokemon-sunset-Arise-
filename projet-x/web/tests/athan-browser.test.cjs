'use strict';
const http = require('node:http');
const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require('playwright');
const root = path.resolve(__dirname, '..');
const mime = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.png':'image/png' };
const server = http.createServer((req, res) => {
  const pathname = decodeURIComponent(new URL(req.url, 'http://127.0.0.1').pathname);
  const file = path.resolve(root, '.' + pathname);
  if (!file.startsWith(root + path.sep) && file !== root) { res.writeHead(403); return res.end(); }
  fs.readFile(file, (err, data) => {
    if (err) { res.writeHead(404); return res.end('Not found'); }
    res.writeHead(200, { 'Content-Type': mime[path.extname(file)] || 'application/octet-stream' });
    res.end(data);
  });
});
(async () => {
  await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
  const browser = await chromium.launch({ headless: true });
  try {
    const page = await browser.newPage({ viewport: { width: 900, height: 650 } });
    await page.addInitScript(() => {
      window.__athanDraws = [];
      const original = CanvasRenderingContext2D.prototype.drawImage;
      CanvasRenderingContext2D.prototype.drawImage = function(image, ...args) {
        if (image && image.src && image.src.includes('/assets/athan/')) window.__athanDraws.push({src:image.src,sx:args[0],sy:args[1],sw:args[2],sh:args[3]});
        return original.call(this, image, ...args);
      };
    });
    await page.goto('http://127.0.0.1:' + server.address().port + '/index.html');
    await page.waitForTimeout(300);
    const loaded = await page.evaluate(async () => Promise.all(['assets/athan/athan-walk.png','assets/athan/athan-run.png'].map(url => new Promise(resolve => {
      const img=new Image(); img.onload=()=>resolve({url,width:img.naturalWidth,height:img.naturalHeight}); img.onerror=()=>resolve({url,error:true}); img.src=url;
    }))));
    if (loaded.some(x=>x.error||x.width!==256||x.height!==192)) throw new Error('Chargement/dimensions spritesheets: '+JSON.stringify(loaded));
    for (const d of [{key:'s',row:0,name:'bas'},{key:'a',row:1,name:'gauche'},{key:'w',row:3,name:'haut'},{key:'d',row:2,name:'droite'}]) {
      await page.keyboard.down(d.key); await page.waitForTimeout(180); await page.keyboard.up(d.key);
      const row=await page.evaluate(()=>{const x=window.__athanDraws.filter(v=>v.src.includes('athan-walk.png')).at(-1);return x?x.sy/48:null;});
      if(row!==d.row) throw new Error('Direction '+d.name+': ligne attendue '+d.row+', obtenue '+row);
    }
    await page.keyboard.down('d'); await page.keyboard.down('Shift'); await page.waitForTimeout(220); await page.keyboard.up('Shift'); await page.keyboard.up('d');
    const run=await page.evaluate(()=>window.__athanDraws.some(x=>x.src.includes('athan-run.png')));
    if(!run) throw new Error('La feuille de course n’a jamais été dessinée.');
    console.log('PASS: sprites marche/course chargés (256x192).');
    console.log('PASS: orientations bas/gauche/haut/droite.');
    console.log('PASS: feuille de course dessinée dans Chromium.');
  } finally { await browser.close(); server.close(); }
})().catch(e=>{console.error(e);process.exitCode=1;server.close();});
