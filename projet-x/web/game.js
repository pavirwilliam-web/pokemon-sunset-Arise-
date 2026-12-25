(() => {
const canvas=document.getElementById('game'),ctx=canvas.getContext('2d');
ctx.imageSmoothingEnabled=false;
const W=480,H=270,world={w:900,h:640};
const sprite=new Image(),atlas=new Image();
sprite.src='assets/ninja_blue.png';atlas.src='assets/nature_atlas.png';
let ready=false,atlasReady=false;
sprite.onload=()=>ready=true;atlas.onload=()=>atlasReady=true;
const player={x:450,y:330,speed:112,dir:0,walkTime:0,moving:false};
const obstacles=[
 {kind:'tree',x:210,y:190,w:48,h:48,src:[0,64,48,48]},
 {kind:'tree',x:345,y:135,w:48,h:48,src:[48,64,48,48]},
 {kind:'tree',x:600,y:210,w:48,h:48,src:[0,64,48,48]},
 {kind:'tree',x:720,y:360,w:48,h:48,src:[48,64,48,48]},
 {kind:'tree',x:145,y:450,w:48,h:48,src:[0,64,48,48]},
 {kind:'rock',x:310,y:315,w:20,h:16,src:[64,48,16,16]},
 {kind:'rock',x:530,y:260,w:20,h:16,src:[80,48,16,16]},
 {kind:'rock',x:670,y:500,w:20,h:16,src:[64,48,16,16]},
 {kind:'rock',x:400,y:500,w:20,h:16,src:[80,48,16,16]}
];
const message=document.getElementById('message');
let joy={x:0,y:0},keys={};
const stick=document.getElementById('stick'),knob=document.getElementById('stick-knob');
let stickPointer=null;
function setMessage(t){message.textContent=t;}
function setStick(e){const r=stick.getBoundingClientRect(),cx=r.left+r.width/2,cy=r.top+r.height/2;let dx=e.clientX-cx,dy=e.clientY-cy;const max=34,len=Math.hypot(dx,dy)||1;if(len>max){dx=dx/len*max;dy=dy/len*max;}joy.x=dx/max;joy.y=dy/max;knob.style.transform=`translate(${dx}px,${dy}px)`;}
stick.addEventListener('pointerdown',e=>{stickPointer=e.pointerId;stick.setPointerCapture(e.pointerId);setStick(e);});
stick.addEventListener('pointermove',e=>{if(e.pointerId===stickPointer)setStick(e);});
function resetStick(){stickPointer=null;joy.x=joy.y=0;knob.style.transform='translate(0,0)';}
stick.addEventListener('pointerup',resetStick);stick.addEventListener('pointercancel',resetStick);
window.addEventListener('keydown',e=>{keys[e.key.toLowerCase()]=true;if(['ArrowUp','ArrowDown','ArrowLeft','ArrowRight',' '].includes(e.key))e.preventDefault();if(e.key.toLowerCase()==='e')interact();});
window.addEventListener('keyup',e=>keys[e.key.toLowerCase()]=false);
document.getElementById('action').addEventListener('pointerdown',e=>{e.preventDefault();interact();});
function interact(){
 let near=null,best=58;
 for(const o of obstacles){const d=Math.hypot(player.x-o.x,player.y-o.y);if(d<best){best=d;near=o;}}
 if(!near){setMessage('Rien à proximité. Continue ton exploration !');return;}
 setMessage(near.kind==='tree'?'Un grand arbre se dresse devant toi.':'Un rocher bloque le passage.');
}
// Les arbres sont dessinés en entier, mais seule la base du tronc bloque le joueur.
// Le feuillage reste traversable : on peut passer derrière et devant l'arbre.
function blocked(x,y){
 const px1=x-6,px2=x+6,py1=y-3,py2=y+3;
 for(const o of obstacles){
  let ox1,ox2,oy1,oy2;
  if(o.kind==='tree'){
   ox1=o.x-6;ox2=o.x+6;oy1=o.y-10;oy2=o.y+1;
  }else{
   ox1=o.x-o.w/2+2;ox2=o.x+o.w/2-2;oy1=o.y-7;oy2=o.y+1;
  }
  if(px1<ox2&&px2>ox1&&py1<oy2&&py2>oy1)return true;
 }
 return false;
}
function drawGround(camX,camY){
 ctx.fillStyle='#79a951';ctx.fillRect(0,0,W,H);
 for(let y=0;y<world.h;y+=16)for(let x=0;x<world.w;x+=16){
  const n=(x*17+y*31)%19;
  if(n<5){ctx.fillStyle=n%2?'#6f9f49':'#82b458';ctx.fillRect(Math.round(x-camX),Math.round(y-camY),2,2);}
  if(n===8){ctx.fillStyle='#94bd63';ctx.fillRect(Math.round(x-camX+7),Math.round(y-camY+4),1,2);}
 }
 // small patches of flowers and darker grass
 for(let i=0;i<48;i++){const x=(i*137+31)%world.w-camX,y=(i*83+19)%world.h-camY;ctx.fillStyle=i%3?'#9cbd62':'#e8d17a';ctx.fillRect(Math.round(x),Math.round(y),2,2);}
}
function drawObject(o,camX,camY){
 const x=Math.round(o.x-o.w/2-camX),y=Math.round(o.y-o.h-camY);
 if(atlasReady){ctx.drawImage(atlas,o.src[0],o.src[1],o.src[2],o.src[3],x,y-o.h,o.w,o.h);}
 else {ctx.fillStyle=o.kind==='tree'?'#356b37':'#777b70';ctx.fillRect(x,y-o.h,o.w,o.h);}
}
function drawPlayer(camX,camY){
 const x=Math.round(player.x-camX-16),y=Math.round(player.y-camY-28);
 if(ready){
  const frame=player.moving?Math.floor(player.walkTime*9)%4:0;
  const col=player.dir;const row=player.moving?Math.floor(player.walkTime*6)%4:0;
  ctx.drawImage(sprite,col*16,row*16,16,16,x,y,32,32);
 }else{ctx.fillStyle='#243b68';ctx.fillRect(x+8,y+8,16,20);}
}
function draw(){
 const camX=Math.max(0,Math.min(world.w-W,player.x-W/2)),camY=Math.max(0,Math.min(world.h-H,player.y-H/2));
 drawGround(camX,camY);
 // Objects are sorted by their foot position so the player can pass behind/in front.
 const things=obstacles.map(o=>({y:o.y,draw:()=>drawObject(o,camX,camY)}));
 things.push({y:player.y,draw:()=>drawPlayer(camX,camY)});
 things.sort((a,b)=>a.y-b.y);for(const t of things)t.draw();
 // soft map-edge shade
 const g=ctx.createLinearGradient(0,0,0,H);g.addColorStop(0,'#15271944');g.addColorStop(.18,'#15271900');g.addColorStop(.82,'#15271900');g.addColorStop(1,'#15271944');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);
}
let last=performance.now();
function loop(now){const dt=Math.min((now-last)/1000,.04);last=now;
 let dx=joy.x+(keys.arrowright||keys.d?1:0)-(keys.arrowleft||keys.a?1:0),dy=joy.y+(keys.arrowdown||keys.s?1:0)-(keys.arrowup||keys.w?1:0);
 const len=Math.hypot(dx,dy);if(len>1){dx/=len;dy/=len;}
 player.moving=Math.hypot(dx,dy)>.12;
 if(player.moving){
  player.walkTime+=dt;
  if(Math.abs(dx)>Math.abs(dy))player.dir=dx<0?2:3;else player.dir=dy<0?1:0;
  const nx=Math.max(18,Math.min(world.w-18,player.x+dx*player.speed*dt)),ny=Math.max(18,Math.min(world.h-18,player.y+dy*player.speed*dt));
  if(!blocked(nx,player.y))player.x=nx;if(!blocked(player.x,ny))player.y=ny;
 }
 draw();requestAnimationFrame(loop);
}
requestAnimationFrame(loop);
})();