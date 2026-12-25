(() => {
'use strict';
const canvas = document.getElementById('game');
const ctx = canvas.getContext('2d', { alpha: false });
const W = 480, H = 270;
const world = { w: 1800, h: 1260 };
const message = document.getElementById('message');
const stick = document.getElementById('stick');
const leftZone = document.getElementById('left-zone');
const knob = document.getElementById('stick-knob');
const dashButton = document.getElementById('dash');
const actionButton = document.getElementById('action');
const STAMINA_MAX = 60;
const WALK_SPEED = 104, RUN_SPEED = 154, DASH_SPEED = 190;
const DASH_DURATION = 0.10, STAMINA_DRAIN = 42, STAMINA_REGEN = 30;
const player = { x: 900, y: 630, r: 7, dirX: 0, dirY: 1, stamina: STAMINA_MAX, walkTime: 0 };
const camera = { x: player.x - W / 2, y: player.y - H / 2 };
let joy = { x: 0, y: 0 }, keys = Object.create(null);
let sprintActive = false, dashTimer = 0, stickPointer = null, joyOrigin = { x: 0, y: 0 };
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const ponds = [
  { x: 330, y: 300, rx: 125, ry: 72 }, { x: 1260, y: 280, rx: 155, ry: 88 },
  { x: 530, y: 950, rx: 145, ry: 82 }, { x: 1450, y: 900, rx: 120, ry: 75 }
];
const trees = [[160,170],[260,540],[460,180],[720,240],[1080,170],[1510,170],[1660,420],[150,760],[360,1110],[820,1040],[1050,690],[1320,610],[1600,1120],[900,440],[650,720],[1190,1080],[1720,760],[80,430],[1420,430],[470,480]]
  .map(([x,y],i)=>({kind:'tree',x,y,r:19+(i%3)*2,id:'ARBRE-'+String(i+1).padStart(2,'0')}));
const rocks = [[210,360],[570,390],[820,150],[960,340],[1140,480],[1530,590],[250,900],[700,850],[980,940],[1220,790],[1600,980],[420,680]]
  .map(([x,y],i)=>({kind:'rock',x,y,r:10+(i%3)*2,id:'ROCHER-'+String(i+1).padStart(2,'0')}));
const props = [...trees,...rocks,...ponds.map((o,i)=>({...o,kind:'water',id:'EAU-'+String(i+1).padStart(2,'0')}))];
function setMessage(text){ message.textContent = text; }
function placeStick(x,y){
  const b=leftZone.getBoundingClientRect();
  const px=clamp(x-b.left,48,b.width-48), py=clamp(y-b.top,48,b.height-48);
  stick.style.left=px+'px'; stick.style.top=py+'px';
  joyOrigin={x:b.left+px,y:b.top+py}; stick.classList.add('visible');
}
function setStick(e){
  let dx=e.clientX-joyOrigin.x, dy=e.clientY-joyOrigin.y;
  const max=32, len=Math.hypot(dx,dy)||1;
  if(len>max){dx=dx/len*max;dy=dy/len*max;}
  joy.x=dx/max; joy.y=dy/max; knob.style.transform=`translate(${dx}px,${dy}px)`;
}
function stopSprint(){
  sprintActive=false; dashTimer=0; dashButton.classList.remove('pressed');
}
function resetStick(){
  stickPointer=null; joy.x=joy.y=0; knob.style.transform='translate(0,0)';
  stick.classList.remove('visible'); stopSprint();
}
leftZone.addEventListener('pointerdown',e=>{
  if(stickPointer!==null)return;
  e.preventDefault(); stickPointer=e.pointerId; leftZone.setPointerCapture(e.pointerId);
  placeStick(e.clientX,e.clientY); setStick(e);
});
leftZone.addEventListener('pointermove',e=>{if(e.pointerId===stickPointer)setStick(e);});
leftZone.addEventListener('pointerup',e=>{if(e.pointerId===stickPointer)resetStick();});
leftZone.addEventListener('pointercancel',e=>{if(e.pointerId===stickPointer)resetStick();});
function activateSprint(){
  if(player.stamina<=0){setMessage('Énergie vide : attends qu’elle se recharge.');return;}
  sprintActive=true; dashTimer=DASH_DURATION; dashButton.classList.add('pressed');
  setMessage('Course activée. Relâche le joystick pour revenir à la marche.');
}
dashButton.addEventListener('pointerdown',e=>{e.preventDefault();activateSprint();});
dashButton.addEventListener('pointerup',e=>e.preventDefault());
dashButton.addEventListener('pointercancel',stopSprint);
function circleRectHit(cx,cy,r,x,y,w,h){
  const px=clamp(cx,x,x+w),py=clamp(cy,y,y+h);
  return (cx-px)**2+(cy-py)**2<r*r;
}
function blocked(x,y){
  const r=player.r;
  if(x-r<0||y-r<0||x+r>world.w||y+r>world.h)return true;
  for(const t of trees) if(circleRectHit(x,y,r,t.x-5,t.y+8,10,12))return true;
  for(const o of rocks) if(circleRectHit(x,y,r,o.x-o.r*.85,o.y-o.r*.55,o.r*1.7,o.r*1.1))return true;
  for(const p of ponds){const nx=(x-p.x)/(p.rx-r),ny=(y-p.y)/(p.ry-r);if(nx*nx+ny*ny<1)return true;}
  return false;
}
function interact(){
  let nearest=null,best=54;
  for(const o of props){
    const d=o.kind==='water'?Math.max(0,Math.hypot((player.x-o.x)/o.rx,(player.y-o.y)/o.ry)-.75)*60:Math.hypot(player.x-o.x,player.y-o.y);
    if(d<best){best=d;nearest=o;}
  }
  if(!nearest){setMessage('Aucun élément interactif à proximité.');return;}
  if(nearest.kind==='tree')setMessage(nearest.id+' : arbre. Le tronc bloque le passage.');
  else if(nearest.kind==='rock')setMessage(nearest.id+' : rocher solide, passage bloqué.');
  else setMessage(nearest.id+' : plan d’eau infranchissable.');
}
actionButton.addEventListener('pointerdown',e=>{e.preventDefault();interact();});
window.addEventListener('keydown',e=>{
  const k=e.key.toLowerCase();
  if(['arrowup','arrowdown','arrowleft','arrowright',' ','w','a','s','d'].includes(k))e.preventDefault();
  keys[k]=true;
  if((k==='e'||k===' ')&&!e.repeat)interact();
  if(k==='shift'&&!e.repeat)activateSprint();
});
window.addEventListener('keyup',e=>{keys[e.key.toLowerCase()]=false;if(e.key.toLowerCase()==='shift')stopSprint();});
function drawGround(){
  ctx.fillStyle='#83aa61';ctx.fillRect(0,0,world.w,world.h);
  for(let y=24;y<world.h;y+=48)for(let x=24;x<world.w;x+=48){
    const n=(x*13+y*7)%17;ctx.fillStyle=n<5?'#789e56':n<9?'#8bb36a':'#82a65d';ctx.fillRect(x,y,2,2);
    if(n===3){ctx.fillStyle='#b3bd70';ctx.fillRect(x+7,y+4,2,2);}
  }
  ctx.strokeStyle='#45683d';ctx.lineWidth=8;ctx.strokeRect(4,4,world.w-8,world.h-8);
}
function drawPond(p){
  ctx.fillStyle='#557d4b';ctx.beginPath();ctx.ellipse(p.x,p.y+5,p.rx+8,p.ry+8,0,0,Math.PI*2);ctx.fill();
  ctx.fillStyle='#6d9b9c';ctx.beginPath();ctx.ellipse(p.x,p.y,p.rx,p.ry,0,0,Math.PI*2);ctx.fill();
  ctx.fillStyle='#83b3b0';ctx.beginPath();ctx.ellipse(p.x-p.rx*.18,p.y-p.ry*.2,p.rx*.55,p.ry*.32,-.12,0,Math.PI*2);ctx.fill();
  ctx.strokeStyle='#c0d3a0';ctx.lineWidth=3;ctx.beginPath();ctx.ellipse(p.x,p.y,p.rx-3,p.ry-3,0,0,Math.PI*2);ctx.stroke();
}
function drawTree(t){
  ctx.fillStyle='#594b32';ctx.fillRect(t.x-5,t.y+4,10,17);
  ctx.fillStyle='#315b35';ctx.beginPath();ctx.arc(t.x+2,t.y+1,t.r,0,Math.PI*2);ctx.fill();
  ctx.fillStyle='#477b40';ctx.beginPath();ctx.arc(t.x-7,t.y-5,t.r*.72,0,Math.PI*2);ctx.fill();
  ctx.fillStyle='#65924a';ctx.beginPath();ctx.arc(t.x+8,t.y-8,t.r*.55,0,Math.PI*2);ctx.fill();
  ctx.fillStyle='#294b30';ctx.fillRect(t.x-5,t.y+17,10,3);
}
function drawRock(o){
  ctx.fillStyle='#59645d';ctx.beginPath();ctx.moveTo(o.x-o.r,o.y+o.r*.35);ctx.lineTo(o.x-o.r*.62,o.y-o.r*.62);ctx.lineTo(o.x+o.r*.18,o.y-o.r);ctx.lineTo(o.x+o.r,o.y-o.r*.2);ctx.lineTo(o.x+o.r*.72,o.y+o.r*.65);ctx.lineTo(o.x-o.r*.6,o.y+o.r*.75);ctx.closePath();ctx.fill();
  ctx.fillStyle='#879087';ctx.beginPath();ctx.moveTo(o.x-o.r*.62,o.y-o.r*.62);ctx.lineTo(o.x+o.r*.18,o.y-o.r);ctx.lineTo(o.x+o.r*.25,o.y+o.r*.08);ctx.lineTo(o.x-o.r*.35,o.y+o.r*.18);ctx.closePath();ctx.fill();
}
function drawPlayer(){
  const x=player.x,y=player.y;
  ctx.fillStyle='#24372a66';ctx.beginPath();ctx.ellipse(x,y+7,10,5,0,0,Math.PI*2);ctx.fill();
  ctx.fillStyle='#2d3d8b';ctx.fillRect(x-6,y-9,12,15);
  ctx.fillStyle='#e2c89a';ctx.fillRect(x-4,y-14,8,6);
  ctx.fillStyle='#f7f1d9';ctx.fillRect(x+(player.dirX<-.2?-4:1),y-12,2,2);
  ctx.fillStyle='#18251b';ctx.fillRect(x-7,y-10,14,2);
  if(sprintActive){
    const pct=clamp(player.stamina/STAMINA_MAX,0,1);
    ctx.lineWidth=3;ctx.strokeStyle='#263b2b';ctx.beginPath();ctx.arc(x+18,y-10,8,-Math.PI/2,Math.PI*1.5);ctx.stroke();
    ctx.strokeStyle='#58d46b';ctx.lineWidth=3;ctx.beginPath();ctx.arc(x+18,y-10,8,-Math.PI/2,-Math.PI/2+Math.PI*2*pct);ctx.stroke();
  }
}
function update(dt){
  let dx=joy.x+(keys.arrowright||keys.d?1:0)-(keys.arrowleft||keys.a?1:0);
  let dy=joy.y+(keys.arrowdown||keys.s?1:0)-(keys.arrowup||keys.w?1:0);
  const len=Math.hypot(dx,dy);if(len>1){dx/=len;dy/=len;}
  const moving=Math.hypot(dx,dy)>.12;
  if(moving){player.dirX=dx;player.dirY=dy;player.walkTime+=dt;}else if(sprintActive)stopSprint();
  let speed=WALK_SPEED;
  if(sprintActive&&moving&&player.stamina>0){
    speed=dashTimer>0?DASH_SPEED:RUN_SPEED;
    dashTimer=Math.max(0,dashTimer-dt);
    player.stamina=Math.max(0,player.stamina-STAMINA_DRAIN*dt);
    if(player.stamina<=0){stopSprint();setMessage('Énergie épuisée : retour à la marche.');}
  }else{
    player.stamina=Math.min(STAMINA_MAX,player.stamina+STAMINA_REGEN*dt);
  }
  const mx=dx*speed*dt,my=dy*speed*dt;
  if(moving){if(!blocked(player.x+mx,player.y))player.x+=mx;if(!blocked(player.x,player.y+my))player.y+=my;}
  const tx=clamp(player.x-W/2,0,world.w-W),ty=clamp(player.y-H/2,0,world.h-H);
  camera.x+=(tx-camera.x)*Math.min(1,dt*8);camera.y+=(ty-camera.y)*Math.min(1,dt*8);
}
function render(){
  ctx.clearRect(0,0,W,H);ctx.save();ctx.translate(-Math.round(camera.x),-Math.round(camera.y));
  drawGround();ponds.forEach(drawPond);
  const objects=[...trees.map(o=>({y:o.y+18,draw:()=>drawTree(o)})),...rocks.map(o=>({y:o.y+o.r,draw:()=>drawRock(o)})),{y:player.y+8,draw:drawPlayer}];
  objects.sort((a,b)=>a.y-b.y).forEach(o=>o.draw());
  ctx.restore();
}
let last=performance.now();
function frame(now){
  const dt=Math.min((now-last)/1000,.033);last=now;update(dt);render();requestAnimationFrame(frame);
}
requestAnimationFrame(frame);
})();