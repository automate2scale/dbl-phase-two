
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
