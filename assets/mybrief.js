/* My brief page: saved videos + notes + short questions -> /shortlist on the brief Worker */
document.addEventListener('DOMContentLoaded',function(){
  var API='https://tcvp-briefs.lava-media-usa.workers.dev', SL=window.tcvpShortlist, ST=window.MB_STUDIOS||{}, TOP=window.MB_TOP||[], t0=Date.now();
  var form=document.getElementById('mb-form'), empty=document.getElementById('mb-empty'), vids=document.getElementById('mb-vids'), to=document.getElementById('mb-to'), INP=!!window.TCVP_INPAGE_BRIEF;
  if(!form)return;
  /* brief template pages: references are optional, links can be typed in */
  var refBox=form.querySelector('.mb-blk-refs'),refTa=null;
  if(INP&&refBox){var lb=document.createElement('label');lb.className='mb-reflinks';lb.innerHTML='Links to videos you like <span class="muted">(optional, one per line)</span><textarea id="mb-reflinks" maxlength="1200" placeholder="https://www.youtube.com/watch?v=… — what you like in it"></textarea>';refBox.appendChild(lb);refTa=lb.querySelector('textarea');}
  function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
  function track(e,p){try{window.gtag&&gtag('event',e,p||{});}catch(_){}}
  function data(){return SL?SL.data():{items:[],answers:{},contact:{}};}
  var q=new URLSearchParams(location.search);
  if(q.get('id')&&/^[a-z0-9]{12}$/.test(q.get('id'))){
    fetch(API+'/s/'+q.get('id')).then(function(r){return r.json();}).then(function(j){if(!j.ok)return;var b=j.brief,d=data();
      if(d.items.length&&!confirm('Replace the videos currently saved in this browser with the brief "'+b.company+'"?'))return;
      d.items=b.items.map(function(x,i){return {k:'b:'+i+':'+(x.u||x.em),t:x.t,c:x.c,d:x.d,sn:x.sn,th:x.th,em:x.em,u:x.u,note:x.note};});d.answers=b.answers||{};d.contact=Object.assign({},d.contact,{name:b.name,company:b.company});
      SL.set(d);history.replaceState(null,'','/my-brief/');draw();}).catch(function(){});
  }
  function draw(){
    var d=data();empty.hidden=INP||!!d.items.length;form.hidden=!INP&&!d.items.length;if(!d.items.length&&!INP){plain();return;}
    if(refTa){if(!refTa._set){refTa.value=d.reflinks||'';refTa._set=1;}refTa.parentNode.hidden=!!d.items.length;}
    vids.innerHTML=d.items.map(function(x,i){return '<article class="mb-v" data-k="'+esc(x.k)+'">'+
      '<a class="tp-thumb mb-play" data-cursor="play" href="'+esc(x.u||'#')+'" target="_blank" rel="noopener nofollow" data-i="'+i+'">'+(x.th?'<img src="'+esc(x.th)+'" alt="'+esc(x.t)+'" loading="lazy" referrerpolicy="no-referrer" onerror="this.remove()">':'')+'<span class="tp-n disp">'+(i+1)+'</span><span class="tp-play" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24"><path d="M7 4l13 8-13 8z" fill="currentColor"/></svg></span></a>'+
      '<div><button type="button" class="mb-rm" data-k="'+esc(x.k)+'">Remove ✕</button><h3>'+esc(x.t)+'</h3><div class="mb-by">'+(x.sn?'by '+esc(x.sn):'')+(x.c&&x.t.indexOf(x.c)<0?' · client: '+esc(x.c):'')+'</div>'+
      '<label>What do you like about this video?<textarea data-note="'+esc(x.k)+'" maxlength="600" placeholder="e.g. the pace and music, how the product UI is animated, real customers on camera">'+esc(x.note||'')+'</textarea></label></div></article>';}).join('');
    vids.querySelectorAll('img[src*="#z="]').forEach(function(im){var s=im.getAttribute('src'),m=/#z=([\d.]+)/.exec(s),dy=/[&#]dy=(-?[\d.]+)/.exec(s);if(m)im.style.setProperty('--z',m[1]);if(dy)im.style.setProperty('--dy',dy[1]+'%');});
    var a=d.answers||{},c=d.contact||{};
    form.querySelectorAll('[data-a]').forEach(function(el){if(!el._set){el.value=a[el.getAttribute('data-a')]||el.getAttribute('data-pre')||'';el._set=1;}});
    ['name','company','email'].forEach(function(k){var el=form.elements[k];if(el&&!el._set){el.value=c[k]||'';el._set=1;}});
    form.querySelectorAll('.mb-chips[data-c]').forEach(function(g){var wh=(a[g.dataset.c]||'').split(', ').filter(Boolean);g.querySelectorAll('button').forEach(function(b){b.classList.toggle('on',wh.indexOf(b.dataset.v)>=0);});});
    wSync();recips();plain();
  }
  function recips(){
    var d=data(),makers=[],seen={};
    d.items.forEach(function(x){if(x.d&&ST[x.d]&&ST[x.d].e&&!seen[x.d]){seen[x.d]=1;makers.push(x.d);}});
    var top=TOP.filter(function(dm){return !seen[dm];});
    var prev={};to.querySelectorAll('input[name=studio]').forEach(function(b){prev[b.value]=b.checked;});
    var had=Object.keys(prev).length;
    function row(dm,why,on){var s=ST[dm]||{n:dm,r:999};var c=had?(prev[dm]!==undefined?prev[dm]:false):on;return '<label class="mb-st"><input type="checkbox" name="studio" value="'+esc(dm)+'"'+(c?' checked':'')+'> '+esc(s.n)+' <em>'+why+(s.r<=20?' · #'+s.r+' in the 2026 ranking':'')+'</em></label>';}
    var h='<label style="margin-bottom:10px">Send it to studios (optional)</label>';
    h+=makers.map(function(dm){var n=d.items.filter(function(x){return x.d===dm;}).length;return row(dm,'made '+(n>1?n+' of your videos':'one of your videos'),true);}).join('');
    h+=top.slice(0,3).map(function(dm){return row(dm,'top studio',true);}).join('');
    if(top.length>3) h+='<details class="vi-more"><summary>Send to more top studios</summary><div class="vi-presets">'+[5,10,15].filter(function(n){return n<=top.length;}).map(function(n){return '<button type="button" class="vi-preset" data-n="'+n+'">Top '+n+'</button>';}).join('')+'</div>'+top.slice(3,15).map(function(dm){return row(dm,'top studio',false);}).join('')+'</details>';
    h+='<p class="mb-legal" style="margin-top:6px">Untick all to just get your brief page and PDF and share it yourself.</p>';
    to.innerHTML=h;label();
  }
  function sel(){return [].slice.call(to.querySelectorAll('input[name=studio]:checked')).map(function(b){return b.value;});}
  function label(){var n=sel().length;document.getElementById('mb-submit').textContent=n?'Send to '+n+' studio'+(n>1?'s':'')+' & get my brief':'Get my brief link & PDF';}
  function saveForm(){var d=data();d.answers=d.answers||{};form.querySelectorAll('[data-a]').forEach(function(el){d.answers[el.getAttribute('data-a')]=el.value;});
    form.querySelectorAll('.mb-chips[data-c]').forEach(function(g){d.answers[g.dataset.c]=[].slice.call(g.querySelectorAll('button.on')).map(function(b){return b.dataset.v;}).join(', ');});
    d.contact={name:form.elements.name.value,company:form.elements.company.value,email:form.elements.email.value};
    vids.querySelectorAll('textarea[data-note]').forEach(function(t){var x=d.items.filter(function(i){return i.k===t.getAttribute('data-note');})[0];if(x)x.note=t.value;});
    if(refTa)d.reflinks=refTa.value;
    try{localStorage.setItem('tcvp_brief_v1',JSON.stringify(d));}catch(e){}plain();}
  /* plain-text version of the brief (live template + copy button) */
  var FL=window.MB_FIELDS||[];
  function txt(){var d=data(),a=d.answers||{},c=d.contact||{},L=[];
    L.push((window.MB_TITLE||'VIDEO BRIEF')+(c.company?' — '+c.company:''));if(c.name)L.push('Prepared by '+c.name+(c.company?', '+c.company:''));L.push('');
    FL.forEach(function(f){
      if(f.refs){L.push(f.h.toUpperCase()+':');if(!d.items.length){var rl=refLines(d);if(rl.length)rl.forEach(function(x,i){L.push((i+1)+'. '+x.u+(x.note?' — what I like: '+x.note:''));});else L.push('1. (link) — what I like:');}d.items.forEach(function(x,i){L.push((i+1)+'. '+x.t+(x.sn?' — by '+x.sn:'')+(x.u||x.em?' — '+(x.u||x.em):''));L.push('   What I like: '+(x.note||''));});L.push('');return;}
      var v=f.keys.map(function(k){return (a[k]||'').trim();}).filter(Boolean).join(' · ');L.push(f.h.toUpperCase()+': '+v);L.push('');});
    return L.join('\n').replace(/\n+$/,'')+'\n';}
  function refLines(d){return String(d.reflinks||'').split('\n').map(function(l){var m=/https:\/\/[^\s"'<>]+/.exec(l);return m?{u:m[0].slice(0,400),note:l.replace(m[0],'').replace(/^[\s—–:-]+/,'').trim().slice(0,600)}:null;}).filter(Boolean).slice(0,6);}
  function plain(){var p=document.getElementById('bp-plain');if(p)p.textContent=txt();var n=document.getElementById('mb-refs-n');if(n){var k=data().items.length;n.textContent=k?k+' saved.':(INP?'None saved yet: press ♡ Save on videos above, paste links below, or skip it.':'None saved yet.');}}
  /* evaluation criteria sliders: must total 100% */
  function wBox(){return form.querySelector('.mb-w');}
  function wSl(b){return [].slice.call(b.querySelectorAll('input[type=range]'));}
  function wSum(b){return wSl(b).reduce(function(a,r){return a+(+r.value);},0);}
  function wShow(b,save){var sum=wSum(b),h=b.querySelector('input[type=hidden]');
    wSl(b).forEach(function(r){r.nextElementSibling.textContent=r.value+'%';r.style.setProperty('--p',(r.value/60*100)+'%');});
    h.value=wSl(b).filter(function(r){return +r.value>0;}).sort(function(x,y){return y.value-x.value;}).map(function(r){return r.dataset.l+' '+r.value+'%';}).join(' · ');
    var ok=sum===100;b.classList.toggle('ok',ok);b.classList.toggle('bad',!ok);b.querySelector('.mb-wsum').textContent=sum+'%';
    b.querySelector('.mb-wmsg').textContent=ok?'✓ Adds up to 100%':(sum>100?'Over by '+(sum-100)+' points — lower some weights':(100-sum)+' points short — raise some weights');
    b.querySelector('.mb-wbal').hidden=ok;if(save)saveForm();}
  function wParse(b){var h=b.querySelector('input[type=hidden]'),t=h.value||'';if(!t)return;var m={};t.split(' · ').forEach(function(p){var x=/^(.*) (\d+)%$/.exec(p.trim());if(x)m[x[1]]=+x[2];});
    if(!Object.keys(m).length)return;wSl(b).forEach(function(r){r.value=m[r.dataset.l]||0;});}
  function wInit(){var b=wBox();if(!b||b._w)return;b._w=1;wSl(b).forEach(function(r){r.dataset.d=r.value;});
    b.addEventListener('input',function(e){if(e.target.type==='range'){e.stopPropagation();wShow(b,true);}});
    b.querySelector('.mb-wbal').addEventListener('click',function(){var R=wSl(b),s=wSum(b);if(!s){R.forEach(function(r){r.value=r.dataset.d;});}else{R.forEach(function(r){r.value=Math.round(r.value/s*100/5)*5;});var d=100-wSum(b);if(d){var big=R.reduce(function(a,r){return +r.value>+a.value?r:a;});big.value=Math.max(0,+big.value+d);}}wShow(b,true);});
    b.querySelector('.mb-wrs').addEventListener('click',function(){wSl(b).forEach(function(r){r.value=r.dataset.d;});wShow(b,true);});}
  function wSync(){var b=wBox();if(!b)return;wInit();wParse(b);wShow(b,false);}
  window.tcvpBriefText=txt;
  form.addEventListener('click',function(e){var b=e.target.closest('.mb-tipb');form.querySelectorAll('.mb-tip.open').forEach(function(t){if(!b||t!==b.parentNode){t.classList.remove('open');t.querySelector('.mb-tipb').setAttribute('aria-expanded','false');}});if(b){var o=b.parentNode.classList.toggle('open');b.setAttribute('aria-expanded',o);}});
  var cpb=document.getElementById('mb-copy');if(cpb)cpb.addEventListener('click',function(){saveForm();var t=txt();(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){cpb.textContent='Copied ✓';setTimeout(function(){cpb.textContent='Copy brief as text';},1600);}).catch(function(){window.prompt('Copy your brief:',t);});track('brief_copy_text');});
  form.addEventListener('input',function(){clearTimeout(form._t);form._t=setTimeout(saveForm,300);});
  form.addEventListener('change',function(e){if(e.target.name==='studio'){to.querySelectorAll('.vi-preset').forEach(function(x){x.classList.remove('on');});label();}});
  form.addEventListener('click',function(e){var b=e.target.closest('.mb-chips[data-c] button');if(!b)return;b.classList.toggle('on');saveForm();});
  to.addEventListener('click',function(e){var b=e.target.closest('.vi-preset');if(!b)return;var n=+b.dataset.n,i=0;to.querySelectorAll('.vi-preset').forEach(function(x){x.classList.toggle('on',x===b);});
    to.querySelectorAll('label.mb-st input').forEach(function(c){var mk=/made /.test(c.parentNode.textContent);if(mk)return;c.checked=i<n;i++;});label();});
  vids.addEventListener('click',function(e){var rm=e.target.closest('.mb-rm');if(rm){saveForm();SL.remove(rm.dataset.k);draw();return;}
    var a=e.target.closest('.mb-play');if(a&&window.tcvpModal){var x=data().items[+a.dataset.i];if(x&&x.em){e.preventDefault();tcvpModal.open(x.em,x.t);}}});
  document.addEventListener('tcvp:brief',function(){if(!form.hidden)saveForm();draw();});
  window.addEventListener('storage',function(e){if(e.key!=='tcvp_brief_v1')return;var before=vids.querySelectorAll('.mb-v').length;if(!form.hidden)saveForm();draw();
    var after=vids.querySelectorAll('.mb-v').length;if(after>before){var v=vids.querySelectorAll('.mb-v')[after-1];if(v){v.classList.add('mb-new');setTimeout(function(){v.classList.remove('mb-new');},2400);}}});
  /* opened automatically after the first save on another page */
  if(q.get('from')==='save'&&!INP){history.replaceState(null,'','/my-brief/');var bn=document.createElement('div');bn.className='mb-live';bn.setAttribute('role','status');
    bn.innerHTML='<div><b>Your brief is open in this tab.</b> Keep browsing in the other tab: every video you save there appears here automatically. When you are ready, add a line on what you like in each and send the brief.</div><button type="button" class="btn btn-ghost btn-sm">Keep browsing</button>';
    var host=form.hidden?empty:form;host.parentNode.insertBefore(bn,host);
    bn.querySelector('button').addEventListener('click',function(){try{if(window.opener&&!window.opener.closed){window.opener.focus();return;}}catch(_){}location.href='/';});
    try{if(window.opener)window.opener.focus();}catch(_){}track('brief_tab_view');}
  draw();
  if(window.tcvpTsNeed)tcvpTsNeed(form);
  form.addEventListener('submit',function(e){e.preventDefault();saveForm();
    var wb=wBox();if(wb&&wSum(wb)!==100){var st0=form.querySelector('.bf-status');st0.textContent='Evaluation criteria must add up to 100% (now '+wSum(wb)+'%). Adjust the sliders or press “Balance to 100%”.';st0.className='bf-status err';wb.scrollIntoView({behavior:'smooth',block:'center'});return;}
    var d=data(),st=form.querySelector('.bf-status'),c=d.contact;
    if(!c.name||!c.company||!/^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(c.email||'')){st.textContent='Please fill in your name, company and a valid work email.';st.className='bf-status err';return;}
    var slot=form.querySelector('.cf-turnstile-slot'),token=(window.turnstile&&slot&&slot.dataset.w)?turnstile.getResponse(slot.dataset.w):'';
    if(!token){st.textContent='Please complete the security check above.';st.className='bf-status err';return;}
    var items=d.items.map(function(x){return {t:x.t,c:x.c,sn:x.sn,d:x.d,u:x.u,th:x.th||'',em:x.em,note:x.note||''};});
    if(!items.length&&INP){items=refLines(d).map(function(x,i){return {t:'Reference link '+(i+1),c:'',sn:'',d:'',u:x.u,th:'',em:'',note:x.note};});
      if(!items.length)items=[{t:'No reference videos yet: ask the client for examples',c:'',sn:'',d:'',u:location.origin+location.pathname,th:'',em:'',note:''}];}
    var btn=document.getElementById('mb-submit');btn.disabled=true;st.textContent='Sending…';st.className='bf-status';var s=sel();
    fetch(API+'/shortlist',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name:c.name,company:c.company,email:c.email,items:items,answers:d.answers,studios:s,website:form.elements.website.value,t0:t0,token:token})})
      .then(function(r){return r.json();}).then(function(j){
        if(j.ok){st.innerHTML='<b>Almost done!</b> Check your inbox and click the confirmation link — '+(s.length?'your brief goes to '+s.length+' studio'+(s.length>1?'s':'')+' after that, and ':'')+'you get your brief page and PDF.';st.className='bf-status ok';track('shortlist_submit',{brief_type:'full',videos:d.items.length,typed_links:d.items.length?0:refLines(d).length,studios:s.length,source_page:location.pathname,form:(location.pathname.indexOf('rfp')>=0?'rfp':location.pathname.replace(/\//g,'')||'my-brief')});}
        else{var m={captcha:'Security check failed — please try again.',email:'Please use a valid work email address.',rate:'Too many requests from this connection today — please try again tomorrow.',timing:'Please take a moment to review and send again.',fields:'Please fill in your name, company and a valid work email.',items:'Save at least one video first.',content:'Your text looks like spam — please rephrase.',size:'Your brief is too long — please shorten the notes.'};st.textContent=m[j.error]||'Something went wrong — please try again.';st.className='bf-status err';}
      }).catch(function(){st.textContent='Network error — please try again.';st.className='bf-status err';})
      .finally(function(){btn.disabled=false;try{turnstile.reset(slot.dataset.w);}catch(_){}});
  });
});
