"""Print kit for a Pillar app (review asks): work order door hanger, leasing desk card, move in and renewal cards.
QR codes open moveinlocal.com/review/<key>/ with a src tag per piece.
Usage: python3 tools/pillar_print.py <key> [<key> ...]   (LL_CHROME = path to Chrome)"""
import os,io,sys,base64,asyncio,html,segno
from playwright.async_api import async_playwright
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import pillar_props
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'..'));FD=os.environ.get('LL_FONTS','/home/user/t/node_modules/@fontsource')
A={'huxley':('huxley-h7k2','Huxley Scottsdale','#2a1412','#9a1b16'),'cuvee':('cuvee-c6v2','Cuvee','#46121f','#7b2340'),'elevation-santan':('elevation-santan-e3t8','Elevation SanTan','#132f45','#2b5f87')}
for k,p in pillar_props.PROPS.items(): A[k]=(p['folder'],p['full'],p['col'][3],p['col'][0])
b64=lambda p:base64.b64encode(open(p,'rb').read()).decode()
FF=''.join(f"@font-face{{font-family:Montserrat;font-weight:{w};src:url(data:font/woff2;base64,{b64(f'{FD}/montserrat/files/montserrat-latin-{w}-normal.woff2')})}}" for w in (400,600))
async def make(b,K):
    folder,name,dk,ac=A[K];L=os.path.join(R,'live',folder);os.makedirs(L+'/print',exist_ok=True);N=html.escape(name)
    def qr(src):
        x=io.BytesIO();segno.make(f'https://moveinlocal.com/review/{K}/?src={src}',error='m').save(x,kind='svg',dark='#1c1c1e',light='#fff',border=2,xmldecl=False,omitsize=True);return x.getvalue().decode()
    img=lambda p:'data:image/'+('png' if p.endswith('png') else 'jpeg')+';base64,'+b64(os.path.join(L,p))
    CSS=FF+f"""*{{box-sizing:border-box}}html,body{{margin:0}}body{{font-family:Montserrat,sans-serif;color:{dk};background:#f7f6f4}}
.pg{{width:var(--w);height:var(--h);overflow:hidden;position:relative;page-break-after:always;background:#f7f6f4;text-align:center}}
.top{{background:{dk};padding:18px 0 14px}}.top img{{height:var(--lg)}}
.ph{{height:var(--ph);background:center/cover}}.k{{font-size:8.5px;letter-spacing:.22em;font-weight:600;color:{ac};margin:16px 0 4px}}
h1,p{{text-wrap:balance}}h1{{font-size:var(--h1);line-height:1.12;font-weight:600;margin:0 18px 8px;letter-spacing:-.01em}}p{{font-size:8.5px;line-height:1.5;margin:0 22px;color:#2b2b2b}}
.q{{width:var(--q);margin:12px auto 6px;background:#fff;border-radius:10px;padding:6px}}.q svg{{width:100%;height:auto;display:block}}
.s{{font-size:7px;color:#5f5f63}}.rule{{width:40px;height:1px;background:#c5c3bf;margin:12px auto}}
.ln{{position:absolute;bottom:26px;left:18px;right:18px;display:flex;gap:16px}}.ln div{{flex:1;border-top:.6px solid #6c6a66;font-size:7px;color:#5f5f63;text-align:left;padding-top:3px}}"""
    page=lambda w,h,inner,lg='34px',ph='70px',h1='19px',z=1.68:f'<div class="pg" style="--w:{w}pt;--h:{h}pt;--lg:{lg};--ph:{ph};--h1:{h1}"><div style="zoom:{z}">{inner}</div></div>'
    W=img('logo-white.png');PH=img('hero.jpg')
    hanger=page(229.92,594,f'<div class="top" style="padding:34px 0 20px"><img src="{W}" alt=""></div><div class="ph" style="background-image:url({PH})"></div><div class="k">SERVICE COMPLETE</div><h1>Your work order<br>is done.</h1><p>We stopped by today and took care of your request.<br>Thank you for letting us in.</p><div class="rule"></div><h1 style="font-size:15px">How did we do?</h1><p>Scan to tell Google. It takes under 30 seconds.</p><div class="q" style="width:132px">{qr("hanger")}</div><div class="s">Point your phone camera at the code</div><div class="ln"><div>Completed by</div><div>Date</div></div>',lg='34px',ph='104px',h1='21px',z=1.25)
    desk=page(360,504,f'<div class="top"><img src="{W}" alt=""></div><div class="k">{N.upper().replace("&AMP;","&amp;")} ON GOOGLE</div><h1>Tell us how<br>we are doing.</h1><p>Scan and tell Google. It takes under 30 seconds.</p><div class="q" style="width:150px">{qr("desk")}</div><div class="s">Thank you for being part of {N}</div>',lg='44px',h1='22px')
    card=lambda k,h,t,src:page(360,504,f'<div class="ph" style="height:100px;background-image:linear-gradient(rgba(0,0,0,.35),rgba(0,0,0,.35)),url({PH})"><img src="{W}" alt="" style="height:38px;margin-top:31px"></div><div class="k">{k}</div><h1>{h}</h1><p>{t}</p><div class="q" style="width:118px">{qr(src)}</div><div class="s">Scan to review {N} on Google</div><div class="s" style="margin-top:8px">With thanks, the {N} team</div>',h1='20px')
    mi=card('MOVE IN DAY','Welcome home.',f'We hope your first days at {N} feel easy. When you have 30 seconds, tell Google how your move in went.','card-movein')+card('RENEWAL','Thank you for staying.',f'Another lease at {N} means a lot to us. When you have 30 seconds, tell Google how living here has been.','card-renew')
    pg=await b.new_page()
    for fn,h_,w,h in [('door-hanger-work-order.pdf',hanger,229.92,594),('leasing-desk-card.pdf',desk,360,504),('move-in-and-renewal-cards.pdf',mi,360,504)]:
        await pg.set_content(f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>{N}</title><style>{CSS}@page{{size:{w}pt {h}pt;margin:0}}</style></head><body>{h_}</body></html>');await pg.wait_for_timeout(300)
        await pg.pdf(path=f'{L}/print/{fn}',width=f'{w/72:.4f}in',height=f'{h/72:.4f}in',print_background=True)
    print('print',K)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=os.environ.get('LL_CHROME','/usr/bin/google-chrome'),args=['--no-sandbox','--disable-gpu','--headless'])
        for K in sys.argv[1:]: await make(b,K)
        await b.close()
asyncio.run(main())
