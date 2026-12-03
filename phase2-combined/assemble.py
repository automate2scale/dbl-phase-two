"""One-off: writes build.py for the combined 27-scene film from ../phase2/build.py + parts_early/late + p2scenes."""
import pathlib
H = pathlib.Path(__file__).resolve().parent
src = (H.parent / 'phase2/build.py').read_text()

def rep(s, a, b, n=1):
    assert s.count(a) >= 1, a
    return s.replace(a, b) if n == 0 else s.replace(a, b, n)

head = src[:src.index('sc = []') + len('sc = []')]
head = rep(head, head[:head.index('import base64')], '"""DBL Phase II, combined film: what we\'ve done (illustrated Motion scenes) + what we\'re doing (Build & Price). Narrated by Coach (A2S).\nMotion scenes run from ./motion through kit.js in Shadow DOM; everything else reuses ../phase2 and ../build-and-price/film."""\n')
head = rep(head, 'LEAD, TAIL, XF = 1.0, 1.4, 0.8', 'LEAD, TAIL, XF = 0.8, 1.1, 0.8')
head = head.replace("f'audio/s{i}.mp3'", "f'audio_fast/s{i}.mp3'").replace("f'audio/s{i}.json'", "f'audio_fast/s{i}.json'")
head = rep(head, "FD = FILM / 'assets/fonts'", "FD = FILM / 'assets/fonts'\nP2 = HERE.parent / 'phase2'")
head = rep(head, 'EXTRA = {6: 1.0, 16: 1.0, 17: 4.5}', 'EXTRA = {11: 1.0, 26: 1.0, 27: 5.5}')
head = rep(head, "uri(HERE / f'crops/{n}.png'", "uri(P2 / f'crops/{n}.png'")
head = rep(head, "uri(HERE / f'img/{i}.jpg'", "uri(P2 / f'img/{i}.jpg'")
head = rep(head, "'Concierge call'", "'Review call'")
head = rep(head, "def cap(n): return uri(FILM / f'cap/{n}.png', 'image/png')",
  "CART = HERE / 'cap_cart'  # shop screens re-captured with 'Add to Cart' buttons\ndef cap(n): return uri(CART / f'{n}.png' if (CART / f'{n}.png').exists() else FILM / f'cap/{n}.png', 'image/png')")
head = rep(head, "BOX = json.loads((FILM / 'cap/boxes.json').read_text())", "BOX = json.loads((FILM / 'cap/boxes.json').read_text()); BOX.update(json.loads((HERE / 'cap_cart/boxes.json').read_text()))")
head = rep(head, "def person(name, sub='', color='#018DC9', cls=''):\n    return (f'<div class=\"person {cls}\"><svg viewBox=\"0 0 80 80\"><circle cx=\"40\" cy=\"40\" r=\"40\" fill=\"{color}\"/><circle cx=\"40\" cy=\"31\" r=\"13\" fill=\"#fff\"/>'\n            f'<path d=\"M16 68c3-14 13-20 24-20s21 6 24 20\" fill=\"#fff\"/></svg>",
           "def person(name, sub='', color='#018DC9', cls='', img=None):\n    pic = f'<img class=\"pimg\" src=\"{uri(HERE / f\"photos/{img}.jpg\", \"image/jpeg\")}\">' if img else (f'<svg viewBox=\"0 0 80 80\"><circle cx=\"40\" cy=\"40\" r=\"40\" fill=\"{color}\"/><circle cx=\"40\" cy=\"31\" r=\"13\" fill=\"#fff\"/>'\n            f'<path d=\"M16 68c3-14 13-20 24-20s21 6 24 20\" fill=\"#fff\"/></svg>')\n    return (f'<div class=\"person {cls}\">{pic}")

p2 = (H / 'p2scenes.py').read_text()
R = [
 # 13 AI inbox
 ("cue(13, 'Build inquiries')", "cue(13, 'build questions')"),
 ('>Build inquiry</div>', '>Build question</div>'),
 ("""<div class="dest d1" {a('slide', t_top)}><img src="{cap('home')}"><b>Build &amp; Price page</b></div>""",
  """<div class="dest d1" {a('slide', t_top)}><img src="{cap('shop_c')}"><b>Shopping cart</b></div>"""),
 ("""<div class="dest d2" {a('slide', t_bot)}>{person('Builder', 'Build inquiries', '#2765EA')}</div>""",
  """<div class="dest d2 d2i" {a('slide', t_bot)}><img src="{cap('home')}"><b>Build configurator</b></div>"""),
 (" {chip(f'It starts in the inbox {LIVE}', S(13, .5))}", " {partlbl(13, *PARTS_AT[13])}\n {chip(f'It starts with an AI inbox {LIVE}', S(13, .5))}"),
 # 17 formal estimate + build review call
 ("cue(17, 'request an estimate'), cue(17, 'concierge call')", "cue(17, 'request a formal estimate'), cue(17, 'build review call')"),
 ("""<div class="rh">Get your formal estimate</div>""", """<div class="rh">Request a formal estimate</div>"""),
 ("""   <div class="reqbtn" {a('press', cue(17, "That's the gate"))}>""",
  """   <div class="fld"><label>Timeframe to purchase</label><div class="inp" {a('fill', cue(17, 'timeframe'))}>Next 30 days</div></div>
   <div class="fld"><label>Additional comments</label><div class="inp" {a('fill', cue(17, 'additional comments'))}>Want it ready for spring.</div></div>
   <div class="reqbtn" {a('press', cue(17, "That's the gate"))}>"""),
 ('4 · Request an estimate, book a concierge call', '4 · Request a formal estimate, book a build review call'),
 ('The gate: no contact info, no estimate', 'The gate: no details, no formal estimate'),
 # 19 build review call
 ("cue(19, 'concierge call')", "cue(19, 'build review call')"),
 ("'6 · The concierge call'", "'6 · The build review call'"),
 ("cue(19, 'builder')", "cue(19, 'sales team')", 0),
 ("cue(19, 'specced')", "cue(19, 'built and priced')"),
 ('>Specced · Priced</div>', '>Built · Priced</div>'),
 ('<b>New Build Call</b>', '<b>Build Review Call</b>'),
 ("{person('Builder or Daniel', '', '#2765EA')}", "{person('Sales team', 'currently Daniel', '#2765EA', img='daniel')}"),
 # 20
 ("cue(20, 'No email chain')", "cue(20, 'No back and forth')", 0),
 ('<b>No email chain to rebuild</b>', '<b>No back-and-forth email or phone tag</b>'),
 ("{person('', color='#018DC9', cls='mini')}<b>Daniel's screen</b>", "{person('', color='#018DC9', cls='mini', img='daniel')}<b>Daniel's screen</b>"),
 # 21
 ("cue(21, 'Shawn sends')", "cue(21, 'Shawn receives')"),
 ("9 · Shawn sends the invoice", "9 · Shawn is notified, sends the invoice"),
 ("{person('Shawn', 'Invoicing', '#2765EA')}", "{person('Shawn Smith', 'Office Manager · Invoicing', '#2765EA', img='shawn')}"),
 # 23
 ("cue(23, 'Only paid')", "cue(23, 'Only invoices')"),
 ('<span>Only paid invoices sync</span>', '<span>Invoices sync automatically</span>'),
 ('<b>Invoice</b><span class="pd">Paid</span>', '<b>Invoice</b><span class="pd">Sent</span>'),
 ("""  <div class="qinv unpaid" {a('pop', t_qb + .4)}>{I_DOC}<b>Invoice</b><span class="up">Not paid · waits here</span></div>\n""", ''),
 ("{person('Ryan', 'Purchasing', '#1F8A4C')}", "{person('Ryan Melvin', 'Purchasing Manager', '#1F8A4C', img='ryan')}"),
 # 24
 ("""   <div class="ir" {a('rise', cue(24, 'Taxes'))}>Taxes</div><div class="ir" {a('rise', cue(24, 'shipping'))}>Shipping</div><div class="ir" {a('rise', cue(24, 'deposit'))}>Deposit for this build</div></div>""",
  """   <div class="ir" {a('rise', cue(24, 'work up') + .3)}>Shipping</div><div class="ir" {a('rise', cue(24, 'work up') + .6)}>Tax</div><div class="ir" {a('rise', cue(24, 'work up') + .9)}>Deposit for this build</div></div>"""),
 ("""{chip("Leads that don't come from the website", S(24, .5))}""", """{chip("Leads that don't come from the website · same configurator", S(24, .5))}"""),
 # 25
 ("{chip('Parts only', S(25, .5))}", "{chip('Parts only · public and installer carts', S(25, .5))}"),
 ("""<div class="fork2 f3" {a('rise', cue(25, 'nothing changes'))}><div class="fh">Parts only?</div><div class="fb">Nothing changes. Straight to the cart.</div><div class="fs" {a('rise', cue(25, 'full builds'))}>The estimate path is for full builds.</div></div>""",
  """<div class="carts">
  <div class="cart" {a('rise', cue(25, 'public shopping cart'))}><span>Public cart</span><b>Approved parts list</b></div>
  <div class="cart inst" {a('rise', cue(25, 'Installers'))}><span>Installer cart</span><b>Installer discount applied</b></div>
  <div class="cart dn" {a('pop', cue(25, 'Daniel gets notified'))}>{photo('daniel')}<div><span>Daniel notified</span><b {a('rise', cue(25, 'fit call'))}>Calls if a fit check is needed</b></div></div>
 </div>"""),
]
for r in R:
    p2 = rep(p2, r[0], r[1], r[2] if len(r) > 2 else 1)

css = src[src.index('# ── CSS'):]
EXTRA_CSS = (H / 'extra.css').read_text()
css = rep(css, '"""\nJS_ADD = r"""', EXTRA_CSS + '"""\nJS_ADD = r"""')
css = rep(css, '"""\nJS = JS_BASE', r"""  else if(k==='out'){const q=ease((t-t0)/.6);st.opacity=1-q;st.visibility=q>=1?'hidden':'visible'}
  else if(k==='slam'){const q=ease((t-t0)/.32);st.opacity=cl((t-t0)/.12);st.transform=`scale(${1.35-.35*q})`}
  else if(k==='sy'){const ks=x.split(';').map(s=>s.split(':').map(Number)),n=ks.length;let y=ks[0][1];if(t>=ks[n-1][0])y=ks[n-1][1];else for(let i=1;i<n;i++){const [ta,ya]=ks[i-1],[tb,yb]=ks[i];if(t>=ta&&t<tb){y=ya+(yb-ya)*eio((t-ta)/(tb-ta));break}}st.transform=`translateY(${y}px)`}
""" + '"""\nJS = JS_BASE')
css = rep(css, "'</div><script>' + JS.replace('__TOTAL__', f'{TOTAL:.3f}').replace('__XF__', str(XF)) + '</script></body></html>')",
          "'</div><script>' + DOMJS + '</script><script>' + JS.replace('__TOTAL__', f'{TOTAL:.3f}').replace('__XF__', str(XF)) + DOM_MOUNT.replace('__CSS__', json.dumps(DOMCSS)) + '</script></body></html>')")
css = rep(css, "page = (", '''DOM_MOUNT = r"""
const DOMCSS=__CSS__;
const doms=[...document.querySelectorAll('[data-dom]')].map(e=>{const p=e.dataset.dom.split(',');return {inst:kit.mount(p[0],e,DOMCSS),a:+p[1],b:+p[2],o:+p[3]}});
const _render=window.render;
window.render=function(t){_render(t);for(const s of scenes){if(t<s.a||t>s.b)continue;const q=(t-s.a)/(s.b-s.a);s.e.style.transform=`scale(${1+.035*q})`}for(const d of doms){if(t<d.a-1||t>d.b+1.5)continue;kit.stage=d.inst._st;d.inst.render(Math.max(0,Math.min(1,(t-d.a)/(d.b-d.a)))*d.o)}};
render(0);
"""
page = (''')
css = rep(css, "'voice': voice, 'lead': LEAD}", "'voice': voice, 'lead': LEAD, 'audio': 'audio_fast', 'hits': sorted(HITS), 'parts': [S(1), S(8), S(13), S(26), t_end]}")
out = head + '\n' + (H / 'parts_early.py').read_text() + '\n' + p2 + '\n' + (H / 'parts_late.py').read_text() + '\n' + css
(H / 'build.py').write_text(out)
print('build.py', len(out))
