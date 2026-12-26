(() => {
'use strict';
const canvas=document.querySelector('#world'),ctx=canvas.getContext('2d');
const traversal=window.ExplorationCore;
if(!traversal)throw new Error('ExplorationCore must load before game.js.');
const status=document.querySelector('#status'),zone=document.querySelector('#touch-left');
const stick=document.querySelector('#joystick'),knob=document.querySelector('#knob');
const dashBtn=document.querySelector('#dash'),actionBtn=document.querySelector('#action'),attackLeftBtn=document.querySelector('#attack-left'),attackRightBtn=document.querySelector('#attack-right'),contextBtn=document.querySelector('#context-action'),menuBtn=document.querySelector('#menu'),pauseMenu=document.querySelector('#pause-menu'),resumeBtn=document.querySelector('#resume'),fullscreenBtn=document.querySelector('#fullscreen'),environmentLabel=document.querySelector('#environment');
const world={w:2200,h:1500},player={x:1100,y:750,r:10,dx:0,dy:1,energy:100,frame:0,animTime:0,moving:false,traversal:traversal.createTraversalState()};
const camera={x:0,y:0},input={x:0,y:0},keys={};
const narrowPassages=[{id:'Faille étroite',axis:'horizontal',start:1450,end:1770,center:950,width:34,edgePadding:9,endCap:5,entryTolerance:16,normalRadius:10,narrowRadius:4}];
const climbRoutes=[{id:'Escalade du promontoire',axis:'vertical',start:690,end:470,center:1260,width:38,edgePadding:10,entryTolerance:12,entryAlignmentPadding:5,startElevation:0,endElevation:3}];
const upperPlatforms=[{id:'Plateforme du promontoire',x:1130,y:350,width:260,height:140,elevation:3}];
const walkSprite=new Image(),runSprite=new Image();walkSprite.src='assets/athan/athan-walk.png';runSprite.src='assets/athan/athan-run.png';
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const ponds=[{x:420,y:390,rx:150,ry:90},{x:1700,y:330,rx:180,ry:100},{x:600,y:1190,rx:175,ry:95},{x:1740,y:1120,rx:145,ry:90}];
const trees=[[170,190],[320,690],[600,180],[820,390],[1200,170],[1510,210],[2000,240],[2050,650],[230,1110],[940,1260],[1300,990],[1580,760],[1950,1320],[1040,580],[700,850],[80,520],[1810,520],[420,900],[1450,460],[1120,1080],[330,300],[1890,900]].map(([x,y],i)=>({x,y,r:24,id:'Arbre '+(i+1)}));
const rocks=[[240,450],[700,500],[990,250],[1120,440],[1430,550],[1900,700],[280,950],[800,1030],[1050,900],[1360,850],[1850,1050],[520,720],[1550,1280]].map(([x,y],i)=>({x,y,r:13+(i%3)*4,id:'Rocher '+(i+1)}));
let joyPointer=null,joyCenter={x:0,y:0},dashTimer=0,sprinting=false,paused=false,last=performance.now(),elapsedSeconds=0;
const weatherSequence=['clear','rain','fog','snow','storm'];
const weatherParticles=Array.from({length:90},(_,i)=>({x:(i*137.5)%1200,y:(i*83.7)%900,seed:i}));
const gameRoot=document.querySelector('#game');
let viewport={width:1,height:1,dpr:1};
function resize(){
  const rect=gameRoot.getBoundingClientRect();
  const width=Math.max(1,rect.width||document.documentElement.clientWidth||window.innerWidth||1);
  const height=Math.max(1,rect.height||document.documentElement.clientHeight||window.innerHeight||1);
  const dpr=Math.min(window.devicePixelRatio||1,2);
  const pixelWidth=Math.max(1,Math.round(width*dpr));
  const pixelHeight=Math.max(1,Math.round(height*dpr));
  if(canvas.width!==pixelWidth)canvas.width=pixelWidth;
  if(canvas.height!==pixelHeight)canvas.height=pixelHeight;
  ctx.setTransform(dpr,0,0,dpr,0,0);
  viewport={width,height,dpr};
}
function scheduleResize(){requestAnimationFrame(resize)}
if('ResizeObserver' in window){const gameResizeObserver=new ResizeObserver(scheduleResize);gameResizeObserver.observe(gameRoot)}
window.addEventListener('resize',scheduleResize,{passive:true});
window.addEventListener('orientationchange',()=>{scheduleResize();setTimeout(scheduleResize,120);setTimeout(scheduleResize,350)},{passive:true});
window.addEventListener('pageshow',scheduleResize,{passive:true});
if(window.visualViewport)window.visualViewport.addEventListener('resize',scheduleResize,{passive:true});
resize();
function message(t){status.textContent=t}
function stopDash(){sprinting=false;dashTimer=0;dashBtn.classList.remove('active')}
function placeStick(x,y){const r=zone.getBoundingClientRect();const px=clamp(x-r.left,55,r.width-55),py=clamp(y-r.top,55,r.height-55);stick.style.left=px+'px';stick.style.top=py+'px';stick.classList.add('visible');joyCenter={x:r.left+px,y:r.top+py}}
function moveStick(e){let x=e.clientX-joyCenter.x,y=e.clientY-joyCenter.y;const n=Math.hypot(x,y)||1;if(n>34){x=x/n*34;y=y/n*34}input.x=x/34;input.y=y/34;knob.style.transform='translate('+x+'px,'+y+'px)'}
function releaseStick(){joyPointer=null;input.x=input.y=0;knob.style.transform='translate(0,0)';stick.classList.remove('visible');stopDash()}
function releaseAllInput(){releaseStick();for(const key of Object.keys(keys))keys[key]=false}
function togglePause(force){paused=typeof force==='boolean'?force:!paused;if(paused)releaseAllInput();pauseMenu.hidden=!paused;menuBtn.setAttribute('aria-label',paused?'Fermer le menu pause':'Mettre le jeu en pause');if(paused)resumeBtn.focus();else{last=performance.now();menuBtn.focus()}}
menuBtn.addEventListener('click',()=>togglePause());resumeBtn.addEventListener('click',()=>togglePause(false));
function syncFullscreenButton(){
  const active=Boolean(document.fullscreenElement);
  fullscreenBtn.textContent=active?'QUITTER LE PLEIN ÉCRAN':'PLEIN ÉCRAN';
  fullscreenBtn.setAttribute('aria-pressed',String(active));
}
async function toggleFullscreen(){
  if(document.fullscreenElement){
    try{await document.exitFullscreen()}catch{message('Impossible de quitter le plein écran depuis ce navigateur.')}
    return;
  }
  if(typeof gameRoot.requestFullscreen==='function'){
    try{
      await gameRoot.requestFullscreen({navigationUI:'hide'});
      if(screen.orientation&&typeof screen.orientation.lock==='function'){
        try{await screen.orientation.lock('landscape')}catch{}
      }
    }catch{message('Le plein écran n’a pas pu être activé. Essaie depuis le navigateur principal.')}
    return;
  }
  const standalone=window.matchMedia('(display-mode: standalone)').matches||window.matchMedia('(display-mode: fullscreen)').matches||navigator.standalone===true;
  message(standalone?'Projet X est déjà lancé en mode application.':'Sur iPhone : ouvre Partager dans Safari puis Ajouter à l’écran d’accueil pour jouer sans les barres du navigateur.');
}
fullscreenBtn.addEventListener('click',toggleFullscreen);
document.addEventListener('fullscreenchange',syncFullscreenButton);
syncFullscreenButton();
pauseMenu.addEventListener('keydown',e=>{if(e.key==='Tab'){e.preventDefault();if(document.activeElement===resumeBtn)fullscreenBtn.focus();else resumeBtn.focus()}});
zone.addEventListener('pointerdown',e=>{if(joyPointer!==null)return;e.preventDefault();joyPointer=e.pointerId;zone.setPointerCapture(e.pointerId);placeStick(e.clientX,e.clientY);moveStick(e)});
zone.addEventListener('pointermove',e=>{if(e.pointerId===joyPointer)moveStick(e)});
zone.addEventListener('pointerup',e=>{if(e.pointerId===joyPointer)releaseStick()});
zone.addEventListener('pointercancel',e=>{if(e.pointerId===joyPointer)releaseStick()});
zone.addEventListener('lostpointercapture',e=>{if(e.pointerId===joyPointer)releaseStick()});
window.addEventListener('blur',releaseAllInput);
document.addEventListener('visibilitychange',()=>{if(document.hidden)releaseAllInput()});
function dash(){if(player.energy<=1){message('Énergie épuisée : laisse-la se recharger.');return}sprinting=true;dashTimer=.22;dashBtn.classList.add('active');message('Dash ! Maintiens le déplacement pour continuer à courir.')}
dashBtn.addEventListener('pointerdown',e=>{e.preventDefault();dash()});
function getContextAction(){
  if(player.traversal.mode!==traversal.MODES.WALK)return null;
  const elevation=player.traversal.elevation;
  if(elevation>0.05){
    for(const route of climbRoutes){
      const topElevation=route.endElevation??1;
      if(Math.abs(elevation-topElevation)>0.25)continue;
      const reverseRoute={...route,start:route.end,end:route.start,startElevation:topElevation,endElevation:route.startElevation??0};
      const climb=traversal.findClimbEntry(player.x,player.y,player.dx,player.dy,[reverseRoute]);
      if(climb)return {type:'climb',label:'DESCENDRE',target:climb};
    }
    return null;
  }
  const water=traversal.findSwimEntry(player.x,player.y,player.dx,player.dy,ponds,28);
  if(water)return {type:'swim',label:'NAGER',target:water};
  const climb=traversal.findClimbEntry(player.x,player.y,player.dx,player.dy,climbRoutes);
  if(climb)return {type:'climb',label:'GRIMPER',target:climb};
  const passage=traversal.findNarrowPassageEntry(player.x,player.y,player.dx,player.dy,narrowPassages);
  if(passage)return {type:'passage',label:'PASSER',target:passage};
  return null;
}
function syncContextAction(){
  const available=getContextAction();
  contextBtn.hidden=!available;
  if(available){contextBtn.textContent=available.label;contextBtn.setAttribute('aria-label',available.label);}
  return available;
}
function activateContextAction(){
  const available=getContextAction();
  if(!available){message('Aucune traversée disponible à proximité.');syncContextAction();return;}
  if(available.type==='swim'){
    player.x+=player.dx*14;player.y+=player.dy*14;
    player.traversal.mode=traversal.MODES.SWIM;
    message('Nage activée. Tu peux maintenant avancer dans l’eau.');
  }else if(available.type==='climb'){
    player.traversal.mode=traversal.MODES.CLIMB;
    player.traversal.activeClimb=available.target;
    if(available.target.axis==='vertical')player.x=available.target.center;else player.y=available.target.center;
    player.traversal.elevation=available.target.startElevation??0;
    message((available.label==='DESCENDRE'?'Descente':'Escalade')+' activée.');
  }else if(available.type==='passage'){
    player.traversal.mode=traversal.MODES.NARROW;
    player.traversal.activePassage=available.target;
    if(available.target.axis==='horizontal')player.y=available.target.center;else player.x=available.target.center;
    player.traversal.narrowRadius=available.target.narrowRadius;
    message('Passage étroit activé.');
  }
  syncContextAction();
}
contextBtn.addEventListener('pointerdown',e=>{e.preventDefault();activateContextAction()});

function action(){let best=null,dist=68;const all=[...trees,...rocks,...ponds.map((p,i)=>({...p,id:'Plan d’eau '+(i+1),water:true}))];for(const o of all){const d=o.water?Math.max(0,Math.hypot((player.x-o.x)/o.rx,(player.y-o.y)/o.ry)-.72)*75:Math.hypot(player.x-o.x,player.y-o.y);if(d<dist){dist=d;best=o}}message(best?best.id+(best.water?' : l’eau bloque le passage.':' : obstacle solide.'):'Rien à proximité pour interagir.')}
actionBtn.addEventListener('pointerdown',e=>{e.preventDefault();action()});
function attack(hand){message('Attaque de la main '+hand+' : commande prête, système de combat à intégrer séparément.')}
attackLeftBtn.addEventListener('pointerdown',e=>{e.preventDefault();attack('gauche')});
attackRightBtn.addEventListener('pointerdown',e=>{e.preventDefault();attack('droite')});
addEventListener('keydown',e=>{const k=e.key.toLowerCase();if(k==='escape'&&!e.repeat){togglePause();return}if(paused)return;keys[k]=true;if(['arrowup','arrowdown','arrowleft','arrowright',' '].includes(k))e.preventDefault();if((k==='e'||k===' ')&&!e.repeat)action();if(k==='shift'&&!e.repeat)dash();if(k==='f'&&!e.repeat){player.traversal.mode===traversal.MODES.FLY?(player.traversal.mode=traversal.MODES.GLIDE,player.traversal.flightTarget=0):player.traversal.mode===traversal.MODES.WALK?(player.traversal.mode=traversal.MODES.FLY,player.traversal.flightTarget=3):null;message('Commande de vol clavier activée.')}});
addEventListener('keyup',e=>{keys[e.key.toLowerCase()]=false;if(e.key.toLowerCase()==='shift')stopDash()});
function blocked(x,y,ignoreWater=false){
  const r=traversal.getEffectiveCollisionRadius(player.traversal,player.r);
  if(x<r||y<r||x>world.w-r||y>world.h-r)return true;
  if(player.traversal.mode===traversal.MODES.WALK){
    for(const route of climbRoutes){
      if(route.axis==='vertical'&&Math.abs(x-route.center)<=route.width/2+(route.edgePadding??10)){
        if(route.end<route.start&&player.y>=route.start&&y<route.start)return true;
        if(route.end>route.start&&player.y<=route.start&&y>route.start)return true;
      }else if(route.axis==='horizontal'&&Math.abs(y-route.center)<=route.width/2+(route.edgePadding??10)){
        if(route.end<route.start&&player.x>=route.start&&x<route.start)return true;
        if(route.end>route.start&&player.x<=route.start&&x>route.start)return true;
      }
    }
    for(const passage of narrowPassages){
      if(passage.axis==='horizontal'&&Math.abs(y-passage.center)<=passage.width/2+(passage.edgePadding??9)){
        if(player.x<=passage.start&&x>passage.start||player.x>=passage.end&&x<passage.end)return true;
      }else if(passage.axis==='vertical'&&Math.abs(x-passage.center)<=passage.width/2+(passage.edgePadding??9)){
        if(player.y<=passage.start&&y>passage.start||player.y>=passage.end&&y<passage.end)return true;
      }
    }
  }
  for(const t of trees)if(Math.hypot(x-t.x,y-(t.y+10))<r+9&&traversal.obstacleBlocksTraversal(player.traversal,{baseElevation:0,height:2}))return true;for(const o of rocks)if(Math.hypot(x-o.x,y-o.y)<r+o.r*.78&&traversal.obstacleBlocksTraversal(player.traversal,{baseElevation:0,height:1}))return true;if(!ignoreWater)for(const p of ponds){const a=(x-p.x)/(p.rx-r),b=(y-p.y)/(p.ry-r);if(a*a+b*b<1)return true}return false}
function updateNarrowPassage(dx,dy){
  const active=player.traversal.activePassage;
  if(active){
    const aligned=traversal.constrainNarrowMovement(player.x,player.y,active);
    player.x=aligned.x;player.y=aligned.y;
    if(traversal.isPastNarrowPassageExit(player.x,player.y,active,5)){
      player.traversal.mode=traversal.MODES.WALK;
      delete player.traversal.activePassage;delete player.traversal.narrowRadius;
      message('Tu as traversé le passage étroit.');
    }
    return;
  }
  if(player.traversal.mode!==traversal.MODES.WALK)return;
  const candidate=traversal.findNarrowPassageEntry(player.x,player.y,dx,dy,narrowPassages);
  if(candidate){
    player.traversal.mode=traversal.MODES.NARROW;
    player.traversal.activePassage=candidate;
    player.traversal.narrowRadius=candidate.narrowRadius;
    const aligned=traversal.constrainNarrowMovement(player.x,player.y,candidate);
    player.x=aligned.x;player.y=aligned.y;
    message('Tu te faufiles dans un passage étroit.');
  }
}
function updateClimbing(dx,dy){
  const active=player.traversal.activeClimb;
  if(!active){
    const route=traversal.findClimbEntry(player.x,player.y,dx,dy,climbRoutes);
    if(!route)return;
    player.traversal.mode=traversal.MODES.CLIMB;
    player.traversal.activeClimb=route;
    player.traversal.elevation=route.startElevation??0;
    message('Tu escalades le promontoire.');
  }
  const route=player.traversal.activeClimb;
  const aligned=traversal.constrainClimbMovement(player.x,player.y,route);
  player.x=aligned.x;player.y=aligned.y;
}
function finishClimbing(){
  const route=player.traversal.activeClimb;
  if(!route)return;
  player.traversal.elevation=traversal.getClimbElevation(player.x,player.y,route);
  if(traversal.isPastClimbExit(player.x,player.y,route)){
    if(route.axis==='vertical')player.y=route.end;else player.x=route.end;
    player.traversal.elevation=route.endElevation??1;
    player.traversal.mode=traversal.MODES.WALK;
    delete player.traversal.activeClimb;
    message((route.endElevation??1)<(route.startElevation??0)?'Tu es redescendu au sol.':'Tu as atteint le niveau supérieur.');
  }
}

function updateSwimming(dx,dy){
  if(player.traversal.mode!==traversal.MODES.SWIM){
    const water=traversal.findSwimEntry(player.x,player.y,dx,dy,ponds);
    if(!water)return;
    player.traversal.mode=traversal.MODES.SWIM;
    message('Tu entres dans l’eau. Déplacement à la nage.');
  }
}
function finishSwimming(){
  if(player.traversal.mode!==traversal.MODES.SWIM)return;
  if(!ponds.some(p=>traversal.isInsideWater(player.x,player.y,p))){
    player.traversal.mode=traversal.MODES.WALK;
    message('Tu sors de l’eau.');
  }
}

function updateFlight(dt){
  const mode=player.traversal.mode;
  if(mode!==traversal.MODES.FLY&&mode!==traversal.MODES.GLIDE)return;
  const gliding=mode===traversal.MODES.GLIDE;
  const target=gliding?0:(player.traversal.flightTarget??3);
  if(gliding&&player.traversal.elevation<=0.65&&!traversal.canLandAt(player.x,player.y,[...trees,...rocks],ponds,player.r))return;
  const previousElevation=player.traversal.elevation;
  const nextElevation=traversal.getFlightElevation(previousElevation,target,dt,gliding?0.8:1.8);
  if(gliding){
    const landingPlatform=traversal.findLandingPlatform(
      player.x,traversal.getScreenY(player.y,previousElevation,player.traversal.verticalPixelsPerLevel),previousElevation,nextElevation,upperPlatforms,player.r
    );
    if(landingPlatform){
      player.traversal.elevation=landingPlatform.elevation;
      player.traversal.mode=traversal.MODES.WALK;
      delete player.traversal.flightTarget;
      message('Atterrissage sur la plateforme.');
      return;
    }
  }
  player.traversal.elevation=nextElevation;
  if(gliding&&player.traversal.elevation<=0.001){
    player.traversal.elevation=0;
    player.traversal.mode=traversal.MODES.WALK;
    delete player.traversal.flightTarget;
    message('Glide terminé : tu as rejoint le sol.');
  }
}
function update(dt){
  elapsedSeconds+=dt;
  let x=input.x+(keys.d||keys.arrowright?1:0)-(keys.a||keys.arrowleft?1:0);
  let y=input.y+(keys.s||keys.arrowdown?1:0)-(keys.w||keys.arrowup?1:0);
  const direction=traversal.normalizeVector(x,y);x=direction.x;y=direction.y;
  if(player.traversal.mode===traversal.MODES.NARROW){
    if(player.traversal.activePassage.axis==='horizontal')y=0;else x=0;
  }
  if(player.traversal.mode===traversal.MODES.CLIMB){
    if(player.traversal.activeClimb.axis==='vertical')x=0;else y=0;
  }else if(player.traversal.mode===traversal.MODES.NARROW){
    if(player.traversal.activePassage.axis==='horizontal')y=0;else x=0;
  }
  const moving=Math.hypot(x,y)>.1;player.moving=moving;
  if(moving){player.animTime+=dt;player.frame=Math.floor(player.animTime*9)%8}
  else{player.frame=0;player.animTime=0}
  if(moving){player.dx=x;player.dy=y}else if(sprinting)stopDash();
  let speed=player.traversal.mode===traversal.MODES.SWIM?105:(player.traversal.mode===traversal.MODES.FLY||player.traversal.mode===traversal.MODES.GLIDE)?175:150;
  if(sprinting&&moving&&player.energy>0){
    speed=dashTimer>0?285:220;dashTimer=Math.max(0,dashTimer-dt);
    player.energy=Math.max(0,player.energy-38*dt);
    if(player.energy===0){stopDash();message('Énergie vide : retour à la marche.')}
  }else player.energy=Math.min(100,player.energy+25*dt);
  if(moving){
    const mx=x*speed*dt,my=y*speed*dt;
    const airborne=player.traversal.mode===traversal.MODES.FLY||player.traversal.mode===traversal.MODES.GLIDE;
    const swimming=player.traversal.mode===traversal.MODES.SWIM;
    const canWalkAt=(x,y)=>traversal.canWalkOnPlatform(x,y,player.traversal,upperPlatforms,player.r);
    if(!blocked(player.x+mx,player.y,airborne||swimming)&&canWalkAt(player.x+mx,player.y))player.x+=mx;
    if(!blocked(player.x,player.y+my,airborne||swimming)&&canWalkAt(player.x,player.y+my))player.y+=my;
  }
  if(player.traversal.mode===traversal.MODES.NARROW)updateNarrowPassage(x,y);\n  if(player.traversal.mode===traversal.MODES.CLIMB)finishClimbing();
  finishSwimming();
  updateFlight(dt);
  syncContextAction();
  const tx=clamp(player.x-viewport.width/2,0,world.w-viewport.width),ty=clamp(player.y-viewport.height/2,0,world.h-viewport.height);
  camera.x+=(tx-camera.x)*Math.min(1,dt*9);camera.y+=(ty-camera.y)*Math.min(1,dt*9);
}
function drawUpperPlatform(p){
  const faceDepth=42;
  ctx.fillStyle='rgba(31,45,34,.38)';
  ctx.beginPath();ctx.ellipse(p.x+p.width*.52,p.y+p.height+faceDepth+12,p.width*.62,22,0,0,Math.PI*2);ctx.fill();
  ctx.fillStyle='#344536';
  ctx.beginPath();ctx.moveTo(p.x-5,p.y+p.height-2);ctx.lineTo(p.x+p.width+5,p.y+p.height-2);ctx.lineTo(p.x+p.width+5,p.y+p.height+faceDepth);ctx.lineTo(p.x-5,p.y+p.height+faceDepth);ctx.closePath();ctx.fill();
  ctx.fillStyle='#665640';
  ctx.fillRect(p.x,p.y+p.height-2,p.width,faceDepth-5);
  ctx.fillStyle='#806d4d';
  for(let row=0;row<3;row++){const yy=p.y+p.height+7+row*11;ctx.fillRect(p.x+8+(row%2)*13,yy,p.width-22,2)}
  ctx.fillStyle='#4c5940';
  ctx.fillRect(p.x-7,p.y+p.height-7,p.width+14,9);
  ctx.fillStyle='#78965a';ctx.fillRect(p.x,p.y,p.width,p.height);
  ctx.fillStyle='#91ad69';ctx.fillRect(p.x+5,p.y+5,p.width-10,p.height-10);
  ctx.strokeStyle='#526f48';ctx.lineWidth=5;ctx.strokeRect(p.x+2,p.y+2,p.width-4,p.height-4);
  ctx.fillStyle='#a6bd78';
  for(let x=p.x+18;x<p.x+p.width-10;x+=34)for(let y=p.y+18;y<p.y+p.height-10;y+=29)ctx.fillRect(x+((y/29)%2)*7,y,3,3);
  ctx.fillStyle='#c4d18a';ctx.fillRect(p.x+8,p.y+7,p.width-16,3);
}
function drawClimbRoute(r){\n  const startElevation=r.startElevation??0,endElevation=r.endElevation??1;\n  const screenStart=traversal.getScreenY(r.start,startElevation,player.traversal.verticalPixelsPerLevel);\n  const screenEnd=traversal.getScreenY(r.end,endElevation,player.traversal.verticalPixelsPerLevel);\n  const top=Math.min(screenStart,screenEnd),bottom=Math.max(screenStart,screenEnd),edge=r.edgePadding??10;\n  ctx.fillStyle='#59634e';ctx.fillRect(r.center-r.width/2-edge,top,r.width+edge*2,bottom-top);\n  ctx.fillStyle='#9b9b82';ctx.fillRect(r.center-r.width/2,top,r.width,bottom-top);\n  ctx.strokeStyle='#6e725e';ctx.lineWidth=5;\n  for(let y=top+12;y<bottom;y+=24){ctx.beginPath();ctx.moveTo(r.center-r.width/2,y);ctx.lineTo(r.center+r.width/2,y);ctx.stroke()}\n  ctx.fillStyle='#d6c99c';ctx.fillRect(r.center-r.width/2-15,screenEnd-8,r.width+30,9);\n  ctx.fillStyle='#52614b';ctx.fillRect(r.center-r.width/2-15,screenStart,r.width+30,10);\n}
function drawNarrowPassage(p){const edge=p.edgePadding??9,cap=p.endCap??5;ctx.fillStyle='#52614b';ctx.fillRect(p.start,p.center-p.width/2-edge,p.end-p.start,p.width+edge*2);ctx.fillStyle='#8a8b75';ctx.fillRect(p.start,p.center-p.width/2-5,p.end-p.start,p.width+10);ctx.fillStyle='#9b9b82';ctx.fillRect(p.start,p.center-p.width/2,p.end-p.start,p.width);ctx.fillStyle='#6e8060';for(let x=p.start+12;x<p.end-8;x+=28){ctx.fillRect(x,p.center-p.width/2-8,13,5);ctx.fillRect(x+12,p.center+p.width/2+3,10,5)}ctx.fillStyle='#d7d4ae';ctx.fillRect(p.start-cap,p.center-7,cap+3,14);ctx.fillRect(p.end-3,p.center-7,cap+3,14)}
function ground(){ctx.fillStyle='#83a961';ctx.fillRect(0,0,world.w,world.h);for(let y=20;y<world.h;y+=44)for(let x=20;x<world.w;x+=44){const v=(x*7+y*11)%19;ctx.fillStyle=v<6?'#789b55':v<11?'#8db36b':'#82a65f';ctx.fillRect(x,y,2,2)}ctx.strokeStyle='#45663d';ctx.lineWidth=9;ctx.strokeRect(4,4,world.w-8,world.h-8)}
function drawPond(p){ctx.fillStyle='#52794a';ctx.beginPath();ctx.ellipse(p.x,p.y+7,p.rx+8,p.ry+8,0,0,Math.PI*2);ctx.fill();ctx.fillStyle='#639697';ctx.beginPath();ctx.ellipse(p.x,p.y,p.rx,p.ry,0,0,Math.PI*2);ctx.fill();ctx.fillStyle='#8bb8b0';ctx.beginPath();ctx.ellipse(p.x-p.rx*.2,p.y-p.ry*.22,p.rx*.5,p.ry*.27,-.2,0,Math.PI*2);ctx.fill()}
function drawTree(t){ctx.fillStyle='#604b31';ctx.fillRect(t.x-6,t.y+3,12,23);ctx.fillStyle='#315c35';ctx.beginPath();ctx.arc(t.x,t.y,t.r,0,Math.PI*2);ctx.fill();ctx.fillStyle='#4a7b40';ctx.beginPath();ctx.arc(t.x-10,t.y-8,t.r*.68,0,Math.PI*2);ctx.fill();ctx.fillStyle='#65934b';ctx.beginPath();ctx.arc(t.x+11,t.y-10,t.r*.52,0,Math.PI*2);ctx.fill()}
function drawRock(o){ctx.fillStyle='#58635d';ctx.beginPath();ctx.moveTo(o.x-o.r,o.y+o.r*.3);ctx.lineTo(o.x-o.r*.6,o.y-o.r*.65);ctx.lineTo(o.x+o.r*.2,o.y-o.r);ctx.lineTo(o.x+o.r,o.y-o.r*.15);ctx.lineTo(o.x+o.r*.65,o.y+o.r*.65);ctx.closePath();ctx.fill();ctx.fillStyle='#89938a';ctx.beginPath();ctx.moveTo(o.x-o.r*.55,o.y-o.r*.55);ctx.lineTo(o.x+o.r*.2,o.y-o.r);ctx.lineTo(o.x+o.r*.2,o.y);ctx.closePath();ctx.fill()}
function facingRow(){if(Math.abs(player.dy)>Math.abs(player.dx))return player.dy>=0?0:3;return player.dx<0?1:2}
function getPlayerRenderProjection(){
  const groundY=player.y,elevation=player.traversal.elevation;
  const playerY=traversal.getScreenY(groundY,elevation,player.traversal.verticalPixelsPerLevel);
  const airborne=player.traversal.mode===traversal.MODES.FLY||player.traversal.mode===traversal.MODES.GLIDE;
  const heightRatio=airborne?clamp(elevation/3,0,1):0;
  const shadowY=traversal.getShadowProjectionY(player.traversal.mode,elevation,playerY,groundY,8);
  return {groundY,playerY,shadowY,shadowScale:1-heightRatio*.22,shadowAlpha:.42-heightRatio*.2};
}
function drawPlayer(){
  const x=player.x,{playerY,shadowY,shadowScale,shadowAlpha}=getPlayerRenderProjection();
  ctx.fillStyle='rgba(36,55,42,'+shadowAlpha.toFixed(3)+')';
  ctx.beginPath();
  ctx.ellipse(x,shadowY,13*shadowScale,6*shadowScale,0,0,Math.PI*2);
  ctx.fill();
  const sprite=sprinting&&runSprite.complete&&runSprite.naturalWidth?runSprite:walkSprite;
  if(sprite.complete&&sprite.naturalWidth){
    ctx.imageSmoothingEnabled=false;
    ctx.drawImage(sprite,(player.moving?player.frame:0)*32,facingRow()*48,32,48,x-24,playerY-62,48,72);
  }else{
    ctx.fillStyle='#293b88';ctx.fillRect(x-7,playerY-11,14,18);
    ctx.fillStyle='#e7cda1';ctx.fillRect(x-5,playerY-19,10,9);
    ctx.fillStyle='#18251b';ctx.fillRect(x-7,playerY-19,14,3);
  }
  if(sprinting){
    const p=player.energy/100;
    ctx.lineWidth=4;ctx.strokeStyle='#263b2b';ctx.beginPath();ctx.arc(x+29,playerY-48,8,0,Math.PI*2);ctx.stroke();
    ctx.strokeStyle='#58d46b';ctx.beginPath();ctx.arc(x+29,playerY-48,8,-Math.PI/2,-Math.PI/2+Math.PI*2*p);ctx.stroke();
  }
}
function drawWeatherOverlay(weather){
  const w=viewport.width,h=viewport.height;
  if(weather==='fog'){ctx.fillStyle='rgba(205,215,202,.22)';ctx.fillRect(0,0,w,h)}
  if(weather==='rain'||weather==='storm'){
    ctx.strokeStyle=weather==='storm'?'rgba(190,215,230,.42)':'rgba(190,220,235,.32)';ctx.lineWidth=1.2;
    const speed=weather==='storm'?420:300;
    for(const p of weatherParticles){const x=(p.x-camera.x*.18+elapsedSeconds*speed*.35)%w;const y=(p.y+elapsedSeconds*speed+p.seed*17)%h;ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x-5,y+13);ctx.stroke()}
  }
  if(weather==='snow'){
    ctx.fillStyle='rgba(255,255,255,.78)';
    for(const p of weatherParticles){const x=(p.x-camera.x*.08+Math.sin(elapsedSeconds+p.seed)*12)%w;const y=(p.y+elapsedSeconds*34+p.seed*9)%h;ctx.beginPath();ctx.arc(x,y,1.2+(p.seed%3)*.45,0,Math.PI*2);ctx.fill()}
  }
  const lightningPhase=elapsedSeconds%9.5;
  if(weather==='storm'&&lightningPhase<0.08){ctx.fillStyle='rgba(230,240,255,.16)';ctx.fillRect(0,0,w,h)}
}
function render(){
  ctx.clearRect(0,0,viewport.width,viewport.height);ctx.save();ctx.translate(-Math.round(camera.x),-Math.round(camera.y));
  ground();ponds.forEach(drawPond);upperPlatforms.forEach(drawUpperPlatform);narrowPassages.forEach(drawNarrowPassage);climbRoutes.forEach(drawClimbRoute);
  const items=[...trees.map(o=>({y:o.y+22,fn:()=>drawTree(o)})),...rocks.map(o=>({y:o.y+o.r,fn:()=>drawRock(o)})),{y:player.y+8,fn:drawPlayer}];
  items.sort((a,b)=>a.y-b.y).forEach(o=>o.fn());ctx.restore();
  const day=window.ExplorationEnvironment.getDayCycle(elapsedSeconds);
  const weather=window.ExplorationEnvironment.getWeather(elapsedSeconds,180,weatherSequence);
  const nightAlpha=(1-day.daylight)*.48;
  if(nightAlpha>.01){ctx.fillStyle='rgba(13,24,58,'+nightAlpha.toFixed(3)+')';ctx.fillRect(0,0,viewport.width,viewport.height)}
  drawWeatherOverlay(weather.type);
  const clock=String(day.hour).padStart(2,'0')+':'+String(day.minute).padStart(2,'0');
  const names={clear:'Dégagé',rain:'Pluie',fog:'Brouillard',snow:'Neige',storm:'Orage'};
  environmentLabel.textContent=clock+' · '+day.period+' · '+names[weather.type];
}

if(new URLSearchParams(window.location.search).get('e2e')==='1'&&['localhost','127.0.0.1'].includes(window.location.hostname)){
  Object.defineProperty(window,'__PROJET_X_E2E__',{value:Object.freeze({
    snapshot:()=>{const projection=getPlayerRenderProjection();return {x:player.x,y:player.y,mode:player.traversal.mode,elevation:player.traversal.elevation,energy:player.energy,elapsedSeconds,paused,playerScreenY:projection.playerY,shadowScreenY:projection.shadowY}},
    setPosition:(x,y)=>{
      if(!Number.isFinite(x)||!Number.isFinite(y))throw new TypeError('E2E coordinates must be finite.');
      player.x=x;player.y=y;player.traversal.mode=traversal.MODES.WALK;player.traversal.elevation=0;
      delete player.traversal.activePassage;delete player.traversal.narrowRadius;delete player.traversal.activeClimb;delete player.traversal.flightTarget;
      stopDash();
    },
    setInput:(x,y)=>{input.x=x;input.y=y},
    setElapsedSeconds:(value)=>{if(!Number.isFinite(value)||value<0)throw new RangeError('E2E elapsed time must be non-negative.');elapsedSeconds=value;render()},
    step:(seconds)=>{
      if(!Number.isFinite(seconds)||seconds<0||seconds>10)throw new RangeError('E2E step must be between 0 and 10 seconds.');
      const count=Math.max(1,Math.ceil(seconds/.04)),dt=seconds/count;
      for(let i=0;i<count;i++){if(!paused)update(dt)}
      last=performance.now();render();
    }
  }),configurable:false});
}
function frame(now){const dt=Math.min((now-last)/1000,.04);last=now;if(!paused)update(dt);render();requestAnimationFrame(frame)}requestAnimationFrame(frame);
})();