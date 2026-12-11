/* City rankings: work pop-ups (video + save to brief + send brief to this studio), card "Send brief" pop-up. Data: window.CR_DATA. */
(function(){
  var D=window.CR_DATA;if(!D)return;
  function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
  function track(e,p){try{window.gtag&&gtag('event',e,p||{});}catch(_){}}
  var LAVA='lavamedia.us';
  function rows(S){
    var h='';
    if(!S){var withE=D.st.filter(function(o){return o.e;});
      h+=withE.slice(0,3).map(function(o){return '<label><input type="checkbox" name="studio" value="'+esc(o.d)+'" checked> '+esc(o.n)+' <em>#'+o.r+' in '+esc(D.city)+'</em></label>';}).join('');
      if(withE.length>3)h+='<details class="vi-more"><summary>More studios in '+esc(D.city)+'</summary>'+withE.slice(3).map(function(o){return '<label><input type="checkbox" name="studio" value="'+esc(o.d)+'"> '+esc(o.n)+' <em>#'+o.r+' in '+esc(D.city)+'</em></label>';}).join('')+'</details>';
      S={d:'',n:''};}
    else if(S.e)h+='<label><input type="checkbox" name="studio" value="'+esc(S.d)+'" checked> '+esc(S.n)+' <em>#'+S.r+' in '+esc(D.city)+'</em></label>';
    else h+='<p class="vi-nomail">We have no public email for '+esc(S.n)+', so we can’t forward your brief to them. <a href="'+esc(S.u)+'" target="_blank" rel="noopener" data-studio="'+esc(S.n)+'" data-place="city-popup">Contact them on their site ↗</a></p>';
    if(S.d!==LAVA)h+='<label><input type="checkbox" name="studio" value="'+LAVA+'" checked> Lava Media <em>#'+D.lavaRank+' in the national Top 20 · publisher of this ranking</em></label>';
    var more=(D.top20||[]).filter(function(o){return o.d!==LAVA&&o.d!==S.d;});
    if(more.length)h+='<details class="vi-more"><summary>Also send to studios from the national Top 20</summary>'+
      more.map(function(o){return '<label><input type="checkbox" name="studio" value="'+esc(o.d)+'"> '+esc(o.n)+' <em>#'+o.r+' in the national Top 20</em></label>';}).join('')+'</details>';
    return h;}
  function form(S,ctx,msg){
    return '<form class="vi-brief briefform" data-uid="city-'+esc(D.slug)+'" data-theme="light" data-context="'+esc(ctx)+'" novalidate>'+
      '<div class="bf-row"><label>Your name<input name="name" autocomplete="name" required maxlength="80"></label><label>Company<input name="company" autocomplete="organization" required maxlength="120"></label></div>'+
      '<label>Work email<input name="email" type="email" autocomplete="email" required maxlength="160"></label>'+
      '<label>Message<textarea name="details" maxlength="1500" placeholder="What do you need, by when, and roughly what budget?">'+esc(msg)+'</textarea></label>'+
      '<div class="vi-to"><h4>Send to</h4>'+rows(S)+'</div>'+
      '<input type="text" name="website" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true"><div class="cf-turnstile-slot"></div>'+
      '<div class="bf-foot"><button type="submit" class="btn btn-dark">Send brief <span class="bf-count"></span></button><span class="bf-status" role="status" aria-live="polite"></span></div>'+
      '<p class="bf-legal">You will get an email to confirm before anything is sent. Your brief goes only to the studios you tick; a copy goes to the publisher of this ranking, Lava Media. We never sell your data.</p></form>';}
  function initForm(el){var f=el.querySelector('form');if(f&&!f._init){f._init=1;window.tcvpBriefInit&&window.tcvpBriefInit(f);}}
  function popupCity(){
    var el=document.createElement('div');el.className='vinfo brief-open';
    el.innerHTML='<div class="vi-top"><div><div class="vi-basis" style="font-size:13px">Free · takes 30 seconds</div></div></div><div class="vi-title">Send your brief to the top studios in '+esc(D.city)+'</div><div class="vi-studio">They reply to you directly — no middlemen, no fees.</div>'+form(null,'Re: '+D.city+' corporate video ranking — '+document.title,'');
    window.tcvpModal.open('','Send a brief',el);initForm(el);track('city_brief_open',{studio:'',from:'hero'});}
  function popup(si,wi){
    var S=D.st[si],v=wi==null?null:(wi==='reel'?S.reel:S.best[wi]);if(!S)return;
    var el=document.createElement('div');el.className='vinfo';
    var t=v?v.t:('Send a brief to '+S.n);
    var meta=v?[v.c?'Client: '+v.c:'',v.y||'',wi==='reel'?(S.reel.isreel===false?'Featured work':'Showreel'):''].filter(Boolean).join(' · '):'';
    el.innerHTML='<div class="vi-top"><div><div class="vi-basis" style="font-size:13px">'+(v?'Real client work':'Free · takes 30 seconds')+'</div></div>'+
      '<div class="vi-actions">'+(v?'<button type="button" class="btn btn-dark vi-open">Send a brief to '+esc(S.n)+'</button>':'')+
      '<a class="btn btn-ghost" href="'+esc(S.u)+'" target="_blank" rel="noopener" data-studio="'+esc(S.n)+'" data-place="city-popup">'+esc(S.n)+' site ↗</a></div></div>'+
      '<div class="vi-title">'+esc(t)+'</div>'+(meta?'<div class="vi-meta">'+esc(meta)+'</div>':'')+
      '<div class="vi-studio">'+(v?'Made by ':'')+esc(S.n)+' · #'+S.r+' in '+esc(D.city)+' · score '+esc(S.s)+'</div>'+
      form(S,v?('Re: video “'+t+'” by '+S.n+' — seen on '+document.title):('Re: '+S.n+' — seen on '+document.title),
        v?('I’d like a video similar to “'+t+'”. '):'');
    if(v&&window.tcvpShortlist){var ac=el.querySelector('.vi-actions');ac.insertBefore(tcvpShortlist.button({k:'c:'+v.em,t:t,c:v.c||'',d:S.d,sn:S.n,th:v.th||'',em:v.em,u:v.u||v.em}),ac.firstChild);}
    if(v){var ob=el.querySelector('.vi-open');ob.addEventListener('click',function(){el.classList.add('brief-open');ob.remove();initForm(el);
      setTimeout(function(){el.scrollIntoView({behavior:'smooth',block:'nearest'});var i=el.querySelector('input[name=name]');if(i)i.focus();},50);track('city_brief_open',{studio:S.n,from:'video'});});}
    else el.classList.add('brief-open');
    window.tcvpModal.open(v?(v.em+(v.em.indexOf('?')<0?'?':'&')+'autoplay=1'):'',t,el);
    if(!v){initForm(el);track('city_brief_open',{studio:S.n,from:'card'});}
    else track(wi==='reel'?'reel_play':'city_work_open',{studio:S.n});
  }
  document.addEventListener('click',function(e){
    var a=e.target.closest('[data-cr]');if(!a||!window.tcvpModal)return;e.preventDefault();
    var p=a.getAttribute('data-cr').split(':');popup(+p[0],p[1]==='b'?null:(p[1]==='r'?'reel':+p[1]));
  });
  document.querySelectorAll('[data-details][data-lbl]').forEach(function(b){b.addEventListener('click',function(){setTimeout(function(){var l=b.querySelector('.lbl');if(l)l.textContent=b.getAttribute('aria-expanded')==='true'?'Close':b.getAttribute('data-lbl');},0);});});
  /* hero CTA: send to the top studios of this city */
  var cta=document.getElementById('cr-top-brief');
  if(cta)cta.addEventListener('click',function(e){e.preventDefault();popupCity();});
})();
