"""Draws every label, package, sign and title as PNG through headless Chrome. The film's own words live in words.py."""
import os, re, random, hashlib, json, glob
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = HERE + '/tex/'
FONTS = {'Alx': 'Alexandria', 'AlmX': 'Almarai-ExtraBold', 'AlmB': 'Almarai-Bold'}
CSS = ''.join(f"@font-face{{font-family:{k};src:url('file://{HERE}/fonts/{v}.ttf');font-weight:100 900}}" for k, v in FONTS.items()) + "*{box-sizing:border-box;margin:0;padding:0}html,body{background:transparent}html{overflow:hidden}body{direction:ltr;-webkit-font-smoothing:antialiased}.a{position:absolute}"
ITEMS = []
from clean import clean
def cleaned(*names): # these arguments are words a viewer reads
    import functools, inspect
    def d(f):
        sg=inspect.signature(f)
        @functools.wraps(f)
        def g(*a,**k):
            b=sg.bind(*a,**k); b.apply_defaults()
            for q in names: b.arguments[q]=clean(b.arguments[q]) if isinstance(b.arguments[q],str) else b.arguments[q]
            return f(*b.args,**b.kwargs)
        return g
    return d
def item(name, w, h, html, pad=0): ITEMS.append((name, w, h, html))
from palette import INK, PAPER, HERO, CREAM, RIVAL, WOOD
def barcode(w, h, seed, col=INK):
    r = random.Random(seed); x = 0; s = ''
    while x < w:
        a = r.choice([2, 2, 3, 4, 6]); s += f'<rect x="{x}" width="{a}" height="{h}" fill="{col}"/>'; x += a+r.choice([2, 3, 3, 5])
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="display:block">{s}</svg>'
item('kraft', 512, 512, '<svg width="512" height="512"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".012 .55" numOctaves="3" seed="4"/><feColorMatrix values="0 0 0 0 .35  0 0 0 0 .22  0 0 0 0 .1  0 0 0 .34 -.05"/></filter><rect width="512" height="512" fill="#C99A63"/><rect width="512" height="512" filter="url(#n)"/></svg>')
item('wood', 512, 512, '<svg width="512" height="512"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".006 .13" numOctaves="4" seed="9"/><feColorMatrix values="0 0 0 0 .24  0 0 0 0 .17  0 0 0 0 .11  0 0 0 1.15 -.36"/></filter><rect width="512" height="512" fill="'+WOOD+'"/><rect width="512" height="512" filter="url(#n)"/></svg>')
item('shadow', 256, 256, '<div class="a" style="inset:0;background:radial-gradient(closest-side,rgba(0,0,0,.95) 0%,rgba(0,0,0,.80) 28%,rgba(0,0,0,.42) 55%,rgba(0,0,0,.13) 80%,rgba(0,0,0,0) 100%)"></div>')
item('glow', 256, 256, '<div class="a" style="inset:0;background:radial-gradient(closest-side,rgba(255,255,255,1) 0%,rgba(255,255,255,.55) 25%,rgba(255,255,255,.18) 58%,rgba(255,255,255,0) 100%)"></div>')
item('ring', 256, 256, '<svg width="256" height="256"><circle cx="128" cy="128" r="112" fill="none" stroke="#fff" stroke-width="14"/></svg>')
item('lid', 256, 256, '<svg width="256" height="256"><rect width="256" height="256" fill="#fff"/><circle cx="128" cy="128" r="104" fill="none" stroke="#000" stroke-opacity=".12" stroke-width="5"/><circle cx="128" cy="128" r="118" fill="none" stroke="#000" stroke-opacity=".08" stroke-width="3"/></svg>')
for ch in '0123456789,': item('dg'+('c' if ch==',' else ch),130 if ch!=',' else 60,220,f'<div class="a" style="inset:0;display:flex;align-items:center;justify-content:center;direction:ltr;font:800 180px/1 Alx;color:#fff;text-shadow:0 5px 26px rgba(0,0,0,.55),0 2px 4px rgba(0,0,0,.4)">{ch}</div>')
def tag(n, big, small='', w=None, code=None, col=INK, bg=PAPER, bfs=92, sfs=36, acc=HERO, sub=''):
    """paper shelf label: barcode end, big figure, small line"""
    import re
    lat = bool(re.fullmatch(r'[0-9٪%+×.,:¢$ –-]+', big)); bw = len(big)*(bfs*.64 if lat else bfs*.585); sw = max(len(small), len(sub))*sfs*.52; W_ = w or int(max(bw+(sw+34 if small else 0), 150)+190)
    item(n, W_+40, 190, f'''<div class="a" style="left:20px;top:16px;width:{W_}px;height:148px;background:{bg};border-radius:9px;box-shadow:0 10px 26px rgba(0,0,0,.34),0 2px 4px rgba(0,0,0,.25);display:flex;align-items:center;padding:0 30px 0 0;overflow:hidden">
    <div style="font:800 {bfs}px/1 Alx;color:{col};white-space:nowrap;{'direction:ltr;' if lat else ''}padding-bottom:{4 if lat else 14}px">{big}</div>
    {f'<div style="margin-right:28px;font:400 {sfs}px/1.32 AlmB;color:{col};white-space:nowrap">{small}{"<br>"+sub if sub else ""}</div>' if small else ''}
    <div class="a" style="left:0;top:0;width:96px;height:148px;background:{acc};display:flex;align-items:center;justify-content:center"><div style="transform:rotate(-90deg)">{barcode(104, 52, n, bg)}</div></div></div>''')
@cleaned('txt')
def pill(n, txt, bg=INK, col='#fff', fs=44, f='AlmX'):
    w = int(len(txt)*fs*.56+80); item(n, w+30, fs+70, f'<div class="a" style="left:15px;top:10px;width:{w}px;height:{fs+40}px;border-radius:9px;background:{bg};box-shadow:0 8px 20px rgba(0,0,0,.3);display:flex;align-items:center;justify-content:center;font:400 {fs}px/1 {f};color:{col};padding-bottom:6px;white-space:nowrap">{txt}</div>')
@cleaned('title','word')
def chap(n, num, title, word='الفصل'): # clean chapter mark: a strong number, a thin line, the name
    w = int(len(title)*27+300); sh='text-shadow:0 2px 16px rgba(0,0,0,.55),0 1px 2px rgba(0,0,0,.35)'; item(n, w, 130, f'<div class="a" style="right:8px;top:14px;height:100px;display:flex;align-items:center;gap:22px;{sh}"><div style="font:250 84px/100px Alx;color:{HERO}">{num}</div><div style="width:2px;height:54px;background:{PAPER};opacity:.55"></div><div style="font:480 38px/1.2 Alx;color:{PAPER};white-space:nowrap;padding-bottom:6px">{title}</div></div>')
@cleaned('small','big')
def title(n, small, big):
    item(n, 1500, 430, f'<div class="a" style="inset:0;text-align:center;direction:rtl;color:#fff"><div style="display:inline-block;background:{HERO};border-radius:10px;padding:2px 44px 16px;font:400 88px/1.25 AlmX;margin-top:16px;box-shadow:0 10px 30px rgba(0,0,0,.45)">{small}</div><div style="font:800 176px/1.28 Alx;margin-top:4px;text-shadow:0 6px 34px rgba(0,0,0,.75),0 2px 6px rgba(0,0,0,.6)">{big}</div></div>')
@cleaned('name','small')
def wraplabel(n, name, base, text='#fff', small='', band=None):
    """1024x384 label that goes round a tub, cup or can; the name is printed front and back"""
    t = lambda x: f'<div class="a" style="left:{x-250}px;top:70px;width:500px;text-align:center;font:800 118px/160px Alx;color:{text}">{name}</div><div class="a" style="left:{x-200}px;top:226px;width:400px;text-align:center;font:400 30px/40px AlmX;color:{text};opacity:.9">{small}</div>'
    item(n, 1024, 384, f'<div class="a" style="inset:0;background:{base}"></div><svg class="a" style="inset:0" width="1024" height="384"><rect width="1024" height="26" fill="#fff" opacity=".22"/><rect y="296" width="1024" height="88" fill="{band or base}"/></svg>{t(512)}{t(0)}{t(1024)}')
@cleaned('name','small')
def flat(n, w, h, name, base, text='#fff', fs=150, small=''):
    """front of a box, bag, sign or screen"""
    item(n, w, h, f'<div class="a" style="inset:0;background:{base};display:flex;flex-direction:column;align-items:center;justify-content:center;color:{text};text-align:center"><div style="font:640 {fs}px/1.25 Alx">{name}</div><div style="font:400 {int(fs*.32)}px/1.4 AlmX;opacity:.92">{small}</div></div>')
exec(open(HERE+'/words.py', encoding='utf8').read())
def main(only=None):
    os.makedirs(OUT, exist_ok=True); man = HERE+'/cache/tex.json'; old = json.load(open(man)) if os.path.exists(man) else {}; todo = []
    for n, w, h, html in ITEMS:
        k = hashlib.md5(('v2'+CSS+html+f'{w}x{h}').encode()).hexdigest()
        if old.get(n) != k or not os.path.exists(OUT+n+'.png'): todo.append((n, w, h, html, k))
    if not todo: return
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=next((x for x in ['/usr/bin/google-chrome','/usr/bin/chromium']+sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')+glob.glob(os.path.expanduser('~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome'))) if os.path.exists(x)), None), args=['--no-sandbox', '--allow-file-access-from-files', '--force-color-profile=srgb']); pg = b.new_page(); f = HERE+'/cache/_t.html'
        for n, w, h, html, k in todo:
            open(f, 'w').write(f'<!doctype html><meta charset=utf-8><style>{CSS}</style><body><div style="position:absolute;left:0;top:0;width:{w}px;height:{h}px;overflow:hidden;direction:rtl">{html}</div>'); pg.set_viewport_size({'width': w, 'height': h}); pg.goto('file://'+f); pg.evaluate('document.fonts.ready'); pg.screenshot(path=OUT+n+'.png', omit_background=True); old[n] = k
        b.close()
    json.dump(old, open(man, 'w')); print('drew', len(todo), 'textures')
if __name__ == '__main__': main()
