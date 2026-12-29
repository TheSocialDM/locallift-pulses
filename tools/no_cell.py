"""Dec 29 2026 (Michael): the staff apps never open the phone's own Messages app, so a consultant's
cell number is never shown to a prospect or resident. Text it and the review ask now copy the message instead.
Usage: python3 tools/no_cell.py <APPV>   (all apps; then rebuild each demo with tools/build_demo.py)"""
import sys,re,glob,pathlib
V=sys.argv[1]
R=[
("""if(k==='text'){location.href='sms:?&body='+encodeURIComponent(mcMsg());}""",
 """if(k==='text'){const ok=()=>open(`<h3 style="margin-top:0">${I("check")}Message copied</h3><p style="margin:0;font-size:15px">Paste it into your office texting tool, work email or work chat. Your cell number stays out of it.</p><button class="btn p" data-mc="open">Back to my card</button><button class="btn g" id="cx">Done</button>`),no=()=>open(`<h3 style="margin-top:0">Copy this message</h3><p style="margin:0 0 8px;font-size:15px">Press and hold the text to copy it.</p><div class="mcmsg" style="user-select:text;-webkit-user-select:text">${esc(mcMsg()).replace(/\\n/g,'<br>')}</div><button class="btn p" data-mc="open">Back to my card</button>`);try{navigator.clipboard.writeText(mcMsg()).then(ok,no)}catch(x){no()}return}"""),
("'Opens Messages with this filled in. You pick the person and tap send.'",
 "'Your cell number stays private. In person, show your QR code. Not in person, copy this into your office texting tool, or go back and tap Email it.'"),
("'Opens Mail with this filled in. Your short named link is in it.'","'Opens your mail app with this filled in. Send it from your work email.'"),
("""'Opens your phone\\'s share menu: AirDrop, WhatsApp, Messenger, anything.'""",
 """'Opens your phone\\'s share menu. Pick a work app or work email. Sharing through Messages or WhatsApp shows your own number.'"""),
('{text:"Open Messages",email:"Open Mail"','{text:"Copy the message",email:"Open Mail"'),
("Or send from my own phone","Copy a short message"),
("logAsk('Text from my phone')","logAsk('Copied message')"),
]
for f in sorted(glob.glob('live/*/v3/index.html')):
    p=pathlib.Path(f);s=p.read_text()
    if "Message copied</h3><p style" in s: print('already',f);continue
    for a,b in R:
        assert s.count(a)==1,(f,s.count(a),a[:60]); s=s.replace(a,b)
    n=s.count('Text or call me at');assert n==3,(f,n);s=s.replace('Text or call me at','Call me at')
    a=s.index("/*llsendlive*/");e=s.index("<p class=\"ok\">",a)
    s=s[:a]+"""try{navigator.clipboard.writeText(txt())}catch(x){}/*llnocell*/box.innerHTML='<h3>Copied</h3><p>Paste it into your office texting tool, work email or resident portal. Your cell number stays out of it.</p>"""+s[e:]
    assert 'sms:?' not in s,f
    s,k=re.subn(r"const APPV='[^']*'",f"const APPV='{V}'",s);assert k==1
    p.write_text(s);(p.parent/'version.txt').write_text(V+('\n' if (p.parent/'version.txt').read_text().endswith('\n') else ''));print('ok',f)
