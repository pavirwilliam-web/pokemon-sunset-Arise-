(() => {
'use strict';
const canvas=document.getElementById('game');
const ctx=canvas.getContext('2d',{alpha:false});
ctx.imageSmoothingEnabled=false;
const W=480,H=270;
const world={w:1800,h:1260};
const message=document.getElementById('message');
const stick=document.getElementById('stick');
const knob=document.getElementById('stick-knob');
const dashButton=document.getElementById('dash');
const actionButton=document.getElementById('action');
const player={x:900,y:630,r:7,dirX:0,dirY:1,stamina:100,walkTime:0};
const camera={x:player.x-W/2,y:player.y-H/2};
let joy={x:0,y:0},keys={},dashHeld=false,exhausted=false,dashTimer=0,last=performance.now();
let stickPointer=null;
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const ponds=[
 {x:330,y:300,rx:125,ry:72},{x:1260,y:280,rx:155,ry:88},
 {x:530,y:950,rx:145,ry:82},{x:1450,y:900,rx:120,ry:75}
];
const trees=[
 [160,170],[260,540],[460,180],[720,240],[1080,170],[1510,170],[1660,420],
 [150,760],[360,1110],[820,1040],[1050,690],[1320,610],[1600,1120],[900,440],
 [650,720],[1190,1080],[1720,760],[80,430],[1420,430],[470,480]
].map(([x,y],i)=>({kind:'tree',x,y,r:19+(i%3)*2}));
const rocks=[
 [210,360],[570,390],[820,150],[960,340],[1140,480],[1530,590],
 [250,900],[700,850],[980,940],[1220,790],[1600,980],[420,680]
].map(([x,y],i)=>({kind:'rock',x,y,r:10+(i%3)*2}));
const props=[
 ...trees.map((o,i)=>({...o,id:'ARBRE-'+String(i+1).padStart(2,'0')})),
 ...rocks.map((o,i)=>({...o,id:'ROCHER-'+String(i+1).padStart(2,'0')})),
 ...ponds.map((o,i)=>({...o,kind:'water',id:'EAU-'+String(i+1).padStart(2,'0')}))
];
function setMessage(t){message.textContent=t;}
function setStick(e){
 const r=stick.getBoundingClientRect(),cx=r.left+r.width/2,cy=r.top+r.height/2;
 let dx=e.clientX-cx,dy=e.clientY-cy;const max=32,len=Math.hypot(dx,dy)||1;
 if(len>max){dx=dx/len*max;dy=dy/len*max;}
 joy.x=dx/max;joy.y=dy/max;knob.style.transform=`translate(${dx}px,${dy}px)`;
}
function resetStick(){stickPointer=null;joy.x=joy.y=0;knob.style.transform='translate(0,0)';}
stick.addEventListener('pointerdown',e=>{stickPointer=e.pointerId;stick.setPointerCapture(e.pointerId);setStick(e);});
stick.addEventListener('pointermove',e=>{if(e.pointerId===stickPointer)setStick(e);});
stick.addEventListener('pointerup',resetStick);stick.addEventListener('pointercancel',resetStick);
function setDash(value){
 dashHeld=value;
 dashButton.classList.toggle('pressed',value);
 if(!value){exhausted=false;dashTimer=0;}
 else if(player.stamina>0&&!exhausted)dashTimer=.22;
}
dashButton.addEventListener('pointerdown',e=>{e.preventDefault();dashButton.setPointerCapture(e.pointerId);setDash(true);});
dashButton.addEventListener('pointerup',()=>setDash(false));
dashButton.addEventListener('pointercancel',()=>setDash(false));
dashButton.addEventListener('lostpointercapture',()=>setDash(false));
window.addEventListener('keydown',e=>{
 const k=e.key.toLowerCase();keys[k]=true;
 if(['arrowup','arrowdown','arrowleft','arrowright',' '].includes(k))e.preventDefault();
 if(k==='shift'&&!dashHeld)setDash(true);
 if(k==='e'||k===' ')interact();
});
window.addEventListener('keyup',e=>{const k=e.key.toLowerCase();keys[k]=false;if(k==='shift')setDash(false);});
window.addEventListener('blur',()=>{keys={};setDash(false);resetStick();});
actionButton.addEventListener('pointerdown',e=>{e.preventDefault();interact();});
function circleRectHit(cx,cy,r,x,y,w,h){
 const px=clamp(cx,x,x+w),py=clamp(cy,y,y+h);
 return (cx-px)**2+(cy-py)**2<r*r;
}
function blocked(x,y){
 const r=player.r;
 if(x-r<0||y-r<0||x+r>world.w||y+r>world.h)return true;
 for(const t of trees){
  // Collision sur le tronc uniquement : le feuillage reste traversable.
  if(circleRectHit(x,y,r,t.x-5,t.y+8,10,12))return true;
 }
 for(const o of rocks){
  if(circleRectHit(x,y,r,o.x-o.r*.85,o.y-o.r*.55,o.r*1.7,o.r*1.1))return true;
 }
 for(const p of ponds){
  const nx=(x-p.x)/(p.rx-r),ny=(y-p.y)/(p.ry-r);
  if(nx*nx+ny*ny<1)return true;
 }
 return false;
}
function interact(){
 let nearest=null,best=54;
 for(const o of props){
  let d;
  if(o.kind==='water')d=Math.max(0,Math.hypot((player.x-o.x)/o.rx,(player.y-o.y)/o.ry)-.75)*60;
  else d=Math.hypot(player.x-o.x,player.y-o.y);
  if(d<best){best=d;nearest=o;}
 }
 if(!nearest){setMessage('Aucun élément interactif à proximité.');return;}
 if(nearest.kind==='tree')setMessage(nearest.id+' : arbre géométrique. Collision au niveau du tronc.');
 else if(nearest.kind==='rock')setMessage(nearest.id+' : rocher solide, passage bloqué.');
 else setMessage(nearest.id+' : plan d’eau. Traversée bloquée.');
}
function drawGround(){
 ctx.fillStyle='#83aa61';ctx.fillRect(0,0,world.w,world.h);
 for(let y=24;y<world.h;y+=48)for(let x=24;x<world.w;x+=48){
  const n=((x*13+y*7)%17);
  ctx.fillStyle=n<5?'#789e56':n<9?'#8bb36a':'#82a65d';
  ctx.fillRect(x,y,2,2);
  if(n===3){ctx.fillStyle='#b3bd70';ctx.fillRect(x+7,y+4,2,2);}
 }
 // Bordure de zone simple et lisible.
 ctx.strokeStyle='#45683d';ctx.lineWidth=8;ctx.strokeRect(4,4,world.w-8,world.h-8);
}
function drawPond(p,i){
 ctx.fillStyle='#557d4b';ctx.beginPath();ctx.ellipse(p.x,p.y+5,p.rx+8,p.ry+8,0,0,Math.PI*2);ctx.fill();
 ctx.fillStyle='#6d9b9c';ctx.beginPath();ctx.ellipse(p.x,p.y,p.rx,p.ry,0,0,Math.PI*2);ctx.fill();
 ctx.fillStyle='#83b3b0';ctx.beginPath();ctx.ellipse(p.x-p.rx*.18,p.y-p.ry*.2,p.rx*.55,p.ry*.32,-.12,0,Math.PI*2);ctx.fill();
 ctx.strokeStyle='#c0d3a0';ctx.lineWidth=3;ctx.beginPath();ctx.ellipse(p.x,p.y,p.rx-3,p.ry-3,0,0,Math.PI*2);ctx.stroke();
}
function drawTree(t,i){
 // Forme volontairement géométrique, sans image externe.
 ctx.fillStyle='#594b32';ctx.fillRect(t.x-5,t.y+4,10,17);
 ctx.fillStyle='#315b35';ctx.beginPath();ctx.arc(t.x+2,t.y+1,t.r,0,Math.PI*2);ctx.fill();
 ctx.fillStyle='#477b40';ctx.beginPath();ctx.arc(t.x-7,t.y-5,t.r*.72,0,Math.PI*2);ctx.fill();
 ctx.fillStyle='#65924a';ctx.beginPath();ctx.arc(t.x+8,t.y-8,t.r*.55,0,Math.PI*2);ctx.fill();
 ctx.fillStyle='#294b30';ctx.fillRect(t.x-5,t.y+17,10,3);
}
function drawRock(o){
 ctx.fillStyle='#59645d';ctx.beginPath();
 ctx.moveTo(o.x-o.r,o.y+o.r*.35);ctx.lineTo(o.x-o.r*.62,o.y-o.r*.62);
 ctx.lineTo(o.x+o.r*.18,o.y-o.r);ctx.lineTo(o.x+o.r,o.y-o.r*.2);
 ctx.lineTo(o.x+o.r*.72,o.y+o.r*.65);ctx.lineTo(o.x-o.r*.6,o.y+o.r*.75);ctx.closePath();ctx.fill();
 ctx.fillStyle='#879087';ctx.beginPath();ctx.moveTo(o.x-o.r*.62,o.y-o.r*.62);ctx.lineTo(o.x+o.r*.18,o.y-o.r);ctx.lineTo(o.x+o.r*.25,o.y+o.r*.08);ctx.lineTo(o.x-o.r*.35,o.y+o.r*.18);ctx.closePath();ctx.fill();
}
function drawPlayer(){
 const x=player.x,y=player.y;
 ctx.fillStyle='#24372a66';ctx.beginPath();ctx.ellipse(x,y+7,10,5,0,0,Math.PI*2);ctx.fill();
 ctx.fillStyle='#2d3d8b';ctx.fillRect(x-6,y-9,12,15);
 ctx.fillStyle='#e2c89a';ctx.fillRect(x-4,y-14,8,6);
 ctx.fillStyle='#f7f1d9';ctx.fillRect(x+(player.dirX<-.2?-4:1),y-12,2,2);
 ctx.fillStyle='#18251b';ctx.fillRect(x-7,y-10,14,2);
 // Jauge circulaire d'énergie verte, attachée au joueur.
 const pct=clamp(player.stamina/100,0,1);
 ctx.lineWidth=3;ctx.strokeStyle='#263b2b';ctx.beginPath();ctx.arc(x+18,y-10,8,-Math.PI/2,Math.PI*1.5);ctx.stroke();
 ctx.strokeStyle='#58d46b';ctx.lineWidth=3;ctx.beginPath();ctx.arc(x+18,y-10,8,-Math.PI/2,-Math.PI/2+Math.PI*2*pct);ctx.stroke();
}
function draw(){
 ctx.save();ctx.translate(-Math.round(camera.x),-Math.round(camera.y));
 drawGround();for(let i=0;i<ponds.length;i++)drawPond(ponds[i],i);
 const list=[...trees.map(o=>({y:o.y+20,fn:()=>drawTree(o)})),...rocks.map(o=>({y:o.y+o.r,fn:()=>drawRock(o)})),{y:player.y+8,fn:drawPlayer}];
 list.sort((a,b)=>a.y-b.y);for(const item of list)item.fn();
 ctx.restore();
}
function update(dt){
 let dx=joy.x+(keys.arrowright||keys.d?1:0)-(keys.arrowleft||keys.a?1:0);
 let dy=joy.y+(keys.arrowdown||keys.s?1:0)-(keys.arrowup||keys.w?1:0);
 const len=Math.hypot(dx,dy);if(len>1){dx/=len;dy/=len;}
 const moving=Math.hypot(dx,dy)>.12;
 if(moving){player.dirX=dx;player.dirY=dy;player.walkTime+=dt;}
 let speed=104;
 if(dashHeld&&!exhausted&&player.stamina>0&&moving){
  if(dashTimer>0){speed=430;dashTimer=Math.max(0,dashTimer-dt);}
  else speed=224;
  const before=player.stamina;
  player.stamina=Math.max(0,player.stamina-34*dt);
  if(before>0&&player.stamina<=0){exhausted=true;setMessage('Énergie épuisée : retour automatique à la marche.');}
 }
 if(!dashHeld&&!exhausted)player.stamina=Math.min(100,player.stamina+24*dt);
 if(exhausted&&!dashHeld)player.stamina=Math.min(100,player.stamina+24*dt);
 const mx=dx*speed*dt,my=dy*speed*dt;
 if(moving){
  // Résolution par axe : permet de glisser le long des obstacles sans traverser.
  if(!blocked(player.x+mx,player.y))player.x+=mx;
  if(!blocked(player.x,player.y+my))player.y+=my;
 }
 const targetX=clamp(player.x-W/2,0,world.w-W),targetY=clamp(player.y-H/2,0,world.h-H);
 camera.x+=(targetX-camera.x)*Math.min(1,dt*8);
 camera.y+=(targetY-camera.y)*Math.min(1,dt*8);
}
function loop(now){
 const dt=Math.min((now-last)/1000,.04);last=now;
 update(dt);draw();requestAnimationFrame(loop);
}
requestAnimationFrame(loop);
})();