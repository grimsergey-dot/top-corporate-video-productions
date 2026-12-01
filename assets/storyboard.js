/* Video storyboard builder. Everything runs in the browser: the script, images and frames are kept on this device
   (localStorage) and are sent only if the person attaches the storyboard to a brief. Benchmarks and example
   timestamps come from window.SB_DATA, built from TCVP's analysis of real corporate videos. */
(function(){
  var D=window.SB_DATA;if(!D)return;
  var $=function(id){return document.getElementById(id);};
  function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
  function track(e,p){try{window.gtag&&gtag('event',e,p||{});}catch(_){}}
  function mmss(s){s=Math.max(0,Math.round(s));return Math.floor(s/60)+':'+('0'+s%60).slice(-2);}
  function wc(t){var m=String(t||'').match(/[\p{L}\p{N}][\p{L}\p{N}'’\-]*/gu);return m?m.length:0;}
  var KEY='tcvp_sb1',uid=0;function nid(){return 'k'+(++uid)+Date.now().toString(36).slice(-3);}
  var PARTS=[['hook','Hook'],['problem','Problem'],['story','Story & people'],['solution','Solution / how it works'],['value','Features, benefits & proof'],['close','Close'],['other','Other']];
  var SHORT={hook:'Hook',problem:'Problem',story:'Story',solution:'Solution',value:'Benefits',close:'Close',other:'Other'},PLAB={};PARTS.forEach(function(p){PLAB[p[0]]=p[1];});
  var WHO=[['interviews','Interview'],['on-camera presenter','Presenter'],['actors/dialogue','Actors']];
  var SHOT=['','Wide','Medium','Close-up','Detail','Drone / aerial','Screen / UI','Animated scene'];
  var MOVE=[['','—'],['locked','Locked-off'],['slider','Slider / dolly'],['handheld','Handheld'],['gimbal','Gimbal'],['drone','Drone']];
  var GFX=[['typo','Typography'],['chart','Infographic'],['map','Map'],['ui','UI / screen'],['split','Split screen'],['cg3d','3D in footage']];
  var S;
  function blank(){return {type:'explainer',aspect:'16:9',goal:60,grade:'',light:'',anim:'',script:'',chips:[],rows:[]};}
  function load(){try{var x=JSON.parse(localStorage.getItem(KEY)||'null');if(x&&x.rows)return x;}catch(_){ }return null;}
  var saveT;function save(){clearTimeout(saveT);saveT=setTimeout(function(){try{localStorage.setItem(KEY,JSON.stringify(S));}catch(e){$('sb-msg').textContent='Your browser storage is full: remove some images to keep autosave working.';}},400);}
  function T(){return D.types[S.type]||null;}
  function pace(kind){var t=T();
    if(kind==='vo'){return (t&&t.pace&&t.pace.med)||D.deliv['voice-over'].med;}
    var d=D.deliv[kind]||D.deliv.interviews;return d.med;}
  /* ---------- script -> chips ---------- */
  var SCREEN=/^\s*(SUPER|TEXT|ON[- ]SCREEN|OST|GFX|GRAPHICS?|TITLE|CARD|LOWER THIRD)\b[^:]*:\s*/i,SKIP=/^\s*(SFX|MUSIC|CUT TO|FADE|SCENE|SHOT|VISUALS?|B-?ROLL)\b[^:]*:/i;
  function chipsFrom(text){var out=[],para=0;
    text.split(/\n/).forEach(function(line){
      if(!line.trim()){para++;return;}if(SKIP.test(line))return;
      if(SCREEN.test(line)){var t=line.replace(SCREEN,'').trim();if(t)out.push({id:nid(),t:t,w:wc(t),k:'screen',used:'',p:para});return;}
      var role='',sp='',m=line.match(/^\s*([A-Z][A-Z .,'\-]{1,50}):\s*/);if(m){role=/^(VO|V\.O\.|NARRATOR|VOICE ?OVER|ANNOUNCER)$/i.test(m[1].trim())?'vo':'cam';if(role==='cam')sp=m[1].trim();line=line.slice(m[0].length);}
      line=line.replace(/\[[^\]]*\]|\([^)]*\)|\{[^}]*\}/g,' ').replace(/\s+/g,' ').trim();if(!line)return;
      (line.match(/[^.!?…]+[.!?…]+["”’')\]]*|[^.!?…]+$/g)||[line]).forEach(function(s){s=s.trim();if(s)out.push({id:nid(),t:s,w:wc(s),k:role||'speech',sp:sp,used:'',p:para});});
    });return out;}
  /* ---------- rows ---------- */
  function newRow(part){return {id:nid(),part:part||'other',name:'',img:'',vo:'',cam:'',who:'interviews',shot:'',move:'',gfx:{},typo:'',refs:[],notes:'',dur:''};}
  function suggestRows(total){var t=T(),n=Math.max(4,Math.min(16,Math.round(total*((t&&t.cpm)||15)/60/2)));
    var sh=(t&&t.parts)||{hook:[0,.05,0],problem:[0,.12,0],solution:[0,.3,0],value:[0,.3,0],close:[0,.1,0]};
    var seq=PARTS.map(function(p){return p[0];}).filter(function(g){return sh[g]&&sh[g][1]>0;});
    var sum=seq.reduce(function(a,g){return a+sh[g][1];},0),rows=[],acc=0;
    seq.forEach(function(g,i){var k=Math.max(1,Math.round(n*sh[g][1]/sum));if(i===seq.length-1)k=Math.max(1,n-acc);acc+=k;for(var j=0;j<k;j++)rows.push(newRow(g));});
    return rows;}
  function seqParts(){var t=T(),sh=(t&&t.parts)||{};var q=PARTS.map(function(p){return p[0];}).filter(function(g){return sh[g]&&sh[g][1]>0;});return q.length?q:['hook','problem','solution','value','close'];}
  function chipTime(c){return c.k==='screen'?0:c.w/pace(c.k==='cam'?'interviews':'vo')*60;}
  function distribute(){var t=T(),seq=seqParts(),ch=S.chips;
    if(!ch.length){S.rows=seq.map(function(g){return newRow(g);});return;}
    var total=ch.reduce(function(a,c){return a+chipTime(c);},0)||1,sh=(t&&t.parts)||{},w=seq.map(function(g){return sh[g]?sh[g][1]:1;}),ws=w.reduce(function(a,b){return a+b;},0);
    var hookEnd=null;if(seq[0]==='hook'){var f=chipTime(ch[0]);hookEnd=Math.max(f,Math.min((t&&t.hook?t.hook[0]:7),total*0.2));}
    var B=[],acc=0;seq.forEach(function(g,i){if(i===0&&hookEnd!==null){acc=hookEnd;}else{var rest=hookEnd!==null?(total-hookEnd)*w[i]/(ws-w[0]):total*w[i]/ws;acc+=rest;}B.push(acc);});
    /* units: paragraphs, or sentences when a paragraph is long */
    var units=[],cur=null;ch.forEach(function(c){if(!cur||c.p!==cur.p){cur={p:c.p,c:[]};units.push(cur);}cur.c.push(c);});
    var U=[];units.forEach(function(u){var ut=u.c.reduce(function(a,c){return a+chipTime(c);},0);if(ut>total*0.25&&u.c.length>1)u.c.forEach(function(c){U.push([c]);});else U.push(u.c);});
    var tt=0,idx=[];U.forEach(function(u){var ut=u.reduce(function(a,c){return a+chipTime(c);},0),mid=tt+ut/2,k=0;while(k<B.length-1&&mid>B[k])k++;if(!ut&&idx.length)k=idx[idx.length-1];idx.push(k);tt+=ut;});
    if(idx.length&&seq[0]==='hook'&&idx[0]!==0)idx[0]=0;
    for(var i=1;i<idx.length;i++)if(idx[i]<idx[i-1])idx[i]=idx[i-1];
    var rows={},order=[];U.forEach(function(u,i){var g=seq[idx[i]];if(!rows[g]){rows[g]=newRow(g);order.push(g);}var r=rows[g];
      u.forEach(function(c){if(c.k==='screen'){r.typo=(r.typo?r.typo+' ':'')+c.t;r.gfx.typo=true;}else if(c.k==='cam'){r.cam=(r.cam?r.cam+' ':'')+c.t;}else{r.vo=(r.vo?r.vo+' ':'')+c.t;}c.used=r.id;});});
    S.rows=order.map(function(g){return rows[g];});}
  /* ---------- smart split (AI) ---------- */
  var AI_API='https://tcvp-ai.lava-media-usa.workers.dev/split',FOOT=['Wide','Medium','Close-up','Detail'],aiBusy=false;
  /* cinematography rules applied on top of the model's suggestions */
  function cine(rows){var dr=0,prev=null;
    rows.forEach(function(r,i){var talk=!!r.cam&&!r.vo;
      if(r.move==='drone'&&r.shot!=='Drone / aerial')r.shot='Drone / aerial';
      if(r.shot==='Drone / aerial'){r.move='drone';if(++dr>2){r.shot='Wide';r.move='gimbal';}}
      if(r.shot==='Screen / UI'||r.shot==='Animated scene')r.move='';
      if(talk){if(r.shot!=='Medium'&&r.shot!=='Close-up')r.shot='Medium';if(r.who==='interviews'&&r.move!=='slider')r.move='locked';}
      if(prev&&FOOT.indexOf(r.shot)>=0&&r.shot===prev.shot)r.shot=r.shot==='Medium'?'Close-up':r.shot==='Detail'?'Close-up':'Medium';
      if(i===0&&talk){r.shot='Close-up';r.move='slider';}
      prev=r;});
    return rows;}
  function fromFrames(F){var ch=S.chips,rows=[];ch.forEach(function(c){c.used='';});
    F.forEach(function(f,i){var end=i+1<F.length?F[i+1].s:ch.length,r=newRow(f.part);r.shot=SHOT.indexOf(f.shot)>0?f.shot:'';r.move=MOVE.some(function(m){return m[0]===f.move;})?f.move:'';
      var v=String(f.visual||'').replace(/\[[^\]]*\]/g,'').replace(/\s+/g,' ').trim();if(v)r.notes='We see: '+v;
      for(var k=f.s;k<end;k++){var c=ch[k];if(!c)continue;if(c.k==='screen'){r.typo=(r.typo?r.typo+' ':'')+c.t;r.gfx.typo=true;}else if(c.k==='cam'){r.cam=(r.cam?r.cam+' ':'')+c.t;}else{r.vo=(r.vo?r.vo+' ':'')+c.t;}c.used=r.id;}
      if(r.shot==='Screen / UI')r.gfx.ui=true;
      var on=String(f.onscreen||'').trim();if(on&&on===on.toUpperCase()&&/[A-Z]{3}/.test(on)&&!/\d/.test(on))on=on.toLowerCase().replace(/(^|[\s,(\-\/])([a-z])/g,function(m,p1,c){return p1+c.toUpperCase();});if(on&&!r.typo){r.typo=on;r.gfx.typo=true;r.typoSug=true;}
      if(r.vo||r.cam||r.typo)rows.push(r);});
    return rows;}
  /* one suggested example per frame, from TCVP's analysed videos (no AI) */
  var SHOTEX2={'Detail':'macro','Drone / aerial':'drone','Screen / UI':'ui','Animated scene':'a_2d','Close-up':'dof'};
  function autoRefs(rows){var used={};
    rows.forEach(function(r){var keys=[];GFX.forEach(function(g){if(r.gfx[g[0]]&&g[0]!=='typo')keys.push(g[0]);});
      if(SHOTEX2[r.shot])keys.push(SHOTEX2[r.shot]);if(r.cam&&!r.vo)keys.push(r.who==='on-camera presenter'?'s_presenter':'s_interview');if(r.move)keys.push(r.move);if(r.gfx.typo)keys.push('typo');
      for(var i=0;i<keys.length;i++){var E=D.ex[keys[i]];if(!E||!E.v.length)continue;
        var c=E.v.filter(function(x){return !used[x[0]];}),pick=c.filter(function(x){return x[3]===S.type;})[0]||c[0];
        if(pick){used[pick[0]]=1;r.refs.push({id:pick[0],s:pick[4],t:String(pick[1]).slice(0,60),l:E.l,sug:1});break;}}});
    return rows;}
  /* select text inside Voiceover / On camera / On screen and move it to its own frame:
     a selection in the first half goes to a new frame above, in the second half to a new frame below */
  var selB=null,selAt=null,selUp=false;
  function selHide(){if(selB)selB.hidden=true;selAt=null;}
  function selDir(v,a,b){var pre=v.slice(0,a).trim(),post=v.slice(b).trim();if(!pre)return true;if(!post)return false;return (a+b)/2<v.length/2;}
  function selCheck(t){var f=t&&t.getAttribute&&t.getAttribute('data-f');if(!t||t.tagName!=='TEXTAREA'||['vo','cam','typo'].indexOf(f)<0)return selHide();
    var a=t.selectionStart,b=t.selectionEnd,v=t.value;if(b-a<2||!v.slice(a,b).trim()||(!v.slice(0,a).trim()&&!v.slice(b).trim()))return selHide();
    if(!selB){selB=document.createElement('button');selB.type='button';selB.className='sb-selbtn';document.body.appendChild(selB);
      selB.addEventListener('mousedown',function(e){e.preventDefault();});selB.addEventListener('click',selMove);}
    selUp=selDir(v,a,b);selB.textContent=selUp?'Move to a new frame above ↑':'Move to a new frame below ↓';
    var r=t.getBoundingClientRect();selB.style.left=(r.left+scrollX)+'px';selB.style.top=(selUp?r.top+scrollY-38:r.bottom+scrollY+6)+'px';selB.hidden=false;selAt=t;}
  function selMove(){var t=selAt;if(!t)return;var r=rowOf(t),f=t.getAttribute('data-f');if(!r)return selHide();
    var v=t.value,a=t.selectionStart,b=t.selectionEnd,pre=v.slice(0,a).trim(),mid=v.slice(a,b).trim(),post=v.slice(b).trim(),i=S.rows.indexOf(r),add=[],at,up=selDir(v,a,b);
    function mk(txt){var n=newRow(r.part);n.who=r.who;n.dm=r.dm;n[f]=txt;if(f==='typo')n.gfx.typo=true;return n;}
    if(up){if(pre)add.push(mk(pre));add.push(mk(mid));r[f]=post;at=i;}
    else{r[f]=pre;add.push(mk(mid));if(post)add.push(mk(post));at=i+1;}
    S.rows.splice.apply(S.rows,[at,0].concat(add));
    S.chips.forEach(function(c){if(c.used!==r.id||String(r[f]).indexOf(c.t)>=0)return;for(var k=0;k<add.length;k++)if(add[k][f]&&add[k][f].indexOf(c.t)>=0){c.used=add[k].id;break;}});
    var target=add[up?add.length-1:0];selHide();renderRows();var el=document.querySelector('[data-row="'+target.id+'"]');if(el)el.scrollIntoView({behavior:'smooth',block:'center'});
    flash('Moved to frame '+(S.rows.indexOf(target)+1)+'. Pick a shot for it.');track('storyboard_sel_move',{field:f,dir:up?'up':'down'});}
  function aiSplit(){if(aiBusy)return;var txt=$('sb-script').value.trim(),b=$('sb-ai'),lab=b.textContent;
    var has=S.rows.some(function(r){return r.vo||r.cam||r.notes||r.img;});if(has&&!confirm('Start over? Your current frames will be replaced.'))return;
    if(!txt){S.script='';start(false);maybeTour();flash('Empty blocks are ready. Paste a script and press Smart split to fill them.');track('storyboard_start',{type:S.type,script:false});return;}
    S.script=txt;S.chips=chipsFrom(txt);sel={};
    if(S.chips.length<2||S.chips.length>140||txt.length>9000){start(false);flash(S.chips.length<2?'The script is too short for a smart split: the standard split is used.':'Smart split works with scripts up to about 9,000 characters: the standard split is used.');return;}
    var total=S.chips.reduce(function(a,c){return a+chipTime(c);},0),body={type:(T()&&T().label)||S.type,parts:PARTS.map(function(p){return p[0];}).filter(function(p){return p!=='other';}),typical:seqParts(),
      lines:S.chips.map(function(c){return {t:c.t,k:c.k==='speech'?'':c.k,sp:c.sp||''};}),frames:Math.max(4,Math.min(30,Math.round(total/6)))};
    aiBusy=true;b.disabled=true;b.textContent='Reading your script…';$('sb-msg').textContent='Smart split usually takes 10–20 seconds.';
    var ac=window.AbortController?new AbortController():null,to=setTimeout(function(){ac&&ac.abort();},45000);
    fetch(AI_API,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body),signal:ac&&ac.signal}).then(function(r){return r.json();}).then(function(j){
      if(!j||!j.ok||!j.frames)throw new Error((j&&j.error)||'bad');var rows=fromFrames(j.frames);if(!rows.length)throw new Error('bad');
      S.rows=autoRefs(cine(rows));renderRows();syncBrief();$('sb-work').scrollIntoView({behavior:'smooth',block:'start'});maybeTour();
      flash('Split by meaning into '+rows.length+' frames with suggested shots and camera moves. Check them and adjust anything that does not fit.');track('storyboard_ai',{frames:rows.length,type:S.type});
    }).catch(function(e){var m=e&&e.message;distribute();renderRows();syncBrief();maybeTour();
      flash(m==='limit'?'You have used today’s smart splits on this connection. The standard split is used instead.':m==='slow_down'?'One moment between smart splits, please. The standard split is used for now.':'Smart split is not available right now, so the standard split is used. Try again in a minute.');track('storyboard_ai_fail',{error:m||'net'});
    }).then(function(){clearTimeout(to);aiBusy=false;b.disabled=false;b.textContent=lab;});}
  /* ---------- shoot kit ---------- */
  function kit(){var L=[],at=function(f){var a=[];S.rows.forEach(function(r,i){if(f(r))a.push(i+1);});return a;},add=function(t,a){if(a.length)L.push([t,a]);};
    add('Tripod with a fluid head',at(function(r){return r.move==='locked';}));
    add('Slider or short dolly track for slow pushes and slides',at(function(r){return r.move==='slider';}));
    add('3-axis gimbal for follow and walk-and-talk shots',at(function(r){return r.move==='gimbal';}));
    add('Shoulder rig for handheld shots',at(function(r){return r.move==='handheld';}));
    add('Drone with a licensed pilot (FAA Part 107 in the US); check airspace and location permits',at(function(r){return r.move==='drone'||r.shot==='Drone / aerial';}));
    add('Wide-angle lens (16–35 mm) for establishing shots',at(function(r){return r.shot==='Wide';}));
    add('Standard zoom (24–70 mm) for medium shots',at(function(r){return r.shot==='Medium';}));
    add('Portrait lens (85 mm or 70–200 mm) for close-ups with a soft background',at(function(r){return r.shot==='Close-up';}));
    add('Macro lens (90–100 mm) for product and hand details',at(function(r){return r.shot==='Detail';}));
    var iv=at(function(r){return r.cam&&r.who==='interviews';});
    add('Interview kit: key, fill and back light, lavalier and boom mic'+(iv.length>=3?', and a second camera on a tighter angle so the interview cuts without jumps':''),iv);
    add('Presenter kit: teleprompter, lavalier mic, soft key light',at(function(r){return r.cam&&r.who==='on-camera presenter';}));
    add('Dialogue kit: boom operator and a lavalier per actor',at(function(r){return r.cam&&r.who==='actors/dialogue';}));
    add('Screen recordings at 4K, 60 fps: no camera needed',at(function(r){return r.shot==='Screen / UI';}));
    add('Motion design in post: no shoot needed for these frames',at(function(r){return r.shot==='Animated scene'||r.gfx.chart||r.gfx.map||r.gfx.cg3d;}));
    return L;}
  function fr(a){return (a.length>1?'Frames ':'Frame ')+a.join(', ');}
  function renderKit(){var el=$('sb-kit');if(!el)return;var L=kit();
    el.innerHTML=L.length?'<div class="sb-k">Shoot kit</div><p class="sb-muted">What the crew needs for the shots and moves in your frames.</p><ul>'+L.map(function(x){return '<li><b>'+esc(x[0])+'</b><em>'+fr(x[1])+'</em></li>';}).join('')+'</ul>':'';}
  function sents(t){return (String(t||'').match(/[^.!?…]+[.!?…]+["”’')\]]*|[^.!?…]+$/g)||[]).map(function(x){return x.trim();}).filter(Boolean);}
  function moveLine(r,dir){var i=S.rows.indexOf(r),o=S.rows[i+(dir<0?-1:1)];if(!o)return;var f=r.vo?'vo':(r.cam?'cam':'');if(!f)return;var a=sents(r[f]);if(!a.length)return;
    if(dir<0){var x=a.shift();o[f]=(o[f]?o[f]+' ':'')+x;}else{var y=a.pop();o[f]=y+(o[f]?' '+o[f]:'');}r[f]=a.join(' ');renderRows();}
  function splitRow(r){var i=S.rows.indexOf(r),n=newRow(r.part);n.who=r.who;n.dm=r.dm;n.name=r.name;['vo','cam'].forEach(function(f){var a=sents(r[f]);if(a.length<2)return;var h=Math.ceil(a.length/2);r[f]=a.slice(0,h).join(' ');n[f]=a.slice(h).join(' ');});S.rows.splice(i+1,0,n);renderRows();}
  function dur(r){var a=wc(r.vo)/pace('vo')*60+wc(r.cam)/pace(r.who)*60,need=Math.max(2,a);return {need:need,d:(+r.dur>0?+r.dur:need)};}
  /* ---------- render ---------- */
  function opt(list,val){return list.map(function(o){var v=Array.isArray(o)?o[0]:o,l=Array.isArray(o)?o[1]:(o||'—');return '<option value="'+esc(v)+'"'+(v===val?' selected':'')+'>'+esc(l)+'</option>';}).join('');}
  function chipHTML(c){return '<button type="button" class="sb-chip'+(c.used?' used':'')+(sel[c.id]?' sel':'')+'" draggable="true" data-chip="'+c.id+'" title="'+(c.used?'Placed in frame '+rowNo(c.used)+'. Click to remove it from there.':'Drag to a frame, or click to select')+'">'+(c.k==='screen'?'<i>on screen</i>':c.k==='vo'?'<i>VO</i>':c.k==='cam'?'<i>on camera</i>':'')+esc(c.t)+'<em>'+c.w+'w</em></button>';}
  function rowNo(id){for(var i=0;i<S.rows.length;i++)if(S.rows[i].id===id)return i+1;return '?';}
  var sel={};
  function renderChips(){var el=$('sb-chips');if(!S.chips.length){el.innerHTML='<p class="sb-muted">Paste a script above to split it into lines you can drag into frames. Or start with empty frames and write in them.</p>';$('sb-left').textContent='';return;}
    el.innerHTML=S.chips.map(chipHTML).join('');var left=S.chips.filter(function(c){return !c.used;}),lw=left.reduce(function(a,c){return a+c.w;},0);var lb=$('sb-lines');if(lb)lb.hidden=!S.chips.length;
    $('sb-left').innerHTML=left.length?'<b>'+left.length+'</b> lines not placed yet · about '+mmss(lw/pace('vo')*60):'All lines are placed ✓';}
  function gfxHTML(r){return GFX.map(function(g){var on=!!r.gfx[g[0]];return '<label class="sb-tg'+(on?' on':'')+'"><input type="checkbox" data-gfx="'+g[0]+'"'+(on?' checked':'')+'>'+esc(g[1])+'</label>';}).join('');}
  var SHOTEX={'Detail':'macro','Drone / aerial':'drone','Screen / UI':'ui','Animated scene':'a_2d'};
  function refsHTML(r){return r.refs.length?'<div class="sb-refs">'+r.refs.map(function(x,i){return '<span'+(x.sug?' class="sug" title="Suggested example: keep it or remove it"':'')+'><a href="https://www.youtube.com/watch?v='+x.id+'&t='+x.s+'s" target="_blank" rel="noopener nofollow">'+(x.sug?'<em>Suggested</em> ':'')+esc(x.l)+': '+esc(x.t)+' @'+mmss(x.s)+'</a><button type="button" data-unref="'+i+'" aria-label="Remove reference">×</button></span>';}).join('')+'</div>':'';}
  var DEL=[['vo','Voiceover'],['interviews','Interview'],['on-camera presenter','Presenter'],['actors/dialogue','Actors']];
  function camLab(r){return (WHO.find(function(w){return w[0]===r.who;})||['','On camera'])[1];}
  function dmode(r){return r.dm||(r.cam&&!r.vo?r.who:'vo');}
  function wordsHTML(r){var dm=dmode(r),h='<div class="sb-col sb-words"><div class="sb-k">Words <em data-wv></em></div>';
    if(r.vo&&r.cam){h+='<div class="sb-wl">Voiceover</div><textarea data-f="vo" data-drop="vo" rows="2">'+esc(r.vo)+'</textarea>'+
      '<select data-f="who" aria-label="Who speaks on camera">'+opt(WHO,r.who)+'</select><textarea data-f="cam" data-drop="cam" rows="2">'+esc(r.cam)+'</textarea>';}
    else{var f=dm==='vo'?'vo':'cam';h+='<select data-f="dm" aria-label="Who says these words">'+opt(DEL,dm)+'</select><textarea data-f="'+f+'" data-drop="'+f+'" rows="3" placeholder="'+(f==='vo'?'Heard over the pictures. Drag script lines here or type':'Said on camera. Drag script lines here or type')+'">'+esc(r[f])+'</textarea>'+
      '<button type="button" class="sb-put" data-put="'+f+'">+ add selected lines</button>';}
    return h+'</div>';}
  function rowHTML(r,i){return '<article class="sb-row" data-row="'+r.id+'">'+
    '<div class="sb-rh"><b class="sb-no">'+(i+1)+'</b><select data-f="part" aria-label="Part of the video">'+opt(PARTS,r.part)+'</select><input class="sb-name" data-f="name" value="'+esc(r.name)+'" placeholder="Rename block" aria-label="Block name"><span class="sb-tc" data-tc></span>'+
    '<label class="sb-dur">sec<input type="number" min="1" step="0.5" data-f="dur" value="'+esc(r.dur)+'" placeholder="auto"></label>'+
    '<span class="sb-rb"><button type="button" data-act="pull" title="Move the first line to the previous block" aria-label="Move first line to previous block">⤒</button><button type="button" data-act="push" title="Move the last line to the next block" aria-label="Move last line to next block">⤓</button><button type="button" data-act="split" title="Split this block into two frames" aria-label="Split block">✂</button><button type="button" data-act="up" aria-label="Move up">↑</button><button type="button" data-act="down" aria-label="Move down">↓</button><button type="button" data-act="add" aria-label="Insert frame below">+</button><button type="button" data-act="del" aria-label="Delete frame">×</button></span></div>'+
    '<div class="sb-rg">'+
     '<div class="sb-img" data-drop-img><input type="file" accept="image/*" data-img aria-label="Add a frame image">'+(r.img?'<img src="'+r.img+'" alt=""><button type="button" class="sb-rmimg" data-act="rmimg" aria-label="Remove image">×</button>':'<span>+ image</span>')+'</div>'+
     wordsHTML(r)+
     '<div class="sb-col"><div class="sb-k">'+(r.vo&&r.cam?'Shot':dmode(r)==='vo'?'Shot <i>(B-roll)</i>':'Shot <i>of the speaker</i>')+(SHOTEX[r.shot]?' <button type="button" class="sb-exb sb-exs" data-ex="'+SHOTEX[r.shot]+'">Examples</button>':'')+'</div><select data-f="shot" aria-label="Shot size">'+opt(SHOT,r.shot)+'</select><div class="sb-mv"><select data-f="move" aria-label="Camera move">'+opt(MOVE,r.move)+'</select>'+(r.move?'<button type="button" class="sb-exb" data-ex="'+r.move+'">Examples</button>':'')+'</div></div>'+
     '<div class="sb-col sb-gfx"><div class="sb-k">Graphics <button type="button" class="sb-exb sb-exs" data-exg="1">Examples</button></div><div class="sb-tgs">'+gfxHTML(r)+'</div>'+(r.gfx.typo?'<textarea data-f="typo" data-drop="typo" rows="2" placeholder="Text on screen">'+esc(r.typo)+'</textarea>'+(r.typoSug?'<em class="sb-sug">Suggested text: edit or delete it</em>':''):'')+'</div>'+
     '<div class="sb-col"><div class="sb-k">Notes</div><textarea data-f="notes" rows="2" placeholder="Location, props, references">'+esc(r.notes)+'</textarea>'+refsHTML(r)+'</div>'+
    '</div><p class="sb-warn" data-warn></p></article>';}
  function grow(t){t.style.height='auto';t.style.height=Math.min(t.scrollHeight+2,320)+'px';}
  function renderRows(){selHide();$('sb-rows').innerHTML=S.rows.map(rowHTML).join('')||'<p class="sb-muted">No frames yet.</p>';$('sb-rows').querySelectorAll('textarea').forEach(grow);update();renderChips();}
  function update(){var t=T(),acc=0,parts={},hookEnd=null,firstNonHook=false;
    S.rows.forEach(function(r){var el=document.querySelector('[data-row="'+r.id+'"]'),x=dur(r);if(!el)return;
      el.querySelector('[data-tc]').textContent=mmss(acc)+'–'+mmss(acc+x.d)+' · '+(Math.round(x.d*2)/2)+' s';
      var nw=wc(r.vo)+wc(r.cam);el.querySelector('[data-wv]').textContent=nw?nw+' words':'';
      var w='';if(+r.dur>0&&x.need>+r.dur+0.5)w='Too many words for '+r.dur+' s: the lines need about '+(Math.round(x.need*2)/2)+' s at a real pace.';
      el.querySelector('[data-warn]').textContent=w;
      parts[r.part]=(parts[r.part]||0)+x.d;acc+=x.d;
      if(r.part==='hook'&&!firstNonHook)hookEnd=acc;else if(r.part!=='hook')firstNonHook=true;});
    summary(acc,parts,hookEnd);renderKit();save();}
  function rank(dec,v){var i=0;while(i<dec.length&&v>dec[i])i++;return i*10;}
  function summary(total,parts,hookEnd){var t=T(),h='',warn=[];
    if(!S.rows.length){$('sb-sum').innerHTML='';return;}
    h+='<div class="sb-tot"><div><span class="sb-k">Total</span><b>'+mmss(total)+'</b></div><div><span class="sb-k">Frames</span><b>'+S.rows.length+'</b></div><div><span class="sb-k">Words</span><b>'+S.rows.reduce(function(a,r){return a+wc(r.vo)+wc(r.cam);},0)+'</b></div>';
    if(t){var rk=rank(t.len.dec,total);h+='<div class="sb-totc">'+(rk>=90?'Longer than 90% of':rk>=60?'Longer than about '+rk+'% of':rk===0?'Shorter than 90% of':rk<=40?'Shorter than about '+(100-rk)+'% of':'About as long as most')+' real '+esc(t.pl)+' (typical '+mmss(t.len.p25)+'–'+mmss(t.len.p75)+').</div>';}
    h+='</div>';
    if(t&&total>0){var seq=PARTS.filter(function(p){return parts[p[0]];});
      h+='<div class="sb-bar" aria-label="Your structure">'+seq.map(function(p){return '<span class="sb-b-'+p[0]+'" style="flex:'+parts[p[0]]+' 1 0" title="'+esc(p[1])+' '+mmss(parts[p[0]])+'">'+(parts[p[0]]/total>.09?SHORT[p[0]]:'')+'</span>';}).join('')+'</div>';
      var typ=PARTS.filter(function(p){return t.parts[p[0]]&&t.parts[p[0]][1]>0;}),ts=typ.reduce(function(a,p){return a+t.parts[p[0]][1];},0);
      h+='<div class="sb-bar sb-bar-t" aria-label="Typical structure">'+typ.map(function(p){return '<span class="sb-b-'+p[0]+'" style="flex:'+t.parts[p[0]][1]+' 1 0" title="'+esc(p[1])+' typically '+Math.round(100*t.parts[p[0]][1]/ts)+'%">'+(t.parts[p[0]][1]/ts>.09?SHORT[p[0]]:'')+'</span>';}).join('')+'</div><div class="sb-barl"><span>Your storyboard</span><span>Typical '+esc(t.label.toLowerCase())+' (median of '+t.nb+' videos)</span></div>';
      var li=[];
      if(hookEnd!==null&&t.hook){var hk=t.hook,c=hookEnd<=hk[0]?'ok':hookEnd<=hk[2]?'mid':'bad';
        li.push(['hook',c,'Hook ends at '+mmss(hookEnd)+(c==='ok'?': in line with real '+t.pl+' (median '+hk[0]+' s).':c==='mid'?': longer than half of real '+t.pl+' (median '+hk[0]+' s).':': longer than 90% of real '+t.pl+'. Most hooks end by second '+hk[0]+'.')]);}
      PARTS.forEach(function(p){var g=p[0],st=t.parts[g];if(g==='hook'||g==='other'||!st)return;var sh=(parts[g]||0)/total,c,txt;
        if(!parts[g]){if(st[1]>0.08)li.push([g,'mid',esc(p[1])+': none yet. Most real '+t.pl+' give it about '+Math.round(st[1]*100)+'% of the runtime.']);return;}
        c=sh>=st[0]&&sh<=st[2]?'ok':(sh>st[2]*1.5||sh<st[0]*0.5?'bad':'mid');
        txt=esc(p[1])+': '+Math.round(sh*100)+'% of your runtime ('+mmss(parts[g])+'); typical '+Math.round(st[0]*100)+'–'+Math.round(st[2]*100)+'%.';
        li.push([g,c,txt]);});
      h+='<ul class="sb-checks">'+li.map(function(x){return '<li class="'+x[1]+'"><i></i>'+x[2]+'</li>';}).join('')+'</ul>';}
    $('sb-sum').innerHTML=h;}
  /* ---------- placing lines ---------- */
  function place(ids,rowId,field){var r=S.rows.find(function(x){return x.id===rowId;});if(!r)return;
    ids.forEach(function(id){var c=S.chips.find(function(x){return x.id===id;});if(!c)return;
      if(c.used){var o=S.rows.find(function(x){return x.id===c.used;});if(o)['vo','cam','typo'].forEach(function(f){o[f]=o[f].replace(c.t,'').replace(/\s{2,}/g,' ').trim();});}
      if(field==='typo')r.gfx.typo=true;
      r[field]=(r[field]?r[field]+' ':'')+c.t;c.used=r.id;});
    sel={};document.body.classList.remove('sb-has-sel');renderRows();track('storyboard_place',{field:field});}
  function unplace(id){var c=S.chips.find(function(x){return x.id===id;});if(!c||!c.used)return;var o=S.rows.find(function(x){return x.id===c.used;});
    if(o)['vo','cam','typo'].forEach(function(f){o[f]=o[f].replace(c.t,'').replace(/\s{2,}/g,' ').trim();});c.used='';renderRows();}
  /* ---------- examples ---------- */
  var exFor=null,GRP={grade:'grade',light:'light',anim:'anim'};
  function examples(key,rowId,lookKey,only){var E=D.ex[key];if(!E)return;exFor={key:key,row:rowId,look:lookKey||null,only:only||null};
    var sib=D.tech.filter(function(x){return x[2]===E.g&&D.ex[x[0]]&&D.ex[x[0]].v.length&&(!only||only.indexOf(x[0])>=0);});
    $('sb-ext').innerHTML=sib.length>1?sib.map(function(x){return '<button type="button" class="sb-extab'+(x[0]===key?' on':'')+'" data-tab="'+x[0]+'">'+esc(x[1])+'</button>';}).join(''):'';var t=S.type,v=E.v.slice().sort(function(a,b){return (b[3]===t)-(a[3]===t);});
    $('sb-exh').textContent=E.l+': real examples';
    $('sb-exn').textContent=E.n+' videos in our analysis use this'+(v.some(function(x){return x[3]===t;})&&T()?'; '+T().pl+' first':'')+'. Each plays from where the video gets going.';
    $('sb-exg').innerHTML=v.slice(0,9).map(function(x){return '<div class="sb-exc"><button type="button" class="sb-play" data-play="'+x[0]+'" data-s="'+x[4]+'" data-t="'+esc(x[1])+'"><img src="https://i.ytimg.com/vi/'+x[0]+'/hqdefault.jpg" alt="" loading="lazy" referrerpolicy="no-referrer"><span>▶ from '+mmss(x[4])+'</span></button><b>'+esc(x[1])+'</b><em>'+esc(x[2])+'</em>'+'<button type="button" class="sb-useref" data-ref="'+x[0]+'" data-s="'+x[4]+'" data-t="'+esc(x[1])+'">'+(rowId?'Add to this frame':'Add to storyboard')+'</button></div>';}).join('');
    $('sb-ex').hidden=false;track('storyboard_examples',{tech:key});}
  function addRef(id,s,t){if(!exFor||!D.ex[exFor.key])return false;var ref={id:id,s:s,t:String(t||'').slice(0,60),l:D.ex[exFor.key].l};
    if(exFor.row){var r=S.rows.find(function(x){return x.id===exFor.row;});if(!r)return false;if(!r.refs.some(function(x){return x.id===id&&x.s===s;}))r.refs.push(ref);renderRows();}
    else{S.lookRefs=S.lookRefs||[];if(!S.lookRefs.some(function(x){return x.id===id&&x.s===s;}))S.lookRefs.push(ref);if(exFor.look){$('sb-'+exFor.look).value=exFor.key;S[exFor.look]=exFor.key;}renderLook();save();}
    var g=$('sb-exg').querySelector('[data-ref="'+id+'"][data-s="'+s+'"]');if(g){g.textContent='Added ✓';g.disabled=true;}
    track('storyboard_add_ref',{tech:exFor.key,level:exFor.row?'frame':'look'});return true;}
  /* example video: player with "Add to this frame" and "Back to examples" */
  function playEx(id,s,t){var target=exFor&&exFor.row?'frame '+rowNo(exFor.row):'storyboard',box=document.createElement('div');box.className='vinfo sb-vbar';
    box.innerHTML='<div class="vi-title">'+esc(t)+'</div><div class="sb-vact"><button type="button" class="btn btn-dark btn-sm" data-vadd>Add to '+esc(target)+'</button><button type="button" class="btn btn-ghost btn-sm" data-vback>← Back to examples</button><span class="sb-muted">'+esc(exFor&&D.ex[exFor.key]?D.ex[exFor.key].l+' · ':'')+'plays from '+mmss(s)+'</span></div>';
    box.addEventListener('click',function(e){var b=e.target.closest('[data-vadd]');
      if(b){if(addRef(id,s,t)){b.textContent='Added to '+target+' ✓';b.disabled=true;}return;}
      if(e.target.closest('[data-vback]')){tcvpModal.close();setTimeout(function(){$('sb-ex').hidden=false;},320);track('storyboard_example_back');}});
    tcvpModal.open('https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&rel=0&start='+s,t,box);track('storyboard_example_play',{tech:exFor&&exFor.key});}
  /* one-time tour */
  var TOUR=[[function(){return document.querySelector('#sb-rows .sb-rh');},'Your frames','Each frame is one picture in the video. Here you see its part of the story and when it plays. Rename it, split it (✂) or add a new one (+). To give part of the text its own frame, select it: a selection near the start moves to a new frame above, near the end to a new frame below.'],
    [function(){return document.querySelector('#sb-rows .sb-words');},'Words: voiceover or on camera','The frame’s words go here. Choose who says them: Voiceover is heard over the pictures; Interview, Presenter or Actors are people we see saying it. Switching moves the text for you.'],
    [function(){var x=document.querySelector('#sb-rows [data-f=shot]');return x&&x.closest('.sb-col');},'Shot and camera move','Shot is how close the camera is: Wide shows the place, Medium the person, Close-up the face, Detail the hands or the product. With voiceover, the shot is the B-roll we see while the voice plays; on camera, it is how we frame the speaker. Below it is how the camera moves. Smart split suggested both; change them freely.'],
    [function(){return document.querySelector('#sb-rows .sb-gfx');},'Graphics','What is added in editing: text on screen, infographics, maps, app screens, split screen or 3D.'],
    [function(){return document.querySelector('#sb-rows [data-exg]');},'Examples','Every shot, move and graphic has real corporate videos that start right where the technique shows. Like one? Press “Add to this frame” in the list or under the video, and the crew gets it as a reference.'],
    [function(){var x=document.querySelector('#sb-rows [data-f=notes]');return x&&x.closest('.sb-col');},'Notes','What we see in the frame, the location and props. Smart split writes a first idea here; examples you add appear below it.'],
    [function(){var k=$('sb-kit');return k&&k.innerHTML?k:document.querySelector('.sb-tools');},'Kit and export','Below the frames: the equipment your shots need, then PDF, Google Docs or Sheets. You can also attach the storyboard to a brief for studios.']],tour=null;
  function tourEnd(){if(!tour)return;tour.el.remove();document.querySelectorAll('.sb-tour-hl').forEach(function(x){x.classList.remove('sb-tour-hl');});tour=null;}
  function tourPlace(){if(!tour)return;var t=document.querySelector('.sb-tour-hl');if(!t)return;var r=t.getBoundingClientRect(),w=Math.min(340,innerWidth-24),x=Math.min(Math.max(12,r.left),innerWidth-w-12),h=tour.el.offsetHeight,below=r.bottom+14+h<innerHeight||r.top-14-h<0;
    tour.el.style.width=w+'px';tour.el.style.left=(x+scrollX)+'px';tour.el.style.top=((below?r.bottom+14:r.top-14-h)+scrollY)+'px';}
  function tourShow(){var st=TOUR[tour.i],t=st[0]();if(!t){if(tour.i<TOUR.length-1){tour.i++;return tourShow();}return tourEnd();}
    document.querySelectorAll('.sb-tour-hl').forEach(function(x){x.classList.remove('sb-tour-hl');});t.classList.add('sb-tour-hl');
    var last=tour.i===TOUR.length-1;tour.el.innerHTML='<div class="sb-tk">'+(tour.i+1)+' / '+TOUR.length+'</div><b>'+st[1]+'</b><p>'+st[2]+'</p><div class="sb-tb"><button type="button" class="sb-clear" data-tskip>Skip</button><span class="sb-sp"></span>'+(tour.i?'<button type="button" class="btn btn-ghost btn-sm" data-tprev>Back</button>':'')+'<button type="button" class="btn btn-dark btn-sm" data-tnext>'+(last?'Got it':'Next')+'</button></div>';
    t.scrollIntoView({block:'center',behavior:'smooth'});tourPlace();setTimeout(tourPlace,450);try{tour.el.querySelector('[data-tnext]').focus({preventScroll:true});}catch(_){}}
  function tourStart(){if(!S.rows.length)return;tourEnd();tour={i:0,el:document.createElement('div')};tour.el.className='sb-tour';tour.el.setAttribute('role','dialog');tour.el.setAttribute('aria-label','How to use the storyboard');document.body.appendChild(tour.el);
    tour.el.addEventListener('click',function(e){if(e.target.closest('[data-tskip]')){track('storyboard_tour_skip',{step:tour.i+1});tourEnd();return;}
      if(e.target.closest('[data-tprev]')){tour.i--;tourShow();return;}if(e.target.closest('[data-tnext]')){if(tour.i>=TOUR.length-1){track('storyboard_tour_done');tourEnd();return;}tour.i++;tourShow();}});
    try{localStorage.setItem('tcvp_sb_tour','1');}catch(_){}tourShow();track('storyboard_tour_start');}
  function maybeTour(){var seen=false;try{seen=!!localStorage.getItem('tcvp_sb_tour');}catch(_){}if(!seen)setTimeout(tourStart,900);}
  addEventListener('resize',function(){tourPlace();});addEventListener('keydown',function(e){if(e.key==='Escape')tourEnd();});
  function renderLook(){var el=$('sb-lookrefs');if(!el)return;var L=S.lookRefs||[];
    el.innerHTML=L.length?'<div class="sb-k">Look references</div>'+L.map(function(x,i){return '<span><a href="https://www.youtube.com/watch?v='+x.id+'&t='+x.s+'s" target="_blank" rel="noopener nofollow">'+esc(x.l)+': '+esc(x.t)+' @'+mmss(x.s)+'</a><button type="button" data-unlook="'+i+'" aria-label="Remove reference">×</button></span>';}).join(''):'';}
  /* ---------- export ---------- */
  function sbText(){var acc=0;return S.rows.map(function(r,i){var x=dur(r),s='#'+(i+1)+' '+mmss(acc)+'-'+mmss(acc+x.d)+' '+(r.name||PLAB[r.part]);acc+=x.d;
    if(r.shot||r.move)s+=' | '+[r.shot,(MOVE.find(function(m){return m[0]===r.move;})||['',''])[1]].filter(Boolean).join(', ');
    var g=GFX.filter(function(q){return r.gfx[q[0]];}).map(function(q){return q[1];});if(g.length)s+=' | GFX: '+g.join(', ');
    if(r.vo)s+='\n  VO: '+r.vo;if(r.cam)s+='\n  '+camLab(r).toUpperCase()+' ON CAMERA: '+r.cam;if(r.typo)s+='\n  ON SCREEN: '+r.typo;if(r.notes)s+='\n  NOTES: '+r.notes;
    r.refs.forEach(function(x){s+='\n  REF: '+x.l+' https://www.youtube.com/watch?v='+x.id+'&t='+x.s+'s';});return s;}).join('\n')+kit().map(function(x,i){return (i?'':'\nSHOOT KIT')+'\n  '+x[0]+' ('+fr(x[1]).toLowerCase()+')';}).join('');}
  var PCOL={hook:'#E8A400',problem:'#B9A9FF',story:'#E0457B',solution:'#5B3BEB',value:'#2B1078',close:'#6B5C99',other:'#CFC4FF'};
  function printView(bl){var acc=0,t=T(),look=[S.grade&&D.ex[S.grade]&&D.ex[S.grade].l,S.light&&D.ex[S.light]&&D.ex[S.light].l,S.anim&&D.ex[S.anim]&&D.ex[S.anim].l].filter(Boolean),tot=S.rows.reduce(function(a,r){return a+dur(r).d;},0);
    var d=new Date(),date=d.toLocaleDateString('en-US',{year:'numeric',month:'short',day:'numeric'});
    var meta=bl?[(t?t.label:'Video'),'16:9','Date ______','Client ______']:[(t?t.label:'Video'),mmss(tot)+' total',S.rows.length+' frames','16:9',date];
    var h='<header class="sbp-hd"><div><div class="sbp-kick">Video storyboard</div><h1>'+esc(bl?'Title: ____________________':(($('sb-title').value||'').trim()||'Untitled video'))+'</h1><div class="sbp-meta">'+meta.map(esc).join('<i>·</i>')+'</div>'+
      (look.length?'<div class="sbp-look"><b>Look</b> '+esc(look.join(' · '))+'</div>':'')+'</div><div class="sbp-brand">Top Corporate<br>Video Productions</div></header>';
    if((S.lookRefs||[]).length&&!bl)h+='<div class="sbp-refs"><b>Look references</b> '+S.lookRefs.map(function(x){return esc(x.l+': '+x.t)+' <span>youtu.be/'+x.id+'?t='+x.s+'</span>';}).join(' · ')+'</div>';
    h+='<table class="sbp-t"><colgroup><col style="width:6%"><col style="width:12%"><col style="width:10%"><col style="width:23%"><col style="width:21%"><col style="width:11%"><col style="width:17%"></colgroup>'+
      '<thead><tr><th>#</th><th>Picture</th><th>Shot &amp; camera</th><th>Voiceover</th><th>On camera</th><th>On screen</th><th>Notes &amp; references</th></tr></thead><tbody>';
    S.rows.forEach(function(r,i){var x=dur(r),mv=(MOVE.find(function(m){return m[0]===r.move;})||['',''])[1],notes=r.notes||'',see='',g=GFX.filter(function(q){return r.gfx[q[0]];}).map(function(q){return q[1];});
      var m=/^We see:\s*([^\n]*)\n?/.exec(notes);if(m){see=m[1];notes=notes.slice(m[0].length).trim();}
      h+='<tr><td class="sbp-c0"><b class="sbp-no">'+(i+1)+'</b>'+(bl?'<span class="sbp-tc">__:__</span>':'<span class="sbp-tc">'+mmss(acc)+'–'+mmss(acc+x.d)+'</span><span class="sbp-pt" style="--c:'+(PCOL[r.part]||'#CFC4FF')+'">'+esc(r.name||PLAB[r.part])+'</span>')+'</td>'+
        '<td><div class="sbp-im"'+(bl?' style="background:#fff"':'')+'>'+(r.img?'<img src="'+r.img+'" alt="">':'')+'</div>'+(see?'<div class="sbp-see">'+esc(see)+'</div>':'')+'</td>'+
        '<td>'+(bl?'':esc([r.shot,mv&&mv!=='—'?mv:''].filter(Boolean).join(', '))+(g.length?'<div class="sbp-g2">'+esc(g.join(', '))+'</div>':''))+'</td>'+
        '<td>'+esc(r.vo)+'</td>'+
        '<td>'+(r.cam?'<div class="sbp-who">'+esc(camLab(r))+'</div>'+esc(r.cam):'')+'</td>'+
        '<td>'+esc(r.typo)+'</td>'+
        '<td>'+(notes?'<div>'+esc(notes)+'</div>':'')+(r.refs.length?r.refs.map(function(z){return '<div class="sbp-ref">'+esc(z.l)+': '+esc(z.t)+' <span>youtu.be/'+z.id+'?t='+z.s+'</span></div>';}).join(''):'')+'</td></tr>';acc+=x.d;});
    h+='</tbody></table>';
    var K=bl?[]:kit();if(K.length)h+='<section class="sbp-kit"><h2>Shoot kit</h2><ul>'+K.map(function(x){return '<li>'+esc(x[0])+' <span>'+fr(x[1]).toLowerCase()+'</span></li>';}).join('')+'</ul></section>';
    return h+'<p class="sbp-ft">Made with the free video storyboard template · topcorporatevideoproduction.com/video-storyboard-template/</p>';}
  function copyTable(){var acc=0,rows=[['#','Time','Part','Shot','Camera','Voiceover','On camera','Speaker','On screen','Graphics','Notes']];
    S.rows.forEach(function(r,i){var x=dur(r);rows.push([i+1,mmss(acc)+'-'+mmss(acc+x.d),r.name||PLAB[r.part],r.shot,(MOVE.find(function(m){return m[0]===r.move;})||['',''])[1],r.vo,r.cam,r.cam?camLab(r):'',r.typo,GFX.filter(function(q){return r.gfx[q[0]];}).map(function(q){return q[1];}).join(', '),r.notes]);acc+=x.d;});
    var tsv=rows.map(function(r){return r.map(function(c){return String(c).replace(/[\t\n]/g,' ');}).join('\t');}).join('\n'),
        htm='<table>'+rows.map(function(r,i){return '<tr>'+r.map(function(c){return (i?'<td>':'<th>')+esc(c)+(i?'</td>':'</th>');}).join('')+'</tr>';}).join('')+'</table>';
    try{navigator.clipboard.write([new ClipboardItem({'text/html':new Blob([htm],{type:'text/html'}),'text/plain':new Blob([tsv],{type:'text/plain'})})]).then(function(){flash('Copied. Paste into Google Docs, Sheets or Word.');},function(){navigator.clipboard.writeText(tsv);flash('Copied as text.');});}catch(e){navigator.clipboard&&navigator.clipboard.writeText(tsv);flash('Copied as text.');}
    track('storyboard_copy');}
  /* ---------- Google Docs / Sheets export (Drive API, drive.file scope, token stays in the browser) ---------- */
  var GCID='301961856999-uemamvoqr93ir0aj96o7v04mu1tcistb.apps.googleusercontent.com',GKEY='tcvp_gtok';
  /* Google sign-in by redirect (no pop-up): Google sends the person back here with a short-lived token in the URL fragment.
     The token stays in this browser tab (sessionStorage) and goes only to Google's Drive API. */
  function gTokGet(){try{var x=JSON.parse(sessionStorage.getItem(GKEY)||'null');if(x&&x.exp>Date.now())return x.t;}catch(_){}return '';}
  function gTokSet(t,sec){try{sessionStorage.setItem(GKEY,JSON.stringify({t:t,exp:Date.now()+((+sec||3600)-120)*1000}));}catch(_){}}
  function gRedirect(kind,consent){var n=Math.random().toString(36).slice(2);try{localStorage.setItem(KEY,JSON.stringify(S));sessionStorage.setItem('tcvp_gst',n);}catch(_){}
    var q={client_id:GCID,redirect_uri:location.origin+location.pathname,response_type:'token',scope:'https://www.googleapis.com/auth/drive.file',include_granted_scopes:'true',state:kind+'.'+n};if(consent)q.prompt='consent';
    location.href='https://accounts.google.com/o/oauth2/v2/auth?'+Object.keys(q).map(function(k){return k+'='+encodeURIComponent(q[k]);}).join('&');}
  function gReturn(){var h=location.hash.slice(1);if(!/(^|&)(access_token|error)=/.test(h))return;var p={};h.split('&').forEach(function(x){var i=x.indexOf('=');p[decodeURIComponent(x.slice(0,i))]=decodeURIComponent(x.slice(i+1));});
    try{history.replaceState(null,'',location.pathname+location.search);}catch(_){}
    var st=String(p.state||'').split('.'),n='';try{n=sessionStorage.getItem('tcvp_gst')||'';sessionStorage.removeItem('tcvp_gst');}catch(_){}
    if(!n||st[1]!==n)return;var kind=st[0]==='sheet'?'sheet':'doc';
    if(p.error||!p.access_token){gMsg('Google access was not given, so nothing was created. You can still copy the storyboard with “Copy as table”.');track('storyboard_g'+kind+'_fail',{error:String(p.error||'no_token').slice(0,30)});return;}
    if(p.scope&&String(p.scope).indexOf('drive.file')<0){gNeedScope(kind);track('storyboard_g'+kind+'_fail',{error:'scope'});return;}
    gTokSet(p.access_token,p.expires_in);setTimeout(function(){gDo(kind);},300);}
  function gNeedScope(kind){try{sessionStorage.removeItem(GKEY);}catch(_){}gMsg('Google did not give access to Drive, so the file was not created. On the Google screen, tick the box that lets this site create files in your Google Drive. <button type="button" class="btn btn-dark btn-sm sb-gopen" data-gretry="'+kind+'">Try again</button>',true);}
  function gMsg(html,raw){var m=$('sb-msg');m.innerHTML=raw?html:esc(html);var t=document.querySelector('.sb-tools');if(t)t.scrollIntoView({behavior:'smooth',block:'center'});}
  function gUpload(tok,name,mime,target,body){var b='tcvp'+Date.now().toString(36),
      data='--'+b+'\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n'+JSON.stringify({name:name,mimeType:target})+'\r\n--'+b+'\r\nContent-Type: '+mime+'; charset=UTF-8\r\n\r\n'+body+'\r\n--'+b+'--';
    return fetch('https://www.googleapis.com/upload/drive/v3/files?uploadType=multipart&fields=id,webViewLink',{method:'POST',headers:{Authorization:'Bearer '+tok,'Content-Type':'multipart/related; boundary='+b},body:data})
      .then(function(r){if(r.ok)return r.json();return r.json().catch(function(){return {};}).then(function(j){var e=(j&&j.error)||{},rs=((e.errors||[])[0]||{}).reason||((e.details||[])[0]||{}).reason||e.status||'';throw new Error('drive '+r.status+' '+rs+' '+String(e.message||'').slice(0,80));});});}
  function sbTitle(){return ($('sb-title').value||'').trim()||((T()?T().label:'Video')+' storyboard');}
  function yt(z){return 'https://www.youtube.com/watch?v='+z.id+'&t='+z.s+'s';}
  function docHtml(){var acc=0,t=T(),look=[S.grade&&D.ex[S.grade]&&D.ex[S.grade].l,S.light&&D.ex[S.light]&&D.ex[S.light].l,S.anim&&D.ex[S.anim]&&D.ex[S.anim].l].filter(Boolean),tot=S.rows.reduce(function(a,r){return a+dur(r).d;},0);
    var th='style="background:#1C0A45;color:#ffffff;padding:6px;text-align:left;font-size:8pt"',td='style="border:1px solid #D9D1F2;padding:6px;vertical-align:top;font-size:8.5pt"';
    var h='<html><head><meta charset="utf-8"></head><body style="font-family:Arial,sans-serif;color:#1C0A45">';
    h+='<p style="color:#5B3BEB;font-size:9pt;font-weight:bold;letter-spacing:1px">VIDEO STORYBOARD</p><h1 style="font-size:20pt;margin:0">'+esc(sbTitle())+'</h1>';
    h+='<p style="color:#4A3D73;font-size:10pt">'+esc([(t?t.label:'Video'),mmss(tot)+' total',S.rows.length+' frames','16:9'].join(' · '))+'</p>';
    if(look.length)h+='<p style="font-size:10pt"><b>Look:</b> '+esc(look.join(' · '))+'</p>';
    if((S.lookRefs||[]).length)h+='<p style="font-size:10pt"><b>Look references:</b> '+S.lookRefs.map(function(z){return '<a href="'+yt(z)+'">'+esc(z.l+': '+z.t)+'</a>';}).join(' · ')+'</p>';
    h+='<table style="border-collapse:collapse;width:100%"><tr><th '+th+'>#</th><th '+th+'>Picture</th><th '+th+'>Shot and camera</th><th '+th+'>Voiceover</th><th '+th+'>On camera</th><th '+th+'>On screen</th><th '+th+'>Notes and references</th></tr>';
    S.rows.forEach(function(r,i){var x=dur(r),mv=(MOVE.find(function(m){return m[0]===r.move;})||['',''])[1],g=GFX.filter(function(q){return r.gfx[q[0]];}).map(function(q){return q[1];}),notes=r.notes||'',see='',m=/^We see:\s*([^\n]*)\n?/.exec(notes);if(m){see=m[1];notes=notes.slice(m[0].length).trim();}
      h+='<tr><td '+td+'><b>'+(i+1)+'</b><br>'+mmss(acc)+'–'+mmss(acc+x.d)+'<br><span style="color:#5B3BEB">'+esc(r.name||PLAB[r.part])+'</span></td>'+
        '<td '+td+'>'+(r.img?'<img src="'+r.img+'" width="110"><br>':'')+(see?'<i>'+esc(see)+'</i>':'')+'</td>'+
        '<td '+td+'>'+esc([r.shot,mv&&mv!=='—'?mv:''].filter(Boolean).join(', '))+(g.length?'<br><span style="color:#6B4A00">Graphics: '+esc(g.join(', '))+'</span>':'')+'</td>'+
        '<td '+td+'>'+esc(r.vo)+'</td><td '+td+'>'+(r.cam?'<span style="color:#5B3BEB;font-size:8pt">'+esc(camLab(r).toUpperCase())+'</span><br>'+esc(r.cam):'')+'</td><td '+td+'>'+esc(r.typo)+'</td>'+
        '<td '+td+'>'+esc(notes)+(r.refs.length?(notes?'<br>':'')+r.refs.map(function(z){return '<a href="'+yt(z)+'">'+esc(z.l+': '+z.t)+' @'+mmss(z.s)+'</a>';}).join('<br>'):'')+'</td></tr>';acc+=x.d;});
    h+='</table>';var K=kit();if(K.length)h+='<h2 style="font-size:14pt">Shoot kit</h2><ul style="font-size:10pt">'+K.map(function(x){return '<li>'+esc(x[0])+' <span style="color:#6B5C99">('+fr(x[1]).toLowerCase()+')</span></li>';}).join('')+'</ul>';
    return h+'<p style="color:#6B5C99;font-size:8pt">Made with the free video storyboard template at <a href="https://topcorporatevideoproduction.com/video-storyboard-template/">topcorporatevideoproduction.com</a></p></body></html>';}
  function sheetCsv(){var acc=0,rows=[['#','Time','Sec','Part','Shot','Camera','Graphics','Voiceover','On camera','Speaker','On screen','Picture','Notes','References']];
    S.rows.forEach(function(r,i){var x=dur(r),mv=(MOVE.find(function(m){return m[0]===r.move;})||['',''])[1],notes=r.notes||'',see='',m=/^We see:\s*([^\n]*)\n?/.exec(notes);if(m){see=m[1];notes=notes.slice(m[0].length).trim();}
      rows.push([i+1,mmss(acc)+' – '+mmss(acc+x.d),Math.round(x.d*2)/2,r.name||PLAB[r.part],r.shot,mv==='—'?'':mv,GFX.filter(function(q){return r.gfx[q[0]];}).map(function(q){return q[1];}).join(', '),r.vo,r.cam,r.cam?camLab(r):'',r.typo,see,notes,r.refs.map(function(z){return z.l+': '+yt(z);}).join('\n')]);acc+=x.d;});
    var K=kit();if(K.length){rows.push([]);rows.push(['Shoot kit']);K.forEach(function(k){rows.push([k[0],fr(k[1])]);});}
    return rows.map(function(r){return r.map(function(c){c=String(c==null?'':c);return /[",\n]/.test(c)?'"'+c.replace(/"/g,'""')+'"':c;}).join(',');}).join('\r\n');}
  /* after the file is created: landscape + column widths for the Doc, header, widths and banding for the Sheet (Docs/Sheets API, same drive.file token) */
  function gDocFix(tok,id){var H={Authorization:'Bearer '+tok,'Content-Type':'application/json'},base='https://docs.googleapis.com/v1/documents/'+id,pt=function(n){return {magnitude:n,unit:'PT'};};
    var post=function(req){return fetch(base+':batchUpdate',{method:'POST',headers:H,body:JSON.stringify({requests:req})}).catch(function(){});};
    return post([{updateDocumentStyle:{documentStyle:{flipPageOrientation:true,marginLeft:pt(36),marginRight:pt(36),marginTop:pt(36),marginBottom:pt(36)},fields:'flipPageOrientation,marginLeft,marginRight,marginTop,marginBottom'}}])
      .then(function(){return fetch(base+'?fields=body(content(startIndex,table(columns)))',{headers:H}).then(function(r){return r.json();});})
      .then(function(d){var t=((d&&d.body&&d.body.content)||[]).filter(function(e){return e.table;})[0];if(!t)return;var W=[44,92,78,156,146,86,118];
        return post(W.slice(0,t.table.columns).map(function(w,i){return {updateTableColumnProperties:{tableStartLocation:{index:t.startIndex},columnIndices:[i],tableColumnProperties:{widthType:'FIXED_WIDTH',width:pt(w)},fields:'widthType,width'}};}));})
      .catch(function(){});}
  var SHEET_W=[36,90,50,130,110,110,130,300,300,90,180,220,200,300];
  function gSheetFix(tok,id,n){var H={Authorization:'Bearer '+tok,'Content-Type':'application/json'},base='https://sheets.googleapis.com/v4/spreadsheets/'+id,C=SHEET_W.length;
    var rgb=function(h){return {red:parseInt(h.slice(1,3),16)/255,green:parseInt(h.slice(3,5),16)/255,blue:parseInt(h.slice(5,7),16)/255};};
    return fetch(base+'?fields=sheets.properties.sheetId',{headers:H}).then(function(r){return r.json();}).then(function(j){var sid=j.sheets[0].properties.sheetId;
      var req=[{updateSheetProperties:{properties:{sheetId:sid,gridProperties:{frozenRowCount:1}},fields:'gridProperties.frozenRowCount'}},
        {repeatCell:{range:{sheetId:sid},cell:{userEnteredFormat:{wrapStrategy:'WRAP',verticalAlignment:'TOP',textFormat:{fontFamily:'Arial',fontSize:10}}},fields:'userEnteredFormat(wrapStrategy,verticalAlignment,textFormat)'}},
        {addBanding:{bandedRange:{range:{sheetId:sid,startRowIndex:0,endRowIndex:n+1,startColumnIndex:0,endColumnIndex:C},rowProperties:{headerColor:rgb('#1C0A45'),firstBandColor:rgb('#FFFFFF'),secondBandColor:rgb('#F5F2FF')}}}},
        {repeatCell:{range:{sheetId:sid,startRowIndex:0,endRowIndex:1},cell:{userEnteredFormat:{textFormat:{bold:true,foregroundColor:rgb('#FFFFFF'),fontFamily:'Arial',fontSize:10},verticalAlignment:'MIDDLE',wrapStrategy:'WRAP'}},fields:'userEnteredFormat(textFormat,verticalAlignment,wrapStrategy)'}},
        {updateDimensionProperties:{range:{sheetId:sid,dimension:'ROWS',startIndex:0,endIndex:1},properties:{pixelSize:36},fields:'pixelSize'}},
        {repeatCell:{range:{sheetId:sid,startRowIndex:n+2,endRowIndex:n+3,startColumnIndex:0,endColumnIndex:1},cell:{userEnteredFormat:{textFormat:{bold:true,fontSize:12}}},fields:'userEnteredFormat.textFormat'}}];
      SHEET_W.forEach(function(w,i){req.push({updateDimensionProperties:{range:{sheetId:sid,dimension:'COLUMNS',startIndex:i,endIndex:i+1},properties:{pixelSize:w},fields:'pixelSize'}});});
      return fetch(base+':batchUpdate',{method:'POST',headers:H,body:JSON.stringify({requests:req})});}).catch(function(){});}
  function gDo(kind,fresh){var tok=gTokGet(),name=kind==='doc'?'Google Doc':'Google Sheet';if(!tok){gRedirect(kind);return;}
    gMsg('<span class="sb-spin"></span>Creating your '+name+' in Google Drive…',true);
    (kind==='doc'?gUpload(tok,sbTitle(),'text/html','application/vnd.google-apps.document',docHtml()):gUpload(tok,sbTitle(),'text/csv','application/vnd.google-apps.spreadsheet',sheetCsv()))
      .then(function(f){gMsg('<span class="sb-spin"></span>Formatting your '+name+'…',true);return (kind==='doc'?gDocFix(tok,f.id):gSheetFix(tok,f.id,S.rows.length)).then(function(){return f;});})
      .then(function(f){var url=f.webViewLink||('https://docs.google.com/'+(kind==='doc'?'document':'spreadsheets')+'/d/'+f.id+'/edit');
        if(fresh){try{window.open(url,'_blank','noopener');}catch(_){}}
        gMsg('Your '+esc(name)+' is ready in your Google Drive. <a class="btn btn-dark btn-sm sb-gopen" href="'+esc(url)+'" target="_blank" rel="noopener">Open the '+esc(name)+' ↗</a>',true);track('storyboard_g'+kind,{mode:'drive'});})
      .catch(function(e){var m=String(e&&e.message||'');
        if(/drive 401/.test(m)){try{sessionStorage.removeItem(GKEY);}catch(_){}gRedirect(kind);return;}
        if(/drive 403/.test(m)&&/scope|insufficient|permission/i.test(m)){gNeedScope(kind);}
        else gMsg('Google Drive did not accept the file ('+m.slice(6,90)+'). Try again, or use “Copy as table”.');
        track('storyboard_g'+kind+'_fail',{error:m.slice(0,60)});});}
  function gExport(kind){if(!S.rows.length){flash('Create the storyboard first.');return;}
    if(gTokGet()){gDo(kind,true);return;}
    gMsg('Taking you to Google to allow this site to create the file in your Drive. You will come straight back here.');track('storyboard_g'+kind+'_auth');setTimeout(function(){gRedirect(kind);},700);}
  function doPrint(){document.body.classList.add('sb-printing');setTimeout(function(){window.print();},50);}
  addEventListener('afterprint',function(){document.body.classList.remove('sb-printing');});
  function flash(m){$('sb-msg').textContent=m;setTimeout(function(){$('sb-msg').textContent='';},4000);}
  /* ---------- brief attach ---------- */
  function syncBrief(){var bw=$('sb-brief-wrap');if(!bw)return;var has=S.rows.some(function(r){return r.vo||r.cam||r.typo||r.notes;});if(has&&bw.hidden)bw.hidden=false;
    var f=bw.querySelector('form.briefform');if(!f)return;var box=$('sb-att');
    if(!box){var foot=f.querySelector('.bf-foot');if(!foot)return;box=document.createElement('label');box.id='sb-att';box.className='st-att';
      box.innerHTML='<input type="checkbox" id="sb-att-cb" checked><span>Attach my storyboard (text only, no images) to this brief. It is sent only when you submit and confirm the brief, and only to the studios you select and the publisher, as described below.</span>';
      foot.parentNode.insertBefore(box,foot);$('sb-att-cb').addEventListener('change',syncBrief);}
    var vt=f.querySelector('input[name=vtype]'),t=T(),tot=S.rows.reduce(function(a,r){return a+dur(r).d;},0);
    if(vt&&!vt.dataset.touched){vt.value=(t?t.label:'Video')+', about '+mmss(tot)+', '+S.rows.length+' frames';if(!vt._sb){vt._sb=1;vt.addEventListener('input',function(){vt.dataset.touched=1;});}}
    if($('sb-att-cb').checked&&has){var s=sbText();f.setAttribute('data-context','STORYBOARD ('+S.rows.length+' frames, about '+mmss(tot)+'):\n'+(s.length>6000?s.slice(0,6000)+'\n[Storyboard shortened. Ask the client for the full version.]':s));}else f.removeAttribute('data-context');}
  /* ---------- events ---------- */
  function rowOf(el){var a=el.closest('[data-row]');return a?S.rows.find(function(r){return r.id===a.getAttribute('data-row');}):null;}
  function init(){
    document.body.appendChild($('sb-printv'));
    S=load()||blank();
    var inc=null;try{inc=JSON.parse(sessionStorage.getItem('tcvp_script')||'null');sessionStorage.removeItem('tcvp_script');}catch(_){}
    if(inc&&inc.text&&(!S.script||confirm('Load the script from the script timer? Your current storyboard will be replaced.'))){S=blank();S.script=inc.text;if(D.types[inc.type])S.type=inc.type;start(true);}
    $('sb-type').value=S.type;$('sb-script').value=S.script||'';$('sb-title').value=S.title||'';$('sb-title').addEventListener('input',function(){S.title=this.value;save();});S.aspect='16:9';
    ['grade','light','anim'].forEach(function(k){$('sb-'+k).value=S[k]||'';});
    renderRows();syncBrief();gReturn();
    $('sb-lines').addEventListener('click',function(){var w=$('sb-work');w.classList.toggle('nolines');this.textContent=w.classList.contains('nolines')?'Show script lines':'Hide script lines';});
    $('sb-tour').addEventListener('click',tourStart);
    $('sb-ai').addEventListener('click',function(){aiSplit();track('storyboard_ai_click',{type:S.type});});
    $('sb-type').addEventListener('change',function(){S.type=this.value;update();});
    ['grade','light','anim'].forEach(function(k){$('sb-'+k).addEventListener('change',function(){S[k]=this.value;save();});$('sb-'+k+'-ex').addEventListener('click',function(e){e.preventDefault();var v=$('sb-'+k).value||(D.tech.find(function(x){return x[2]===k&&D.ex[x[0]]&&D.ex[x[0]].v.length;})||[])[0];if(v)examples(v,null,k);});});
    $('sb-addrow').addEventListener('click',function(){S.rows.push(newRow('other'));renderRows();});
    $('sb-print').addEventListener('click',function(){$('sb-printv').innerHTML=printView();track('storyboard_pdf');doPrint();});
    $('sb-copy').addEventListener('click',copyTable);
    $('sb-gdoc').addEventListener('click',function(){gExport('doc');});
    $('sb-msg').addEventListener('click',function(e){var b=e.target.closest('[data-gretry]');if(b)gRedirect(b.getAttribute('data-gretry'),true);});
    $('sb-gsheet').addEventListener('click',function(){gExport('sheet');});

    renderLook();$('sb-lookrefs').addEventListener('click',function(e){var u=e.target.getAttribute('data-unlook');if(u===null)return;S.lookRefs.splice(+u,1);renderLook();save();});
    $('sb-clear').addEventListener('click',function(){if(confirm('Clear the whole storyboard on this device?')){S=blank();$('sb-script').value='';renderRows();syncBrief();}});
    $('sb-blank').addEventListener('click',function(){var n=+this.getAttribute('data-n')||9,keep=S;S=blank();S.aspect=keep.aspect;S.type=keep.type;for(var i=0;i<n;i++)S.rows.push(newRow('other'));var h=printView(true);S=keep;$('sb-printv').innerHTML=h;doPrint();track('storyboard_blank');});
    var chips=$('sb-chips');
    chips.addEventListener('click',function(e){var b=e.target.closest('[data-chip]');if(!b)return;var id=b.getAttribute('data-chip'),c=S.chips.find(function(x){return x.id===id;});
      if(c.used){if(confirm('Remove this line from frame '+rowNo(c.used)+'?'))unplace(id);return;}
      if(e.shiftKey&&lastSel){var ids=S.chips.map(function(x){return x.id;}),a=ids.indexOf(lastSel),z=ids.indexOf(id);ids.slice(Math.min(a,z),Math.max(a,z)+1).forEach(function(k){var cc=S.chips.find(function(x){return x.id===k;});if(!cc.used)sel[k]=1;});}
      else{if(sel[id])delete sel[id];else sel[id]=1;}lastSel=id;renderChips();document.body.classList.toggle('sb-has-sel',Object.keys(sel).length>0);});
    var lastSel=null,drag=null;
    chips.addEventListener('dragstart',function(e){var b=e.target.closest('[data-chip]');if(!b)return;var id=b.getAttribute('data-chip');drag=sel[id]?Object.keys(sel):[id];e.dataTransfer.setData('text/plain',drag.map(function(k){return S.chips.find(function(x){return x.id===k;}).t;}).join(' '));e.dataTransfer.effectAllowed='copy';});
    var rows=$('sb-rows');
    rows.addEventListener('dragover',function(e){var z=e.target.closest('[data-drop]');if(z&&drag){e.preventDefault();z.classList.add('over');}});
    rows.addEventListener('dragleave',function(e){var z=e.target.closest('[data-drop]');if(z)z.classList.remove('over');});
    rows.addEventListener('drop',function(e){var z=e.target.closest('[data-drop]');if(!z||!drag)return;e.preventDefault();var r=rowOf(z);place(drag,r.id,z.getAttribute('data-drop'));drag=null;});
    document.addEventListener('dragend',function(){drag=null;});
    rows.addEventListener('input',function(e){var f=e.target.getAttribute('data-f'),r=rowOf(e.target);if(!r||!f)return;if(f==='typo'&&r.typoSug){r.typoSug=false;var sg=e.target.parentNode.querySelector('.sb-sug');if(sg)sg.remove();}if(e.target.tagName==='TEXTAREA')grow(e.target);r[f]=e.target.value;update();syncBrief();});
    ['mouseup','keyup','select'].forEach(function(ev){rows.addEventListener(ev,function(e){setTimeout(function(){selCheck(e.target);},0);});});
    rows.addEventListener('focusout',function(){setTimeout(function(){if(selAt&&document.activeElement!==selAt)selHide();},150);});
    addEventListener('scroll',function(){if(selAt)selCheck(selAt);},{passive:true});
    rows.addEventListener('change',function(e){var r=rowOf(e.target);if(!r)return;var f=e.target.getAttribute('data-f');
      if(e.target.hasAttribute('data-gfx')){r.gfx[e.target.getAttribute('data-gfx')]=e.target.checked;renderRows();return;}
      if(e.target.hasAttribute('data-img')){var file=e.target.files[0];if(!file)return;var rd=new FileReader();rd.onload=function(){var im=new Image();im.onload=function(){var w=Math.min(640,im.width),cv=document.createElement('canvas');cv.width=w;cv.height=Math.round(im.height*w/im.width);cv.getContext('2d').drawImage(im,0,0,cv.width,cv.height);r.img=cv.toDataURL('image/jpeg',0.72);renderRows();};im.src=rd.result;};rd.readAsDataURL(file);track('storyboard_image');return;}
      if(f==='dm'){var v=e.target.value;if(v==='vo'){if(r.cam&&!r.vo){r.vo=r.cam;r.cam='';}}else{r.who=v;if(r.vo&&!r.cam){r.cam=r.vo;r.vo='';}}r.dm=v;renderRows();track('storyboard_delivery',{mode:v});return;}
      if(f==='part'||f==='move'||f==='who'||f==='shot'){r[f]=e.target.value;renderRows();}});
    rows.addEventListener('click',function(e){var r=rowOf(e.target);if(!r)return;var a=e.target.getAttribute('data-act'),i=S.rows.indexOf(r);
      if(a==='del'){if((r.vo||r.cam||r.img)&&!confirm('Delete frame '+(i+1)+'?'))return;S.chips.forEach(function(c){if(c.used===r.id)c.used='';});S.rows.splice(i,1);renderRows();syncBrief();return;}
      if(a==='up'&&i>0){S.rows.splice(i-1,0,S.rows.splice(i,1)[0]);renderRows();return;}
      if(a==='down'&&i<S.rows.length-1){S.rows.splice(i+1,0,S.rows.splice(i,1)[0]);renderRows();return;}
      if(a==='add'){S.rows.splice(i+1,0,newRow(r.part));renderRows();return;}
      if(a==='rmimg'){r.img='';renderRows();return;}
      if(a==='pull'){moveLine(r,-1);return;}if(a==='push'){moveLine(r,1);return;}if(a==='split'){splitRow(r);return;}
      var p=e.target.getAttribute('data-put');if(p){var ids=Object.keys(sel);if(!ids.length){flash('Select lines in the script first: click them (Shift+click for a range).');return;}place(ids,r.id,p);return;}
      var x=e.target.getAttribute('data-ex');if(x){examples(x,r.id);return;}
      if(e.target.hasAttribute('data-exg')){var on=GFX.map(function(g){return g[0];}).filter(function(k){return r.gfx[k]&&D.ex[k]&&D.ex[k].v.length;});examples(on[0]||'typo',r.id,null,on.length?on:null);return;}
      var u=e.target.getAttribute('data-unref');if(u!==null){r.refs.splice(+u,1);renderRows();}});
    var ex=$('sb-ex');
    ex.addEventListener('click',function(e){if(e.target===ex||e.target.closest('.sb-exx')){ex.hidden=true;return;}
      var tb=e.target.closest('[data-tab]');if(tb){var k=tb.getAttribute('data-tab');if(exFor&&exFor.look){$('sb-'+exFor.look).value=k;S[exFor.look]=k;save();}examples(k,exFor&&exFor.row,exFor&&exFor.look,exFor&&exFor.only);return;}
      var p=e.target.closest('[data-play]');if(p&&window.tcvpModal){ex.hidden=true;playEx(p.getAttribute('data-play'),+p.getAttribute('data-s'),p.getAttribute('data-t'));return;}
      var u=e.target.closest('[data-ref]');if(u&&exFor){addRef(u.getAttribute('data-ref'),+u.getAttribute('data-s'),u.getAttribute('data-t'));}});
    addEventListener('keydown',function(e){if(e.key==='Escape'&&!ex.hidden)ex.hidden=true;});
  }
  function start(fromTimer){S.chips=chipsFrom(S.script||'');distribute();sel={};if(!fromTimer){renderRows();syncBrief();}
    $('sb-work').scrollIntoView({behavior:'smooth',block:'start'});}
  init();
})();
