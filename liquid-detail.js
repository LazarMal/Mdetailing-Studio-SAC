(() => {
const main=document.querySelector('.liquid-detail');if(!main)return;
const opening=main.querySelector('.liquid-opening'),hero=main.querySelector('.liquid-hero'),visual=main.querySelector('.liquid-visual');
const reduce=matchMedia('(prefers-reduced-motion: reduce)'),touch=matchMedia('(max-width:760px), (pointer:coarse) and (max-width:1024px)');
const treatments=[...main.querySelectorAll('.liquid-treatment')],pictures=[...main.querySelectorAll('.liquid-service-image')];
const planes=[...visual.querySelectorAll('.liquid-plane')], originals=planes.slice();
const caption=document.createElement('div');caption.className='liquid-scene-caption';caption.textContent='Pažnja u svakom detalju.';caption.setAttribute('aria-hidden','true');hero.append(caption);
pictures.forEach((p,i)=>{const el=originals[i].cloneNode(true);el.style.setProperty('--n',i+4);el.querySelector('img').replaceWith(p.querySelector('img').cloneNode(true));el.querySelector('img').loading='lazy';el.setAttribute('aria-hidden','true');visual.insertBefore(el,visual.querySelector('.liquid-photo-credit'));planes.push(el);});
let frame=0,visible=true,progress=0,last=0,mx=-999,my=-999,active=0;
const clamp=x=>Math.max(0,Math.min(1,x)),mix=(a,b,t)=>a+(b-a)*t,ease=t=>{t=clamp(t);return t*t*(3-2*t)};
function pose(i,stage,m,w,h,time){
const a=i*Math.PI/4, drift=Math.sin(time*.00065+i*1.8),b=Math.cos(time*.00051+i);
if(stage===0){const coords=m?[[-.28,.22],[.06,.18],[.30,.31],[-.16,.39],[.36,.09],[-.38,.04],[.13,.40],[-.05,.28]]:[[.13,-.22],[.32,-.12],[.18,.19],[.40,.24],[.44,-.31],[.04,.35],[.32,.04],[.06,-.36]];return [coords[i][0]*w+drift*9,coords[i][1]*h+b*11,m?w*.31:w*.19,m?h*.20:h*.32,Math.sin(i*2)*12,Math.cos(i)*16,1];}
if(stage===1){const angle=a+time*.00012;return [Math.cos(angle)*w*(m?.32:.31),Math.sin(angle)*h*(m?.24:.32),m?w*.29:w*.20,m?h*.24:h*.35,Math.sin(angle)*20,Math.cos(angle)*36,1];}
if(stage===2){return [((i%4)-1.5)*w*.245,(Math.floor(i/4)-.5)*h*.47,w*.255,h*.49,0,0,1];}
return [((i%4)-1.5)*w*.29,(Math.floor(i/4)-.5)*h*.56-h*.12,w*.30,h*.57,0,0,1];
}
// Every card samples the same continuous timeline with its own phase and curved path.
// No stage boundary changes its pose or stacking order.
const smooth=x=>{x=clamp(x);return x*x*x*(x*(x*6-15)+10)};
function sample(i,t,m,w,h,now){
 const delay=(i/7-.5)*.085;
 const a=smooth((t-.045-delay)/.43);
 const b=smooth((t-.39-delay)/.46);
 const c=smooth((t-.73-delay*.55)/.27);
 const p=pose(i,0,m,w,h,now),q=pose(i,1,m,w,h,now),r=pose(i,2,m,w,h,now),s=pose(i,3,m,w,h,now);
 const v=p.map((x,k)=>mix(mix(mix(x,q[k],a),r[k],b),s[k],c));
 const arcA=Math.sin(Math.PI*a)**2*(1-b),arcB=Math.sin(Math.PI*b)**2*(1-c);
 const direction=i%2?1:-1;
 v[0]+=direction*w*(arcA*.055+arcB*.035);
 v[1]+=Math.sin(i*1.7)*h*(arcA*.07+arcB*.045);
 v[4]+=direction*(arcA*9+arcB*6);
 v[5]+=Math.cos(i*1.3)*(arcA*13+arcB*9);
 // Keep a little independent motion alive even in the completed wall.
 const settle=(1-a)*.4+a*(1-b)*.8+b*(1-c)*.35+c*.12;
 v[0]+=Math.sin(now*.0007+i*1.9)*w*.008*settle;
 v[1]+=Math.cos(now*.00053+i*1.4)*h*.009*settle;
 return v;
}
const repel=Array.from({length:planes.length},()=>[0,0]);
function draw(now){frame=0;if(!visible||document.hidden||reduce.matches)return;const box=opening.getBoundingClientRect(),w=hero.clientWidth,h=hero.clientHeight,m=touch.matches;const target=clamp(-box.top/Math.max(1,box.height-h));const dt=Math.min(40,now-(last||now));last=now;progress=mix(progress,target,1-Math.exp(-dt/(m?48:115)));const t=progress;
planes.forEach((el,i)=>{
 const v=sample(i,t,m,w,h,now);
 const dx=w/2+v[0]-mx,dy=h/2+v[1]-my,d=Math.hypot(dx,dy);
 const influence=!m&&d>1?Math.max(0,150-d)*.28*(1-smooth((t-.08)/.22)):0;
 const k=1-Math.exp(-dt/125);
 repel[i][0]=mix(repel[i][0],d>1?dx/d*influence:0,k);
 repel[i][1]=mix(repel[i][1],d>1?dy/d*influence:0,k);
 v[0]+=repel[i][0];v[1]+=repel[i][1];
 const props={'--dx':v[0].toFixed(2)+'px','--dy':v[1].toFixed(2)+'px','--card-w':v[2].toFixed(2)+'px','--card-h':v[3].toFixed(2)+'px','--rot':v[4].toFixed(2)+'deg','--ry':v[5].toFixed(2)+'deg','--alpha':v[6],'--depth':i+1,'--radius':mix(10,0,smooth((t-.43)/.43)).toFixed(2)+'px'};
 for(const key in props)el.style.setProperty(key,props[key]);
});
const fade=smooth((t-.075)/.35);hero.style.setProperty('--text-alpha',1-fade);hero.style.setProperty('--text-x',-fade*w*.23+'px');hero.style.setProperty('--text-y',-fade*90+'px');hero.style.setProperty('--text-events',fade>.95?'none':'auto');hero.style.setProperty('--scene-alpha',smooth((t-.65)/.30));frame=requestAnimationFrame(draw);}
function schedule(){if(!frame&&visible&&!document.hidden&&!reduce.matches){last=0;frame=requestAnimationFrame(draw);}}
function sync(){main.classList.toggle('motion-ready',!reduce.matches);planes.slice(4).forEach(el=>el.hidden=reduce.matches);caption.hidden=reduce.matches;if(reduce.matches){cancelAnimationFrame(frame);frame=0;planes.forEach(el=>['--dx','--dy','--rot','--ry','--card-w','--card-h','--alpha','--depth','--radius'].forEach(k=>el.style.removeProperty(k)));}schedule();}
if('IntersectionObserver'in window)new IntersectionObserver(e=>{visible=e[0].isIntersecting;main.classList.toggle('is-visible',visible);if(visible)schedule();else{cancelAnimationFrame(frame);frame=0;}},{rootMargin:'80px'}).observe(opening);
hero.addEventListener('pointermove',e=>{const r=hero.getBoundingClientRect();mx=e.clientX-r.left;my=e.clientY-r.top;},{passive:true});hero.addEventListener('pointerleave',()=>{mx=-999;my=-999;});
addEventListener('scroll',schedule,{passive:true});addEventListener('resize',schedule,{passive:true});document.addEventListener('visibilitychange',schedule);reduce.addEventListener('change',sync);touch.addEventListener('change',schedule);
function select(index){active=index;treatments.forEach((b,i)=>b.setAttribute('aria-pressed',String(i===index)));pictures.forEach((p,i)=>{p.classList.toggle('is-active',i===index);p.setAttribute('aria-hidden',String(i!==index));if(i===index)p.querySelector('img').loading='eager';});}
treatments.forEach((b,i)=>{b.addEventListener('click',()=>select(i));b.addEventListener('focus',()=>select(i));b.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse'&&matchMedia('(hover:hover)').matches)select(i);});});
select(0);sync();
})();