"""DBL Design · Build & Price walkthrough film. Narrated by Coach (A2S).
DBL palette from the prototype (navy #0D1D2B, blue #018DC9/#0B6EAE, CTA #2765EA), Oswald + IBM Plex Sans.
Parts, prices and photos: real items from DBL's GHL store catalog (go.dbldesign.com), shown as an example build.
render(t) sets every element for time t; reveals are cued to the narration's word timestamps."""
import base64, json, pathlib, subprocess

HERE = pathlib.Path(__file__).resolve().parent
FD = HERE / 'assets/fonts'
TEXTS = json.loads((HERE / 'scenes.json').read_text())
N = len(TEXTS)
LEAD, TAIL, XF = 1.0, 1.4, 0.8
EXTRA = {4: 1.0, 13: 4.0}

def b64(p): return base64.b64encode(pathlib.Path(p).read_bytes()).decode()
def dur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(p)]))

starts, lens, voice = [], [], []
t = 0.0
for i in range(1, N + 1):
    v = dur(HERE / f'audio/s{i}.mp3'); voice.append(v)
    d = LEAD + v + TAIL + EXTRA.get(i, 0)
    starts.append(t); lens.append(d); t += d - XF
TOTAL = starts[-1] + lens[-1]
ALIGN = [json.loads((HERE / f'audio/s{i}.json').read_text()) for i in range(1, N + 1)]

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
LOGO = b64(HERE / 'assets/dbl-logo.png')
def img(i): return 'data:image/jpeg;base64,' + b64(HERE / f'assets/img/shop/{i}.jpg')

# Example build: real catalog items (go.dbldesign.com), 2023 Ford F-550
PARTS = [  # the build captured in the prototype (super single path, 2023 F-550 cab chassis 4x4)
 ('Wheels', '20x10 2-piece Ford/Dodge, matte black', 5, 1075.00, None),
 ('Tires', 'Continental MPT 91 365/80R20', 5, 1082.00, None),
 ('Fenders', 'Fiberglass flares, Gen 1 (2023+)', 1, 925.00, None),
 ('Lift kits', 'Front lift kit, universal 2017+', 1, 701.00, None),
 ('Lift kits', 'Rear lift 2.5", cab chassis (2023+)', 1, 535.00, None),
 ('Suspension', 'Fox 2.5 external reservoir', 1, 3710.00, None),
 ('Gears', 'Dana 60, 6.17 ratio', 1, 350.00, None),
 ('Accessories', 'A2 Series Base front bumper', 1, 3050.00, None),
]
def money(v): return f'${v:,.2f}'
SUB = sum((p[3] or 0) * p[2] for p in PARTS)
TRUCK = '2023 Ford F-550 cab chassis, 4x4'

FLOW = ['Build', 'Estimate', 'GHL', 'Daniel notified', 'Customer signs', 'Concierge call', 'Daniel approves', 'Sean']
def flow(cur_times, live_from=3, big=False):
    """cur_times: list of times when node i lights (None = never in this scene, 'done' = already lit)."""
    out = []
    for i, n in enumerate(FLOW):
        tt = cur_times[i] if i < len(cur_times) else None
        cls = 'fn' + (' later' if i >= live_from else '')
        attr = '' if tt is None else (f'data-a="lit,{tt}"' if tt != 'done' else 'data-a="lit,0"')
        out.append(f'<div class="{cls}" {attr}><i></i><span>{n}</span></div>')
        if i < len(FLOW) - 1: out.append('<b class="far">›</b>')
    return f'<div class="flow{" big" if big else ""}">{"".join(out)}</div>'

def browser(url, inner, cls=''):
    return f'<div class="browser {cls}"><div class="bbar"><span></span><span></span><span></span><div class="url">{url}</div></div><div class="bbody">{inner}</div></div>'

BOX = json.loads((HERE / 'cap/boxes.json').read_text())
def cap(n): return 'data:image/png;base64,' + b64(HERE / f'cap/{n}.png')
def shots(seq):
    """seq: list of (capture name, time in). Each later screen dissolves in over the one before (both opaque)."""
    return ''.join(f'<img class="shot" src="{cap(n)}" {a("shot", t)}>' for n, t in seq)
def ring(b, t_in, t_out, cls=''):
    pad = .006
    return (f'<div class="ring {cls}" style="left:{(b["x"]-pad)*100:.2f}%;top:{(b["y"]-pad*2)*100:.2f}%;width:{(b["w"]+pad*2)*100:.2f}%;height:{(b["h"]+pad*4)*100:.2f}%" '
            f'{a("ring", t_in, t_out)}></div>')
def cursor(keys, press=None):
    k = ';'.join(f'{t}:{x}:{y}' for t, x, y in keys)
    return f'<div class="cur" data-a="cur,{keys[0][0]},{k}"><svg viewBox="0 0 24 24" width="40" height="40"><path d="M3 2l7 19 2.6-7.4L20 11z" fill="#fff" stroke="#0D1D2B" stroke-width="1.6" stroke-linejoin="round"/></svg></div>'
def shotbrowser(inner, cls='', url='dbldesign.com/build-and-price', tag='Example build', attr=''):
    t = f'<em class="extag">{tag}</em>' if tag else ''
    return f'<div class="browser shots {cls}" {attr}><div class="bbar"><span></span><span></span><span></span><div class="url">{url}</div>{t}</div><div class="bbody">{inner}</div></div>'
def mid(b): return round(b['x'] + b['w'] / 2, 4), round(b['y'] + b['h'] / 2, 4)

sc = []
# 1 Today
sc.append(f'''<section class="sc navy" data-s="{S(1)},{E(1)}">
 <div class="eyebrow top" {a('rise', S(1, .6))}>Today</div>
 <div class="today">
  <div class="tcard" {a('pop', cue(1, 'fills out the form'))}><div class="th">New build form</div><div class="row"><span>Truck</span><b>F-550</b></div><div class="row"><span>Wish list</span><b>Everything</b></div><div class="row"><span>Budget</span><b class="q">?</b></div></div>
  <div class="tarr" {a('fade', cue(1, 'Then they email'))}>›</div>
  <div class="tcard mail" {a('pop', cue(1, 'email you a wish list'))}><div class="th">Inbox</div>
   <div class="m" {a('rise', cue(1, 'email you a wish list'))}>Wish list for my build</div>
   <div class="m" {a('rise', cue(1, 'You call'))}>Re: Wish list for my build</div>
   <div class="m" {a('rise', cue(1, 'You email'))}>Re: Re: Wish list…</div>
   <div class="m" {a('rise', cue(1, 'Back and forth'))}>Re: Re: Re: so how much?</div></div>
  <div class="tarr" {a('fade', cue(1, 'Nine times'))}>›</div>
  <div class="tcard big" {a('pop', cue(1, 'how much'))}><div class="hm">“How much?”</div><div class="sub9">9 out of 10 just want the price</div></div>
 </div>
 <div class="cal" {a('rise', cue(1, 'when a call'))}><div class="calh">Call booked</div><div class="slot">New build consult · 1 hr</div><div class="bad" {a('pop', cue(1, "can't afford"))}>Can't afford the build</div></div>
</section>''')

lines = ''.join(f'<div class="ln"><span>{(str(p[2]) + " × ") if p[2] > 1 else ""}{p[1]}</span><b>{"On request" if p[3] is None else money(p[3] * p[2])}</b></div>' for p in PARTS)

# 2 New flow: the real new homepage
H = BOX['home']
sc.append(f'''<section class="sc navy" data-s="{S(2)},{E(2)}">
 <div class="eyebrow top2" {a('rise', S(2, .5))}>The new flow · Build &amp; Price</div>
 <div class="sames2"><span {a('rise', cue(2, 'Same website'))}>Same website</span><span {a('rise', cue(2, 'Same store'))}>Same store</span><span {a('rise', cue(2, 'Same GoHighLevel'))}>Same GoHighLevel</span></div>
 {shotbrowser(shots([('home', S(2))]) + ring(H['nav'], cue(2, 'sees the price'), E(2) + 5) + ring(H['start'], cue(2, 'sees the price', lead=-.5), E(2) + 5), 'dark', 'dbldesign.com', None)}
 <div class="pricefirst" {a('pop', cue(2, 'sees the price'))}>Price first.</div>
</section>''')

# 3 Your truck: click Start your build, pick the truck
B3 = BOX['truck_a']; B3b = BOX['truck_b']; sx, sy = mid(H['start'])
t_click = cue(3, 'Start your build')
sc.append(f'''<section class="sc light" data-s="{S(3)},{E(3)}">
 <div class="stepchip" {a('rise', S(3, .5))}>1 · Build My Truck</div>
 {shotbrowser(shots([('home', S(3)), ('truck_a', round(t_click + .7, 3)), ('truck_b', cue(3, 'cab', lead=.3))])
   + ring(H['start'], t_click - .1, t_click + .7)
   + ring(B3['make'], cue(3, 'make'), cue(3, 'cab', lead=.3)) + ring(B3['model'], cue(3, 'model'), cue(3, 'cab', lead=.3))
   + ring(B3b['body'], cue(3, 'cab'), E(3) + 5) + ring(B3b['year'], cue(3, 'cab', lead=-.3), E(3) + 5) + ring(B3b['drive'], cue(3, 'drive'), E(3) + 5)
   + cursor([(S(3, .3), .62, .55), (round(t_click - .3, 3), sx, sy), (round(t_click + .6, 3), sx, sy), (cue(3, 'make'), .58, .52), (cue(3, 'model'), .64, .84), (cue(3, 'cab'), .6, .32), (cue(3, 'drive'), .8, .5)]), url='dbldesign.com')}
</section>''')

# 4 Stage by stage: the real build steps, total updating
words = ['Wheels', 'Tires', 'Gears', 'Lift kits', 'Fenders', 'Brakes', 'Accessories']
st_t = [cue(4, w) for w in words]
seq4 = ['wt_b', 'wt_c', 'sd_b', 'fl_b', 'fl_a', 'sd_c', 'ac_a']
t_store, t_total = cue(4, 'Every part'), cue(4, 'The total at the bottom')
rings4 = ''.join(ring(BOX[n]['pick'], st_t[i], (st_t[i + 1] if i + 1 < len(st_t) else t_store) - .05) for i, n in enumerate(seq4))
TOT = {'x': .012, 'y': .885, 'w': .1, 'h': .105}
sc.append(f'''<section class="sc light" data-s="{S(4)},{E(4)}">
 <div class="stepchip" {a('rise', S(4, .5))}>2 · Pick parts, stage by stage</div>
 {shotbrowser(shots([('path_b', S(4))] + list(zip(seq4, [round(x - .1, 3) for x in st_t])) + [('shop_a', t_store), ('ac_a', round(t_total - .2, 3))]) + rings4 + ring(TOT, t_total, E(4) + 5, 'big'))}
 <div class="storetag" {a('pop', cue(4, 'GoHighLevel store'))}><b>Live from your GHL store</b><span>go.dbldesign.com</span><span {a('fade', cue(4, 'hundred and thirty'))}>≈138 products · same photos, same stock</span></div>
</section>''')

# 5 Request estimate: the real summary, then the estimate request
sc.append(f'''<section class="sc light" data-s="{S(5)},{E(5)}">
 {flow([ 'done', cue(5, 'formal estimate') ])}
 {shotbrowser(shots([('sum_a', S(5)), ('sum_b', cue(5, 'subtotal', lead=.4))]) + ring(TOT, cue(5, 'subtotal'), cue(5, 'formal estimate'), 'big') + f"""<div class="scrim" {a('fade', cue(5, 'formal estimate'))}></div>
  <div class="reqform r2" {a('slide', cue(5, 'formal estimate'))}><div class="rh">Get your formal estimate</div>
   <div class="fld"><label>Name</label><div class="inp" {a('fill', cue(5, 'Name'))}>Sample Customer</div></div>
   <div class="fld"><label>Email</label><div class="inp" {a('fill', cue(5, 'email'))}>customer@example.com</div></div>
   <div class="fld"><label>Phone</label><div class="inp" {a('fill', cue(5, 'phone'))}>(555) 010-0000</div></div>
   <div class="reqbtn" {a('press', cue(5, "That's the gate"))}>Request my estimate</div></div>""", 'hi')}
 <div class="stepchip bot" {a('rise', S(5, .5))}>3 · Request an estimate</div>
 <div class="gate g2" {a('pop', cue(5, "That's the gate"))}>The gate: no contact info, no estimate</div>
</section>''')

# 6 Into GHL
ghl_fields = [('contact.website_estimate', 'Full line-item build', 'contact'), ('contact.website_estimate_truck', TRUCK, 'The truck'), ('contact.website_estimate_total', money(SUB), 'the total')]
sc.append(f'''<section class="sc light" data-s="{S(6)},{E(6)}">
 {flow(['done', 'done', cue(6, 'GoHighLevel')])}
 <div class="stepchip low" {a('rise', S(6, .5))}>4 · Into GoHighLevel</div>
 <div class="ghl">
  <div class="gcard" {a('pop', cue(6, 'the contact'))}><div class="gh"><span class="gtag">Contact</span>Sample Customer</div>{''.join(f'<div class="gf" {a("rise", cue(6, p))}><code>{k}</code><span>{v}</span></div>' for k, v, p in ghl_fields)}</div>
  <div class="pipe" {a('pop', cue(6, 'opportunity card'))}><div class="ph">Sales Pipeline</div><div class="cols"><div class="col"><div class="ch">Build No Appt Booked</div><div class="opp" {a('drop', cue(6, 'opportunity card', lead=-.4))}><b>Sample Customer</b><span>{TRUCK}</span><span>{len(PARTS)} line items · {money(SUB)}</span><code>opportunity.website_estimate</code></div></div><div class="col"><div class="ch">Booked Appointment</div></div></div></div>
 </div>
 <div class="caption dark" {a('rise', cue(6, 'workflows you already'))}>Then it drops into the workflows DBL already has.</div>
</section>''')

# 7 Auto send + notify (when live)
sc.append(f'''<section class="sc light" data-s="{S(7)},{E(7)}">
 {flow(['done', 'done', 'done', cue(7, 'heads-up')])}
 <div class="stepchip low" {a('rise', S(7, .5))}>5 · The estimate goes out on its own <em>When live</em></div>
 <div class="phones">
  <div class="phone" {a('pop', cue(7, 'customer gets'))}><div class="pbar">Inbox</div><div class="mailc"><b>DBL Design</b><span>Your Build &amp; Price estimate</span><div class="mini">{TRUCK}<br>{len(PARTS)} line items · {money(SUB)}</div><div class="mbtn">View estimate</div></div></div>
  <div class="notify" {a('slide', cue(7, 'heads-up'))}><div class="nh">New estimate sent</div><div class="nr" {a('rise', cue(7, 'Who asked'))}><span>Who</span><b>Sample Customer</b></div><div class="nr" {a('rise', cue(7, 'which truck'))}><span>Truck</span><b>{TRUCK}</b></div><div class="nr" {a('rise', cue(7, 'the total'))}><span>Total</span><b>{money(SUB)}</b></div></div>
 </div>
</section>''')

# 8 Daniel reviews
sc.append(f'''<section class="sc light" data-s="{S(8)},{E(8)}">
 {flow(['done', 'done', 'done', 'done'])}
 <div class="stepchip low" {a('rise', S(8, .4))}>6 · Daniel reviews in GHL</div>
 <div class="oppbig" {a('pop', cue(8, 'one card'))}><div class="oh"><b>Sample Customer</b><span>{TRUCK}</span></div>{lines}<div class="ln tot"><span>Estimate total</span><b>{money(SUB)}</b></div></div>
 <div class="nochain" {a('pop', cue(8, 'No email chain'))}><s>Re: Re: Re: Wish list…</s><b>No email chain to rebuild</b></div>
</section>''')

# 9 Sign + concierge
sc.append(f'''<section class="sc light" data-s="{S(9)},{E(9)}">
 {flow(['done', 'done', 'done', 'done', cue(9, 'signs'), cue(9, 'book a call')])}
 <div class="stepchip low" {a('rise', S(9, .5))}>7 · Accept and sign &nbsp;·&nbsp; 8 · Concierge call <em>When live</em></div>
 <div class="signrow">
  <div class="signdoc" {a('pop', cue(9, 'accepts'))}><div class="sh">Estimate · {TRUCK}</div><div class="sl"></div><div class="sl short"></div><div class="sig"><svg viewBox="0 0 400 90"><path {a('draw', cue(9, 'signs'))} pathLength="1" d="M10 60 C40 10 60 80 90 40 S140 20 160 55 S210 70 230 30 S290 60 320 45 S370 35 390 50" fill="none" stroke="#0D1D2B" stroke-width="4" stroke-linecap="round"/></svg><span>Accepted and signed</span></div></div>
  <div class="bookcard" {a('slide', cue(9, 'book a call'))}><img src="{cap('book_card')}"><div class="ring" style="left:4.5%;top:63%;width:91%;height:17%" {a('ring', cue(9, 'concierge visit'), E(9) + 5)}></div><div class="fromproto">From the prototype</div></div>
 </div>
 <div class="caption dark" {a('rise', cue(9, 'concierge visit'))}>A concierge visit with the builder or Daniel: right fit, nothing missing.</div>
</section>''')

# 10 Approve -> Sean, parts fork
sc.append(f'''<section class="sc light" data-s="{S(10)},{E(10)}">
 {flow(['done', 'done', 'done', 'done', 'done', 'done', cue(10, 'You approve'), cue(10, 'goes to Sean')])}
 <div class="stepchip low" {a('rise', S(10, .5))}>9 · Daniel approves → Sean <em>When live</em></div>
 <div class="handoff"><div class="hbox" {a('pop', cue(10, 'You approve'))}><b>Approved</b><span>Daniel</span></div><div class="harr" {a('fade', cue(10, 'goes to Sean'))}>→</div><div class="hbox sean" {a('pop', cue(10, 'goes to Sean'))}><b>Sean</b><span>DBL's normal build process</span></div></div>
 {shotbrowser(shots([('shop_c', S(10)), ('shop_d', cue(10, 'shopping cart'))]) + ring(BOX['shop_c']['add'], cue(10, 'just wants parts'), cue(10, 'shopping cart')) + ring({'x': .806, 'y': .015, 'w': .042, 'h': .075}, cue(10, 'shopping cart'), E(10) + 5), 'mini', 'dbldesign.com/shop', None, a('rise', cue(10, 'just wants parts')))}
 <div class="fork2" {a('rise', cue(10, 'just wants parts'))}><div class="fh">Parts only?</div><div class="fb">Nothing changes. Straight to the cart.</div><div class="fs" {a('rise', cue(10, 'full builds'))}>The estimate path is for full builds.</div></div>
</section>''')

# 11 Leads that don't come from the website: Daniel builds it on the call
sc.append(f'''<section class="sc light" data-s="{S(11)},{E(11)}">
 <div class="stepchip" {a('rise', S(11, .5))}>Leads that don't come from the website</div>
 {shotbrowser(shots([('truck_b', S(11)), ('sum_a', cue(11, 'build the truck'))]), 'side')}
 <div class="oncall" {a('pop', cue(11, 'on the call'))}><i>☎</i> Daniel, on the call</div>
 <div class="dcol">
  <div class="dcard yes" {a('slide', cue(11, 'clearly accept'))}><span>Customer</span><b>“That price works. Let's do it.”</b></div>
  <div class="dcard acc" {a('slide', cue(11, 'accept the estimate'))}><span>Daniel</span><div class="accbtn" {a('press', cue(11, 'yourself'))}>Accept estimate</div><em {a('fade', cue(11, 'yourself', lead=-.4))}>✓ Accepted by Daniel</em></div>
  <div class="dcard sean" {a('slide', cue(11, 'Sean gets'))}><span>Notice to Sean</span><b>Work up the invoice</b>
   <div class="ir" {a('rise', cue(11, 'Taxes'))}>Taxes</div><div class="ir" {a('rise', cue(11, 'shipping'))}>Shipping</div><div class="ir" {a('rise', cue(11, 'deposit'))}>Deposit for this build</div></div>
  <div class="tags"><span class="man" {a('pop', cue(11, 'For now'))}>Manual today</span><span class="auto" {a('pop', cue(11, 'next phase'))}>Automatic next phase</span></div>
 </div>
</section>''')

# 12 Payoff
pay = [('Prices up front', 'The “how much?” emails and calls go away', 'Prices are out front'),
       ('Only serious buyers', 'Seen the price · asked for an estimate · signed', 'The only people'),
       ('Every call starts ready', 'The truck already specced and priced', 'every call starts')]
sc.append(f'''<section class="sc navy" data-s="{S(12)},{E(12)}">
 <div class="eyebrow top" {a('rise', S(12, .5))}>What changes for Daniel</div>
 {flow(['done'] * 8, live_from=99, big=True)}
 <div class="pays">{''.join(f'<div class="pay" {a("pop", cue(12, p))}><b>{h}</b><span>{s}</span></div>' for h, s, p in pay)}</div>
</section>''')

# 13 CTA
sc.append(f'''<section class="sc navy" data-s="{S(13)},{E(13)}">
 <div class="center">
  <div class="logobox" {a('fade', S(13, .3))}><img src="data:image/png;base64,{LOGO}"></div>
  <div class="hd huge2" {a('rise', cue(13, 'Open the prototype'))}>Build your own truck.</div>
  <div class="hd mid2" {a('rise', cue(13, "what's missing"))}>Then tell us what's missing.</div>
  <div class="ctab" {a('pop', cue(13, 'Open the prototype'))}>Start your build <span {a('bounce', cue(13, 'Build your own'))}>→</span></div>
  <div class="byline" {a('fade', cue(13, "what's missing"))}>Coach · Automate2Scale</div>
 </div>
</section>''')

CSS = FONTS + """
:root{--navy:#0D1D2B;--navy2:#16303F;--ink:#0D1D2B;--ink2:#3D5466;--ink3:#6B8193;--rule:#CBD6DF;--blue:#018DC9;--blue2:#0B6EAE;--cta:#2765EA;--light:#EDF3F7;--paper:#FFFFFF;--red:#C2412D;--green:#1F8A4C}
*{box-sizing:border-box}html,body{margin:0;background:#000}
#stage{position:relative;width:1920px;height:1080px;overflow:hidden;font-family:'Plex';color:#EDF3F7;background:var(--navy)}
.sc{position:absolute;inset:0;opacity:0}
.navy{background:radial-gradient(110% 90% at 80% 10%,#1B3A4F 0%,var(--navy2) 35%,var(--navy) 75%)}
.light{background:linear-gradient(180deg,#F4F7FA,#E3EAF0);color:var(--ink)}
.center{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:30px;text-align:center}
.hd{font-family:'Oswald';font-weight:700;letter-spacing:.005em}
.huge{font-size:150px;line-height:1}.huge2{font-size:104px;line-height:1.02}.mid2{font-size:60px;color:#A9BECD}
.eyebrow{font:600 28px 'Oswald';letter-spacing:.18em;text-transform:uppercase;color:#6FC0EC}
.top{position:absolute;top:90px;left:140px}
.logobox{background:#fff;border-radius:14px;padding:24px 40px;box-shadow:0 0 0 3px rgba(1,141,201,.6),0 20px 60px rgba(0,0,0,.4)}.logobox img{height:120px;display:block}
.sames{display:flex;gap:22px}.sames span{font:500 34px 'Plex';padding:12px 26px;border:2px solid rgba(255,255,255,.25);border-radius:999px;color:#EDF3F7}
/* scene 1 */
.today{position:absolute;left:140px;right:140px;top:220px;display:flex;align-items:center;gap:26px}
.tcard{flex:1;background:#fff;color:var(--ink);border-radius:16px;padding:30px 32px;min-height:340px;box-shadow:0 20px 50px rgba(0,0,0,.35)}
.th{font:600 30px 'Oswald';margin-bottom:18px;color:var(--ink2)}
.row{display:flex;justify-content:space-between;font-size:30px;padding:12px 0;border-bottom:1px solid #E1E8EE}.row b{font-weight:600}.q{color:var(--red);font-size:44px}
.mail .m{font-size:26px;padding:13px 16px;margin-bottom:10px;background:#EDF3F7;border-radius:8px;border-left:5px solid var(--blue)}
.tcard.big{display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center}
.hm{font:700 78px 'Oswald';color:var(--cta)}.sub9{font-size:28px;color:var(--ink2);margin-top:14px}
.tarr{font:700 80px 'Oswald';color:#6FC0EC}
.cal{position:absolute;left:50%;transform:translateX(-50%);bottom:90px;width:1150px;background:rgba(255,255,255,.07);border:2px solid rgba(255,255,255,.2);border-radius:16px;padding:22px 30px;display:flex;align-items:center;gap:26px}
.calh{font:600 26px 'Oswald';color:#6FC0EC;text-transform:uppercase;letter-spacing:.1em}.slot{font-size:30px;flex:1;white-space:nowrap}
.bad{background:var(--red);color:#fff;font:600 28px 'Plex';padding:10px 20px;border-radius:8px}
/* browser */
.browser{position:absolute;left:150px;right:150px;top:170px;bottom:70px;background:#fff;border-radius:16px;box-shadow:0 30px 80px rgba(13,29,43,.25);overflow:hidden;display:flex;flex-direction:column}
.bbar{height:56px;background:#E1E8EE;display:flex;align-items:center;gap:10px;padding:0 20px}.bbar>span{width:16px;height:16px;border-radius:50%;background:#C3CFD8}
.url{margin-left:20px;background:#fff;border-radius:8px;padding:8px 18px;font-size:22px;color:var(--ink2);flex:1}
.bbody{flex:1;position:relative}
.sitehdr{background:var(--navy);display:flex;align-items:center;gap:40px;padding:18px 36px;border-bottom:4px solid var(--blue)}
.sitehdr img{height:52px;background:#fff;border-radius:6px;padding:6px 12px}.sitehdr nav{display:flex;gap:28px;flex:1}.sitehdr nav span{color:#A9BECD;font-size:24px}.sitehdr nav .on{color:#fff;font-weight:600}
.startbtn,.reqbtn{background:var(--cta);color:#fff;font:600 26px 'Plex';padding:14px 28px;border-radius:8px}
.ytruck{padding:50px 70px}.yt{font:700 60px 'Oswald';margin-bottom:30px}
.fgrid{display:grid;grid-template-columns:repeat(5,1fr);gap:22px}
.fld label{display:block;font-size:22px;color:var(--ink3);margin-bottom:8px}
.inp{border:2px solid var(--rule);border-radius:8px;padding:16px 18px;font-size:30px;font-weight:600;min-height:66px;color:transparent}
.stepchip{position:absolute;left:150px;top:92px;background:var(--navy);color:#fff;font:600 30px 'Oswald';padding:12px 26px;border-radius:10px;letter-spacing:.02em}
.stepchip.low{top:150px}.stepchip em{font:600 20px 'Plex';font-style:normal;background:#F2B84B;color:#3A2A00;padding:4px 12px;border-radius:6px;margin-left:14px;vertical-align:4px}
/* scene 4 */
.tabs{display:flex;border-bottom:2px solid #E1E8EE;padding:0 30px}
.tab{padding:22px 20px 18px;font-size:24px;color:var(--ink3);border-bottom:5px solid transparent;display:flex;gap:10px;align-items:center}
.tab b{width:34px;height:34px;border-radius:50%;border:2px solid currentColor;display:grid;place-items:center;font-size:18px}
.pstage{position:absolute;left:60px;right:60px;top:110px;bottom:150px}
.pcard{position:absolute;inset:0;display:flex;gap:50px;align-items:center}
.pcard img{width:560px;height:420px;object-fit:contain;background:#fff;border:2px solid #E1E8EE;border-radius:12px;padding:16px}
.pcat{font:600 26px 'Oswald';color:var(--blue2);text-transform:uppercase;letter-spacing:.12em}.pname{font:700 52px 'Oswald';line-height:1.1;margin:12px 0 18px}
.pprice{font:700 48px 'Plex';color:var(--ink)}.fit{display:inline-block;margin-top:20px;background:#E3F1FA;color:var(--blue2);font-weight:600;font-size:24px;padding:8px 16px;border-radius:6px}
.totbar{position:absolute;left:0;right:0;bottom:0;height:120px;background:var(--navy);color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 50px}
.totbar .k{font-size:22px;color:#A9BECD}.totbar .v{font:700 54px 'Oswald'}.truckk{font-size:26px;color:#A9BECD}
.storetag{position:absolute;right:190px;top:40px;background:#fff;border:3px solid var(--blue);border-radius:12px;padding:12px 22px;display:flex;flex-direction:column;gap:2px;box-shadow:0 10px 30px rgba(13,29,43,.2)}
.storetag b{font:600 26px 'Oswald'}.storetag span{font-size:20px;color:var(--ink2)}
/* flow strip */
.flow{position:absolute;left:150px;right:150px;top:56px;display:flex;align-items:center;justify-content:space-between}
.fn{display:flex;flex-direction:column;align-items:center;gap:8px;width:150px}
.fn i{width:28px;height:28px;border-radius:50%;border:3px solid #9FB2C1;background:#fff}
.fn span{font:600 19px 'Plex';color:var(--ink3);white-space:nowrap}
.fn.later i{border-style:dashed}
.far{color:#9FB2C1;font-size:30px}
.navy .fn i{background:transparent;border-color:rgba(255,255,255,.4)}.navy .fn span{color:#A9BECD}.navy .far{color:rgba(255,255,255,.4)}
.flow.big{top:300px;left:120px;right:120px}.flow.big .fn{width:190px}.flow.big .fn i{width:46px;height:46px}.flow.big .fn span{font-size:24px}.flow.big .far{font-size:40px}
/* scene 5 */
.estwrap{position:absolute;left:150px;right:150px;top:240px;bottom:150px;display:grid;grid-template-columns:1.35fr 1fr;gap:40px}
.est,.reqform,.gcard,.pipe,.oppbig,.notify,.phone,.signdoc,.calendar{background:#fff;border-radius:16px;box-shadow:0 20px 60px rgba(13,29,43,.18);padding:28px 32px}
.eh{font:700 40px 'Oswald'}.eh small{font:600 18px 'Plex';background:#F2B84B;color:#3A2A00;padding:4px 10px;border-radius:6px;vertical-align:8px;margin-left:10px}
.etr,.oh span{color:var(--ink3);font-size:22px;margin:4px 0 14px}
.ln{display:flex;justify-content:space-between;gap:20px;font-size:22px;padding:8px 0;border-bottom:1px solid #E1E8EE}.ln b{white-space:nowrap}
.ln.tot{font-size:28px;font-weight:700;border-bottom:0;border-top:3px solid var(--navy);margin-top:6px;padding-top:12px}
.rh{font:700 40px 'Oswald';margin-bottom:16px}.reqform .fld{margin-bottom:16px}.reqform .inp{font-size:26px;min-height:60px;padding:12px 16px}
.reqbtn{text-align:center;margin-top:10px}
.gate{position:absolute;left:0;right:0;bottom:64px;margin:0 auto;width:fit-content;background:var(--navy);color:#fff;font:600 32px 'Oswald';padding:14px 30px;border-radius:10px}
/* scene 6 */
.ghl{position:absolute;left:150px;right:150px;top:240px;display:grid;grid-template-columns:1fr 1.1fr;gap:40px}
.gh{font:700 36px 'Oswald';margin-bottom:18px;display:flex;align-items:center;gap:14px}.gtag{font:600 18px 'Plex';background:#E3F1FA;color:var(--blue2);padding:4px 10px;border-radius:6px}
.gf{padding:12px 0;border-bottom:1px solid #E1E8EE}.gf code,.opp code{display:block;font:500 20px ui-monospace,monospace;color:var(--blue2)}.gf span{font-size:26px;font-weight:600}
.ph{font:700 32px 'Oswald';margin-bottom:14px}.cols{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.col{background:#F1F5F8;border-radius:10px;padding:14px;min-height:300px}.ch{font:600 20px 'Plex';color:var(--ink2);margin-bottom:12px}
.opp{background:#fff;border-left:5px solid var(--blue);border-radius:8px;padding:14px;display:flex;flex-direction:column;gap:4px;box-shadow:0 6px 18px rgba(13,29,43,.15)}
.opp b{font-size:24px}.opp span{font-size:19px;color:var(--ink2)}
.caption{position:absolute;left:0;right:0;bottom:70px;text-align:center;font-size:34px}.caption.dark{color:var(--ink2)}
/* scene 7 */
.phones{position:absolute;left:150px;right:150px;top:250px;display:flex;gap:80px;justify-content:center;align-items:flex-start}
.phone{width:440px;border:12px solid var(--navy);border-radius:44px;padding:0;overflow:hidden;min-height:620px}
.pbar{background:var(--navy);color:#fff;font-size:22px;padding:10px 24px}
.mailc{padding:26px;display:flex;flex-direction:column;gap:10px}.mailc b{font:700 30px 'Oswald'}.mailc span{font-size:24px}.mini{background:#F1F5F8;border-radius:8px;padding:14px;font-size:21px;line-height:1.5}
.mbtn{background:var(--cta);color:#fff;text-align:center;border-radius:8px;padding:12px;font-weight:600;font-size:22px}
.notify{width:700px;border-top:8px solid var(--blue)}.nh{font:700 38px 'Oswald';margin-bottom:16px}
.nr{display:flex;justify-content:space-between;font-size:28px;padding:14px 0;border-bottom:1px solid #E1E8EE}.nr span{color:var(--ink3)}
/* scene 8 */
.oppbig{position:absolute;left:150px;width:1100px;top:240px;border-left:8px solid var(--blue)}.oh b{font:700 40px 'Oswald';display:block}
.nochain{position:absolute;right:150px;top:420px;width:470px;display:flex;flex-direction:column;gap:14px;text-align:center}
.nochain s{font-size:26px;color:var(--ink3)}.nochain b{font:700 44px 'Oswald';color:var(--navy)}
/* scene 9 */
.signrow{position:absolute;left:150px;right:150px;top:250px;display:grid;grid-template-columns:1fr 1fr;gap:50px}
.sh{font:700 32px 'Oswald';margin-bottom:22px}.sl{height:16px;background:#E1E8EE;border-radius:8px;margin-bottom:14px}.sl.short{width:60%}
.sig{margin-top:40px;border-top:2px dashed var(--rule);padding-top:10px}.sig svg{width:100%;height:110px}.sig span{font-size:22px;color:var(--ink3)}
.calh2{font:700 36px 'Oswald';margin-bottom:16px}.days{display:grid;grid-template-columns:repeat(6,1fr);gap:10px;margin-bottom:18px}
.days i{font-style:normal;text-align:center;font-size:24px;padding:12px 0;border-radius:8px;background:#F1F5F8}.days i.pick{background:var(--cta);color:#fff}
.times{display:flex;gap:12px}.times span{flex:1;text-align:center;border:2px solid var(--rule);border-radius:8px;padding:12px 0;font-size:24px}.times .pick{border-color:var(--cta);color:var(--cta);font-weight:700}
/* scene 10 */
.handoff{position:absolute;left:0;right:0;top:290px;display:flex;justify-content:center;align-items:center;gap:50px}
.hbox{background:#fff;border-radius:16px;padding:36px 56px;text-align:center;box-shadow:0 20px 60px rgba(13,29,43,.18);border-top:8px solid var(--green)}
.hbox b{display:block;font:700 56px 'Oswald'}.hbox span{font-size:26px;color:var(--ink2)}.hbox.sean{border-top-color:var(--cta)}
.harr{font:700 90px 'Oswald';color:var(--blue)}
.fork{position:absolute;left:0;right:0;bottom:90px;margin:0 auto;width:1100px;background:#fff;border:3px dashed var(--rule);border-radius:16px;padding:22px 30px;text-align:center}
.fh{font:700 34px 'Oswald'}.fb{font-size:28px;color:var(--ink2);margin-top:6px}.fb i{font-style:normal}.fs{font:600 26px 'Plex';color:var(--blue2);margin-top:10px}
/* scene 11 */
.pays{position:absolute;left:150px;right:150px;top:520px;display:grid;grid-template-columns:repeat(3,1fr);gap:36px}
.pay{background:rgba(255,255,255,.06);border:2px solid rgba(111,192,236,.35);border-top:6px solid #6FC0EC;border-radius:16px;padding:30px}
.pay b{display:block;font:700 44px 'Oswald';margin-bottom:10px}.pay span{font-size:28px;color:#A9BECD;line-height:1.35}
/* scene 12 */
.ctab{background:var(--cta);color:#fff;font:700 44px 'Oswald';padding:20px 54px;border-radius:999px;box-shadow:0 12px 40px rgba(39,101,234,.5)}.ctab span{display:inline-block;margin-left:12px}
.byline{font-size:26px;color:#A9BECD}

/* real prototype captures */
.browser.shots{left:150px;right:auto;width:1620px;top:170px;bottom:auto;height:840px}
.browser.shots .bbody{height:784px;overflow:hidden;background:#fff}
.browser.shots.hi{top:120px}
.browser.shots.dark{box-shadow:0 30px 80px rgba(0,0,0,.5)}
.shot{position:absolute;left:0;top:0;width:100%;height:100%;opacity:0}
.browser.shots .url{min-width:0;overflow:hidden;white-space:nowrap}.extag{flex:none;font-style:normal;font:600 18px 'Plex';background:#F2B84B;color:#3A2A00;padding:6px 14px;border-radius:6px;margin-left:16px}
.ring{position:absolute;border:4px solid var(--cta);border-radius:12px;box-shadow:0 0 0 7px rgba(39,101,234,.28);opacity:0;pointer-events:none}
.ring.big{border-width:5px}
.cur{position:absolute;left:0;top:0;width:40px;height:40px;opacity:0;filter:drop-shadow(0 3px 6px rgba(0,0,0,.45));z-index:5}
.top2{position:absolute;top:88px;left:150px}
.sames2{position:absolute;right:150px;top:74px;display:flex;gap:14px}.sames2 span{font:500 26px 'Plex';padding:8px 20px;border:2px solid rgba(255,255,255,.3);border-radius:999px;color:#EDF3F7;background:var(--navy)}
.pricefirst{position:absolute;left:0;right:0;bottom:120px;margin:0 auto;width:fit-content;background:var(--cta);color:#fff;font:700 64px 'Oswald';padding:12px 44px;border-radius:14px;box-shadow:0 20px 50px rgba(0,0,0,.45)}
.stepchip.bot{top:auto;bottom:22px;left:150px}
.gate.g2{bottom:22px;left:auto;right:150px;margin:0}
.scrim{position:absolute;inset:0;background:rgba(13,29,43,.55);opacity:0}
.reqform.r2{position:absolute;right:70px;top:90px;width:560px;background:#fff;border-radius:16px;box-shadow:0 30px 80px rgba(0,0,0,.4);padding:30px 34px;opacity:0}
.bookcard{position:relative;background:#fff;border-radius:16px;box-shadow:0 20px 60px rgba(13,29,43,.18);overflow:hidden;align-self:start}
.bookcard img{display:block;width:100%}
.fromproto{position:absolute;right:14px;top:14px;font:600 16px 'Plex';background:#E3F1FA;color:var(--blue2);padding:4px 10px;border-radius:6px}
.handoff{top:215px}
.browser.shots.mini{width:900px;height:492px;top:470px}.browser.shots.mini .bbody{height:436px}
.fork2{position:absolute;left:1110px;right:150px;top:560px;background:#fff;border:3px dashed var(--rule);border-radius:16px;padding:30px}
.fork2 .fh{font:700 44px 'Oswald'}.fork2 .fb{font-size:30px;color:var(--ink2);margin-top:10px;line-height:1.35}.fork2 .fs{font:600 28px 'Plex';color:var(--blue2);margin-top:18px;line-height:1.3}
/* scene 11: Daniel on the call */
.browser.shots.side{width:1000px;height:540px;top:220px}.browser.shots.side .bbody{height:484px}
.oncall{position:absolute;left:150px;top:790px;background:var(--navy);color:#fff;font:600 32px 'Oswald';padding:14px 26px;border-radius:12px;display:flex;gap:14px;align-items:center}.oncall i{font-style:normal;color:#6FC0EC}
.dcol{position:absolute;left:1200px;right:150px;top:170px;display:flex;flex-direction:column;gap:22px}
.dcard{background:#fff;border-radius:16px;box-shadow:0 18px 50px rgba(13,29,43,.18);padding:20px 26px;border-left:8px solid var(--blue)}
.dcard>span{display:block;font:600 18px 'Plex';color:var(--ink3);text-transform:uppercase;letter-spacing:.1em;margin-bottom:6px}
.dcard>b{font:700 32px 'Oswald';display:block}
.dcard.acc{border-left-color:var(--green)}.dcard.sean{border-left-color:var(--cta)}
.accbtn{display:inline-block;background:var(--green);color:#fff;font:600 26px 'Plex';padding:12px 26px;border-radius:8px}
.dcard.acc em{font-style:normal;font:600 24px 'Plex';color:var(--green);margin-left:20px}
.ir{font-size:26px;padding:9px 0;border-bottom:1px solid #E1E8EE}.ir:last-child{border-bottom:0}
.tags{display:flex;gap:14px}.tags span{font:600 22px 'Plex';padding:8px 16px;border-radius:8px}.tags .man{background:#F2B84B;color:#3A2A00}.tags .auto{background:var(--navy);color:#fff}
"""

JS = r"""
const TL_TOTAL=__TOTAL__,XF=__XF__;
const cl=x=>Math.max(0,Math.min(1,x)),ease=x=>1-Math.pow(1-cl(x),3),eio=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const money=v=>'$'+v.toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2});
const scenes=[...document.querySelectorAll('.sc')].map(e=>{const [a,b]=e.dataset.s.split(',').map(Number);return {e,a,b}});
const els=[...document.querySelectorAll('[data-a]')].map(e=>{const p=e.dataset.a.split(',');return {e,k:p[0],t:+p[1],x:p.slice(2).join(','),txt:e.textContent}});
window.render=function(t){
 for(const s of scenes){const h=XF/2;let o=Math.min(cl((t-s.a-h)/h),cl((s.b-h-t)/h));
  if(s.a===0)o=Math.min(cl(t/0.8),cl((s.b-h-t)/h)); if(s.b>=TL_TOTAL-0.01)o=Math.min(cl((t-s.a-h)/h),cl((TL_TOTAL-t)/0.9));
  s.e.style.opacity=o;s.e.style.visibility=o>0?'visible':'hidden';}
 for(const el of els){const {e,k,t:t0,x}=el,p=ease((t-t0)/0.6),st=e.style;
  if(k==='fade'){st.opacity=ease((t-t0)/1.0)}
  else if(k==='rise'){st.opacity=p;st.transform=`translateY(${(1-p)*36}px)`}
  else if(k==='slide'){st.opacity=p;st.transform=`translateX(${(1-p)*80}px)`}
  else if(k==='pop'){st.opacity=p;st.transform=(e.classList.contains('gate')?'':'')+`scale(${.88+.12*p})`}
  else if(k==='inout'){const q=Math.min(ease((t-t0)/.45),1-ease((t-(+x))/.3));st.opacity=q;st.transform=`translateX(${(1-ease((t-t0)/.45))*60}px)`}
  else if(k==='lion'){const q=ease((t-t0)/1.6);st.opacity=q;st.transform=`scale(${.85+.15*q})`}
  else if(k==='fill'){const q=cl((t-t0)/.5);st.color=q>0?'#0D1D2B':'transparent';st.borderColor=q>0?'#018DC9':'';st.background=q>0?'#F3FAFE':''}
  else if(k==='press'){const q=Math.sin(Math.PI*cl((t-t0)/.5));st.transform=`scale(${1-.06*q})`;st.boxShadow=t>=t0?'0 0 0 6px rgba(39,101,234,.35)':'none'}
  else if(k==='tab'){const on=t>=t0&&t<(+x)+0.0,done=t>=(+x);st.color=on?'#0D1D2B':done?'#3D5466':'';st.borderBottomColor=on?'#2765EA':'transparent';const b=e.querySelector('b');b.style.background=done?'#0B6EAE':'';b.style.color=done?'#fff':'';b.style.borderColor=done?'#0B6EAE':''}
  else if(k==='count'){const ks=x.split(';').map(s=>s.split(':').map(Number));let v=0;for(let i=0;i<ks.length;i++){const [tk,vk]=ks[i];const prev=i?ks[i-1][1]:0;if(t>=tk)v=prev+(vk-prev)*eio((t-tk)/.8)}e.textContent=money(v)}
  else if(k==='lit'){const q=ease((t-t0)/.5),i=e.querySelector('i'),sp=e.querySelector('span');const nav=e.closest('.navy');i.style.background=q>0?(nav?'#6FC0EC':'#018DC9'):'';i.style.borderColor=q>0?(nav?'#6FC0EC':'#018DC9'):'';i.style.borderStyle=q>.5?'solid':'';i.style.transform=`scale(${1+.25*Math.sin(Math.PI*cl((t-t0)/.6))})`;sp.style.color=q>.5?(nav?'#fff':'#0D1D2B'):''}
  else if(k==='drop'){const q=eio((t-t0)/.7);st.opacity=cl((t-t0)/.3);st.transform=`translateY(${(1-q)*-120}px)`}
  else if(k==='draw'){st.strokeDasharray='1';st.strokeDashoffset=String(1-eio((t-t0)/1.4))}
  else if(k==='shot'){st.opacity=t0<=0.01?1:ease((t-t0)/.18)}
  else if(k==='ring'){const q=Math.min(ease((t-t0)/.3),1-ease((t-(+x))/.3));st.opacity=q;st.transform=`scale(${1+.04*Math.sin(Math.PI*cl((t-t0)/.5))})`}
  else if(k==='cur'){const ks=x.split(';').map(s=>s.split(':').map(Number)),n=ks.length;let px=ks[0][1],py=ks[0][2];
   if(t>=ks[n-1][0]){px=ks[n-1][1];py=ks[n-1][2]}else for(let i=1;i<n;i++){const [ta,xa,ya]=ks[i-1],[tb,xb,yb]=ks[i];if(t>=ta&&t<tb){const d=Math.min(.9,tb-ta),q=eio((t-(tb-d))/d);px=xa+(xb-xa)*q;py=ya+(yb-ya)*q;break}}
   st.opacity=Math.min(cl((t-t0)/.3),1-cl((t-ks[n-1][0]-1.2)/.4));const W=e.parentElement.clientWidth,H=e.parentElement.clientHeight;st.transform=`translate(${px*W-6}px,${py*H-4}px)`}
  else if(k==='bounce'){const ph=Math.max(0,t-t0);st.transform=`translateX(${Math.abs(Math.sin(ph*3.2))*12}px)`}
 }};
render(0);
"""
page = ('<!doctype html><html><head><meta charset=utf-8><style>' + CSS + '</style></head><body><div id="stage">' + ''.join(sc) +
        '</div><script>' + JS.replace('__TOTAL__', f'{TOTAL:.3f}').replace('__XF__', str(XF)) + '</script></body></html>')
(HERE / 'film.html').write_text(page)
(HERE / 'timeline.json').write_text(json.dumps({'total': TOTAL, 'starts': starts, 'lens': lens, 'voice': voice, 'lead': LEAD}, indent=1))
print(f'total {TOTAL:.1f}s', [round(s, 1) for s in starts], 'subtotal', money(SUB))
