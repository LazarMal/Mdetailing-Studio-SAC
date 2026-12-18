(() => {
  const main = document.querySelector('.liquid-detail');
  if (!main) return;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const touch = matchMedia('(max-width:760px), (pointer:coarse) and (max-width:1024px)');
  const opening = main.querySelector('.liquid-opening');
  const hero = main.querySelector('.liquid-hero');
  const visual = main.querySelector('.liquid-visual');
  const planes = [...main.querySelectorAll('.liquid-plane')];
  const treatments = [...main.querySelectorAll('.liquid-treatment')];
  const pictures = [...main.querySelectorAll('.liquid-service-image')];
  let frame = 0, visible = true;
  const clamp = x => Math.max(0, Math.min(1, x));
  const lerp = (a,b,t) => a + (b-a)*t;
  const poses = [[0,-12,-5, -5,0,0],[0,0,8,-4,-2,0],[0,0,10,8,4,0],[0,0,-8,8,7,0]];
  function draw(){
    frame=0;
    if(!visible || document.hidden || reduce.matches) return;
    const box=opening.getBoundingClientRect();
    const mobile=touch.matches;
    const distance=mobile ? Math.max(1,box.height*.7) : Math.max(1,box.height-hero.offsetHeight);
    const t=clamp(-box.top/distance);
    const e=t*t*(3-2*t);
    const f=mobile ? .38 : 1;
    const width=visual.clientWidth;
    const height=visual.clientHeight;
    for(let k=0;k<planes.length;k++){
      const [x0,y0,r0,x1,y1,r1]=poses[k];
      const el=planes[k];
      el.style.setProperty('--dx', (lerp(x0,x1,e)*width/100*f).toFixed(2)+'px');
      el.style.setProperty('--dy', (lerp(y0,y1,e)*height/100*f).toFixed(2)+'px');
      el.style.setProperty('--rot',lerp(r0,r1,e*f).toFixed(2)+'deg');
    }
    hero.style.setProperty('--copy-drift',(-e*16*f).toFixed(1)+'px');
  }
  function schedule(){if(!frame && visible&&!reduce.matches&&!document.hidden) frame=requestAnimationFrame(draw);}
  function sync(){
    main.classList.toggle('motion-ready', !reduce.matches);
    main.classList.toggle('is-visible', visible);
    if(reduce.matches){planes.forEach(p=>['--dx','--dy','--rot'].forEach(key=>p.style.removeProperty(key)));hero.style.removeProperty('--copy-drift');}
    schedule();
  }
  if('IntersectionObserver' in window){
    const observer=new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;main.classList.toggle('is-visible',visible);if(visible)schedule();},{rootMargin:'100px'});
    observer.observe(opening);
  }
  addEventListener('scroll',schedule,{passive:true});addEventListener('resize',schedule,{passive:true});
  document.addEventListener('visibilitychange',schedule);reduce.addEventListener('change',sync);touch.addEventListener('change',schedule);
  function select(index){
    treatments.forEach((button,i)=>button.setAttribute('aria-pressed',String(i===index)));
    pictures.forEach((picture,i)=>{
      const active=i===index;
      picture.classList.toggle('is-active',active);
      picture.setAttribute('aria-hidden',String(!active));
      if(active){const img=picture.querySelector('img');if(img)img.loading='eager';}
    });
  }
  treatments.forEach((button,index)=>{
    button.addEventListener('click',()=>select(index));
    button.addEventListener('focus',()=>select(index));
    button.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse'&&matchMedia('(hover:hover)').matches) select(index);});
  });
  select(0);sync();
})();
