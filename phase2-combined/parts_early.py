
# ── Domino scenes (Motion film, mounted via kit.js in Shadow DOM, time-stretched to each new narration line) ──
DD = HERE / 'domino'
ORIG = {'open': 12, 'wrong-way': 13, 'one-desk': 8, 'phone-tree': 10, 'self-book': 8, 'capacity': 11, 'still-standing': 5,
        'what-fits': 11, 'seven-ten': 9, 'inbox': 11, 'the-site': 10, 'first-domino': 9, 'chain': 16, 'end-card': 10}
DOMCSS = (DD / 'base.css').read_text() + "#stage{--display:'Oswald',sans-serif;--sans:'Plex',sans-serif;--ground:#0D1D2B;--main:#018DC9;--second:#EDF3F7;--accent:#8FA3B3}"
def _scene_js(p):
    s = p.read_text()
    if p.name == 'scene-end-card.js': s = s.replace('We’re not chasing a hundred fixes.', 'We only have one Daniel.')
    return '(function(){' + s + '\n})();'
DOMJS = (HERE / 'kit.js').read_text() + (DD / 'shared.js').read_text() + ''.join(_scene_js(p) for p in sorted(DD.glob('scene-*.js')))
def dom(id, t0, t1): return f'<div class="dom" data-dom="{id},{round(t0, 3)},{round(t1, 3)},{ORIG[id]}"></div>'
def photo(name, cls=''): return f'<img class="ph {cls}" src="{uri(HERE / f"photos/{name}.jpg", "image/jpeg")}">'
def badge(name, full, role, t, cls=''):
    return f'<div class="badge {cls}" {a("pop", t)}>{photo(name)}<div><b>{full}</b><span>{role}</span></div></div>'
def partlbl(n, k, title): return f'<div class="partlbl" {a("inout", S(n, .4), S(n, 5.0))}><i>Part {k}</i>{title}</div>'

PARTS_AT = {1: (1, "What we've done"), 8: (2, 'The biggest domino'), 13: (3, "What we're doing"), 26: (4, 'The payoff')}
DOMS = {1: 'open', 2: 'wrong-way', 3: 'one-desk', 4: 'phone-tree', 5: 'self-book', 6: 'capacity', 7: 'still-standing',
        8: 'what-fits', 9: 'seven-ten', 10: 'inbox'}
for n, id in DOMS.items():
    extra = ''
    if n == 3: extra = badge('daniel', 'Daniel Little', 'Founder &amp; CEO', cue(3, 'Daniel.'), 'br')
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
ests = ''.join(f'<div class="ec" {a("pop", t_even + .5 + k * .1)}><div class="ecin" {a("gdrop", t_80 + .4 + k * .14, 9999) if k < 8 else ""}>{I_DOC}<b>Estimate</b><span>{"No reply" if k < 8 else "Won"}</span></div></div>' for k in range(10))
sc.append(f'''<section class="sc navy" data-s="{S(11)},{E(11)}">
 <div class="grpA" {a('inout', S(11, .2), t_even - .2)}>
  <div class="eyebrow top">dbldesign.com today</div>
  <div class="browser oldb"><div class="bbar"><span></span><span></span><span></span><div class="url">dbldesign.com/products/ford-products/build</div></div>
   <div class="bbody"><div class="oldscroll" data-a="sy,{S(11)},{scroll11}"><img src="{uri(HERE / 'photos/old_build.jpg', 'image/jpeg')}">{tags11}</div></div></div>
  <div class="nolist">
   <div class="no" {a('slide', t_price)}><i>✕</i>No prices</div>
   <div class="no" {a('slide', t_fits)}><i>✕</i>No fit check</div>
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

# ── 12 The first domino → the new site ──
t_nw = cue(12, 'New website'); t_sp = cue(12, 'sees the price')
H = BOX['home']
sc.append(f'''<section class="sc navy" data-s="{S(12)},{E(12)}">
 <div class="domw" {a('out', t_nw - .4)}>{dom('first-domino', S(12), t_nw + .4)}</div>
 <div class="grpA" {a('fade', t_nw - .4)}>
  <div class="eyebrow top2">Phase II</div>
  <div class="sames2"><span {a('rise', t_nw)}>New website</span><span {a('rise', cue(12, 'New store'))}>New store</span><span {a('rise', cue(12, 'New automations'))}>New automations</span></div>
  {shotbrowser(shots([('home', S(12))]) + ring(H['nav'], t_sp, E(12) + 5) + ring(H['start'], t_sp + .5, E(12) + 5), 'dark', 'dbldesign.com', None, a('rise', t_nw - .2))}
  <div class="pricefirst" {a('pop', t_sp)}>Price first.</div>
 </div>
</section>''')
sc[-1] = sc[-1].replace('<section class="sc navy" data-s', '<section class="sc navy" data-s', 1)
