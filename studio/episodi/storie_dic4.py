"""Storie 1080x1920 nello stile di daily/: python3 storie_dic4.py <cartella_uscita>"""
import sys, os
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
FN = HERE + 'fonts/'; IMG = HERE + 'img/'
def ff(fam, f, w): return f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(file://{FN}{f})}}"
FONTS = ff('PJ', 'plus-jakarta-sans/files/plus-jakarta-sans-latin-800-normal.woff2', 800) + \
        ff('PJ', 'plus-jakarta-sans/files/plus-jakarta-sans-latin-ext-800-normal.woff2', 800) + \
        ff('DM', 'dm-sans/files/dm-sans-latin-500-normal.woff2', 500) + ff('DM', 'dm-sans/files/dm-sans-latin-700-normal.woff2', 700)
def html(bg, kicker, kbg, title, sub, handle):
    chip = (f'<span style="background:{kbg};color:#0e2b60;border-radius:999px;padding:12px 26px;font-weight:700;font-size:32px;letter-spacing:.06em">{kicker}</span>'
            if kbg else f'<span style="color:#ffd84d;font-weight:700;font-size:32px;letter-spacing:.08em">{kicker}</span>')
    h = '<div style="background:#fff;color:#0e2b60;font-family:PJ;font-weight:800;font-size:44px;border-radius:24px;padding:24px 40px;margin-top:30px">@ciaomilo.it</div>' if handle else ''
    return f'''<html><head><style>{FONTS}*{{box-sizing:border-box}}body{{margin:0;width:1080px;height:1920px;background:{bg};color:#fff;font-family:DM;overflow:hidden}}
.w{{padding:190px 90px 0;display:flex;flex-direction:column;gap:34px}}</style></head><body>
<div class="w"><div style="display:flex;align-items:center;gap:22px"><img src="file://{IMG}milo-icon.png" style="width:76px;height:76px;border-radius:50%"><span style="font-family:PJ;font-weight:800;font-size:38px">Ciao Milo</span></div>
<div>{chip}</div><div style="font-family:PJ;font-weight:800;font-size:100px;line-height:1.08;letter-spacing:-.02em">{title}</div>
<div style="font-size:46px;line-height:1.35;opacity:.92">{sub}</div></div>
<div style="position:absolute;left:0;right:0;top:1060px;display:flex;flex-direction:column;align-items:center">
<img src="file://{IMG}milo-welcome.webp" style="width:560px;height:420px;object-fit:cover;border-radius:36px;box-shadow:0 20px 50px rgba(0,0,0,.25)">{h}</div></body></html>'''
S = {
 'story-2026-12-26': html('#0f7a52', 'IL FRANCESE FONETICO', '#ffd84d', 'Dal medico senza figuracce', 'Sei parole da dire bene quando stai male. Il Reel è sul profilo.', True),
 'story-2026-12-27': html('#5b3cc4', 'DOMANDA DELLA DOMENICA', None, 'Cosa vorresti che Milo spiegasse nel 2027?', 'Rispondi a questa storia in messaggio. Le domande più utili diventano un «Milo risponde».', False),
}
out = sys.argv[1] if len(sys.argv) > 1 else HERE + 'out/'
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    for k, h in S.items():
        f = f'/tmp/milo-{k}.html'; open(f, 'w').write(h); pg.goto('file://' + f); pg.wait_for_timeout(800)
        pg.screenshot(path=f'{out}/{k}.jpg', type='jpeg', quality=90); print(k)
    b.close()
