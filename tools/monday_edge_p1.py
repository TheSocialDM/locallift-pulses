"""Monday Edge phase 1 for a LocalLift Live v3 app (Montage first, Dec 3 2026).
Adds: Tour Score (5 during tour boxes plus how it ended), Copy Yardi note,
tour follow up timer card on Today (24 hour window), per staff code event store
(localStorage <pre>-edge, plus GA4 app_action with a code param), and a What's new
sheet shown once per phone per release (3 features, Try it buttons).
Usage: python3 tools/monday_edge_p1.py live/montage-r8x2 2026-12-03a"""
import sys,re,pathlib
app=pathlib.Path(sys.argv[1]);NEWV=sys.argv[2]
p=app/'v3/index.html';s=p.read_text()
if 'id="lledge"' in s:
    print('already patched');sys.exit(0)
def rep(old,new):
    global s
    assert s.count(old)==1,('count',s.count(old),old[:80]);s=s.replace(old,new)
PROP=re.search(r"var P='([a-z-]+)',ME=",s).group(1)
NAME=re.search(r"short_name:'([^']+?) Live'",s).group(1)

# 1. GA4 app_action carries a short staff code id and lands in the local edge store
rep("var A=function(a,d){try{if(typeof gtag==='function')gtag('event','app_action',{property:P,staff:who(),action:a,detail:d||'',transport_type:'beacon'})}catch(x){}};",
    "var cid=function(){var c='';try{c=localStorage.getItem(['ll','team'].join('-'))||''}catch(e){}return c.replace(/[^a-f0-9]/g,'').slice(0,8)||'none'};\n"
    "var A=function(a,d){try{if(typeof gtag==='function')gtag('event','app_action',{property:P,staff:who(),code:cid(),action:a,detail:d||'',transport_type:'beacon'})}catch(x){}try{if(window.llEdgeStore)window.llEdgeStore(a,d)}catch(x){}};")

# 2. a tour with Tour Score taps counts as a tour
rep("const tHas=t=>t&&(t.name||t.heard||t.rivals.length||t.qs.length||t.notes||(t.shown&&t.shown.length));",
    "const tHas=t=>t&&(t.name||t.heard||t.rivals.length||t.qs.length||t.notes||(t.shown&&t.shown.length)||(t.sc&&((t.sc.b||[]).some(Boolean)||t.sc.end)));")

EDGE=r"""
/* ===== Monday Edge phase 1: Tour Score, Copy Yardi note, tour follow ups, edge event store ===== */
const EK='ll-edge';
const edgeGet=()=>{try{return JSON.parse(localStorage.getItem(EK)||'[]')}catch(x){return []}};
window.llEdgeStore=(a,d)=>{try{const c=(localStorage.getItem(['ll','team'].join('-'))||'').replace(/[^a-f0-9]/g,'').slice(0,8)||'none';const L=edgeGet().filter(e=>e.t>Date.now()-60*864e5);L.push({t:Date.now(),d:dkey(Date.now()),c,n:(me||'').split(' ')[0].slice(0,20),a:String(a).slice(0,30),x:String(d||'').slice(0,60)});localStorage.setItem(EK,JSON.stringify(L.slice(-1500)))}catch(x){}};
const edge=(a,d)=>{if(typeof window.llAppAction==='function')window.llAppAction(a,d);else window.llEdgeStore(a,d)};
window.llEdgeWeek=(from)=>{const f=from||dkey(Date.now()-6*864e5),o={};edgeGet().filter(e=>e.d>=f).forEach(e=>{const k=e.c+'|'+(e.n||'');const r=o[k]||(o[k]={code:e.c,name:e.n,counts:{}});r.counts[e.a]=(r.counts[e.a]||0)+1});return Object.values(o)};
const TSB=['Asked their move in date','Showed a home that fits their budget','Shared today\'s offer and when it ends','Asked which other places they\'re touring','Asked for the application'];
const TSE=[['applied','Applied today'],['deciding','Still deciding'],['notready','Not ready: moving in 60+ days'],['notnow','Not ready: buying a home, credit or other'],['rival','Chose another community']];
const TSN={applied:'Applied today',deciding:'Still deciding',notready:'Not ready, moving in 60+ days (not counted against closing)',notnow:'Not ready, buying a home, credit or other (not counted against closing)',rival:'Chose another community'};
const tsOf=t=>t.sc||(t.sc={b:[0,0,0,0,0],end:''});
const tsScore=t=>t&&t.sc?(t.sc.b||[]).filter(Boolean).length*20:0;
const tsBox=T=>{const S=tsOf(T);return `<div class="tsx" id="tsBox"><div class="tsh"><b>Tour Score</b><span><em id="tsN">${tsScore(T)}</em>/100</span></div><p class="tsp">Tap as you go. Your Yardi note writes itself from the same taps.</p><small class="tsk">During the tour</small>${TSB.map((x,i)=>`<button type="button" class="tsc${S.b[i]?' on':''}" data-tsb="${i}" aria-pressed="${!!S.b[i]}"><i aria-hidden="true"></i><span>${esc(x)}</span></button>`).join('')}<small class="tsk">How it ended</small><div class="tse">${TSE.map(([k,l])=>`<button type="button" data-tse="${k}" aria-pressed="${S.end===k}">${esc(l)}</button>`).join('')}</div><button type="button" class="btn g tsy" data-yc="live"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3"/></svg>Copy Yardi note</button></div>`};
const ycNote=(t,k)=>{const S=t.sc||{b:[],end:''},ds=new Date((k||dkey(Date.now()))+'T12:00').toLocaleDateString('en-US',{weekday:'short',month:'short',day:'numeric'});const done=TSB.filter((x,i)=>S.b[i]),miss=TSB.filter((x,i)=>!S.b[i]);let n=`__NAME__ tour, ${ds}, ${t.t}${me?'. Leasing: '+me:''}\n`;if(t.name)n+=`Prospect: ${t.name}\n`;if(t.heard)n+=`Found us: ${t.heard}\n`;if(t.rivals.length)n+=`Also touring: ${t.rivals.join(', ')}\n`;if(t.shown&&t.shown.length)n+=`Shown: ${t.shown.join(', ')}\n`;if(t.qs.length)n+=`Asked: ${t.qs.map(q=>q[0]).join(' / ')}\n`;if(S.end)n+=`Outcome: ${TSN[S.end].replace(/ \(.*\)/,'')}${S.end==='rival'&&t.rivals.length?' ('+t.rivals.join(', ')+')':''}\n`;n+=`Tour Score ${tsScore(t)}/100${done.length?'. Done: '+done.join('; '):''}${miss.length?'. Next time: '+miss.join('; '):''}\n`;if(t.notes)n+=`Notes: ${t.notes}\n`;return n.trim()};
const ycCopy=(txt,b)=>{const ok=()=>{if(b){b.classList.add('done');b.lastChild.textContent='Copied. Paste it into Yardi'}};const fb=()=>{try{const ta=document.createElement('textarea');ta.value=txt;ta.setAttribute('readonly','');ta.style.position='fixed';ta.style.opacity='0';document.body.appendChild(ta);ta.select();document.execCommand('copy');ta.remove();ok()}catch(x){}};try{if(navigator.clipboard&&window.isSecureContext)navigator.clipboard.writeText(txt).then(ok,fb);else fb()}catch(x){fb()}};
const ycBtn=(k,i)=>`<button type="button" class="btn g tsy" data-yc="${k}|${i}"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3"/></svg>Copy Yardi note</button>`;
const tfuDue=()=>{const out=[],now=Date.now();Object.keys(LOG).forEach(k=>{(LOG[k].tours||[]).forEach((t,i)=>{if(!t.fin||t.fu||(t.sc&&t.sc.end==='applied'))return;const h=(now-t.fin)/36e5;if(h>=0&&h<=72)out.push({k,i,t,h})})});return out.sort((a,b)=>a.t.fin-b.t.fin)};
const tfuText=t=>{const sp=D&&D.compete&&D.compete.us&&D.compete.us.special;return `Hi${t.name?' '+t.name:''}! Thanks for touring __NAME__. It was great to meet you.${sp?' A reminder on today\'s offer: '+sp+'.':''} Any questions about the homes you saw, just text me back.\n${me||''}${me?', ':''}__NAME__`};
const tfuCard=()=>{const l=tfuDue();if(!l.length)return'';return `<section class="w tfu" id="tfuCard"><div class="wt"><b>Tour follow ups</b><span>${l.length} to send</span></div><p class="tsp">Follow up within 24 hours of the tour. Copy the text, send it from your phone, then tap Sent.</p>${l.map(x=>{const left=Math.round(24-x.h);return `<div class="fu" style="display:block"><b>${esc(x.t.name||'Your tour')} · ${x.k===dkey(Date.now())?'today':'on '+x.k.slice(5).replace('-','/')} ${esc(x.t.t)}</b><small class="${left>0?'':'late'}">${left>0?left+' hour'+(left===1?'':'s')+' left in the 24 hour window':'Past 24 hours. Send it now anyway.'}</small><div style="display:flex;gap:8px;margin-top:8px"><button class="btn p" style="flex:1;padding:10px" data-tfc="${x.k}|${x.i}">Copy follow up</button><button class="btn g" style="flex:1;padding:10px" data-tfd="${x.k}|${x.i}">Sent</button></div></div>`}).join('')}</section>`};
const tsPaint=()=>{const lt=liveT();const n=document.getElementById('tsN');if(n&&lt)n.textContent=tsScore(lt)};
document.addEventListener('click',e=>{try{
 const b=e.target.closest('[data-tsb],[data-tse]');if(b){const lt=liveT();if(!lt)return;const S=tsOf(lt);
  if(b.dataset.tsb!==undefined){const i=+b.dataset.tsb;S.b[i]=S.b[i]?0:1;b.classList.toggle('on',!!S.b[i]);b.setAttribute('aria-pressed',!!S.b[i])}
  else{const k=b.dataset.tse;S.end=S.end===k?'':k;b.parentNode.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x.dataset.tse===S.end))}
  svL();tsPaint();return}
 const y=e.target.closest('[data-yc]');if(y){let t=null,k=dkey(Date.now());if(y.dataset.yc==='live')t=liveT();else{const [kk,ii]=y.dataset.yc.split('|');k=kk;t=LOG[kk]&&LOG[kk].tours[+ii]}if(!t)return;ycCopy(ycNote(t,k),y);t.yc=1;svL();edge('yardi_copy',String(tsScore(t)));return}
 const f=e.target.closest('[data-tfc],[data-tfd]');if(f){const [k,i]=(f.dataset.tfc||f.dataset.tfd).split('|');const t=LOG[k]&&LOG[k].tours[+i];if(!t)return;
  if(f.dataset.tfc){ycCopy(tfuText(t),null);f.textContent='Copied';t.fuc=1;svL();edge('follow_up_copy','');return}
  const h=(Date.now()-t.fin)/36e5;t.fu=Date.now();svL();edge('follow_up',h<=24?'within_24h':'late');logEv('fu','Tour follow up sent'+(t.name?' to '+t.name:'')+(h<=24?' within 24 hours':''));show(cur);return}
}catch(x){}});
/* finishing a tour: stamp it, start the 24 hour follow up timer, log score and outcome events (runs before the tour saved sheet) */
document.addEventListener('click',e=>{try{if(!e.target.closest('#tFin'))return;const lt=liveT();if(!lt||!tHas(lt))return;lt.fin=Date.now();svL();const S=lt.sc||{end:''};edge('tour_scored',String(tsScore(lt)));if(S.end==='applied')edge('applied','tour');else if(S.end)edge('tour_end',S.end)}catch(x){}},true);
/* ===== end Monday Edge phase 1 ===== */
""".replace('__NAME__',NAME)
rep("const tour=(k)=>{",EDGE+"const tour=(k)=>{")
rep("<h4>Notes and follow up</h4>","${tsBox(T)}<h4>Notes and follow up</h4>")
rep("if(t.notes)s+=`Notes and follow up: ${t.notes}\\n`",
    "if(t.sc&&((t.sc.b||[]).some(Boolean)||t.sc.end))s+=`Tour Score: ${tsScore(t)}/100${t.sc.end?' · '+TSN[t.sc.end]:''}\\n`;if(t.notes)s+=`Notes and follow up: ${t.notes}\\n`")
rep("${fuCard()}","${fuCard()}${tfuCard()}")
rep('<button class="btn p" id="dOpen">📤 Send my day to my desk</button>',
    '${lt&&tHas(lt)?`<p class="tsp" style="margin:10px 0 0">Tour Score <b>${tsScore(lt)}/100</b>${lt.sc&&lt.sc.end?" · "+esc(TSN[lt.sc.end].replace(/ \\(.*\\)/,"")):""}. ${lt.sc&&lt.sc.end==="applied"?"Nice close.":"Your follow up is waiting on Today."}</p>`+ycBtn(dkey(Date.now()),L.tours.indexOf(lt)):""}<button class="btn p" id="dOpen">📤 Send my day to my desk</button>')

WN=r"""
/* ===== What's new: once per phone per release, max 3 features, Try it buttons ===== */
const WNREL='__REL__',WNK='ll-wn';
const WNF=[['score','Tour Score','Tap 5 quick boxes during the tour, then how it ended. Your score fills in as you go. Not ready prospects never count against you.','tour'],
 ['copy','Copy Yardi note','One tap copies a clean guest card note with everything you tapped on the tour. Paste it into Yardi. No retyping.','copy'],
 ['clock','Follow up in 24 hours','Finished tours land on Today with a follow up text ready to send. Tap Sent and it counts on your week.','fu']];
const WNI={score:'<circle cx="12" cy="12" r="8"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',copy:'<rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3"/>',clock:'<circle cx="12" cy="12" r="8"/><path d="M12 8v4l3 2"/>'};
const wnSeen=()=>{try{return localStorage.getItem(WNK)===WNREL}catch(x){return true}};
window.__llWN=!wnSeen();
const wnShow=()=>{try{localStorage.setItem(WNK,WNREL)}catch(x){}window.__llWN=false;edge('whats_new_seen',WNREL);open(`<div class="wn"><span class="wnb">NEW</span><h3>3 new ways to win this week</h3><p class="tsp">Takes 30 seconds to learn.</p>${WNF.map(f=>`<div class="wnf"><i><svg viewBox="0 0 24 24" aria-hidden="true">${WNI[f[0]]}</svg></i><span><b>${esc(f[1])}</b><small>${esc(f[2])}</small><button type="button" data-wn="${f[3]}">Try it ›</button></span></div>`).join('')}<button class="btn p" id="cx">Got it</button></div>`)};
const wnPending=()=>{if(!D)return true;const r=RA();let k='';try{k=localStorage.getItem('ll-ralert')||''}catch(x){}if(r&&r.day===dkey(Date.now())&&k!==r.day)return true;const N=D.notice;if(N&&N.id&&localStorage.getItem('ll-notice')!==N.id&&!(N.until&&dkey(Date.now())>N.until))return true;return false};
const wnTry=(n=0)=>{try{if(wnSeen()){window.__llWN=false;return}if(document.visibilityState!=='visible'||sh.classList.contains('on')||gateUp()||wnPending()){if(n<600)setTimeout(()=>wnTry(n+1),1500);else window.__llWN=false;return}wnShow()}catch(x){window.__llWN=false}};
setTimeout(()=>wnTry(),1800);
document.addEventListener('click',e=>{const b=e.target.closest('[data-wn]');if(!b)return;const k=b.dataset.wn;edge('whats_new_try',k);
 if(k==='fu'&&tfuDue().length){close();show('today');setTimeout(()=>{const c=document.getElementById('tfuCard');if(c)c.scrollIntoView({behavior:'smooth',block:'center'})},120);return}
 tour('');setTimeout(()=>{const t=document.getElementById('tsBox');if(!t)return;const y=k==='copy'?t.querySelector('.tsy'):t;y.scrollIntoView({behavior:'smooth',block:k==='copy'?'center':'start'});if(k==='copy')y.classList.add('pulse1')},200)});
/* ===== end What's new ===== */
""".replace('__REL__',NEWV)
rep("$('bTour').addEventListener('click',()=>tour(''));","$('bTour').addEventListener('click',()=>tour(''));"+WN)
# the one time My card intro waits for What's new
rep("&&!(g&&g.offsetParent)){clearInterval(iv);mcIntro()}","&&!(g&&g.offsetParent)&&!window.__llWN){clearInterval(iv);mcIntro()}")

CSS="""<style id="lledge">.tsx{margin:14px 0 4px;background:#fff;border:1px solid #eadfce;border-radius:16px;padding:14px}.tsh{display:flex;justify-content:space-between;align-items:baseline}.tsh b{font-size:17px}.tsh span{font-size:13px;font-weight:700;color:#6e6155}.tsh em{font-style:normal;font-size:24px;font-weight:800;color:#b46e26;margin-right:1px}.tsp{margin:4px 0 6px;font-size:13.5px;color:#6e6155;line-height:1.45}.tsk{display:block;margin:12px 0 2px;font-size:11.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#6e6155}.tsc{display:flex;align-items:center;gap:10px;width:100%;text-align:left;background:#fff;border:1px solid #eadfce;border-radius:12px;padding:11px 12px;margin-top:7px;font:inherit;font-size:14.5px;color:inherit;cursor:pointer;min-height:46px}.tsc i{width:22px;height:22px;border-radius:7px;border:2px solid #cdbfae;flex-shrink:0;display:grid;place-items:center}.tsc.on{border-color:#b7dcc2;background:#f3faf5}.tsc.on i{background:#15803D;border-color:#15803D}.tsc.on i:after{content:"";width:6px;height:11px;border:solid #fff;border-width:0 2.5px 2.5px 0;transform:translateY(-1px) rotate(45deg)}.tse{display:flex;flex-wrap:wrap;gap:7px;margin-top:7px}.tse button{border:1px solid #eadfce;background:#fff;border-radius:99px;padding:9px 13px;font:inherit;font-size:13.5px;font-weight:600;color:inherit;cursor:pointer;min-height:40px;text-align:left}.tse button[aria-pressed=true]{background:#2a1d14;border-color:#2a1d14;color:#fff}.tsy{display:flex;align-items:center;justify-content:center;gap:8px;margin-top:12px}.tsy svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}.tsy.done{border-color:#15803D;color:#15803D}.tsy.pulse1{animation:tsp1 1s ease 2}@keyframes tsp1{50%{box-shadow:0 0 0 6px rgba(180,110,38,.25)}}.tfu small.late{color:#b42318;font-weight:700}
.wn{position:relative}.wnb{display:inline-block;background:linear-gradient(135deg,#b46e26,#d08a3c);color:#fff;font-size:11px;font-weight:800;letter-spacing:.12em;border-radius:99px;padding:5px 10px;animation:wnpop .6s cubic-bezier(.3,1.6,.5,1)}@keyframes wnpop{from{transform:scale(0)}}.wn h3{margin:10px 0 0}.wnf{display:flex;gap:12px;align-items:flex-start;background:#fff;border:1px solid #eadfce;border-radius:16px;padding:12px;margin-top:9px;animation:wnup .45s ease backwards}.wnf:nth-of-type(2){animation-delay:.12s}.wnf:nth-of-type(3){animation-delay:.24s}@keyframes wnup{from{opacity:0;transform:translateY(14px)}}.wnf i{width:36px;height:36px;border-radius:11px;background:#2a1d14;display:grid;place-items:center;flex-shrink:0}.wnf i svg{width:20px;height:20px;fill:none;stroke:#fff;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}.wnf b{display:block;font-size:15px}.wnf small{display:block;font-size:13.5px;color:#6e6155;line-height:1.45;margin-top:2px}.wnf button{margin-top:6px;border:0;background:none;padding:6px 0;font:inherit;font-size:14px;font-weight:800;color:#b46e26;cursor:pointer;min-height:36px}
@media (prefers-reduced-motion:reduce){.wnb,.wnf,.tsy.pulse1{animation:none}}
@media (prefers-color-scheme:dark){.tsx,.tsc,.tse button,.wnf{background:#1c1c1e;border-color:#3a3a3c;color:#f2f2f7}.tsp,.tsk,.tsh span,.wnf small{color:#aeaeb2}.tsh em,.wnf button{color:#e0a463}.tsc.on{background:#0f2a18;border-color:#1f6b3a}.tsc i{border-color:#636366}.tse button[aria-pressed=true]{background:#e0a463;border-color:#e0a463;color:#1c1712}.wnf i{background:#3a2a1c}.tfu small.late{color:#ff8a80}.tsy.done{color:#6ee7a0;border-color:#6ee7a0}}</style>
"""
rep("</head>\n<body class=\"gated\">",CSS+"</head>\n<body class=\"gated\">")

# release
s,n=re.subn(r"const APPV='[^']*';","const APPV='"+NEWV+"';",s);assert n==1
p.write_text(s);(app/'v3/version.txt').write_text(NEWV)
print('patched',p,NEWV,NAME,PROP)
