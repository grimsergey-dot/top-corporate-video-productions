/* Video script timer: counts spoken words in the browser (nothing is sent) and estimates finished-video length
   from the measured pace of real corporate videos (window.ST_DATA, built from TCVP's video analysis). */
(function(){
  var D=window.ST_DATA;if(!D)return;
  var $=function(id){return document.getElementById(id);};
  var tx=$('st-text'),wn=$('st-words'),ty=$('st-type'),dv=$('st-deliv'),gl=$('st-goal'),out=$('st-out');
  function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
  function track(e,p){try{window.gtag&&gtag('event',e,p||{});}catch(_){}}
  function mmss(s){s=Math.round(s);return Math.floor(s/60)+':'+('0'+s%60).slice(-2);}
  var SKIP=/^\s*(SUPER|TEXT|ON[- ]SCREEN|OST|GFX|GRAPHIC|GRAPHICS|SFX|MUSIC|VISUAL|VISUALS|CUT TO|FADE|SCENE|SHOT|B-?ROLL|LOWER THIRD|TITLE|CARD)\b[^:]*:/i;
  function count(t){
    var lines=t.split(/\n/),n=0,first=0,firstDone=false,cur=0;
    lines.forEach(function(l){
      if(SKIP.test(l)){return;}
      l=l.replace(/\[[^\]]*\]|\([^)]*\)|\{[^}]*\}/g,' ').replace(/^\s*[A-Z][A-Z .'-]{1,30}:\s*/,' ');
      var m=l.match(/[\p{L}\p{N}][\p{L}\p{N}'’\-]*/gu),k=m?m.length:0;n+=k;
      if(!firstDone){cur+=k;if(!l.trim()&&cur>0){first=cur;firstDone=true;}}
    });
    if(!firstDone)first=cur;
    return {n:n,first:first};
  }
  function pace(t,d){
    var T=D.types[t],c=t&&d?D.combo[t+'|'+d]:null;
    if(c)return {p:c,src:c.n+' '+T.pl+' with '+D.deliv[d].label.toLowerCase().replace(/ \(.*\)/,'')};
    if(T&&T.pace)return {p:T.pace,src:T.pace.n+' '+T.pl};
    if(d&&D.deliv[d].pace)return {p:D.deliv[d].pace,src:D.deliv[d].pace.n+' videos with '+D.deliv[d].label.toLowerCase().replace(/ \(.*\)/,'')};
    return {p:D.all,src:D.all.n+' corporate videos'};
  }
  function lenRank(dec,s){var i=0;while(i<dec.length&&s>dec[i])i++;return i*10;}
  var last='';
  function render(){
    var t=ty.value,d=dv.value,g=+gl.value||0,c=count(tx.value||''),words=c.n;
    if(!words&&+wn.value>0){words=+wn.value;c.first=0;}
    var P=pace(t,d),p=P.p,T=D.types[t],L=T?T.len:D.lenall,h='';
    var label=T?T.label.toLowerCase():'corporate video',plural=T?T.pl:'corporate videos';
    if(!words&&!g){out.innerHTML='<div class="st-empty"><b>Paste a script or enter a word count.</b><span>The pace for '+esc(plural)+' in our data is <b>'+p.med+'</b> words per minute (middle half '+p.p25+'–'+p.p75+'), based on '+esc(P.src)+'.</span></div>';return;}
    if(words){
      var mid=words/p.med*60,fast=words/p.p75*60,slow=words/p.p25*60;
      h+='<div class="st-big"><div><span class="st-k">Finished video</span><b>'+mmss(mid)+'</b><span class="st-rng">likely '+mmss(fast)+'–'+mmss(slow)+'</span></div><div class="st-wc"><b>'+words+'</b><span>spoken words</span></div></div>';
      h+='<p class="st-src">At '+p.med+' words per minute, the median pace of '+esc(P.src)+' we analyzed.</p>';
      var rk=lenRank(L.dec,mid),cmp=rk>=90?'Longer than at least 90%':(rk>=60?'Longer than about '+rk+'%':(rk===0?'Shorter than at least 90%':(rk<=40?'Shorter than about '+(100-rk)+'%':'About the typical length')));
      var pos=Math.max(2,Math.min(98,(mid-L.dec[0])/(L.dec[8]-L.dec[0])*80+10));
      h+='<div class="st-cmp"><div class="st-k">Compared with real '+esc(plural)+'</div><div class="st-bar"><span class="st-iqr" style="left:'+((L.p25-L.dec[0])/(L.dec[8]-L.dec[0])*80+10)+'%;width:'+((L.p75-L.p25)/(L.dec[8]-L.dec[0])*80)+'%"></span><span class="st-mk" style="left:'+pos+'%"></span></div><div class="st-bl"><span>'+mmss(L.dec[0])+'</span><span>typical '+mmss(L.p25)+'–'+mmss(L.p75)+'</span><span>'+mmss(L.dec[8])+'</span></div><p>'+cmp+(rk>=60||rk<=40?' of the '+L.n+' '+esc(plural)+' in our data.':' for '+esc(plural)+' in our data (median '+mmss(L.med)+').')+'</p></div>';
    }
    if(g){
      var lo=Math.round(g*p.p25/60),hi=Math.round(g*p.p75/60),md=Math.round(g*p.med/60),hi90=Math.round(g*p.p90/60);
      var msg='To fit <b>'+mmss(g)+'</b>: <b>'+lo+'–'+hi+'</b> words (aim for about '+md+').';
      if(words>hi90)msg+=' <span class="st-warn">Your script has '+words+' words, more than 90% of real '+esc(plural)+' would fit into '+mmss(g)+'. Cut about '+(words-hi)+' words.</span>';
      else if(words>hi)msg+=' Cut about '+(words-hi)+' words, or the voice will sound rushed.';
      else if(words&&words<lo)msg+=' You have room for about '+(lo-words)+' more words.';
      h+='<div class="st-goal">'+msg+'</div>';
    }
    var W=g?Math.round(g*p.med/60):words,dur=g?g:words/p.med*60;
    if(T&&T.shares&&W){
      var sh=T.shares,gs=D.groups.filter(function(x){return sh[x[0]];});
      h+='<div class="st-parts"><div class="st-k">Word budget by part'+(g?' for '+mmss(g):'')+', from the structure of '+T.nb+' real '+esc(plural)+'</div>'+gs.map(function(x){var f=sh[x[0]],w=Math.round(W*f);return '<div class="st-pr"><span>'+esc(x[1])+'</span><i style="width:'+Math.max(4,f*100)+'%"></i><b>~'+w+' words · '+mmss(dur*f)+'</b></div>';}).join('')+'</div>';
    }
    var tips=[];
    if(T&&T.hook&&c.first){var hw=Math.round(T.hook*p.med/60);if(c.first>hw*1.5)tips.push('Your opening paragraph has '+c.first+' words. In '+esc(plural)+', the hook typically ends by second '+T.hook+', about '+hw+' words.');}
    if(T&&T.cpm&&dur)tips.push('Expect roughly '+Math.max(1,Math.round(T.cpm*dur/60))+' cuts at the typical edit pace of '+esc(plural)+' ('+T.cpm+' per minute).');
    if(tips.length)h+='<ul class="st-tips">'+tips.map(function(x){return '<li>'+x+'</li>';}).join('')+'</ul>';
    if(T&&T.ex&&T.ex.length&&dur){
      var ex=T.ex.slice().sort(function(a,b){return Math.abs(a[3]-dur)/dur+Math.abs(a[4]-p.med)/p.med-(Math.abs(b[3]-dur)/dur+Math.abs(b[4]-p.med)/p.med);}).slice(0,3);
      h+='<div class="st-ex"><div class="st-k">Real '+esc(plural)+' of a similar length</div><div class="st-exg">'+ex.map(function(e){return '<a class="st-ev" href="https://www.youtube.com/watch?v='+e[0]+'" data-video="https://www.youtube-nocookie.com/embed/'+e[0]+'?autoplay=1&rel=0" data-title="'+esc(e[1])+'" target="_blank" rel="noopener nofollow"><img src="https://i.ytimg.com/vi/'+e[0]+'/hqdefault.jpg" alt="" loading="lazy" referrerpolicy="no-referrer"><span><b>'+esc(e[1])+'</b><em>'+esc(e[2])+' · '+mmss(e[3])+' · '+e[4]+' wpm</em></span></a>';}).join('')+'</div></div>';
    }
    h+='<div class="st-cta">'+(T?'<a href="'+T.price+'" target="_blank" rel="noopener">What '+esc(plural)+' cost →</a>':'<a href="/corporate-video-prices/" target="_blank" rel="noopener">What corporate videos cost →</a>')+'<a class="btn btn-dark btn-sm" href="#brief-examples" id="st-brief">Get quotes for this video</a></div>'+(words&&c.n?'<a class="st-sb" href="/video-storyboard-template/" id="st-tosb">Turn this script into a storyboard →</a>':'');
    out.innerHTML=h;
    if(words>0){var bw=$('st-brief-wrap');if(bw&&bw.hidden){bw.hidden=false;track('script_timer_brief_shown');}}
    attach(c.n,words?words/p.med*60:0,label);
    var vt=document.querySelector('#st-brief-wrap input[name=vtype]');
    if(vt&&!vt.dataset.touched){if(!vt._st){vt._st=1;vt.addEventListener('input',function(){vt.dataset.touched=1;});}
      vt.value=(T?T.label:'Video')+(words?', about '+mmss(words/p.med*60):(g?', '+mmss(g):''));}
    var key=t+'|'+d+'|'+g+'|'+(words>0);if(key!==last){last=key;track('script_timer',{type:t||'other',deliv:d||'',goal:g,has_words:words>0});}
  }
  /* attach the script to the brief (only if the person keeps the box ticked) */
  var MAXS=6000;
  function attach(n,sec,label){
    var f=document.querySelector('#st-brief-wrap form.briefform');if(!f)return;
    var box=document.getElementById('st-att');
    if(!box){var foot=f.querySelector('.bf-foot');if(!foot)return;
      box=document.createElement('label');box.id='st-att';box.className='st-att';
      box.innerHTML='<input type="checkbox" id="st-att-cb" checked><span>Attach my script (<b id="st-att-n">0</b> words) to this brief. It is sent only when you submit and confirm the brief, and only to the studios you select and the publisher, as described below.</span>';
      foot.parentNode.insertBefore(box,foot);
      document.getElementById('st-att-cb').addEventListener('change',function(){render();track('script_timer_attach',{on:this.checked});});}
    box.hidden=!n;document.getElementById('st-att-n').textContent=n;
    var on=document.getElementById('st-att-cb').checked&&n>0,t=(tx.value||'').trim();
    if(on){var cut=t.length>MAXS;f.setAttribute('data-context','SCRIPT ('+n+' words, about '+mmss(sec)+' as a typical '+label+'):\n'+(cut?t.slice(0,MAXS)+'\n[Script shortened here. The full script has '+n+' words; ask the client for it.]':t));}
    else f.removeAttribute('data-context');
  }
  var tm;[tx,wn].forEach(function(e){e.addEventListener('input',function(){clearTimeout(tm);tm=setTimeout(render,150);});});
  [ty,dv,gl].forEach(function(e){e.addEventListener('change',render);});
  out.addEventListener('click',function(e){var sb=e.target.closest('#st-tosb');if(sb){try{sessionStorage.setItem('tcvp_script',JSON.stringify({text:tx.value,type:ty.value}));}catch(_){}track('script_timer_to_storyboard');return;}
    var a=e.target.closest('#st-brief');if(!a)return;
    var bw=$('st-brief-wrap');if(bw)bw.hidden=false;
    var f=document.querySelector('#brief-examples');var v=f&&f.querySelector('input[name=vtype]');
    var words=count(tx.value||'').n||+wn.value||0,P=pace(ty.value,dv.value).p,T=D.types[ty.value];
    if(v)v.value=(T?T.label:'Video')+(words?', about '+mmss(words/P.med*60):(+gl.value?', '+mmss(+gl.value):''));
    var u=f&&f.querySelector('.bf-unfold');if(u&&u.getAttribute('aria-expanded')==='false')u.click();
    track('script_timer_brief',{type:ty.value||'other'});});
  render();
})();
