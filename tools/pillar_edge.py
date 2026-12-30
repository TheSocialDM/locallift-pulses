"""Bring a Pillar app up to the Montage shell: Tour Score, Copy Yardi note, 24 hour tour follow ups and the round Help button.
Blocks are read from live/montage-r8x2/v3 so later Montage fixes come along. No What's new sheet (nothing is new to a new team).
Usage: python3 tools/pillar_edge.py huxley-h7k2|cuvee-c6v2|elevation-santan-e3t8 <APPV>"""
import sys,re,os
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'..'))
A,NEWV=sys.argv[1],sys.argv[2]
P=os.path.join(R,'live',A,'v3/index.html');s=open(P).read();m=open(os.path.join(R,'live/montage-r8x2/v3/index.html')).read()
if 'id="lledge"' in s: print('already patched');sys.exit(0)
PRE=re.search(r"const K='([a-z]+)-team'",s).group(1)
COL={'huxley-h7k2':('#c8241d','#d9534d','#f2a49f','200,36,29'),'cuvee-c6v2':('#7b2340','#a03a5c','#e3a6b8','123,35,64'),'elevation-santan-e3t8':('#2b5f87','#4d86b3','#9cc3e0','43,95,135')}[A]
def rep(old,new):
    global s
    assert s.count(old)==1,('count',s.count(old),old[:90]);s=s.replace(old,new)
def grab(a,b):
    i=m.index(a);return m[i:m.index(b,i)+len(b)]
NAME=re.search(r"short_name:'([^']+?) Live'",s).group(1)
FULL={'Huxley':'Huxley Scottsdale','Elevation':'Elevation SanTan'}.get(NAME,NAME)
rep("var A=function(a,d){try{if(typeof gtag==='function')gtag('event','app_action',{property:P,staff:who(),action:a,detail:d||'',transport_type:'beacon'})}catch(x){}};",
 "var cid=function(){var c='';try{c=localStorage.getItem(['%s','team'].join('-'))||''}catch(e){}return c.replace(/[^a-f0-9]/g,'').slice(0,8)||'none'};\n"%PRE+
 "var A=function(a,d){try{if(typeof gtag==='function')gtag('event','app_action',{property:P,staff:who(),code:cid(),action:a,detail:d||'',transport_type:'beacon'})}catch(x){}try{if(window.llEdgeStore)window.llEdgeStore(a,d)}catch(x){}};")
rep("const tHas=t=>t&&(t.name||t.heard||t.rivals.length||t.qs.length||t.notes||(t.shown&&t.shown.length));",
 "const tHas=t=>t&&(t.name||t.heard||t.rivals.length||t.qs.length||t.notes||(t.shown&&t.shown.length)||(t.sc&&((t.sc.b||[]).some(Boolean)||t.sc.end)));")
E=grab('/* ===== Monday Edge phase 1','/* ===== end Monday Edge phase 1 ===== */')+'\n'
E=E.replace("['ll','team']","['%s','team']"%PRE).replace("'ll-edge'","'%s-edge'"%PRE).replace('Montage',FULL)
# the staff version of the offer ends with "ask your manager", so a prospect's text gets the short offer instead
assert 'D.compete.us.special;' in E
E=E.replace("const sp=D&&D.compete&&D.compete.us&&D.compete.us.special;","const sp0=D&&D.compete&&D.compete.us&&D.compete.us.specialShort,sp=sp0?sp0[0].toUpperCase()+sp0.slice(1):'';")
E=E.replace("A reminder on today\\'s offer. ","Today\\'s offer: ")
rep("const tour=(k)=>{",E+"const tour=(k)=>{")
rep("<h4>Notes and follow up</h4>","${tsBox(T)}<h4>Notes and follow up</h4>")
rep("if(t.notes)s+=`Notes and follow up: ${t.notes}\\n`","if(t.sc&&((t.sc.b||[]).some(Boolean)||t.sc.end))s+=`Tour Score: ${tsScore(t)}/100${t.sc.end?' · '+TSN[t.sc.end]:''}\\n`;if(t.notes)s+=`Notes and follow up: ${t.notes}\\n`")
rep("${fuCard()}","${fuCard()}${tfuCard()}")
q='<button class="btn p" id="dOpen">'
i=m.index(q);k=m.rindex('${lt&&tHas(lt)?`<p class="tsp"',0,i);rep(q,m[k:i]+q)
css=grab('<style id="lledge">','</style>');css=re.sub(r'\n?\.wn\{position:relative\}.*?(?=\n@media)','',css,count=1,flags=re.S).replace('.wnb,.wnf,.tsy.pulse1','.tsy.pulse1')
css=css.replace(',.wnf{','{').replace(',.wnf small{','{').replace(',.wnf button{','{');css=re.sub(r'\.wn[a-z]*[^{},]*\{[^{}]*\}','',css)
for a,b in {'#b46e26':COL[0],'#d08a3c':COL[1],'#e0a463':COL[2],'180,110,38':COL[3],'#2a1d14':'#1c1c1e','#eadfce':'#e7e5e2','#6e6155':'#5f5f63','#cdbfae':'#b9b6b2','#1c1712':'#1c1c1e','#3a2a1c':'#2c2c2e'}.items(): css=css.replace(a,b)
left=[h for h in set(re.findall(r'#[0-9a-f]{6}',css)) if h in ('#b46e26','#2a1d14')];assert not left
rep('</head>\n<body class="gated">',css+'\n</head>\n<body class="gated">')
# round Help button in the dock
rep("#mcBtn svg{color:","#mcHelp{background:rgba(255,255,255,.94);color:#1c1c1e;padding:11px!important;width:44px;height:44px;justify-content:center}#mcHelp svg{width:20px;height:20px}#mcBtn svg{color:")
i=m.index('<button id="mcHelp"');h=m[i:m.index('</button>',i)+9]
rep("</button><button id=\"mcBtn\" type","</button>"+h+"<button id=\"mcBtn\" type")
i=m.index("dk.querySelector('#mcHelp')");ln=m[i:m.index('\n',i)]
rep("dk.querySelector('#mcBtn').addEventListener('click',mcCard);","dk.querySelector('#mcBtn').addEventListener('click',mcCard);\n"+ln)
assert '.hlph' in s
s,n=re.subn(r"const APPV='[^']*';","const APPV='"+NEWV+"';",s);assert n==1
open(P,'w').write(s);open(os.path.join(R,'live',A,'v3/version.txt'),'w').write(NEWV+'\n')
print('patched',A,NEWV,PRE,FULL)
