'use strict';
(()=>{
  const scene=document.getElementById('globe-scene');
  const canvas=document.getElementById('defense-globe');
  if(!scene||!canvas)return;
  const ctx=canvas.getContext('2d',{alpha:true});
  if(!ctx)return;
  // A conceptual network, not a map of observed attacks or live telemetry.
  const golden=Math.PI*(3-Math.sqrt(5));
  const points=Array.from({length:1050},(_,i)=>{
    const y=1-2*(i+.5)/1050,r=Math.sqrt(1-y*y),a=i*golden;
    return {x:r*Math.cos(a),y,z:r*Math.sin(a),highlight:i%79===0};
  });
  let frame=0,last=0,rotation=.28,visible=true,enabled=document.documentElement.dataset.motion==='on';
  let pointerX=0,pointerY=0,tiltX=0,tiltY=0,clock=0;
  function project(x,y,z){
    const a=rotation+tiltX, ca=Math.cos(a),sa=Math.sin(a);
    const xr=x*ca-z*sa,zr=x*sa+z*ca;
    const t=-.23+tiltY,ct=Math.cos(t),st=Math.sin(t);
    const yr=y*ct-zr*st,zz=y*st+zr*ct;
    return {x:320+xr*226,y:320+yr*226,z:zz};
  }
  function resize(){
    const dpr=Math.min(window.devicePixelRatio||1,1.75);
    const size=Math.max(1,Math.round(canvas.getBoundingClientRect().width*dpr));
    canvas.width=size;canvas.height=size;ctx.setTransform(size/640,0,0,size/640,0,0);draw();
  }
  function gridLine(latitude,longitude){
    let previous;
    for(let i=0;i<=72;i++){
      const a=i/72*Math.PI*2;
      const p=latitude===null?project(Math.cos(longitude)*Math.sin(a),Math.cos(a),Math.sin(longitude)*Math.sin(a)):project(Math.cos(latitude)*Math.cos(a),Math.sin(latitude),Math.cos(latitude)*Math.sin(a));
      if(previous){ctx.beginPath();ctx.moveTo(previous.x,previous.y);ctx.lineTo(p.x,p.y);ctx.strokeStyle=`rgba(141,195,155,${.017+(p.z+1)*.025})`;ctx.lineWidth=.65;ctx.stroke();}previous=p;
    }
  }
  function draw(){
    ctx.clearRect(0,0,640,640);
    for(let lat=-Math.PI/3;lat<=Math.PI/3;lat+=Math.PI/6)gridLine(lat,0);
    for(let lng=0;lng<Math.PI;lng+=Math.PI/5)gridLine(null,lng);
    for(const point of points){
      const p=project(point.x,point.y,point.z);
      const front=(p.z+1)/2;
      const band=Math.max(0,1-Math.abs(p.y-(170+(clock*.018%300)))/34);
      const alpha=.1+front*.56+band*.19;
      ctx.beginPath();ctx.arc(p.x,p.y,point.highlight?1.7: .65+front*.7,0,Math.PI*2);
      ctx.fillStyle=point.highlight?`rgba(219,242,168,${alpha})`:`rgba(151,211,174,${alpha})`;ctx.fill();
      if(point.highlight&&p.z>.25){ctx.beginPath();ctx.arc(p.x,p.y,4,0,Math.PI*2);ctx.strokeStyle=`rgba(205,235,159,${front*.2})`;ctx.lineWidth=.7;ctx.stroke();}
    }
    ctx.beginPath();ctx.arc(320,320,228,0,Math.PI*2);ctx.strokeStyle='rgba(180,223,156,.13)';ctx.lineWidth=.7;ctx.stroke();
  }
  function tick(now){
    frame=0;
    if(!enabled||!visible||document.hidden)return;
    if(now-last>=32){const dt=Math.min(now-last,60);last=now;clock+=dt;rotation+=dt*.000042;tiltX+=(pointerX-tiltX)*.055;tiltY+=(pointerY-tiltY)*.055;draw();}
    frame=requestAnimationFrame(tick);
  }
  function sync(){
    enabled=document.documentElement.dataset.motion==='on';
    if(frame){cancelAnimationFrame(frame);frame=0;}
    if(enabled&&visible&&!document.hidden){last=performance.now();frame=requestAnimationFrame(tick);}else draw();
  }
  scene.addEventListener('pointermove',event=>{if(event.pointerType==='touch'||!enabled)return;const box=scene.getBoundingClientRect();pointerX=((event.clientX-box.left)/box.width-.5)*.35;pointerY=((event.clientY-box.top)/box.height-.5)*.2;},{passive:true});
  scene.addEventListener('pointerleave',()=>{pointerX=0;pointerY=0;});
  new MutationObserver(sync).observe(document.documentElement,{attributes:true,attributeFilter:['data-motion']});
  if('IntersectionObserver'in window)new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;sync();},{rootMargin:'80px'}).observe(scene);
  if('ResizeObserver'in window)new ResizeObserver(resize).observe(scene);else window.addEventListener('resize',resize,{passive:true});
  document.addEventListener('visibilitychange',sync);
  resize();scene.classList.add('canvas-ready');sync();
})();
(()=>{
  // Hero lookup: one public API call. A failed request is never shown as a clean result.
  const form=document.getElementById('domain-check');
  if(!form||!window.fetch)return;
  const input=document.getElementById('domain-check-input');
  const out=document.getElementById('domain-check-result');
  const button=form.querySelector('button');
  const appeal='https://phishdestroy.io/appeals/';
  const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'})[c]);
  const host=value=>{
    let v=value.trim().replace(/^[a-z][a-z0-9+.-]*:\/\//i,'');
    v=v.replace(/^[^/@]*@/,'').split(/[/?#\\]/)[0];
    try{v=new URL('http://'+v).hostname;}catch(e){return null;}
    v=v.replace(/\.$/,'').toLowerCase();
    return /^(?=.{4,253}$)([a-z0-9-]{1,63}\.)+[a-z0-9-]{2,63}$/.test(v)?v:null;
  };
  const day=s=>s?String(s).slice(0,10):'';
  const show=(state,html)=>{out.dataset.state=state;out.innerHTML=html;out.hidden=false;};
  form.addEventListener('submit',async event=>{
    event.preventDefault();
    const domain=host(input.value);
    if(!domain){show('error','<b>That does not look like a domain.</b><small>Enter a name such as example.com, or paste a full link.</small>');return;}
    input.value=domain;
    button.disabled=true;show('busy','Checking '+esc(domain)+'\u2026');
    const controller=new AbortController();const timer=setTimeout(()=>controller.abort(),12000);
    try{
      const response=await fetch('https://api.destroy.tools/v1/check?domain='+encodeURIComponent(domain),{signal:controller.signal,credentials:'omit',headers:{'Accept':'application/json'}});
      if(response.status===429){const wait=response.headers.get('Retry-After');throw new Error('Too many checks. Try again'+(wait?' in '+wait+' s':' shortly')+'.');}
      const data=await response.json().catch(()=>null);
      if(!response.ok||!data||data.error||typeof data.threat!=='boolean')throw new Error(data&&data.error?data.error:'The API returned no verdict.');
      const name=esc(data.matched_domain||data.domain||domain);
      if(data.threat){
        const where=data.lists&&data.lists.primary?'the curated Primary list':'the Community list';
        const facts=[data.severity&&('severity '+esc(data.severity)),data.listed_since&&('listed since '+esc(day(data.listed_since))),data.liveness&&('currently '+esc(data.liveness))].filter(Boolean).join(' \u00b7 ');
        show('listed','<b>'+name+' is listed</b> in '+where+'.'+(facts?'<small>'+facts+'</small>':'')+'<small>Think this is wrong? <a href="'+appeal+'" target="_blank" rel="noopener noreferrer">Request a review \u2197</a></small>');
      }else if(data.whitelisted){
        show('allow','<b>'+name+' is on the allowlist.</b><small>Reviewed and cleared as legitimate.</small>');
      }else{
        show('clear','<b>'+name+' is not listed.</b><small>Not being listed does not make a site safe. Seen something phishing? <a href="#community-tools" data-tool-route="report">Report it</a></small>');
      }
    }catch(error){
      const text=error&&error.name==='AbortError'?'The check timed out.':(error&&error.message)||'The check failed.';
      show('error','<b>No verdict.</b> '+esc(text)+'<small>A failed check is not a clean result. <a href="https://api.destroy.tools/v1/check?domain='+encodeURIComponent(domain)+'" target="_blank" rel="noopener noreferrer">Open the API response \u2197</a></small>');
    }finally{clearTimeout(timer);button.disabled=false;}
  });
})();
