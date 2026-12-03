"""DBL Phase II, combined film: what we've done (illustrated Motion scenes) + what we're doing (Build & Price). Narrated by Coach (A2S).
Motion scenes run from ./motion through kit.js in Shadow DOM; everything else reuses ../phase2 and ../build-and-price/film."""
import base64, json, pathlib, subprocess

HERE = pathlib.Path(__file__).resolve().parent
FILM = HERE.parent / 'build-and-price' / 'film'
FD = FILM / 'assets/fonts'
P2 = HERE.parent / 'phase2'
TEXTS = json.loads((HERE / 'scenes.json').read_text())
N = len(TEXTS)
LEAD, TAIL, XF = 0.8, 1.1, 0.8
EXTRA = {11: 1.0, 26: 1.0, 27: 5.5}

def b64(p): return base64.b64encode(pathlib.Path(p).read_bytes()).decode()
def dur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(p)]))

starts, lens, voice = [], [], []
t = 0.0
for i in range(1, N + 1):
    v = dur(HERE / f'audio_fast/s{i}.mp3'); voice.append(v)
    d = LEAD + v + TAIL + EXTRA.get(i, 0)
    starts.append(t); lens.append(d); t += d - XF
TOTAL = starts[-1] + lens[-1]
ALIGN = [json.loads((HERE / f'audio_fast/s{i}.json').read_text()) for i in range(1, N + 1)]

def cue(scene, phrase, lead=0.12, nth=0):
    s = TEXTS[scene - 1]; idx = -1
    for _ in range(nth + 1):
        idx = s.find(phrase, idx + 1)
    assert idx >= 0, (scene, phrase)
    return round(starts[scene - 1] + LEAD + ALIGN[scene - 1]['character_start_times_seconds'][idx] - lead, 3)
def S(n, off=0.0): return round(starts[n - 1] + off, 3)
def E(n): return round(starts[n - 1] + lens[n - 1], 3)
def a(kind, t_in, extra=''): return f'data-a="{kind},{t_in}{"," + str(extra) if extra != "" else ""}"'

def font(fam, f, w): return f"@font-face{{font-family:'{fam}';src:url(data:font/ttf;base64,{b64(FD / f)}) format('truetype');font-weight:{w}}}"
FONTS = ''.join(font('Oswald', f'Oswald-{w}.ttf', w) for w in (500, 600, 700)) + ''.join(font('Plex', f'IBMPlexSans-{w}.ttf', w) for w in (400, 500, 600, 700))
LOGO = 'data:image/png;base64,' + b64(FILM / 'assets/dbl-logo.png')
_cache = {}
def uri(p, mime):
    if p not in _cache: _cache[p] = f'data:{mime};base64,' + b64(p)
    return _cache[p]
CART = HERE / 'cap_cart'  # shop screens re-captured with 'Add to Cart' buttons
def cap(n): return uri(CART / f'{n}.png' if (CART / f'{n}.png').exists() else FILM / f'cap/{n}.png', 'image/png')
def crop(n): return uri(P2 / f'crops/{n}.png', 'image/png')
def part(i): return uri(P2 / f'img/{i}.jpg', 'image/jpeg')

PARTS = [  # the example build captured in the prototype
 ('20x10 2-piece Ford/Dodge, matte black', 5, 1075.00), ('Continental MPT 91 365/80R20', 5, 1082.00),
 ('Fiberglass flares, Gen 1 (2023+)', 1, 925.00), ('Front lift kit, universal 2017+', 1, 701.00),
 ('Rear lift 2.5", cab chassis (2023+)', 1, 535.00), ('Fox 2.5 external reservoir', 1, 3710.00),
 ('Dana 60, 6.17 ratio', 1, 350.00), ('A2 Series Base front bumper', 1, 3050.00)]
def money(v): return f'${v:,.0f}'
SUB = sum(p[1] * p[2] for p in PARTS)
TRUCK = '2023 Ford F-550 cab chassis, 4x4'
lines = ''.join(f'<div class="ln"><span>{(str(q) + " × ") if q > 1 else ""}{n}</span><b>{money(p * q)}</b></div>' for n, q, p in PARTS)

BOX = json.loads((FILM / 'cap/boxes.json').read_text()); BOX.update(json.loads((HERE / 'cap_cart/boxes.json').read_text()))
def shots(seq): return ''.join(f'<img class="shot" src="{cap(n)}" {a("shot", t)}>' for n, t in seq)
def ring(b, t_in, t_out, cls=''):
    pad = .006
    return (f'<div class="ring {cls}" style="left:{(b["x"]-pad)*100:.2f}%;top:{(b["y"]-pad*2)*100:.2f}%;width:{(b["w"]+pad*2)*100:.2f}%;height:{(b["h"]+pad*4)*100:.2f}%" '
            f'{a("ring", t_in, t_out)}></div>')
ARROW = '<svg viewBox="0 0 24 24" width="40" height="40"><path d="M3 2l7 19 2.6-7.4L20 11z" fill="#fff" stroke="#0D1D2B" stroke-width="1.6" stroke-linejoin="round"/></svg>'
def mover(keys, inner, cls='cur', kind='cur'):
    k = ';'.join(f'{t}:{x}:{y}' for t, x, y in keys)
    return f'<div class="{cls}" data-a="{kind},{keys[0][0]},{k}">{inner}</div>'
def cursor(keys): return mover(keys, ARROW)
def shotbrowser(inner, cls='', url='dbldesign.com/build-and-price', tag='Example build', attr=''):
    tg = f'<em class="extag">{tag}</em>' if tag else ''
    return f'<div class="browser shots {cls}" {attr}><div class="bbar"><span></span><span></span><span></span><div class="url">{url}</div>{tg}</div><div class="bbody">{inner}</div></div>'
def mid(b): return round(b['x'] + b['w'] / 2, 4), round(b['y'] + b['h'] / 2, 4)
def chip(text, t, cls='', y=92): return f'<div class="stepchip {cls}" style="top:{y}px" {a("rise", t)}>{text}</div>'
LIVE = '<em>When live</em>'

# icons
I_PHONE = '<svg viewBox="0 0 24 24"><path d="M6.6 10.8a15.1 15.1 0 006.6 6.6l2.2-2.2a1 1 0 011-.25 11.4 11.4 0 003.6.57 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.25.2 2.45.57 3.6a1 1 0 01-.25 1z" fill="currentColor"/></svg>'
I_MAIL = '<svg viewBox="0 0 24 24"><rect x="2" y="4.5" width="20" height="15" rx="2" fill="#fff" stroke="currentColor" stroke-width="1.6"/><path d="M3 6l9 7 9-7" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'
I_CAL = '<svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="16" rx="2" fill="#fff" stroke="currentColor" stroke-width="1.6"/><path d="M3 10h18M8 3v4M16 3v4" stroke="currentColor" stroke-width="1.6"/><rect x="7" y="13" width="4" height="3" fill="currentColor"/></svg>'
I_DOC = '<svg viewBox="0 0 24 30"><path d="M2 1h14l6 6v22H2z" fill="#fff" stroke="#0B6EAE" stroke-width="1.6"/><path d="M6 12h12M6 16h12M6 20h8" stroke="#9FB2C1" stroke-width="1.6"/></svg>'
def person(name, sub='', color='#018DC9', cls='', img=None):
    pic = f'<img class="pimg" src="{uri(HERE / f"photos/{img}.jpg", "image/jpeg")}">' if img else (f'<svg viewBox="0 0 80 80"><circle cx="40" cy="40" r="40" fill="{color}"/><circle cx="40" cy="31" r="13" fill="#fff"/>'
            f'<path d="M16 68c3-14 13-20 24-20s21 6 24 20" fill="#fff"/></svg>')
    return (f'<div class="person {cls}">{pic}<b>{name}</b>{f"<span>{sub}</span>" if sub else ""}</div>')
def desk(cls=''):
    """Flat illustration: Daniel at his desk."""
    return f'''<svg class="desk {cls}" viewBox="0 0 600 420">
 <ellipse cx="300" cy="400" rx="260" ry="14" fill="rgba(0,0,0,.25)"/>
 <rect x="390" y="120" width="170" height="120" rx="10" fill="#16303F" stroke="#6FC0EC" stroke-width="4"/><rect x="465" y="240" width="20" height="40" fill="#6FC0EC"/>
 <circle cx="235" cy="118" r="46" fill="#F1D9C4"/><path d="M190 112c4-40 86-48 92 0-14-14-60-18-92 0z" fill="#2B2B2B"/>
 <path d="M140 300c8-80 50-118 95-118s88 38 96 118z" fill="#018DC9"/><path d="M215 182l20 40 20-40" fill="#fff"/>
 <rect x="60" y="280" width="500" height="26" rx="6" fill="#A9BECD"/><rect x="90" y="306" width="22" height="90" fill="#7E95A6"/><rect x="508" y="306" width="22" height="90" fill="#7E95A6"/>
 <text x="235" y="345" text-anchor="middle" font-family="Oswald" font-weight="600" font-size="30" fill="#EDF3F7">Daniel</text></svg>'''

FLOW = ['Build', 'Estimate', 'HighLevel', 'Review call', 'Accept', 'Daniel approves', 'Invoice', 'Paid']
def flow(cur_times, live_from=2, big=False):
    out = []
    for i, n in enumerate(FLOW):
        tt = cur_times[i] if i < len(cur_times) else None
        cls = 'fn' + (' later' if i >= live_from else '')
        attr = '' if tt is None else (f'data-a="lit,{tt}"' if tt != 'done' else 'data-a="lit,0"')
        out.append(f'<div class="{cls}" {attr}><i></i><span>{n}</span></div>')
        if i < len(FLOW) - 1: out.append('<b class="far">›</b>')
    return f'<div class="flow{" big" if big else ""}">{"".join(out)}</div>'

sc = []

# ── Motion scenes (illustrated shop scenes, mounted via kit.js in Shadow DOM, time-stretched to each new narration line) ──
DD = HERE / 'motion'
ORIG = {'one-desk': 8, 'phone-tree': 10, 'self-book': 8, 'capacity': 11, 'what-fits': 11, 'seven-ten': 9, 'inbox': 11}
DOMCSS = (DD / 'base.css').read_text() + "#stage{--display:'Oswald',sans-serif;--sans:'Plex',sans-serif;--ground:#0D1D2B;--main:#018DC9;--second:#EDF3F7;--accent:#8FA3B3}"
def _scene_js(p): return '(function(){' + p.read_text() + '\n})();'
USED = ['one-desk', 'phone-tree', 'self-book', 'capacity', 'what-fits', 'seven-ten', 'inbox']
SHARED = (DD / 'shared.js').read_text()
DOMJS = (HERE / 'kit.js').read_text() + SHARED + ''.join(_scene_js(DD / f'scene-{u}.js') for u in USED)
HITS = []  # (time, kind) accents for the music
def dom(id, t0, t1): return f'<div class="dom" data-dom="{id},{round(t0, 3)},{round(t1, 3)},{ORIG[id]}"></div>'
def photo(name, cls=''): return f'<img class="ph {cls}" src="{uri(HERE / f"photos/{name}.jpg", "image/jpeg")}">'
def badge(name, full, role, t, cls=''):
    return f'<div class="badge {cls}" {a("pop", t)}>{photo(name)}<div><b>{full}</b><span>{role}</span></div></div>'
def partlbl(n, k, title): return f'<div class="partlbl" {a("inout", S(n, .4), S(n, 5.0))}><i>Part {k}</i>{title}</div>'

PARTS_AT = {1: (1, "What we've done"), 8: (2, 'The biggest bottleneck'), 13: (3, "What we're doing"), 26: (4, 'The payoff')}
DOMS = {3: 'one-desk', 4: 'phone-tree', 5: 'self-book', 6: 'capacity', 8: 'what-fits', 9: 'seven-ten', 10: 'inbox'}
HERO, HEROBG = uri(HERE / 'photos/hero.jpg', 'image/jpeg'), uri(HERE / 'photos/hero_bg.jpg', 'image/jpeg')

def scene1():
    t_sev, t_but = cue(1, 'severe duty'), cue(1, 'But almost')
    t_q, t_qt, t_d, t_one, t_dan = cue(1, 'every question'), cue(1, 'every quote'), cue(1, 'every decision'), cue(1, 'one person'), cue(1, 'Daniel.')
    HITS.extend([(t_q, 'tick'), (t_qt, 'tick'), (t_d, 'tick'), (t_dan, 'impact')])
    return f'''<section class="sc navy" data-s="{S(1)},{E(1)}">
 <img class="herobg" src="{HEROBG}" {a('fade', S(1))}>
 <div class="logobig" {a('inout', S(1, .2), t_sev - .3)}><img src="{LOGO}"></div>
 <div class="heroc" {a('inout', t_sev - .2, t_but - .3)}><img src="{HERO}"><div class="hd herot">Severe duty trucks.<em>For the toughest jobs on earth.</em></div></div>
 <div class="every">
  <b {a('slam', t_q)}>Every question.</b><b {a('slam', t_qt)}>Every quote.</b><b {a('slam', t_d)}>Every decision.</b>
 </div>
 <div class="onep" {a('rise', t_one - .1)}>One person.</div>
 <div class="danbig" {a('pop', t_one + .2)}>{photo('daniel', 'dbig')}<div class="dname" {a('rise', t_dan)}><b>Daniel</b><span>Daniel Little · Founder &amp; CEO</span></div></div>
 {partlbl(1, *PARTS_AT[1])}
</section>'''

def scene2():
    t_ch, t_done, t_next = cue(2, 'changing that'), cue(2, 'already done'), cue(2, 'doing next')
    HITS.append((S(2, .3), 'impact'))
    return f'''<section class="sc navy" data-s="{S(2)},{E(2)}">
 <div class="ph2t" {a('slam', S(2, .3))}>Phase II</div>
 <div class="ph2s" {a('rise', t_ch)}>Taking the load off Daniel</div>
 <div class="ph2cards">
  <div class="p2c" {a('rise', t_done)}><i>Done</i><b>What we've done</b><span>Phone tree · Self-booking · 20 hours a week back</span></div>
  <div class="p2c nx" {a('rise', t_next)}><i>Next</i><b>What we're doing next</b><span>Prices up front · Build configurator · Automations</span></div>
 </div>
</section>'''

def scene7():
    t_prog, t_big = cue(7, "That's real progress"), cue(7, 'But the biggest')
    HITS.append((t_big, 'impact'))
    done = [('Phone tree', '50 calls a week skip Daniel'), ('Self-booking', '10 calls a week book themselves'), ('Capacity', '$10,000 a week back in the business')]
    return f'''<section class="sc navy" data-s="{S(7)},{E(7)}">
 <div class="prog" {a('inout', t_prog - .2, t_big - .2)}><div class="hd progh">That's real progress.</div>
  {''.join(f'<div class="pr" {a("slide", t_prog + .4 + k * .3)}><i>✓</i><b>{x}</b><span>{y}</span></div>' for k, (x, y) in enumerate(done))}</div>
 <div class="bneck" {a('rise', t_big)}><div class="bk1">But the biggest bottleneck</div><div class="bk2" {a('slam', cue(7, 'still there'))}>is still there.</div>
  <div class="bk3" {a('pop', cue(7, 'still there') + .5)}>Prices and estimates still run through Daniel</div></div>
</section>'''

CUSTOM = {1: scene1, 2: scene2, 7: scene7}
for n in range(1, 11):
    if n in CUSTOM: sc.append(CUSTOM[n]()); continue
    id = DOMS[n]
    extra = ''
    if n == 3: extra = badge('daniel', 'Daniel Little', 'Founder &amp; CEO', cue(3, 'Daniel.'), 'br')
    if n == 6: HITS.append((round(S(6) + lens[5] * 7.0 / 11, 3), 'impact'))
    if n == 9: HITS.append((S(9, .6), 'impact'))
    if n == 9: extra = badge('daniel', 'Daniel Little', 'Founder &amp; CEO', cue(9, 'ends with Daniel'), 'br')
    pl = partlbl(n, *PARTS_AT[n]) if n in PARTS_AT else ''
    sc.append(f'<section class="sc dark" data-s="{S(n)},{E(n)}">{dom(id, S(n), E(n))}{extra}{pl}</section>')

# ── 11 The old website: no prices. And 80%+ of estimates never convert ──
t_price, t_fits, t_opt = cue(11, "doesn't show a price"), cue(11, 'Or what fits'), cue(11, 'one option')
t_call, t_em, t_bk, t_dan = cue(11, 'Call,'), cue(11, 'email or'), cue(11, 'book a call'), cue(11, 'with Daniel')
t_even, t_80 = cue(11, 'And even then'), cue(11, 'more than eighty')
t_cost, t_imp, t_know = cue(11, "Maybe they didn't"), cue(11, 'Maybe the buying'), cue(11, "We don't know")
t_fu, t_resp = cue(11, 'no follow-up'), cue(11, 'no response')
OLDW = 1060
q_tags = [(14, 46.5), (31, 46.5), (47, 46.5), (64, 46.5), (17, 71.5), (39, 71.5), (61, 71.5), (17, 89), (39, 89)]
tags11 = ''.join(f'<b class="qp" style="left:{x}%;top:{y}%" {a("pop", t_price + .9 + k * .12)}>$ ?</b>' for k, (x, y) in enumerate(q_tags))
scroll11 = f'{S(11)}:0;{round(t_price + .2, 3)}:0;{round(t_price + 1.0, 3)}:-610;{round(t_opt, 3)}:-610;{round(t_opt + 1.2, 3)}:-1180'
HITS.extend([(t_80, 'impact'), (t_know, 'tick')])
ests = ''.join(f'<div class="ec" {a("pop", t_even + .5 + k * .1)}><div class="ecin" {a("gdrop", t_80 + .4 + k * .14, 9999) if k < 8 else ""}>{I_DOC}<b>Estimate</b><span>{"No reply" if k < 8 else "Won"}</span></div></div>' for k in range(10))
sc.append(f'''<section class="sc navy" data-s="{S(11)},{E(11)}">
 <div class="grpA" {a('inout', S(11, .2), t_even - .2)}>
  <div class="eyebrow top">dbldesign.com today</div>
  <div class="browser oldb"><div class="bbar"><span></span><span></span><span></span><div class="url">dbldesign.com/products/ford-products/build</div></div>
   <div class="bbody"><div class="oldscroll" data-a="sy,{S(11)},{scroll11}"><img src="{uri(HERE / 'photos/old_build.jpg', 'image/jpeg')}">{tags11}</div></div></div>
  <div class="nolist">
   <div class="no" {a('slide', t_price)}><i>✕</i>No prices</div>
   <div class="no" {a('slide', t_fits)}><i>✕</i>No Clear Build Path</div>
   <div class="opt" {a('rise', t_opt)}>One option:</div>
   <div class="btns"><span {a('pop', t_call)}>{I_PHONE} Call</span><span {a('pop', t_em)}>{I_MAIL} Email</span><span {a('pop', t_bk)}>{I_CAL} Book a call</span></div>
   <div class="arrowd" {a('fade', t_dan - .2)}>↓</div>
   {badge('daniel', 'Daniel', 'Every buyer, every question', t_dan, 'big')}
  </div>
 </div>
 <div class="grpB" {a('rise', t_even)}>
  <div class="eyebrow top">Estimates Daniel sends</div>
  <div class="dcol2">{photo('daniel', 'dbig')}<b>Daniel Little</b><span>Builds and sends every estimate</span></div>
  <div class="egrid">{ests}</div>
  <div class="big80" {a('pop', t_80)}><b>80%+</b><span>of estimates never convert</span></div>
  <div class="why">
   <div class="bub" {a('slide', t_cost)}>Didn't understand what it would cost?</div>
   <div class="bub" {a('slide', t_imp)}>The buying experience didn't impress them?</div>
  </div>
  <div class="unk"><b {a('rise', t_know)}>We don't know.</b><span {a('pop', t_fu)}>No follow-up from DBL</span><span {a('pop', t_resp)}>No response from the lead</span></div>
 </div>
</section>''')

# ── 12 The fix → the new site ──
t_nw = cue(12, 'New website'); t_sp = cue(12, 'sees the price')
H = BOX['home']
t_fix, t_put, t_let = cue(12, "That's the fix"), cue(12, 'Put prices'), cue(12, 'let buyers build')
HITS.extend([(t_fix, 'impact'), (t_sp, 'impact')])
sc.append(f'''<section class="sc navy" data-s="{S(12)},{E(12)}">
 <div class="fix" {a('inout', t_fix - .1, t_nw - .4)}>
  <div class="hd fixh" {a('slam', t_fix)}>That's the fix.</div>
  <div class="fixr" {a('slide', t_put)}><i>$</i><b>Put prices on the website</b></div>
  <div class="fixr" {a('slide', t_let)}><i>✓</i><b>Let buyers build their own truck</b></div>
 </div>
 <div class="grpA" {a('fade', t_nw - .4)}>
  <div class="eyebrow top2">Phase II</div>
  <div class="sames2"><span {a('rise', t_nw)}>New website</span><span {a('rise', cue(12, 'New store'))}>New store</span><span {a('rise', cue(12, 'New automations'))}>New automations</span></div>
  {shotbrowser(shots([('home', S(12))]) + ring(H['nav'], t_sp, E(12) + 5) + ring(H['start'], t_sp + .5, E(12) + 5), 'dark', 'dbldesign.com', None, a('rise', t_nw - .2))}
  <div class="pricefirst" {a('pop', t_sp)}>Price first.</div>
 </div>
</section>''')
sc[-1] = sc[-1].replace('<section class="sc navy" data-s', '<section class="sc navy" data-s', 1)

# ── 13 Emails sorted by AI ─────────────────────────────────────
t_in, t_scan = cue(13, 'When an email'), cue(13, 'AI reads')
t_top, t_bot = cue(13, 'Price questions'), cue(13, 'build questions')
def env(keys): return mover(keys, I_MAIL, 'env', 'cur')
envs = (env([(t_in, -.05, .44), (t_scan - .3, .33, .44), (t_top + .4, .33, .44), (t_top + 1.3, .75, .13)])
        + env([(t_top, -.05, .44), (t_bot - .2, .33, .44), (t_bot + .5, .33, .44), (t_bot + 1.4, .75, .75)])
        + env([(t_bot + .4, -.05, .44), (t_bot + 1.2, .33, .44), (t_bot + 1.8, .33, .44), (t_bot + 2.7, .75, .13)])
        + env([(t_bot + 1.2, -.05, .44), (t_bot + 2.1, .33, .44), (t_bot + 2.7, .33, .44), (t_bot + 3.6, .75, .75)]))
sc.append(f'''<section class="sc light" data-s="{S(13)},{E(13)}">
 {partlbl(13, *PARTS_AT[13])}
 {chip(f'It starts with an AI inbox {LIVE}', S(13, .5))}
 <div class="sortbox">
  <div class="inbox" {a('rise', S(13, .7))}><b>Inbox</b>{''.join(f'<div class="irow"><i>{I_MAIL}</i><span></span></div>' for _ in range(4))}</div>
  <svg class="lanes" viewBox="0 0 1620 760" preserveAspectRatio="none">
   <path {a('draw', cue(13, 'right path'))} pathLength="1" d="M640 330 C860 330 900 150 1250 150" fill="none" stroke="#018DC9" stroke-width="14" stroke-linecap="round" opacity=".85"/>
   <path {a('draw', cue(13, 'right path', lead=-.2))} pathLength="1" d="M640 360 C860 360 900 590 1250 590" fill="none" stroke="#2765EA" stroke-width="14" stroke-linecap="round" opacity=".85"/></svg>
  <div class="ai" {a('pop', t_scan - .4)}><b>AI</b><span>reads every email</span><i {a('scan', t_scan, t_scan + 3.5)}></i></div>
  <div class="lanelbl l1" {a('rise', t_top)}>Price question</div><div class="lanelbl l2" {a('rise', t_bot)}>Build question</div>
  <div class="dest d1" {a('slide', t_top)}><img src="{cap('shop_c')}"><b>Shopping cart</b></div>
  <div class="dest d2 d2i" {a('slide', t_bot)}><img src="{cap('home')}"><b>Build configurator</b></div>
  {envs}
 </div>
</section>''')

# ── 14 Pick your truck ─────────────────────────────────────────
B3, B3b = BOX['truck_a'], BOX['truck_b']; sx, sy = mid(H['start'])
t_click = cue(14, 'Start your build'); t_fit = cue(14, 'From then on')
fitimgs = [('2e93d18f2e', 1), ('076c627541', 0), ('2698c39feb', 1), ('02dcf80b3a', 0), ('7fab9dbc3e', 1), ('05055e3bc2', 0), ('cb7c63020d', 1), ('0c09de52d4', 0), ('9f6e65e69c', 1), ('5145d89ffa', 1)]
grid = ''.join(f'<div class="gi" {"" if ok else a("gdrop", t_fit + .9 + k * .08, t_fit + 2.0 + k * .08)}><img src="{part(i)}"></div>' for k, (i, ok) in enumerate(fitimgs))
sc.append(f'''<section class="sc light" data-s="{S(14)},{E(14)}">
 {chip('1 · Pick your truck', S(14, .5))}
 {shotbrowser(shots([('home', S(14)), ('truck_a', round(t_click + .7, 3)), ('truck_b', cue(14, 'cab', lead=.3))])
   + ring(H['start'], t_click - .1, t_click + .7)
   + ring(B3['make'], cue(14, 'make'), cue(14, 'cab', lead=.3)) + ring(B3['model'], cue(14, 'model'), cue(14, 'cab', lead=.3))
   + ring(B3b['body'], cue(14, 'cab'), E(14) + 5) + ring(B3b['year'], cue(14, 'cab', lead=-.3), E(14) + 5) + ring(B3b['drive'], cue(14, 'drive'), E(14) + 5)
   + cursor([(S(14, .3), .62, .55), (round(t_click - .3, 3), sx, sy), (round(t_click + .6, 3), sx, sy), (cue(14, 'make'), .58, .52), (cue(14, 'model'), .64, .84), (cue(14, 'cab'), .6, .32), (cue(14, 'drive'), .8, .5)])
   + f'<div class="fitgrid" {a("rise", t_fit)}><div class="fgh">Parts for your 2023 F-550 <span {a("fade", t_fit + 2.4)}>✓ Only what fits</span></div><div class="gg">{grid}</div></div>', url='dbldesign.com')}
</section>''')

# ── 15 Two ways to build ───────────────────────────────────────
t_std, t_add, t_trim, t_scr = cue(15, 'standard builds'), cue(15, 'add or'), cue(15, 'trim'), cue(15, 'start from scratch')
t_vid, t_sales = cue(15, 'Short videos'), cue(15, 'salesperson')
stdrows = [('5 × 20x10 2-piece wheels', None), ('5 × Continental 365/80R20 tires', None), ('Fiberglass flares, Gen 1', None), ('Front lift kit, universal', 'trim'), ('A2 Series Base front bumper', 'add')]
rows = ''
for n, k in stdrows:
    if k == 'add': rows += f'<div class="tr add" {a("pop", t_add + .2)}><span>{n}</span><b class="pl">+</b></div>'
    elif k == 'trim': rows += f'<div class="tr" {a("strike", t_trim + .1)}><span>{n}</span><b class="mi">−</b></div>'
    else: rows += f'<div class="tr"><span>{n}</span><b class="mi">−</b></div>'
snaps = [('Wheels', '16%', '62%'), ('Tires', '71%', '62%'), ('Flares', '24%', '30%'), ('Lift', '50%', '70%')]
snap = ''.join(f'<div class="snap" style="left:{x};top:{y}" {a("drop", t_scr + .6 + k * .45)}>{n} ✓</div>' for k, (n, x, y) in enumerate(snaps))
def vid(label, t): return f'<div class="vid" {a("pop", t)}><div class="vth"><img src="{crop("truck")}"><i>▶</i><u {a("grow", t + .2, 8)}></u></div><span>{label}</span></div>'
sc.append(f'''<section class="sc light" data-s="{S(15)},{E(15)}">
 {chip('2 · Two ways to build', S(15, .5))}
 <div class="ways">
  <div class="way" {a('rise', t_std - .3)}><h3>Start from a standard build</h3><img class="sscard" src="{crop('ss')}"><div class="trows">{rows}</div>{vid('Video: the super single conversion', t_vid)}</div>
  <div class="way" {a('rise', t_scr - .3)}><h3>Build from scratch</h3><div class="scratch"><img src="{crop('truck')}" {a('colorize', t_scr + .5, t_scr + 2.6)}>{snap}</div>{vid('Video: picking wheels and tires', t_vid + .3)}</div>
 </div>
 <div class="sharedtot"><span>Estimated total · example build</span><b {a('count', t_std, f"{t_std}:12036;{t_add + .2}:15086;{t_trim + .1}:14385")}>$0</b></div>
 <div class="sales" {a('slide', t_sales)}>{person('Sales team', 'learns from the same videos', '#0B6EAE')}</div>
</section>''')

# ── 16 Stage by stage ──────────────────────────────────────────
words = ['Wheels', 'Tires', 'Gears', 'Lift kits', 'Fenders', 'Brakes', 'Accessories']
st_t = [cue(16, w) for w in words]
seq6 = ['wt_b', 'wt_c', 'sd_b', 'fl_b', 'fl_a', 'sd_c', 'ac_a']
t_store, t_total = cue(16, 'Every part'), cue(16, 'The total at the bottom')
rings6 = ''.join(ring(BOX[n]['pick'], st_t[i], (st_t[i + 1] if i + 1 < len(st_t) else t_store) - .05) for i, n in enumerate(seq6))
TOT = {'x': .012, 'y': .885, 'w': .1, 'h': .105}
sc.append(f'''<section class="sc light" data-s="{S(16)},{E(16)}">
 {chip('3 · Pick parts, stage by stage', S(16, .5))}
 {shotbrowser(shots([('path_b', S(16))] + list(zip(seq6, [round(x - .1, 3) for x in st_t])) + [('shop_a', t_store), ('ac_a', round(t_total - .2, 3))]) + rings6 + ring(TOT, t_total, E(16) + 5, 'big'))}
 <div class="storetag" {a('pop', cue(16, 'GoHighLevel store'))}><b>Live from your GHL store</b><span>go.dbldesign.com</span><span {a('fade', cue(16, 'hundred and thirty'))}>≈138 products · same photos, same stock</span></div>
</section>''')

# ── 17 Request an estimate + book the concierge call ───────────
t_req, t_book = cue(17, 'request a formal estimate'), cue(17, 'build review call')
sc.append(f'''<section class="sc light" data-s="{S(17)},{E(17)}">
 {flow([S(17, .8), t_req])}
 {shotbrowser(shots([('sum_a', S(17)), ('sum_b', cue(17, 'subtotal', lead=.4))]) + ring(TOT, cue(17, 'subtotal'), t_req, 'big') + f"""<div class="scrim" {a('fade', t_req)}></div>
  <div class="reqform r2" {a('inout', t_req, t_book - .1)}><div class="rh">Request a formal estimate</div>
   <div class="fld"><label>Name</label><div class="inp" {a('fill', cue(17, 'Name'))}>Sample Customer</div></div>
   <div class="fld"><label>Email</label><div class="inp" {a('fill', cue(17, 'email'))}>customer@example.com</div></div>
   <div class="fld"><label>Phone</label><div class="inp" {a('fill', cue(17, 'phone'))}>(555) 010-0000</div></div>
   <div class="fld"><label>Timeframe to purchase</label><div class="inp" {a('fill', cue(17, 'timeframe'))}>Next 30 days</div></div>
   <div class="fld"><label>Additional comments</label><div class="inp" {a('fill', cue(17, 'additional comments'))}>Want it ready for spring.</div></div>
   <div class="reqbtn" {a('press', cue(17, "That's the gate"))}>Request my estimate</div></div>
  <div class="bookin" {a('slide', t_book + .1)}><img src="{cap('book_card') if False else ''}"></div>""", 'hi')}
 <div class="stepchip bot" {a('rise', S(17, .5))}>4 · Request a formal estimate, book a build review call</div>
 <div class="gate g2" {a('inout', cue(17, "That's the gate"), t_book - .1)}>The gate: no details, no formal estimate</div>
</section>''')
sc[-1] = sc[-1].replace(f'<div class="bookin" {a("slide", t_book + .1)}><img src=""></div>',
    f'<div class="bookin" {a("slide", t_book + .1)}><img src="{uri(FILM / "cap/book_card.png", "image/png")}"><div class="ring" style="left:4.5%;top:63%;width:91%;height:17%" {a("ring", t_book + .6, E(17) + 5)}></div></div>')

# ── 18 Into HighLevel, out to the customer ─────────────────────
t_wh, t_contact, t_opp = cue(18, 'webhook'), cue(18, 'the contact'), cue(18, 'opportunity card')
t_out, t_heads = cue(18, 'straight out'), cue(18, 'heads-up')
ghl_fields = [('contact.website_estimate_truck', TRUCK, 'the truck'), ('contact.website_estimate', f'{len(PARTS)} line items', 'every line item'), ('contact.website_estimate_total', money(SUB), 'the total')]
sc.append(f'''<section class="sc light" data-s="{S(18)},{E(18)}">
 {flow(['done', 'done', t_wh + .8])}
 {chip(f'5 · Into HighLevel, out to the customer {LIVE}', S(18, .5), 'low', 140)}
 <div class="whrow">
  <div class="whsrc" {a('pop', S(18, .8))}><img src="{cap('sum_a')}"><span>Estimate request</span></div>
  <svg class="whline" viewBox="0 0 300 40"><path {a('draw', t_wh)} pathLength="1" d="M0 20H300" stroke="#018DC9" stroke-width="6" stroke-dasharray="1" fill="none"/></svg>
  <div class="pulse" {a('slidex', t_wh, 300)}></div>
  <div class="hlbadge" {a('pop', t_wh + .7)}>HighLevel</div><div class="whlbl" {a('rise', t_wh + .3)}>Webhook</div>
 </div>
 <div class="hlgrid">
  <div class="gcard" {a('pop', t_contact)}><div class="gh"><span class="gtag">Contact</span>Sample Customer</div>{''.join(f'<div class="gf" {a("rise", cue(18, p))}><code>{k}</code><span>{v}</span></div>' for k, v, p in ghl_fields)}</div>
  <div class="pipe" {a('pop', t_opp)}><div class="ph">Pipeline</div><div class="col1"><div class="opp" {a('drop', t_opp + .3)}><b>Sample Customer</b><span>{TRUCK}</span><span>{len(PARTS)} line items · {money(SUB)}</span><code>opportunity.website_estimate</code></div></div></div>
  <div class="phone" {a('pop', t_out - .3)}><div class="pbar">Inbox</div><div class="mailc" {a('rise', t_out + 1.1)}><b>DBL Design</b><span>Your Build &amp; Price estimate</span><div class="mini">{TRUCK}<br>{len(PARTS)} line items · {money(SUB)}</div><div class="mbtn">View estimate</div></div></div>
  <div class="notify" {a('slide', t_heads)}><div class="nh">New estimate</div><div class="nr" {a('rise', cue(18, 'Who asked'))}><span>Who</span><b>Sample Customer</b></div><div class="nr" {a('rise', cue(18, 'which truck'))}><span>Truck</span><b>2023 Ford F-550</b></div><div class="nr" {a('rise', cue(18, 'the total', nth=1))}><span>Total</span><b>{money(SUB)}</b></div><div class="nfor">For Daniel</div></div>
  {mover([(t_out, .36, .02), (t_out + 1.0, .70, .18)], I_DOC, 'docfly')}
 </div>
 <div class="extag2">Example build</div>
</section>''')

# ── 19 Concierge call ──────────────────────────────────────────
sc.append(f'''<section class="sc light" data-s="{S(19)},{E(19)}">
 {flow(['done', 'done', 'done', cue(19, 'build review call')])}
 {chip('6 · The build review call', S(19, .5), 'low', 140)}
 <div class="slot" {a('inout', S(19, .6), cue(19, 'sales team') - .1)}><span>{I_CAL}</span><div><b>Build Review Call</b><em>Booked · with the estimate attached</em></div></div>
 <div class="callframe" {a('pop', cue(19, 'sales team'))}>
  <div class="tile2">{person('Customer', '', '#6FC0EC')}</div>
  <div class="estmid" {a('rise', cue(19, 'sales team') + .5)}><div class="eh">Estimate</div><div class="etr">{TRUCK}</div>{lines}<div class="ln tot"><span>Estimate total</span><b>{money(SUB)}</b></div>
   <div class="stamp" {a('stamp', cue(19, 'built and priced'))}>Built · Priced</div></div>
  <div class="tile2">{person('Sales team', 'currently Daniel', '#2765EA', img='daniel')}</div>
 </div>
 <div class="checks"><span {a('pop', cue(19, 'build fits'))}>✓ Fits the truck</span><span {a('pop', cue(19, "nothing's missing"))}>✓ Nothing missing</span></div>
</section>''')

# ── 20 Accept, then Daniel reviews ────────────────────────────
t_acc, t_land, t_rev = cue(20, 'clicks Accept'), cue(20, "lands on Daniel"), cue(20, 'reviews it')
accX, accY = .5, .86
sc.append(f'''<section class="sc light" data-s="{S(20)},{E(20)}">
 {flow(['done', 'done', 'done', 'done', t_acc + .4, t_rev])}
 {chip(f'7 · Customer accepts &nbsp;·&nbsp; 8 · Daniel reviews {LIVE}', S(20, .5), 'low', 140)}
 <div class="custest" {a('inout', S(20, .7), cue(20, 'No back and forth') - .6)}><div class="eh">Your estimate <small>Example build</small></div><div class="etr">{TRUCK}</div>{lines}<div class="ln tot"><span>Estimate total</span><b>{money(SUB)}</b></div>
  <div class="accrow"><div class="accept" {a('press', t_acc + .3)}>Accept</div><em {a('pop', t_acc + .5)}>✓ Accepted</em></div>
  {cursor([(S(20, 1.0), .8, .4), (t_acc + .2, accX - .05, accY), (t_land, accX - .05, accY)])}</div>
 <div class="dscreen" {a('slide', t_land + .2)}><div class="dsh">{person('', color='#018DC9', cls='mini', img='daniel')}<b>Daniel's screen</b></div>
  <div class="oppbig2"><div class="oh"><b>Sample Customer</b><span>{TRUCK} · Estimate accepted</span></div><div class="scroller" {a('scroll', cue(20, 'opens one card'), 3.0)}>{lines}<div class="ln tot"><span>Estimate total</span><b>{money(SUB)}</b></div></div></div>
  <div class="bigcheck" {a('stamp', t_rev)}>✓</div></div>
 <div class="nochain2" {a('inout', cue(20, 'No back and forth'), t_rev - .2)}><s>Re: Re: Re: Wish list…</s><b>No back-and-forth email or phone tag</b></div>
 <div class="caption dark" {a('rise', t_rev)}>Daniel reviews and approves before anything is invoiced.</div>
</section>''')

# ── 21 Invoice and deposit ────────────────────────────────────
t_inv = cue(21, 'Shawn receives')
sc.append(f'''<section class="sc light" data-s="{S(21)},{E(21)}">
 {flow(['done'] * 6 + [t_inv, cue(21, 'client pays')])}
 {chip(f'9 · Shawn is notified, sends the invoice {LIVE}', S(21, .5), 'low', 140)}
 <div class="invrow">
  <div class="shawn" {a('pop', S(21, .7))}>{person('Shawn Smith', 'Office Manager · Invoicing', '#2765EA', img='shawn')}</div>
  <div class="invoice" {a('slide', t_inv)}><div class="ih">Invoice <small>Sample Customer · {TRUCK}</small></div>
   <div class="il"><span>Approved estimate</span><b>✓</b></div>
   <div class="il" {a('rise', cue(21, 'shipping'))}><span>Shipping</span><b>Added</b></div>
   <div class="il" {a('rise', cue(21, 'tax'))}><span>Tax</span><b>Added</b></div>
   <div class="il dep" {a('rise', cue(21, 'the deposit'))}><span>Deposit</span><b>Due to start</b></div></div>
  <div class="arrow2" {a('fade', cue(21, 'client pays') - .3)}>→</div>
  <div class="payc" {a('pop', cue(21, 'client pays'))}><b>Pay invoice</b><div class="paybtn" {a('press', cue(21, 'client pays') + .5)}>Pay now</div>
   <div class="stamps"><span class="sd" {a('stamp', cue(21, 'deposit or'))}>Deposit paid</span><span class="sf" {a('stamp', cue(21, 'full amount'))}>Paid in full</span></div></div>
 </div>
</section>''')

# ── 22 The pipeline moves itself ──────────────────────────────
cols = ['Appointment', 'Estimate Sent', 'Estimate Accepted', 'Daniel Approved', 'Invoice Sent', 'Deposit Paid / Fully Paid']
ct = [S(22, .8), cue(22, 'Estimate sent'), cue(22, 'Estimate accepted'), cue(22, 'Daniel approved'), cue(22, 'Invoice sent'), cue(22, 'deposit paid')]
cw = 1 / 6
keys = [(ct[0], .006, .16)] + [(t, i * cw + .006, .16) for i, t in enumerate(ct) if i > 0]
keys = [(round(t, 3), round(x, 4), y) for t, x, y in keys]
card = '<div class="pcard"><b>Sample Customer</b><span>2023 Ford F-550</span><span>Build estimate</span></div>'
sc.append(f'''<section class="sc light" data-s="{S(22)},{E(22)}">
 {chip(f'The pipeline moves itself {LIVE}', S(22, .5))}
 <div class="board" {a('rise', S(22, .6))}><div class="bh">HighLevel · Build pipeline</div>
  <div class="bcols">{''.join(f'<div class="bcol"><div class="bch" {a("hl", ct[i], ct[i + 1] if i + 1 < len(ct) else 9999)}>{c}</div></div>' for i, c in enumerate(cols))}</div>
  <div class="track">{mover(keys, card, 'mv', 'mv')}<div class="pcard2" style="left:{5 * cw * 100 + .6:.2f}%;top:47%" {a('pop', cue(22, 'fully paid'))}><b>Sample Customer</b><span>Fully paid</span></div></div>
  <div class="paidtag" {a('pop', cue(22, 'deposit paid') + .4)}>Deposit paid</div>
 </div>
 <div class="caption dark" {a('rise', cue(22, 'all tracked'))}>No one drags the card. Every step moves it, and HighLevel tracks it all.</div>
</section>''')

# ── 23 QuickBooks and purchasing ──────────────────────────────
t_qb, t_twice, t_p1, t_ryan = cue(23, 'Only invoices'), cue(23, 'never enters'), cue(23, 'from Phase One'), cue(23, 'Ryan')
sc.append(f'''<section class="sc light" data-s="{S(23)},{E(23)}">
 {chip('10 · Books and parts take care of themselves', S(23, .5))}
 <div class="qrow r1">
  <div class="qinv paid" {a('pop', S(23, .7))}>{I_DOC}<b>Invoice</b><span class="pd">Sent</span></div>
  <svg class="qline" viewBox="0 0 500 40"><path {a('draw', t_qb + .3)} pathLength="1" d="M0 20H500" stroke="#018DC9" stroke-width="6" fill="none"/></svg>
  {mover([(t_qb + .3, .0, .1), (t_qb + 1.4, .80, .1)], I_DOC, 'docfly2')}
  <div class="qb" {a('pop', t_qb + 1.2)}><b>QuickBooks</b><span>Invoices sync automatically</span></div>
  <div class="twice" {a('pop', t_twice)}><s>Entered twice</s><b>Entered once</b></div>
  <div class="qtag" {a('rise', t_qb)}>When live</div>
 </div>
 <div class="qrow r2">
  <div class="qinv dep" {a('pop', t_p1 - .2)}><b>Deposit paid</b></div>
  <svg class="qline g" viewBox="0 0 300 40"><path {a('draw', t_p1 + .2)} pathLength="1" d="M0 20H300" stroke="#1F8A4C" stroke-width="6" fill="none"/></svg>
  <div class="inv" {a('pop', t_p1 + .9)}><b>Inventory system</b><span class="livetag">Phase One · Live</span></div>
  <svg class="qline g g2" viewBox="0 0 300 40"><path {a('draw', t_ryan - .6)} pathLength="1" d="M0 20H300" stroke="#1F8A4C" stroke-width="6" fill="none"/></svg>
  <div class="ryan" {a('pop', t_ryan - .1)}>{person('Ryan Melvin', 'Purchasing Manager', '#1F8A4C', img='ryan')}</div>
  <div class="po" {a('slide', cue(23, 'order parts'))}><b>Purchase order</b><span>Parts ordered ✓</span></div>
 </div>
</section>''')

# ── 24 Leads that don't come from the website ─────────────────
sc.append(f'''<section class="sc light" data-s="{S(24)},{E(24)}">
 {chip("Leads that don't come from the website · same configurator", S(24, .5))}
 {shotbrowser(shots([('truck_b', S(24)), ('sum_a', cue(24, 'builds the truck'))]), 'side')}
 <div class="oncall" {a('pop', cue(24, 'on the call'))}><i>☎</i> Daniel, on the call</div>
 <div class="dcol">
  <div class="dcard yes" {a('slide', cue(24, 'clearly accept'))}><span>Customer</span><b>“That price works. Let's do it.”</b></div>
  <div class="dcard acc" {a('slide', cue(24, 'accepts the estimate'))}><span>Daniel</span><div class="accbtn" {a('press', cue(24, 'himself'))}>Accept estimate</div><em {a('fade', cue(24, 'himself', lead=-.4))}>✓ Accepted by Daniel</em></div>
  <div class="dcard sean" {a('slide', cue(24, 'Shawn gets'))}><span>Notice to Shawn</span><b>Work up the invoice</b>
   <div class="ir" {a('rise', cue(24, 'work up') + .3)}>Shipping</div><div class="ir" {a('rise', cue(24, 'work up') + .6)}>Tax</div><div class="ir" {a('rise', cue(24, 'work up') + .9)}>Deposit for this build</div></div>
  <div class="tags"><span class="man" {a('pop', cue(24, 'For now'))}>Manual today</span><span class="auto" {a('pop', cue(24, 'next phase'))}>Automatic next phase</span></div>
 </div>
</section>''')

# ── 25 Parts only ─────────────────────────────────────────────
sc.append(f'''<section class="sc light" data-s="{S(25)},{E(25)}">
 {chip('Parts only · public and installer carts', S(25, .5))}
 {shotbrowser(shots([('shop_c', S(25)), ('shop_d', cue(25, 'shopping cart'))]) + ring(BOX['shop_c']['add'], cue(25, 'just wants parts'), cue(25, 'shopping cart')) + ring({'x': .806, 'y': .015, 'w': .042, 'h': .075}, cue(25, 'shopping cart'), E(25) + 5)
   + cursor([(S(25, .6), .7, .5), (cue(25, 'just wants parts') + .4, *mid(BOX['shop_c']['add'])), (cue(25, 'shopping cart'), *mid(BOX['shop_c']['add']))]), 'wide2', 'dbldesign.com/shop', None)}
 <div class="carts">
  <div class="cart" {a('rise', cue(25, 'public shopping cart'))}><span>Public cart</span><b>Approved parts list</b></div>
  <div class="cart inst" {a('rise', cue(25, 'Installers'))}><span>Installer cart</span><b>Installer discount applied</b></div>
  <div class="cart dn" {a('pop', cue(25, 'Daniel gets notified'))}>{photo('daniel')}<div><span>Daniel notified</span><b {a('rise', cue(25, 'fit call'))}>Calls if a fit check is needed</b></div></div>
 </div>
</section>''')



# ── 26 The payoff ──
t_free = cue(26, 'That frees him'); t_goal = cue(26, 'growth goals')
res = [('Prices are out front', 'Prices up front', 'The “how much?” emails and calls go away'),
       ('Every lead is captured', 'Every lead captured', "Even if they don't book"),
       ('follow-up keeps', 'Follow-up keeps them warm', 'Automated, every time'),
       ('Daniel only talks', 'Only qualified buyers reach Daniel', "They've seen the price and said yes")]
HITS.extend([(cue(26, p), 'tick') for p, _, _ in res] + [(t_goal, 'impact')])
bars = [18, 27, 38, 52, 70, 100]
sc.append(f'''<section class="sc navy" data-s="{S(26)},{E(26)}">
 <div class="grpA" {a('inout', S(26, .2), t_free - .3)}>
  <div class="hd chh" {a('slam', cue(26, "Here's what changes"))}>Here's what changes.</div>
  <div class="res">{''.join(f'<div class="rs" {a("slide", cue(26, p))}><i>✓</i><div><b>{h}</b><span>{s}</span></div></div>' for p, h, s in res)}</div>
 </div>
 {partlbl(26, *PARTS_AT[26])}
 <div class="grpB" {a('rise', t_free - .2)}>
  <div class="eyebrow top">What changes for Daniel</div>
  <div class="dfocus">{photo('daniel', 'dbig')}<div class="folder" {a('pop', cue(26, 'enterprise'))}><b>Enterprise deals</b><span>Daniel's focus</span></div></div>
  <div class="counter c2"><span>Inbox</span><b {a('num', t_free + .3, f"{t_free + 2.0}:47:4")}>47</b></div>
  <div class="pay p3" {a('pop', cue(26, 'takes work off'))}><b>Less work everywhere</b><span>Off Daniel, and off the whole company</span></div>
  <div class="chart"><div class="bars">{''.join(f'<i style="height:{h}%" {a("growy", t_free + .6 + k * .35 if k < 5 else t_goal - .3)}></i>' for k, h in enumerate(bars))}</div>
   <div class="goal" {a('slam', t_goal)}>Growth goals</div><div class="cl">Reached much faster</div></div>
 </div>
</section>''')

# ── 27 One Daniel + close ──
t_one, t_auto = cue(27, 'one Daniel'), cue(27, 'automations can handle')
t_imp2, t_asset, t_fix27 = cue(27, 'improve every aspect'), cue(27, 'most valuable asset'), cue(27, 'Fix the front')
t_end = round(E(27) - 5.2, 3)
HITS.extend([(t_one, 'impact'), (t_fix27, 'impact'), (t_end, 'end')])
autos = [('Price questions', 'The website'), ('Estimates', 'HighLevel, automatically'), ('Invoices', 'Shawn + QuickBooks'), ('Follow-up', 'Automated sequences')]
sc.append(f'''<section class="sc navy" data-s="{S(27)},{E(27)}">
 <div class="grpA" {a('inout', S(27, .3), t_fix27 - .3)}>
  <div class="eyebrow top">The primary constraint</div>
  <div class="oned">{photo('daniel', 'dbig')}<div class="asset" {a('stamp', t_asset)}>Most valuable asset</div></div>
  <div class="onehd" {a('slam', t_one)}>We only have one Daniel.</div>
  <div class="autos">{''.join(f'<div class="au" {a("slide", t_auto + k * .35)}><b>{x}</b><i>→</i><span>{y}</span></div>' for k, (x, y) in enumerate(autos))}</div>
  <div class="caption2" {a('rise', t_imp2)}>Automations improve every step of the client journey.</div>
 </div>
 <img class="herobg" src="{HEROBG}" {a('fade', t_fix27 - .3)}>
 <div class="closer"><div class="cl1" {a('slam', t_fix27)}>Fix the front of the journey.</div><div class="cl2" {a('rise', cue(27, 'whole business'))}>The whole business moves faster.</div></div>
 <div class="endcard" {a('fade', t_end)}>
  <div class="logobox" {a('lion', t_end + .4)}><img src="{LOGO}"></div>
  <div class="hd ph2" {a('rise', t_end + 1.0)}>DBL Design · Phase II</div>
  <div class="pw" {a('rise', t_end + 1.6)}>Powered by Automate2Scale</div>
 </div>
</section>''')

# ── CSS ───────────────────────────────────────────────────────
src = (FILM / 'build.py').read_text()
CSS_BASE = src[src.index('CSS = FONTS + """') + len('CSS = FONTS + """'):src.index('"""\n\nJS = r"""')]
JS_BASE = src[src.index('JS = r"""') + len('JS = r"""'):src.index('"""\npage = ')]
CSS = FONTS + CSS_BASE + """
.flow{left:130px;right:130px}.fn{width:170px}
.stepchip.low{top:140px}
/* 1 */
.deskwrap{position:absolute;left:140px;top:360px;width:720px}.desk{width:100%;display:block}
.ico{position:absolute;width:96px;height:96px;background:#fff;border-radius:22px;padding:18px;color:var(--navy);box-shadow:0 14px 36px rgba(0,0,0,.4)}
.ico>div{width:100%;height:100%}.ico svg{width:100%;height:100%}.ring1{color:var(--red)}.mail1{color:var(--blue2)}.cal1{color:var(--cta)}
.counter{position:absolute;left:140px;top:170px;background:var(--red);color:#fff;border-radius:14px;padding:10px 22px;display:flex;gap:14px;align-items:baseline}
.counter span{font:600 22px 'Plex';opacity:.85}.counter b{font:700 58px 'Oswald'}
.oldsite{position:absolute;left:1000px;right:140px;top:170px;background:#fff;border-radius:16px;padding:22px;color:var(--ink);box-shadow:0 20px 60px rgba(0,0,0,.4)}
.osh{display:flex;align-items:center;gap:16px;font:600 26px 'Oswald';margin-bottom:14px}.osh img{height:40px}
.tiles{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}.tile{position:relative;background:#F1F5F8;border-radius:10px;padding:8px}.tile img{width:100%;height:120px;object-fit:contain;display:block}
.tile b{position:absolute;right:6px;bottom:6px;background:var(--red);color:#fff;font:700 24px 'Oswald';padding:2px 10px;border-radius:6px}
.thread{position:absolute;left:1000px;right:140px;top:520px;background:#fff;border-radius:16px;padding:20px;color:var(--ink);box-shadow:0 20px 60px rgba(0,0,0,.4)}
.thread .m{font-size:24px;padding:10px 14px;margin-bottom:8px;background:#EDF3F7;border-radius:8px;border-left:5px solid var(--blue)}
.bubble{position:absolute;left:430px;top:80px;background:#fff;color:var(--cta);font:700 64px 'Oswald';padding:14px 34px;border-radius:24px;box-shadow:0 16px 40px rgba(0,0,0,.4)}
.waiting{position:absolute;left:1000px;right:140px;top:880px;display:flex;align-items:center;gap:20px;font:500 26px 'Plex';color:#A9BECD}
.waiting i,.waiting em{display:block;font-style:normal}
.person{display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center}.person svg{width:110px;height:110px}.person b{font:700 30px 'Oswald';color:var(--ink)}.person span{font-size:20px;color:var(--ink2)}
.person.mini svg{width:70px;height:70px}.person.mini b:empty{display:none}
.dollar{font:700 70px 'Oswald';color:#F2B84B;margin-left:20px}
/* 2 */
.logobig{position:absolute;left:0;right:0;top:380px;margin:0 auto;width:fit-content;background:#fff;border-radius:16px;padding:30px 50px}.logobig img{height:150px;display:block}
/* 3 */
.sortbox{position:absolute;left:150px;top:200px;width:1620px;height:760px}
.lanes{position:absolute;inset:0;width:100%;height:100%}
.inbox{position:absolute;left:0;top:200px;width:250px;background:#fff;border-radius:16px;padding:18px;box-shadow:0 20px 50px rgba(13,29,43,.18)}.inbox b{font:700 30px 'Oswald'}
.irow{display:flex;gap:10px;align-items:center;margin-top:12px}.irow i{width:36px;height:36px;color:var(--blue2)}.irow svg{width:100%;height:100%}.irow span{flex:1;height:12px;background:#E1E8EE;border-radius:6px}
.ai{position:absolute;left:480px;top:255px;width:220px;height:200px;background:var(--navy);border-radius:20px;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;overflow:hidden;box-shadow:0 0 0 6px rgba(1,141,201,.35)}
.ai b{font:700 72px 'Oswald';color:#6FC0EC}.ai span{font-size:20px;color:#A9BECD}
.ai i{position:absolute;left:0;right:0;height:6px;background:#6FC0EC;box-shadow:0 0 20px #6FC0EC;top:0;opacity:0}
.env{position:absolute;left:0;top:0;width:110px;height:80px;opacity:0;color:var(--blue2);z-index:4}.env svg{width:100%;height:100%;filter:drop-shadow(0 8px 14px rgba(13,29,43,.3))}
.lanelbl{position:absolute;font:600 28px 'Oswald';color:var(--ink2);background:#fff;padding:6px 16px;border-radius:8px}.lanelbl.l1{left:880px;top:150px}.lanelbl.l2{left:880px;top:560px}
.dest{position:absolute;left:1270px;width:350px;background:#fff;border-radius:16px;padding:14px;box-shadow:0 20px 50px rgba(13,29,43,.18);text-align:center}
.dest.d1{top:20px}.dest.d1 img{width:100%;border-radius:8px;display:block}.dest b{font:700 28px 'Oswald';display:block;margin-top:8px}.dest.d2{top:470px;padding:24px}
/* 4 */
.fitgrid{position:absolute;left:3%;right:3%;bottom:3%;height:46%;background:#fff;border-radius:14px;box-shadow:0 -10px 40px rgba(13,29,43,.25);padding:18px 22px;overflow:hidden}
.fgh{font:700 30px 'Oswald';display:flex;justify-content:space-between}.fgh span{font:600 24px 'Plex';color:var(--green)}
.gg{display:grid;grid-template-columns:repeat(10,1fr);gap:10px;margin-top:14px}.gi{background:#F1F5F8;border-radius:10px;padding:6px}.gi img{width:100%;height:150px;object-fit:contain;display:block}
/* 5 */
.ways{position:absolute;left:150px;right:150px;top:180px;display:grid;grid-template-columns:1fr 1fr;gap:40px}
.way{background:#fff;border-radius:18px;padding:24px 28px;box-shadow:0 20px 60px rgba(13,29,43,.16);height:640px;position:relative}
.way h3{font:700 38px 'Oswald';margin:0 0 14px}.sscard{width:330px;display:block;border-radius:10px}
.trows{position:absolute;left:380px;right:24px;top:84px}.tr{display:flex;justify-content:space-between;align-items:center;font-size:21px;padding:9px 0;border-bottom:1px solid #E1E8EE;position:relative}
.tr b{width:32px;height:32px;border-radius:8px;display:grid;place-items:center;font:700 24px 'Plex';border:2px solid var(--rule);color:var(--ink2)}.tr .pl{background:var(--green);border-color:var(--green);color:#fff}
.tr.add{background:#EAF7EF}.tr:after{content:'';position:absolute;left:0;top:50%;height:3px;background:var(--red);width:var(--sw,0%)}
.scratch{position:relative;margin-top:6px}.scratch img{width:100%;display:block;border-radius:10px}
.snap{position:absolute;background:var(--cta);color:#fff;font:600 22px 'Plex';padding:6px 14px;border-radius:8px;box-shadow:0 8px 20px rgba(39,101,234,.4)}
.vid{position:absolute;left:28px;bottom:24px;display:flex;gap:16px;align-items:center}.vid span{font:600 22px 'Plex';color:var(--ink2);max-width:300px}
.vth{position:relative;width:200px;height:112px;border-radius:10px;overflow:hidden;background:#0D1D2B}.vth img{width:100%;height:100%;object-fit:cover;opacity:.75}
.vth i{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:50px;height:50px;border-radius:50%;background:rgba(255,255,255,.95);color:var(--cta);font-style:normal;display:grid;place-items:center;font-size:22px}
.vth u{position:absolute;left:0;bottom:0;height:6px;background:var(--cta);width:0}
.sharedtot{position:absolute;left:150px;right:150px;bottom:60px;height:110px;background:var(--navy);color:#fff;border-radius:14px;display:flex;align-items:center;justify-content:space-between;padding:0 40px}
.sharedtot span{font-size:24px;color:#A9BECD}.sharedtot b{font:700 58px 'Oswald'}
.sales{position:absolute;left:0;right:0;bottom:60px;margin:0 auto;width:fit-content;background:#fff;border-radius:14px;padding:6px 26px;z-index:3;transform-origin:center}
.sales .person{flex-direction:row;gap:14px}.sales .person svg{width:70px;height:70px}.sales .person b{font-size:26px}
/* 7 */
.bookin{position:absolute;right:70px;top:120px;width:620px;border-radius:14px;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.4);opacity:0}.bookin img{width:100%;display:block}
/* 8 */
.whrow{position:absolute;left:150px;top:200px;height:200px;width:1620px}
.whsrc{position:absolute;left:0;top:0;width:360px;background:#fff;border-radius:12px;padding:10px;box-shadow:0 12px 30px rgba(13,29,43,.18)}.whsrc img{width:100%;display:block;border-radius:6px}.whsrc span{font:600 20px 'Plex';color:var(--ink2)}
.whline{position:absolute;left:380px;top:80px;width:300px;height:40px}
.pulse{position:absolute;left:380px;top:88px;width:24px;height:24px;border-radius:50%;background:#6FC0EC;box-shadow:0 0 24px #018DC9;opacity:0}
.hlbadge{position:absolute;left:700px;top:56px;background:var(--navy);color:#fff;font:700 40px 'Oswald';padding:18px 34px;border-radius:14px;box-shadow:0 0 0 6px rgba(1,141,201,.3)}
.whlbl{position:absolute;left:470px;top:40px;font:600 22px 'Plex';color:var(--blue2)}
.hlgrid{position:absolute;left:150px;right:150px;top:440px;height:580px}
.hlgrid .gcard{position:absolute;left:0;top:0;width:600px}.hlgrid .pipe{position:absolute;left:630px;top:0;width:360px;min-height:380px}
.col1{background:#F1F5F8;border-radius:10px;padding:14px;min-height:280px}
.hlgrid .phone{position:absolute;left:1020px;top:-250px;width:290px;min-height:520px}
.hlgrid .notify{position:absolute;left:1330px;top:-250px;width:290px;padding:22px}.notify .nh{font-size:32px}.notify .nr{flex-direction:column;font-size:22px;padding:10px 0}.nfor{margin-top:12px;font:600 20px 'Plex';color:var(--blue2)}
.mailc b{font-size:26px}.mailc span{font-size:20px}.mini{font-size:18px}
.docfly,.docfly2{position:absolute;left:0;top:0;width:70px;height:88px;opacity:0;z-index:5}.docfly svg,.docfly2 svg{width:100%;height:100%;filter:drop-shadow(0 10px 16px rgba(13,29,43,.35))}
.extag2{position:absolute;right:150px;bottom:30px;font:600 18px 'Plex';background:#F2B84B;color:#3A2A00;padding:6px 14px;border-radius:6px}
/* 9 */
.slot{position:absolute;left:0;right:0;top:420px;margin:0 auto;width:fit-content;background:#fff;border-radius:16px;padding:26px 36px;display:flex;gap:24px;align-items:center;box-shadow:0 20px 60px rgba(13,29,43,.18)}
.slot span{width:90px;height:90px;color:var(--cta)}.slot svg{width:100%;height:100%}.slot b{font:700 48px 'Oswald';display:block}.slot em{font-style:normal;font-size:26px;color:var(--ink2)}
.callframe{position:absolute;left:150px;right:150px;top:220px;height:620px;background:var(--navy);border-radius:20px;display:grid;grid-template-columns:300px 1fr 300px;gap:30px;padding:30px;align-items:center}
.tile2{background:#16303F;border-radius:16px;height:100%;display:grid;place-items:center}.tile2 .person b{color:#fff;font-size:28px}
.estmid{background:#fff;border-radius:14px;padding:22px 28px;position:relative}.estmid .ln{font-size:19px;padding:6px 0}
.stamp{position:absolute;right:30px;top:20px;border:5px solid var(--green);color:var(--green);font:700 34px 'Oswald';padding:4px 18px;border-radius:10px;transform:rotate(-6deg);background:#fff}
.checks{position:absolute;left:0;right:0;bottom:70px;display:flex;justify-content:center;gap:30px}.checks span{background:var(--green);color:#fff;font:600 32px 'Plex';padding:12px 28px;border-radius:12px}
/* 10 */
.custest{position:absolute;left:150px;top:220px;width:790px;background:#fff;border-radius:16px;padding:26px 32px;box-shadow:0 20px 60px rgba(13,29,43,.18)}
.custest .ln{font-size:20px;padding:6px 0}
.accrow{display:flex;align-items:center;gap:24px;margin-top:20px}.accept{background:var(--green);color:#fff;font:700 30px 'Plex';padding:14px 60px;border-radius:10px}.accrow em{font-style:normal;font:600 28px 'Plex';color:var(--green)}
.dscreen{position:absolute;right:150px;top:220px;width:790px;background:var(--navy);border-radius:18px;padding:22px;box-shadow:0 20px 60px rgba(13,29,43,.3)}
.dsh{display:flex;align-items:center;gap:14px;color:#fff;margin-bottom:14px}.dsh b{font:600 28px 'Oswald'}.dsh .person svg{width:50px;height:50px}
.oppbig2{background:#fff;border-radius:12px;padding:20px 24px;border-left:8px solid var(--blue);height:520px;overflow:hidden}.oppbig2 .oh b{font:700 34px 'Oswald';display:block}.oppbig2 .ln{font-size:21px;padding:9px 0}
.bigcheck{position:absolute;right:50px;bottom:40px;width:150px;height:150px;border-radius:50%;background:var(--green);color:#fff;font:700 100px 'Plex';display:grid;place-items:center;box-shadow:0 14px 40px rgba(31,138,76,.5)}
.nochain2{position:absolute;left:150px;top:300px;width:820px;background:#fff;border-radius:16px;padding:40px;display:flex;flex-direction:column;gap:16px;text-align:center;box-shadow:0 20px 60px rgba(13,29,43,.18)}
.nochain2 s{font-size:30px;color:var(--ink3)}.nochain2 b{font:700 50px 'Oswald'}
/* 11 */
.invrow{position:absolute;left:150px;right:150px;top:250px;display:flex;align-items:center;gap:40px}
.shawn{flex:none}.invoice{flex:1;background:#fff;border-radius:16px;padding:28px 34px;box-shadow:0 20px 60px rgba(13,29,43,.18);border-top:8px solid var(--cta)}
.ih{font:700 44px 'Oswald';margin-bottom:12px}.ih small{display:block;font:500 20px 'Plex';color:var(--ink3)}
.il{display:flex;justify-content:space-between;font-size:30px;padding:16px 0;border-bottom:1px solid #E1E8EE}.il b{color:var(--ink2);font-weight:600}.il.dep b{color:var(--cta)}
.arrow2{font:700 90px 'Oswald';color:var(--blue)}
.payc{width:420px;background:#fff;border-radius:16px;padding:28px;box-shadow:0 20px 60px rgba(13,29,43,.18);text-align:center}.payc>b{font:700 38px 'Oswald';display:block;margin-bottom:16px}
.paybtn{background:var(--cta);color:#fff;font:600 28px 'Plex';padding:14px;border-radius:10px}
.stamps{display:flex;flex-direction:column;gap:16px;margin-top:24px;align-items:center}.stamps span{font:700 34px 'Oswald';padding:6px 20px;border:5px solid;border-radius:10px;transform:rotate(-4deg)}
.stamps .sd{color:var(--blue2)}.stamps .sf{color:var(--green)}
/* 12 */
.board{position:absolute;left:150px;right:150px;top:200px;height:680px;background:#fff;border-radius:18px;padding:24px;box-shadow:0 20px 60px rgba(13,29,43,.16)}
.bh{font:700 34px 'Oswald';margin-bottom:16px}
.bcols{position:absolute;left:24px;right:24px;top:84px;bottom:24px;display:grid;grid-template-columns:repeat(6,1fr);gap:12px}
.bcol{background:#F1F5F8;border-radius:12px}.bch{font:600 21px 'Plex';color:var(--ink2);padding:14px;border-radius:12px 12px 0 0;min-height:76px}
.track{position:absolute;left:24px;right:24px;top:84px;bottom:24px}
.mv{position:absolute;left:0;top:0;width:calc(16.6667% - 22px);opacity:0;z-index:3}
.pcard,.pcard2{background:#fff;border-left:6px solid var(--cta);border-radius:10px;padding:14px;box-shadow:0 10px 26px rgba(13,29,43,.22);display:flex;flex-direction:column;gap:4px}
.pcard b,.pcard2 b{font-size:22px}.pcard span,.pcard2 span{font-size:18px;color:var(--ink2)}
.pcard2{position:absolute;width:calc(16.6667% - 22px);border-left-color:var(--green)}
.paidtag{position:absolute;right:40px;top:28px;background:var(--green);color:#fff;font:600 22px 'Plex';padding:6px 16px;border-radius:8px}
/* 13 */
.qrow{position:absolute;left:150px;right:150px;height:300px}.qrow.r1{top:190px}.qrow.r2{top:600px}
.qinv{position:absolute;top:60px;width:200px;background:#fff;border-radius:14px;padding:18px;text-align:center;box-shadow:0 14px 40px rgba(13,29,43,.18)}
.qinv svg{width:60px;height:76px}.qinv b{display:block;font:700 28px 'Oswald'}.pd{background:var(--green);color:#fff;font:600 20px 'Plex';padding:3px 12px;border-radius:6px}.up{color:var(--red);font:600 19px 'Plex'}
.qinv.paid{left:0}.qinv.unpaid{left:0;top:330px;width:260px;opacity:.9;display:none}
.qline{position:absolute;left:220px;top:130px;width:500px;height:40px}
.docfly2{left:220px !important}
.qb{position:absolute;left:740px;top:70px;background:#2CA01C;color:#fff;border-radius:16px;padding:26px 34px}.qb b{font:700 42px 'Oswald';display:block}.qb span{font-size:22px}
.twice{position:absolute;left:1180px;top:80px;background:#fff;border-radius:14px;padding:20px 30px;display:flex;flex-direction:column;box-shadow:0 14px 40px rgba(13,29,43,.18)}.twice s{font-size:26px;color:var(--ink3)}.twice b{font:700 40px 'Oswald';color:var(--green)}
.qtag{position:absolute;left:740px;top:20px;font:600 18px 'Plex';background:#F2B84B;color:#3A2A00;padding:4px 12px;border-radius:6px}
.qinv.dep{left:0;top:80px;background:var(--green);color:#fff}.qinv.dep b{font-size:30px}
.qline.g{left:220px;top:110px;width:300px}.qline.g2{left:860px}
.inv{position:absolute;left:530px;top:60px;background:var(--navy);color:#fff;border-radius:16px;padding:22px 28px}.inv b{font:700 36px 'Oswald';display:block;margin-bottom:8px}
.livetag{background:var(--green);font:600 18px 'Plex';padding:4px 12px;border-radius:6px}
.ryan{position:absolute;left:1180px;top:30px}.po{position:absolute;left:1370px;top:70px;background:#fff;border-radius:14px;padding:20px 26px;border-left:8px solid var(--green);box-shadow:0 14px 40px rgba(13,29,43,.18)}
.po b{font:700 30px 'Oswald';display:block}.po span{font:600 24px 'Plex';color:var(--green)}
/* 14 */
.browser.shots.side{width:1000px;height:540px;top:220px}.browser.shots.side .bbody{height:484px}
.oncall{position:absolute;left:150px;top:790px;background:var(--navy);color:#fff;font:600 32px 'Oswald';padding:14px 26px;border-radius:12px;display:flex;gap:14px;align-items:center}.oncall i{font-style:normal;color:#6FC0EC}
.dcol{position:absolute;left:1200px;right:150px;top:170px;display:flex;flex-direction:column;gap:22px}
.dcard{background:#fff;border-radius:16px;box-shadow:0 18px 50px rgba(13,29,43,.18);padding:20px 26px;border-left:8px solid var(--blue)}
.dcard>span{display:block;font:600 18px 'Plex';color:var(--ink3);text-transform:uppercase;letter-spacing:.1em;margin-bottom:6px}
.dcard>b{font:700 32px 'Oswald';display:block}.dcard.acc{border-left-color:var(--green)}.dcard.sean{border-left-color:var(--cta)}
.accbtn{display:inline-block;background:var(--green);color:#fff;font:600 26px 'Plex';padding:12px 26px;border-radius:8px}
.dcard.acc em{font-style:normal;font:600 24px 'Plex';color:var(--green);margin-left:20px}
.ir{font-size:26px;padding:9px 0;border-bottom:1px solid #E1E8EE}.ir:last-child{border-bottom:0}
.tags{display:flex;gap:14px}.tags span{font:600 22px 'Plex';padding:8px 16px;border-radius:8px}.tags .man{background:#F2B84B;color:#3A2A00}.tags .auto{background:var(--navy);color:#fff}
/* 15 */
.browser.shots.wide2{width:1100px;height:588px;top:200px}.browser.shots.wide2 .bbody{height:532px}
.fork2.f3{position:absolute;left:1300px;right:150px;top:300px;background:#fff;border:3px dashed var(--rule);border-radius:16px;padding:30px}
.fork2 .fh{font:700 44px 'Oswald'}.fork2 .fb{font-size:30px;color:var(--ink2);margin-top:10px;line-height:1.35}.fork2 .fs{font:600 28px 'Plex';color:var(--blue2);margin-top:18px;line-height:1.3}
/* 16 */
.grpA,.grpB{position:absolute;inset:0}
.pays{top:540px;grid-template-columns:repeat(2,1fr);left:300px;right:300px}
.deskwrap.calm{left:140px;top:300px;width:700px}
.folder{position:absolute;left:330px;top:150px;background:#F2B84B;color:#3A2A00;border-radius:10px;padding:14px 22px;transform:rotate(-3deg)}.folder b{font:700 30px 'Oswald';display:block}.folder span{font-size:20px}
.counter.c2{left:140px;top:160px;background:#1F8A4C}
.pay.p3{position:absolute;left:140px;top:800px;width:700px;padding:22px 28px}
.chart{position:absolute;left:1000px;right:140px;top:170px;height:760px}
.bars{position:absolute;left:0;right:0;bottom:60px;top:120px;display:flex;align-items:flex-end;gap:24px}
.bars i{flex:1;background:linear-gradient(180deg,#6FC0EC,#018DC9);border-radius:10px 10px 0 0;transform-origin:bottom;transform:scaleY(0)}
.bars i:last-child{background:linear-gradient(180deg,#F2B84B,#2765EA)}
.goal{position:absolute;right:0;top:20px;font:700 90px 'Oswald';color:#F2B84B;text-shadow:0 0 40px rgba(242,184,75,.6)}
.cl{position:absolute;left:0;bottom:0;font:600 26px 'Plex';color:#A9BECD}
/* 17 */
.browser.shots.endb{left:410px;width:1100px;height:588px;top:70px}.browser.shots.endb .bbody{height:532px}
.ask1{position:absolute;left:0;right:0;top:720px;text-align:center;font-size:96px}.ask2{position:absolute;left:0;right:0;top:860px;text-align:center;font-size:56px;color:#A9BECD}
.endcard{position:absolute;inset:0;background:radial-gradient(110% 90% at 50% 30%,#1B3A4F 0%,var(--navy2) 40%,var(--navy) 80%);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:34px;opacity:0;z-index:10}
.ph2{font-size:110px}.pw{font:500 36px 'Plex';color:#6FC0EC;letter-spacing:.06em}

/* ── combined film additions ── */
.sc.dark{background:#0D1D2B}
.dom,.domw,.domw2{position:absolute;inset:0}
.domw2{opacity:0}
.ph{object-fit:cover;object-position:50% 22%;border-radius:50%;display:block}
.person .pimg{width:110px;height:110px;border-radius:50%;object-fit:cover;object-position:50% 25%;border:4px solid #fff;box-shadow:0 8px 24px rgba(13,29,43,.25)}
.person.mini .pimg{width:56px;height:56px;border-width:2px}
.tile2 .person .pimg{width:170px;height:170px}
.badge{position:absolute;display:flex;align-items:center;gap:20px;background:rgba(13,29,43,.88);border:2px solid #018DC9;border-radius:90px;padding:12px 34px 12px 12px;color:#EDF3F7;opacity:0;z-index:5}
.badge .ph{width:110px;height:110px;border:3px solid #6FC0EC}
.badge b{font:700 36px 'Oswald';display:block}.badge span{font:500 22px 'Plex';color:#A9BECD}
.badge.br{right:80px;bottom:80px}
.badge.big{position:relative;margin-top:10px}
.partlbl{position:absolute;right:70px;top:48px;background:#018DC9;color:#fff;font:600 30px 'Oswald';padding:10px 26px;border-radius:10px;opacity:0;z-index:8;letter-spacing:.02em}
.partlbl i{font-style:normal;color:#0D1D2B;background:#EDF3F7;border-radius:6px;padding:2px 12px;margin-right:14px}
/* 11 */
.browser.oldb{position:absolute;left:110px;top:150px;width:1060px;height:860px;border-radius:14px;overflow:hidden;background:#fff;box-shadow:0 30px 80px rgba(0,0,0,.45)}
.browser.oldb .bbody{position:relative;height:804px;overflow:hidden}
.oldscroll{position:relative;width:1060px}.oldscroll img{width:100%;display:block}
.qp{position:absolute;transform:translate(-50%,-50%);background:#D93A3A;color:#fff;font:700 30px 'Oswald';padding:4px 14px;border-radius:8px;box-shadow:0 6px 18px rgba(0,0,0,.35);opacity:0}
.nolist{position:absolute;left:1240px;right:90px;top:170px;display:flex;flex-direction:column;gap:20px}
.no{font:700 54px 'Oswald';color:#EDF3F7;display:flex;gap:18px;align-items:center}.no i{font-style:normal;color:#F06A6A}
.opt{font:600 34px 'Plex';color:#A9BECD;margin-top:24px}
.btns{display:flex;gap:14px}.btns span{display:flex;align-items:center;gap:10px;background:#EDF3F7;color:#0D1D2B;font:600 26px 'Plex';padding:12px 18px;border-radius:10px}
.btns svg{width:30px;height:30px;color:#0B6EAE}
.arrowd{font:700 60px 'Oswald';color:#6FC0EC;text-align:center;width:100%;line-height:1}
.dcol2{position:absolute;left:110px;top:230px;width:330px;text-align:center;color:#EDF3F7}
.dbig{width:300px;height:300px;margin:0 auto 18px;border:5px solid #6FC0EC}
.dcol2 b{font:700 40px 'Oswald';display:block}.dcol2 span{font:500 24px 'Plex';color:#A9BECD}
.egrid{position:absolute;left:500px;top:220px;width:720px;display:grid;grid-template-columns:repeat(5,1fr);gap:20px}
.ec{opacity:0}.ecin{background:#fff;border-radius:12px;padding:16px 10px;text-align:center;box-shadow:0 12px 30px rgba(0,0,0,.3);border-top:6px solid #018DC9}
.ecin svg{width:44px;height:56px}.ecin b{display:block;font:700 22px 'Oswald';color:#0D1D2B}.ecin span{font:600 17px 'Plex';color:#D93A3A}
.ec:nth-child(9) .ecin span,.ec:nth-child(10) .ecin span{color:#1F8A4C}
.big80{position:absolute;left:1270px;top:200px;width:560px;opacity:0}.big80 b{font:700 190px 'Oswald';color:#F2B84B;line-height:1;display:block;text-shadow:0 0 50px rgba(242,184,75,.45)}
.big80 span{font:600 38px 'Plex';color:#EDF3F7}
.why{position:absolute;left:500px;top:640px;width:1330px;display:flex;gap:24px}
.bub{flex:1;background:#16303F;border:2px solid #6FC0EC;color:#EDF3F7;font:600 32px 'Plex';padding:20px 26px;border-radius:18px 18px 18px 4px;opacity:0}
.unk{position:absolute;left:110px;right:90px;top:850px;display:flex;align-items:center;gap:28px}
.unk b{font:700 64px 'Oswald';color:#fff;margin-right:20px}
.unk span{font:600 30px 'Plex';color:#fff;background:#B33A3A;padding:12px 24px;border-radius:10px;opacity:0}
/* 13 */
.dest.d2i{padding:14px}.dest.d2i img{width:100%;border-radius:8px;display:block}
/* 25 */
.carts{position:absolute;left:1300px;right:90px;top:220px;display:flex;flex-direction:column;gap:22px}
.cart{background:#fff;border-radius:16px;padding:22px 26px;border-left:8px solid #018DC9;box-shadow:0 18px 50px rgba(13,29,43,.18)}
.cart span{display:block;font:600 20px 'Plex';color:#5C7385;text-transform:uppercase;letter-spacing:.1em}.cart b{font:700 32px 'Oswald';color:#0D1D2B}
.cart.inst{border-left-color:#2765EA}
.cart.dn{display:flex;gap:20px;align-items:center;background:#0D1D2B;border-left-color:#F2B84B}.cart.dn .ph{width:96px;height:96px;flex:none;border:3px solid #6FC0EC}
.cart.dn span{color:#F2B84B}.cart.dn b{color:#fff;font-size:30px}
/* 26 */
.dfocus{position:absolute;left:180px;top:250px;width:520px}.dfocus .dbig{width:420px;height:420px}
.dfocus .folder{left:280px;top:300px}
.goal{font-size:76px}
/* 27 */
.oned{position:absolute;left:150px;top:220px;width:460px}.oned .dbig{width:440px;height:440px}
.asset{position:absolute;left:30px;bottom:-30px;background:#F2B84B;color:#3A2A00;font:700 34px 'Oswald';padding:8px 22px;border-radius:10px;opacity:0}
.onehd{position:absolute;left:720px;top:200px;font:700 92px 'Oswald';color:#fff}
.autos{position:absolute;left:720px;top:360px;width:1050px;display:flex;flex-direction:column;gap:16px}
.au{display:grid;grid-template-columns:330px 60px 1fr;align-items:center;background:#16303F;border-radius:12px;padding:16px 24px;opacity:0}
.au b{font:700 34px 'Oswald';color:#fff}.au i{font-style:normal;font:700 34px 'Oswald';color:#6FC0EC}.au span{font:600 30px 'Plex';color:#A9BECD}
.caption2{position:absolute;left:720px;top:820px;font:600 36px 'Plex';color:#6FC0EC;opacity:0}
.tile2 .person span{color:#A9BECD;font-size:22px}

/* v2: emphasis + new scenes */
.herobg{position:absolute;left:0;top:0;width:1920px;height:1080px;object-fit:cover;opacity:0}
.heroc{position:absolute;left:0;right:0;top:120px;margin:0 auto;width:1300px;text-align:center;opacity:0}
.heroc img{width:1300px;border-radius:18px;box-shadow:0 40px 100px rgba(0,0,0,.6);display:block}
.herot{font-size:96px;margin-top:26px;color:#fff}.herot em{display:block;font:500 40px "Plex";color:#A9BECD;font-style:normal;margin-top:6px}
.every{position:absolute;left:130px;top:250px;display:flex;flex-direction:column;gap:18px}
.every b{font:700 118px "Oswald";color:#fff;line-height:1.05;opacity:0;transform-origin:left center}
.every b:nth-child(3){color:#F2B84B}
.onep{position:absolute;right:150px;top:150px;width:520px;text-align:center;font:700 64px "Oswald";color:#6FC0EC;opacity:0}
.danbig{position:absolute;right:150px;top:250px;width:520px;text-align:center;opacity:0}
.danbig .dbig{width:440px;height:440px;border:6px solid #6FC0EC;box-shadow:0 0 80px rgba(1,141,201,.55)}
.dname b{font:700 72px "Oswald";color:#fff;display:block}.dname span{font:500 28px "Plex";color:#A9BECD}
.ph2t{position:absolute;left:0;right:0;top:170px;text-align:center;font:700 220px "Oswald";color:#fff;letter-spacing:.02em;opacity:0;text-shadow:0 0 70px rgba(1,141,201,.6)}
.ph2s{position:absolute;left:0;right:0;top:480px;text-align:center;font:600 52px "Plex";color:#6FC0EC;opacity:0}
.ph2cards{position:absolute;left:260px;right:260px;top:640px;display:grid;grid-template-columns:1fr 1fr;gap:40px}
.p2c{background:#16303F;border-radius:18px;padding:30px 36px;border-top:8px solid #1F8A4C;opacity:0}.p2c.nx{border-top-color:#F2B84B}
.p2c i{font-style:normal;font:700 22px "Plex";letter-spacing:.14em;text-transform:uppercase;color:#6FC0EC}.p2c b{display:block;font:700 54px "Oswald";color:#fff;margin:6px 0}.p2c span{font:500 28px "Plex";color:#A9BECD}
.prog{position:absolute;left:180px;right:180px;top:170px;opacity:0}.progh{font-size:110px;color:#fff;margin-bottom:40px}
.pr{display:grid;grid-template-columns:80px 360px 1fr;align-items:center;font:600 40px "Plex";color:#A9BECD;padding:18px 0;border-bottom:1px solid #284456;opacity:0}
.pr i{font-style:normal;color:#1F8A4C;font:700 54px "Oswald"}.pr b{font:700 50px "Oswald";color:#fff}
.bneck{position:absolute;left:0;right:0;top:250px;text-align:center;opacity:0}
.bk1{font:700 90px "Oswald";color:#fff}.bk2{font:700 150px "Oswald";color:#F2B84B;opacity:0;text-shadow:0 0 60px rgba(242,184,75,.45)}
.bk3{display:inline-block;margin-top:40px;background:#B33A3A;color:#fff;font:600 40px "Plex";padding:16px 34px;border-radius:12px;opacity:0}
.fix{position:absolute;left:160px;right:160px;top:220px;opacity:0}.fixh{font-size:170px;color:#fff;opacity:0;transform-origin:left center}
.fixr{display:flex;align-items:center;gap:30px;margin-top:36px;opacity:0}.fixr i{width:100px;height:100px;border-radius:50%;background:#018DC9;color:#fff;font:700 60px "Oswald";display:grid;place-items:center;font-style:normal}
.fixr b{font:700 72px "Oswald";color:#EDF3F7}
.chh{position:absolute;left:160px;top:130px;font-size:120px;color:#fff;opacity:0;transform-origin:left center}
.res{position:absolute;left:160px;right:160px;top:330px;display:flex;flex-direction:column;gap:22px}
.rs{display:flex;gap:30px;align-items:center;background:#16303F;border-radius:16px;padding:22px 32px;opacity:0;border-left:8px solid #1F8A4C}
.rs i{font-style:normal;font:700 58px "Oswald";color:#1F8A4C}.rs b{display:block;font:700 54px "Oswald";color:#fff}.rs span{font:500 30px "Plex";color:#A9BECD}
.closer{position:absolute;left:0;right:0;top:330px;text-align:center}
.cl1{font:700 130px "Oswald";color:#fff;opacity:0;text-shadow:0 10px 50px rgba(0,0,0,.6)}.cl2{font:700 84px "Oswald";color:#F2B84B;opacity:0;margin-top:20px;text-shadow:0 10px 50px rgba(0,0,0,.6)}
.big80 b{font-size:230px}

/* pipeline card: undo the Build & Price film's .pcard layout so the text sits inside the card */
.mv .pcard{position:relative;inset:auto;gap:6px;align-items:flex-start;padding:16px 18px;min-height:118px;justify-content:center}
.mv .pcard b{font-size:25px;line-height:1.15}.mv .pcard span{font-size:20px;line-height:1.25}
.pcard2{padding:16px 18px}.pcard2 b{font-size:25px}.pcard2 span{font-size:20px}
"""
JS_ADD = r"""
  else if(k==='shake'){const on=t>=t0&&t<(+x);st.transform=on?`rotate(${Math.sin(t*38)*9*Math.max(0,Math.sin((t-t0)*2.2))}deg)`:''}
  else if(k==='num'){const [t1,a0,b0]=x.split(':').map(Number);const q=eio((t-t0)/(t1-t0));e.textContent=Math.round(a0+(b0-a0)*q).toLocaleString('en-US')}
  else if(k==='leave'){const q=ease((t-t0)/.7);st.opacity=1-q;st.transform=`translateX(${q*160}px)`}
  else if(k==='gdrop'){const g=cl((t-t0)/.4),d=ease((t-(+x))/.6);st.filter=`grayscale(${g})`;st.opacity=(1-.55*g)*(1-d);st.transform=`translateY(${d*260}px)`}
  else if(k==='colorize'){const q=cl((t-t0)/((+x)-t0));st.filter=`grayscale(${1-q}) opacity(${.35+.65*q})`}
  else if(k==='strike'){const q=ease((t-t0)/.5);e.style.setProperty('--sw',(q*100)+'%');st.opacity=1-.55*q}
  else if(k==='grow'){st.width=(cl((t-t0)/(+x))*100)+'%'}
  else if(k==='growy'){st.transform=`scaleY(${eio((t-t0)/.8)})`}
  else if(k==='scan'){const on=t>=t0&&t<(+x);st.opacity=on?1:0;st.top=on?((Math.sin((t-t0)*3.2-1.57)+1)/2*190)+'px':'0px'}
  else if(k==='slidex'){const q=cl((t-t0)/.9);st.opacity=q>0&&q<1?1:0;st.transform=`translateX(${q*(+x)}px)`}
  else if(k==='stamp'){const q=ease((t-t0)/.35);st.opacity=q;st.transform=`scale(${1.6-.6*q}) rotate(-5deg)`}
  else if(k==='scroll'){const q=eio((t-t0)/(+x));const p=e.parentElement;st.transform=`translateY(${-q*Math.max(0,e.scrollHeight-p.clientHeight+90)}px)`}
  else if(k==='hl'){const on=t>=t0&&t<(+x);st.background=on?'#2765EA':(t>=(+x)?'#DCE8F2':'');st.color=on?'#fff':''}
  else if(k==='mv'){const ks=x.split(';').map(s=>s.split(':').map(Number)),n=ks.length;let px=ks[0][1],py=ks[0][2];
   if(t>=ks[n-1][0]){px=ks[n-1][1];py=ks[n-1][2]}else for(let i=1;i<n;i++){const [ta,xa,ya]=ks[i-1],[tb,xb,yb]=ks[i];if(t>=ta&&t<tb){const d=Math.min(.7,tb-ta),q=eio((t-(tb-d))/d);px=xa+(xb-xa)*q;py=ya+(yb-ya)*q;break}}
   st.opacity=cl((t-t0)/.3);const W=e.parentElement.clientWidth,H=e.parentElement.clientHeight;st.transform=`translate(${px*W}px,${py*H}px)`}
  else if(k==='out'){const q=ease((t-t0)/.6);st.opacity=1-q;st.visibility=q>=1?'hidden':'visible'}
  else if(k==='slam'){const q=ease((t-t0)/.32);st.opacity=cl((t-t0)/.12);st.transform=`scale(${1.35-.35*q})`}
  else if(k==='sy'){const ks=x.split(';').map(s=>s.split(':').map(Number)),n=ks.length;let y=ks[0][1];if(t>=ks[n-1][0])y=ks[n-1][1];else for(let i=1;i<n;i++){const [ta,ya]=ks[i-1],[tb,yb]=ks[i];if(t>=ta&&t<tb){y=ya+(yb-ya)*eio((t-ta)/(tb-ta));break}}st.transform=`translateY(${y}px)`}
"""
JS = JS_BASE.replace("  else if(k==='bounce')", JS_ADD + "  else if(k==='bounce')")
DOM_MOUNT = r"""
const DOMCSS=__CSS__;
const doms=[...document.querySelectorAll('[data-dom]')].map(e=>{const p=e.dataset.dom.split(',');return {inst:kit.mount(p[0],e,DOMCSS),a:+p[1],b:+p[2],o:+p[3]}});
const _render=window.render;
window.render=function(t){_render(t);for(const s of scenes){if(t<s.a||t>s.b)continue;const q=(t-s.a)/(s.b-s.a);s.e.style.transform=`scale(${1+.035*q})`}for(const d of doms){if(t<d.a-1||t>d.b+1.5)continue;kit.stage=d.inst._st;d.inst.render(Math.max(0,Math.min(1,(t-d.a)/(d.b-d.a)))*d.o)}};
render(0);
"""
page = ('<!doctype html><html><head><meta charset=utf-8><style>' + CSS + '</style></head><body><div id="stage">' + ''.join(sc) +
        '</div><script>' + DOMJS + '</script><script>' + JS.replace('__TOTAL__', f'{TOTAL:.3f}').replace('__XF__', str(XF)) + DOM_MOUNT.replace('__CSS__', json.dumps(DOMCSS)) + '</script></body></html>')
(HERE / 'film.html').write_text(page)
(HERE / 'timeline.json').write_text(json.dumps({'total': TOTAL, 'starts': starts, 'lens': lens, 'voice': voice, 'lead': LEAD, 'audio': 'audio_fast', 'hits': sorted(HITS), 'parts': [S(1), S(8), S(13), S(26), t_end]}, indent=1))
print(f'total {TOTAL:.1f}s', [round(s, 1) for s in starts], f'{len(page) / 1e6:.1f} MB')
