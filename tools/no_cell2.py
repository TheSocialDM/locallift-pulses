"""Auditor fixes for no_cell.py: honest copy results, no 'from your phone' wording. Run once after it."""
import glob,pathlib
for f in sorted(glob.glob('live/*/v3/index.html')):
    p=pathlib.Path(f);s=p.read_text();M='montage' in f
    def r(a,b,n=1):
        global s
        assert s.count(a)==n,(f,s.count(a),a[:70]); s=s.replace(a,b)
    # review ask: log and say Copied only when it copied
    a=s.index("if(id==='send'){asks++;logAsk('Copied message');");e=s.index("\n",a);old=s[a:e]
    new="""if(id==='send'){const T=txt(),ok=()=>{asks++;logAsk('Copied message');/*llnocell*/box.innerHTML='<h3>Copied</h3><p>Paste it into your office texting tool, work email or resident portal. Your cell number stays out of it.</p><p class="ok">Added to your day and your desk list. Tomorrow you get a reminder to follow up once.</p><button class="btn p" id="cx">Done</button>'},no=()=>{box.innerHTML='<h3>Copy did not work</h3><p>Press and hold the message to copy it.</p><div class="msg" style="user-select:text;-webkit-user-select:text"></div><button class="btn p" id="cx">Done</button>';box.querySelector('.msg').textContent=T};try{navigator.clipboard.writeText(T).then(ok,no)}catch(x){no()}return}"""
    assert old.endswith("id=\"cx\">Done</button>'}"),old[-80:]
    s=s[:a]+new+s[e:]
    # card: count a copy as sent only when it copied
    r("mcLog('Sent by '+({text:'text',email:'email',share:'share'}[b.dataset.k]));","if(b.dataset.k!=='text')mcLog('Sent by '+b.dataset.k);")
    r("if(k==='text'){const ok=()=>open(","if(k==='text'){const ok=()=>{mcLog('Message copied');open(")
    r("""id="cx">Done</button>`),no=()=>open(""","""id="cx">Done</button>`)},no=()=>open(""")
    # review reminder copy
    r("""try{navigator.clipboard.writeText(fuText(a)).catch(()=>{})}catch(x){}c.textContent='Copied ✓';a.fuc=1;svL();return}""",
      """const no=()=>{c.textContent='Copy did not work'};try{navigator.clipboard.writeText(fuText(a)).then(()=>{c.textContent='Copied ✓';a.fuc=1;svL()},no)}catch(x){no()}return}""")
    if M:
        r("just text me back.","just reply or call our office.")
        r("Copy the text, send it from your phone, then tap Sent.","Copy the message, paste it into your office texting tool or work email, then tap Sent.")
        r("with a follow up text ready to send.","with a follow up message ready to copy.")
    p.write_text(s);print('ok',f)
