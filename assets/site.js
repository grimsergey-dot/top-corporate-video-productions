(function(){
  function track(n,p){try{if(window.gtag)gtag('event',n,p||{});}catch(e){}}
  window.__track=track;
  document.addEventListener('click',function(e){var a=e.target.closest('a[data-studio]');if(a&&!a.hasAttribute('data-video'))track('studio_site_click',{studio:a.getAttribute('data-studio'),place:a.getAttribute('data-place')||''});},true);
  var lerp=function(a,b,t){return a+(b-a)*t;};
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- scroll-drawn ribbon (lusion-style) ---------- */
  var svg=document.getElementById('ribbon');
  if(svg){
    var path=svg.querySelector('#ribbon-path'), base=svg.querySelector('#ribbon-base');
    // normalized control points: x in [0,1] of width, y in [0,1] of page height
    var P=[[1.04,.012],[.80,.035],[.64,.06],[.86,.095],[1.0,.12],[.95,.16],[.62,.18],[.10,.205],[-.04,.24],[.08,.28],[.35,.30],[.92,.33],[1.03,.37],[.90,.41],[.40,.43],[.04,.47],[-.03,.52],[.12,.56],[.55,.58],[.97,.62],[1.03,.67],[.80,.71],[.30,.73],[-.02,.77],[.03,.82],[.40,.85],[.88,.88],[1.02,.92],[.70,.96],[.30,.985]];
    var len=0, samples=[], drawn=0, W=0, H=0;
    function build(){
      var page=document.querySelector('.page');W=page.offsetWidth;H=page.offsetHeight;
      svg.setAttribute('viewBox','0 0 '+W+' '+H);svg.style.height=H+'px';
      var sl=document.getElementById('shortlist'), y0=sl?Math.max(0,sl.getBoundingClientRect().top-page.getBoundingClientRect().top-40):0;
      var pts=P.map(function(p){return [p[0]*W,y0+p[1]*(H-y0)];});
      // Catmull-Rom -> cubic Bezier
      var d='M'+pts[0][0]+' '+pts[0][1];
      for(var i=0;i<pts.length-1;i++){var p0=pts[i-1]||pts[i],p1=pts[i],p2=pts[i+1],p3=pts[i+2]||p2;
        d+=' C'+(p1[0]+(p2[0]-p0[0])/6)+' '+(p1[1]+(p2[1]-p0[1])/6)+','+(p2[0]-(p3[0]-p1[0])/6)+' '+(p2[1]-(p3[1]-p1[1])/6)+','+p2[0]+' '+p2[1];}
      path.setAttribute('d',d);base.setAttribute('d',d);
      path.setAttribute('stroke-width',W<720?12:W<1180?18:26);len=path.getTotalLength();path.style.strokeDasharray=len+' '+len;
      samples=[];var maxY=0;for(var s=0;s<=400;s++){var l=len*s/400,pt=path.getPointAtLength(l);maxY=Math.max(maxY,pt.y);samples.push([l,maxY]);}
    }
    function target(){ // length whose y reaches the viewport's lower third
      var y=scrollY+innerHeight*0.62, lo=0, hi=samples.length-1;
      if(!samples.length||y<samples[0][1]) return 0;
      while(lo<hi){var m=(lo+hi)>>1; if(samples[m][1]<y) lo=m+1; else hi=m;}
      return samples[lo][0];
    }
    function tick(){var t=target();drawn=reduce?t:lerp(drawn,t,0.085);path.style.strokeDashoffset=(len-drawn).toFixed(1);requestAnimationFrame(tick);}
    build();drawn=target();var rbT;function rebuild(){clearTimeout(rbT);rbT=setTimeout(build,300);}
    addEventListener('resize',rebuild);
    new ResizeObserver(rebuild).observe(document.querySelector('.page'));
    requestAnimationFrame(tick);
  }

  /* ---------- cuberto-style cursor ---------- */
  var fine=matchMedia('(pointer: fine)').matches;
  var cursorEl=document.getElementById('cursor');
  if(cursorEl&&fine){var cur=cursorEl;
    var mx=-100,my=-100,cx=-100,cy=-100;
    addEventListener('mousemove',function(e){mx=e.clientX;my=e.clientY;cur.classList.add('on');},{passive:true});
    document.addEventListener('mouseleave',function(){cur.classList.remove('on');});
    var upT;function up(){clearTimeout(upT);cur.classList.remove('is-down');setTimeout(function(){lastT=undefined;state(document.elementFromPoint(mx,my));},60);}
    addEventListener('mousedown',function(){cur.classList.add('is-down');clearTimeout(upT);upT=setTimeout(up,350);});
    ['mouseup','pointerup','pointercancel','dragend','drop','click','contextmenu','blur'].forEach(function(ev){addEventListener(ev,up,true);});
    addEventListener('blur',function(){cur.classList.remove('on','is-play','is-link');});
    document.addEventListener('visibilitychange',function(){up();cur.classList.remove('is-play','is-link');});
    (function loop(){var nx=lerp(cx,mx,0.22),ny=lerp(cy,my,0.22);if(Math.abs(nx-cx)>.05||Math.abs(ny-cy)>.05){cx=nx;cy=ny;cur.style.transform='translate3d('+cx+'px,'+cy+'px,0)';}requestAnimationFrame(loop);})();
    var lastT=null,qT=0;function state(target){
      if(target&&target.tagName==='IFRAME'){cur.classList.remove('on','is-play','is-link');return;}
      var t=target&&target.closest?target.closest('[data-cursor],a,button'):null;if(t===lastT)return;lastT=t;
      cur.classList.toggle('is-play',!!(t&&t.getAttribute('data-cursor')==='play'));
      cur.classList.toggle('is-link',!!(t&&!t.hasAttribute('data-cursor')));}
    document.addEventListener('mouseover',function(e){state(e.target);});
    addEventListener('mousemove',function(e){if(qT)return;qT=requestAnimationFrame(function(){qT=0;state(document.elementFromPoint(mx,my));});},{passive:true});
  }

  /* ---------- hero fallback tilt (if no WebGL) ---------- */

  /* ---------- details: expand in place (CSS grid-rows transition) ---------- */
  document.querySelectorAll('[data-details]').forEach(function(btn){
    var panel=document.getElementById(btn.getAttribute('aria-controls'));
    btn.addEventListener('click',function(){
      var open=btn.getAttribute('aria-expanded')==='true';
      btn.setAttribute('aria-expanded',!open);
      btn.querySelector('.lbl').textContent=open?'Details':'Close';
      panel.classList.toggle('open',!open);
      if(!open) track('details_open',{studio:btn.getAttribute('data-studio')||''});
    });
  });

  /* ---------- video modal ---------- */
  var modal=document.getElementById('vmodal');
  if(modal){
    var frame=modal.querySelector('.vframe');
    function open(src,title,extra){
      frame.innerHTML=src?'<iframe src="'+src+'" title="'+(title||'Showreel')+'" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen></iframe>':'';frame.hidden=!src;
      var old=modal.querySelector('.vinfo');if(old)old.remove();
      if(extra){modal.appendChild(extra);modal.classList.add('has-info');}else modal.classList.remove('has-info');
      modal.hidden=false;modal.scrollTop=0;document.body.style.overflow='hidden';requestAnimationFrame(function(){modal.classList.add('show');});
      ppAttach(src,title,extra);}
    /* ---------- video passport (AI analysis data, lazy-loaded) ---------- */
    var PPp=null;
    function ppLoad(){if(!PPp)PPp=fetch('/assets/passport.json?v=1796640000').then(function(r){return r.json();}).catch(function(){return null;});return PPp;}
    function ppEsc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
    function ppId(src){var m=/(?:embed\/|watch\?v=|youtu\.be\/)([\w-]{11})/.exec(src||'');return m&&m[1];}
    var PPC={h:'#FFC94D',p:'#CFC4FF',s:'#5B3BEB',f:'#2B1078',b:'#8B74F5',B:'#3F80FD',w:'#14A38B',u:'#E0457B',i:'#9FC2FF',r:'#1C0A45',t:'#FF8139',m:'#B9A9FF',e:'#7FD6C5',j:'#FFB4C8',d:'#6B5C99'};
    function ppRows(L){return L.map(function(x){var v=x[1];return '<div class="pp-row"><div class="pp-k">'+ppEsc(x[0])+'</div>'+(Array.isArray(v)?'<div class="pp-chips">'+v.map(function(c){return '<span class="pp-chip">'+ppEsc(c)+'</span>';}).join('')+'</div>':'<div class="pp-v">'+ppEsc(v)+'</div>')+'</div>';}).join('');}
    function ppHtml(p,M){
      var T=[['g','At a glance'],['s',p.t.an?'How it\u2019s made':(p.t.ai?'How it\u2019s made':'How it\u2019s shot')],['t','How it\u2019s told']].filter(function(x){return p.t[x[0]]&&p.t[x[0]].length;}),on=T.some(function(x){return x[0]==='s';})?'s':(T[0]||[''])[0];
      var h='<section class="pp" aria-label="Video passport"><div class="pp-head"><h4 class="pp-h">Video passport</h4><div class="pp-tabs" role="tablist">'+
        T.map(function(x){return '<button type="button" role="tab" class="pp-tab'+(x[0]===on?' on':'')+'" aria-selected="'+(x[0]===on)+'" data-pp="'+x[0]+'">'+x[1]+'</button>';}).join('')+'</div></div>';
      h+='<div class="pp-facts">'+p.f.map(function(x){return '<div class="pp-fact"><div class="pp-k">'+ppEsc(x[0])+'</div><b>'+ppEsc(x[1])+'</b></div>';}).join('')+'</div>';
      T.forEach(function(x){h+='<div class="pp-panel" role="tabpanel" data-pp="'+x[0]+'"'+(x[0]===on?'':' hidden')+'>'+ppRows(p.t[x[0]])+'</div>';});
      if(p.b&&p.b.length&&p.l){var seg='',seen={},leg='';p.b.forEach(function(b,i){var st=b[0],en=i+1<p.b.length?p.b[i+1][0]:p.l,w=Math.max(en-st,1),lab=M.bt[b[1]],c=PPC[b[1]]||'#E3DBFF';
          var mm=Math.floor(st/60)+':'+('0'+st%60).slice(-2);
          seg+='<span class="pp-seg" style="flex:'+w+' 1 0;background:'+(lab?c:'#E3DBFF')+'"'+(lab?' title="'+mm+' '+ppEsc(lab)+'"':'')+'></span>';
          if(lab&&!seen[b[1]]){seen[b[1]]=1;leg+='<span><i style="background:'+c+'"></i>'+ppEsc(lab)+' '+mm+'</span>';}});
        h+='<div class="pp-beats"><div class="pp-ribbon">'+seg+'</div><div class="pp-legend"><b>Story beats</b>'+leg+'</div></div>';}
      var sim=(p.sl||[]).map(function(i){var s=M.sl[i];return s?'<a class="pp-sim" href="'+s[0]+'" target="_blank" rel="noopener">'+ppEsc(s[1])+'</a>':'';}).join('');
      if(p.c||sim)h+='<div class="pp-foot">'+(p.c?'<div class="pp-cmp">'+p.c+'</div>':'<div></div>')+(sim?'<div class="pp-sims"><span>Find similar:</span>'+sim+'</div>':'')+'</div>';
      return h+'<p class="pp-note">Passport data comes from TCVP\u2019s AI analysis of the published video. <a href="/methodology/#video-analysis" target="_blank" rel="noopener">How we analyze videos</a></p></section>';}
    function ppAttach(src,title,extra){var id=ppId(src);if(!id)return;
      ppLoad().then(function(D){if(!D||!D.v[id]||modal.hidden)return;var fr=frame.querySelector('iframe');if(!fr||ppId(fr.getAttribute('src'))!==id)return;
        var host=extra&&extra.parentNode===modal?extra:null;
        if(!host){if(modal.querySelector('.vinfo'))return;host=document.createElement('div');host.className='vinfo vinfo-pp';host.innerHTML='<div class="vi-title">'+ppEsc(title||'')+'</div>';modal.appendChild(host);modal.classList.add('has-info');}
        var wrap=document.createElement('div');wrap.innerHTML=ppHtml(D.v[id],D.m);var sec=wrap.firstChild;
        var before=host.querySelector('.vi-note,.vi-brief');if(before)host.insertBefore(sec,before);else host.appendChild(sec);
        sec.addEventListener('click',function(e){var b=e.target.closest('.pp-tab');if(!b)return;var k=b.getAttribute('data-pp');
          sec.querySelectorAll('.pp-tab').forEach(function(x){var o=x===b;x.classList.toggle('on',o);x.setAttribute('aria-selected',o);});
          sec.querySelectorAll('.pp-panel').forEach(function(x){x.hidden=x.getAttribute('data-pp')!==k;});track('passport_tab',{tab:k});});
        track('passport_view',{id:id});});}
    function close(){modal.classList.remove('show');setTimeout(function(){modal.hidden=true;frame.innerHTML='';var o=modal.querySelector('.vinfo');if(o)o.remove();document.body.style.overflow='';},300);}
    window.tcvpModal={open:open,close:close};
    document.addEventListener('click',function(e){var el=e.target.closest('[data-video]');if(!el)return;
      var v=el.getAttribute('data-video');if(!v)return;e.preventDefault();open(v,el.getAttribute('data-title'));track(el.hasAttribute('data-price')?'price_video_play':'reel_play',{studio:el.getAttribute('data-studio')||''});});
    modal.addEventListener('click',function(e){if(e.target===modal||e.target.closest('.vclose'))close();});
    modal.addEventListener('mousedown',function(e){if(e.target.closest('.vinfo'))e.stopPropagation();});
    addEventListener('keydown',function(e){if(e.key==='Escape'&&!modal.hidden)close();});
  }

  /* ---------- feedback form ---------- */
  var fb=document.getElementById('fbform');
  if(fb){fb.addEventListener('submit',function(e){e.preventDefault();
    var st=fb.querySelector('.fb-status'),btn=fb.querySelector('button[type=submit]');
    if(fb.querySelector('[name=botcheck]').checked)return;
    var key=fb.getAttribute('data-key');
    if(!key||key.indexOf('PLACEHOLDER')>-1){st.textContent='The form is being connected — please try again shortly.';st.className='fb-status err';return;}
    btn.disabled=true;st.textContent='Sending…';st.className='fb-status';
    var data=Object.fromEntries(new FormData(fb).entries());data.access_key=key;data.subject='Top Corporate Video Productions — '+(data.topic||'feedback');data.from_name='topcorporatevideoproduction.com';
    fetch('https://api.web3forms.com/submit',{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(data)})
      .then(function(r){return r.json();}).then(function(j){if(j.success){fb.reset();st.textContent='Thank you — we read every message and reply within a few days.';st.className='fb-status ok';track('feedback_submit',{topic:data.topic||''});}else{throw 0;}})
      .catch(function(){st.textContent='Something went wrong. Please try again in a minute.';st.className='fb-status err';})
      .finally(function(){btn.disabled=false;});
  });}

  /* ---------- brief forms (reusable: ranking pages + the video pop-up on the prices page) ---------- */
  var BRIEF_API='https://tcvp-briefs.lava-media-usa.workers.dev/brief', TS_KEY='0x4AAAAAAGFxLy0uhEwTKJCC', t0=Date.now(), tsAsked=false, tsWait=[];
  function tsRender(f){var slot=f.querySelector('.cf-turnstile-slot');if(slot&&!slot.dataset.w&&window.turnstile){slot.dataset.w=turnstile.render(slot,{sitekey:TS_KEY,theme:f.getAttribute('data-theme')||'dark',size:'flexible',action:'brief'});}}
  function tsNeed(f){if(window.turnstile){tsRender(f);return;}tsWait.push(f);if(tsAsked)return;tsAsked=true;
    window.__tsReady=function(){tsWait.forEach(tsRender);tsWait=[];};
    var sc=document.createElement('script');sc.src='https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit&onload=__tsReady';sc.async=true;sc.defer=true;document.head.appendChild(sc);}
  function initBrief(f){
    var boxes=[].slice.call(f.querySelectorAll('input[name=studio]')),cnt=f.querySelector('.bf-count'),st=f.querySelector('.bf-status');
    function upd(){var n=boxes.filter(function(b){return b.checked;}).length;if(cnt)cnt.textContent='to '+n+' studio'+(n===1?'':'s');}
    f.querySelectorAll('.preset').forEach(function(p){p.addEventListener('click',function(){var n=+p.dataset.n;f.querySelectorAll('.preset').forEach(function(x){x.classList.toggle('on',x===p);});boxes.forEach(function(b,i){b.checked=!b.disabled&&i<n;});upd();});});
    boxes.forEach(function(b){b.addEventListener('change',function(){f.querySelectorAll('.preset').forEach(function(x){x.classList.remove('on');});upd();});});upd();
    tsNeed(f);
    f.addEventListener('submit',function(e){e.preventDefault();
      var fd=new FormData(f),sel=boxes.filter(function(b){return b.checked;}).map(function(b){return b.value;});
      if(!fd.get('name')||!fd.get('company')||!/^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(fd.get('email')||'')){st.textContent='Please fill in your name, company and a valid work email.';st.className='bf-status err';return;}
      if(!sel.length){st.textContent='Choose at least one studio.';st.className='bf-status err';return;}
      var slot=f.querySelector('.cf-turnstile-slot'),token=(window.turnstile&&slot&&slot.dataset.w)?turnstile.getResponse(slot.dataset.w):'';
      if(!token){st.textContent='Please complete the security check above.';st.className='bf-status err';return;}
      var btn=f.querySelector('button[type=submit]');btn.disabled=true;st.textContent='Sending…';st.className='bf-status';
      var details=(fd.get('vtype')?'Video type: '+fd.get('vtype')+'\n':'')+(f.getAttribute('data-context')?f.getAttribute('data-context')+'\n\n':'')+(fd.get('details')||'');
      fetch(BRIEF_API,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name:fd.get('name'),company:fd.get('company'),email:fd.get('email'),budget:fd.get('budget')||'',details:details,studios:sel,website:fd.get('website'),t0:t0,token:token,page:location.pathname,pageTitle:document.title})})
        .then(function(r){return r.json();}).then(function(j){
          if(j.ok){f.reset();upd();st.innerHTML='<b>Almost done!</b> Check your inbox and click the confirmation link — your brief goes out after that.';st.className='bf-status ok';track('brief_submit',{brief_type:'quick',studios:sel.length,source_page:location.pathname,form_place:f.closest('#vmodal')?'video_popup':'page_form',place:f.getAttribute('data-uid')||''});}
          else{var m={captcha:'Security check failed — please try again.',email:'Please use a valid work email address.',rate:'Too many briefs from this connection today — please try again tomorrow.',busy:'We are at today\'s limit — please try again tomorrow.',timing:'Please take a moment to review the form and send again.',studios:'Choose at least one studio.',fields:'Please fill in your name, company and a valid work email.',links:'Please remove extra links from your message.',content:'Your message looks like spam — please rephrase.'};st.textContent=m[j.error]||'Something went wrong — please try again.';st.className='bf-status err';}
        }).catch(function(){st.textContent='Network error — please try again.';st.className='bf-status err';})
        .finally(function(){btn.disabled=false;try{turnstile.reset(slot.dataset.w);}catch(e){}});
    });
  }
  window.tcvpBriefInit=initBrief;window.tcvpTsNeed=tsNeed;
  [].slice.call(document.querySelectorAll('.briefform')).forEach(initBrief);
  [].slice.call(document.querySelectorAll('.brief.folded')).forEach(function(sec){
    var b=sec.querySelector('.bf-unfold'),inn=sec.querySelector('.brief-in');
    function open(e){if(!sec.classList.contains('folded'))return;if(e)e.preventDefault();sec.classList.remove('folded');if(b)b.setAttribute('aria-expanded','true');
      var i=sec.querySelector('input[name=name]');if(i)setTimeout(function(){try{i.focus({preventScroll:true});}catch(_){i.focus();}},60);
      if(typeof track==='function')track('brief_unfold',{place:(sec.id||'').replace('brief-',''),page:location.pathname});}
    if(inn)inn.addEventListener('click',open);
  });

  /* ---------- mobile nav ---------- */
  var bg=document.querySelector('.burger'),mn=document.getElementById('mnav');
  if(bg&&mn){bg.addEventListener('click',function(){var o=bg.getAttribute('aria-expanded')!=='true';bg.setAttribute('aria-expanded',o);mn.classList.toggle('open',o);});}

  /* ---------- tiles, accordion ---------- */
  document.querySelectorAll('.tilerow').forEach(function(row){var tiles=[].slice.call(row.children);
    var tm=null;function act(t){tiles.forEach(function(x){x.classList.toggle('on',x===t);});}
    tiles.forEach(function(t){
      t.addEventListener('mouseenter',function(){clearTimeout(tm);if(t.classList.contains('on'))return;tm=setTimeout(function(){act(t);},110);});
      t.addEventListener('mouseleave',function(){clearTimeout(tm);});
      t.addEventListener('focus',function(){clearTimeout(tm);act(t);});});});
  document.querySelectorAll('.acc').forEach(function(a){a.addEventListener('click',function(){a.setAttribute('aria-expanded',a.getAttribute('aria-expanded')!=='true');});});

  /* ---------- reveal on scroll ---------- */
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{rootMargin:'0px 0px -8% 0px'});
  document.querySelectorAll('.rv').forEach(function(el){io.observe(el);});
})();
/* cover zoom for letterboxed thumbnails: '#z=1.33' on the image URL -> --z */
(function(){function ap(i){var s=i.getAttribute('src')||'',m=/#z=([\d.]+)/.exec(s),d=/[&#]dy=(-?[\d.]+)/.exec(s);if(m)i.style.setProperty('--z',m[1]);if(d)i.style.setProperty('--dy',d[1]+'%');}
document.querySelectorAll('img[src*="#z="]').forEach(ap);
new MutationObserver(function(ms){ms.forEach(function(m){m.addedNodes.forEach(function(n){if(n.nodeType!==1)return;if(n.tagName==='IMG')ap(n);else if(n.querySelectorAll)n.querySelectorAll('img[src*="#z="]').forEach(ap);});});}).observe(document.documentElement,{childList:true,subtree:true});})();

/* footer groups collapse on phones */
(function(){if(!matchMedia('(max-width:720px)').matches)return;document.querySelectorAll('.ftr-g[open]').forEach(function(d){d.removeAttribute('open');});})();
