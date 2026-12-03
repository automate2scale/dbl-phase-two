# ── 13 Emails sorted by AI ─────────────────────────────────────
t_in, t_scan = cue(13, 'When an email'), cue(13, 'AI reads')
t_top, t_bot = cue(13, 'Price questions'), cue(13, 'Build inquiries')
def env(keys): return mover(keys, I_MAIL, 'env', 'cur')
envs = (env([(t_in, -.05, .44), (t_scan - .3, .33, .44), (t_top + .4, .33, .44), (t_top + 1.3, .75, .13)])
        + env([(t_top, -.05, .44), (t_bot - .2, .33, .44), (t_bot + .5, .33, .44), (t_bot + 1.4, .75, .75)])
        + env([(t_bot + .4, -.05, .44), (t_bot + 1.2, .33, .44), (t_bot + 1.8, .33, .44), (t_bot + 2.7, .75, .13)])
        + env([(t_bot + 1.2, -.05, .44), (t_bot + 2.1, .33, .44), (t_bot + 2.7, .33, .44), (t_bot + 3.6, .75, .75)]))
sc.append(f'''<section class="sc light" data-s="{S(13)},{E(13)}">
 {chip(f'It starts in the inbox {LIVE}', S(13, .5))}
 <div class="sortbox">
  <div class="inbox" {a('rise', S(13, .7))}><b>Inbox</b>{''.join(f'<div class="irow"><i>{I_MAIL}</i><span></span></div>' for _ in range(4))}</div>
  <svg class="lanes" viewBox="0 0 1620 760" preserveAspectRatio="none">
   <path {a('draw', cue(13, 'right path'))} pathLength="1" d="M640 330 C860 330 900 150 1250 150" fill="none" stroke="#018DC9" stroke-width="14" stroke-linecap="round" opacity=".85"/>
   <path {a('draw', cue(13, 'right path', lead=-.2))} pathLength="1" d="M640 360 C860 360 900 590 1250 590" fill="none" stroke="#2765EA" stroke-width="14" stroke-linecap="round" opacity=".85"/></svg>
  <div class="ai" {a('pop', t_scan - .4)}><b>AI</b><span>reads every email</span><i {a('scan', t_scan, t_scan + 3.5)}></i></div>
  <div class="lanelbl l1" {a('rise', t_top)}>Price question</div><div class="lanelbl l2" {a('rise', t_bot)}>Build inquiry</div>
  <div class="dest d1" {a('slide', t_top)}><img src="{cap('home')}"><b>Build &amp; Price page</b></div>
  <div class="dest d2" {a('slide', t_bot)}>{person('Builder', 'Build inquiries', '#2765EA')}</div>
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
t_req, t_book = cue(17, 'request an estimate'), cue(17, 'concierge call')
sc.append(f'''<section class="sc light" data-s="{S(17)},{E(17)}">
 {flow([S(17, .8), t_req])}
 {shotbrowser(shots([('sum_a', S(17)), ('sum_b', cue(17, 'subtotal', lead=.4))]) + ring(TOT, cue(17, 'subtotal'), t_req, 'big') + f"""<div class="scrim" {a('fade', t_req)}></div>
  <div class="reqform r2" {a('inout', t_req, t_book - .1)}><div class="rh">Get your formal estimate</div>
   <div class="fld"><label>Name</label><div class="inp" {a('fill', cue(17, 'Name'))}>Sample Customer</div></div>
   <div class="fld"><label>Email</label><div class="inp" {a('fill', cue(17, 'email'))}>customer@example.com</div></div>
   <div class="fld"><label>Phone</label><div class="inp" {a('fill', cue(17, 'phone'))}>(555) 010-0000</div></div>
   <div class="reqbtn" {a('press', cue(17, "That's the gate"))}>Request my estimate</div></div>
  <div class="bookin" {a('slide', t_book + .1)}><img src="{cap('book_card') if False else ''}"></div>""", 'hi')}
 <div class="stepchip bot" {a('rise', S(17, .5))}>4 · Request an estimate, book a concierge call</div>
 <div class="gate g2" {a('inout', cue(17, "That's the gate"), t_book - .1)}>The gate: no contact info, no estimate</div>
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
 {flow(['done', 'done', 'done', cue(19, 'concierge call')])}
 {chip('6 · The concierge call', S(19, .5), 'low', 140)}
 <div class="slot" {a('inout', S(19, .6), cue(19, 'builder') - .1)}><span>{I_CAL}</span><div><b>New Build Call</b><em>Booked · with the estimate attached</em></div></div>
 <div class="callframe" {a('pop', cue(19, 'builder'))}>
  <div class="tile2">{person('Customer', '', '#6FC0EC')}</div>
  <div class="estmid" {a('rise', cue(19, 'builder') + .5)}><div class="eh">Estimate</div><div class="etr">{TRUCK}</div>{lines}<div class="ln tot"><span>Estimate total</span><b>{money(SUB)}</b></div>
   <div class="stamp" {a('stamp', cue(19, 'specced'))}>Specced · Priced</div></div>
  <div class="tile2">{person('Builder or Daniel', '', '#2765EA')}</div>
 </div>
 <div class="checks"><span {a('pop', cue(19, 'build fits'))}>✓ Fits the truck</span><span {a('pop', cue(19, "nothing's missing"))}>✓ Nothing missing</span></div>
</section>''')

# ── 20 Accept, then Daniel reviews ────────────────────────────
t_acc, t_land, t_rev = cue(20, 'clicks Accept'), cue(20, "lands on Daniel"), cue(20, 'reviews it')
accX, accY = .5, .86
sc.append(f'''<section class="sc light" data-s="{S(20)},{E(20)}">
 {flow(['done', 'done', 'done', 'done', t_acc + .4, t_rev])}
 {chip(f'7 · Customer accepts &nbsp;·&nbsp; 8 · Daniel reviews {LIVE}', S(20, .5), 'low', 140)}
 <div class="custest" {a('inout', S(20, .7), cue(20, 'No email chain') - .6)}><div class="eh">Your estimate <small>Example build</small></div><div class="etr">{TRUCK}</div>{lines}<div class="ln tot"><span>Estimate total</span><b>{money(SUB)}</b></div>
  <div class="accrow"><div class="accept" {a('press', t_acc + .3)}>Accept</div><em {a('pop', t_acc + .5)}>✓ Accepted</em></div>
  {cursor([(S(20, 1.0), .8, .4), (t_acc + .2, accX - .05, accY), (t_land, accX - .05, accY)])}</div>
 <div class="dscreen" {a('slide', t_land + .2)}><div class="dsh">{person('', color='#018DC9', cls='mini')}<b>Daniel's screen</b></div>
  <div class="oppbig2"><div class="oh"><b>Sample Customer</b><span>{TRUCK} · Estimate accepted</span></div><div class="scroller" {a('scroll', cue(20, 'opens one card'), 3.0)}>{lines}<div class="ln tot"><span>Estimate total</span><b>{money(SUB)}</b></div></div></div>
  <div class="bigcheck" {a('stamp', t_rev)}>✓</div></div>
 <div class="nochain2" {a('inout', cue(20, 'No email chain'), t_rev - .2)}><s>Re: Re: Re: Wish list…</s><b>No email chain to rebuild</b></div>
 <div class="caption dark" {a('rise', t_rev)}>Daniel reviews and approves before anything is invoiced.</div>
</section>''')

# ── 21 Invoice and deposit ────────────────────────────────────
t_inv = cue(21, 'Shawn sends')
sc.append(f'''<section class="sc light" data-s="{S(21)},{E(21)}">
 {flow(['done'] * 6 + [t_inv, cue(21, 'client pays')])}
 {chip(f'9 · Shawn sends the invoice {LIVE}', S(21, .5), 'low', 140)}
 <div class="invrow">
  <div class="shawn" {a('pop', S(21, .7))}>{person('Shawn', 'Invoicing', '#2765EA')}</div>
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
t_qb, t_twice, t_p1, t_ryan = cue(23, 'Only paid'), cue(23, 'never enters'), cue(23, 'from Phase One'), cue(23, 'Ryan')
sc.append(f'''<section class="sc light" data-s="{S(23)},{E(23)}">
 {chip('10 · Books and parts take care of themselves', S(23, .5))}
 <div class="qrow r1">
  <div class="qinv paid" {a('pop', S(23, .7))}>{I_DOC}<b>Invoice</b><span class="pd">Paid</span></div>
  <svg class="qline" viewBox="0 0 500 40"><path {a('draw', t_qb + .3)} pathLength="1" d="M0 20H500" stroke="#018DC9" stroke-width="6" fill="none"/></svg>
  {mover([(t_qb + .3, .0, .1), (t_qb + 1.4, .80, .1)], I_DOC, 'docfly2')}
  <div class="qb" {a('pop', t_qb + 1.2)}><b>QuickBooks</b><span>Only paid invoices sync</span></div>
  <div class="twice" {a('pop', t_twice)}><s>Entered twice</s><b>Entered once</b></div>
  <div class="qinv unpaid" {a('pop', t_qb + .4)}>{I_DOC}<b>Invoice</b><span class="up">Not paid · waits here</span></div>
  <div class="qtag" {a('rise', t_qb)}>When live</div>
 </div>
 <div class="qrow r2">
  <div class="qinv dep" {a('pop', t_p1 - .2)}><b>Deposit paid</b></div>
  <svg class="qline g" viewBox="0 0 300 40"><path {a('draw', t_p1 + .2)} pathLength="1" d="M0 20H300" stroke="#1F8A4C" stroke-width="6" fill="none"/></svg>
  <div class="inv" {a('pop', t_p1 + .9)}><b>Inventory system</b><span class="livetag">Phase One · Live</span></div>
  <svg class="qline g g2" viewBox="0 0 300 40"><path {a('draw', t_ryan - .6)} pathLength="1" d="M0 20H300" stroke="#1F8A4C" stroke-width="6" fill="none"/></svg>
  <div class="ryan" {a('pop', t_ryan - .1)}>{person('Ryan', 'Purchasing', '#1F8A4C')}</div>
  <div class="po" {a('slide', cue(23, 'order parts'))}><b>Purchase order</b><span>Parts ordered ✓</span></div>
 </div>
</section>''')

# ── 24 Leads that don't come from the website ─────────────────
sc.append(f'''<section class="sc light" data-s="{S(24)},{E(24)}">
 {chip("Leads that don't come from the website", S(24, .5))}
 {shotbrowser(shots([('truck_b', S(24)), ('sum_a', cue(24, 'builds the truck'))]), 'side')}
 <div class="oncall" {a('pop', cue(24, 'on the call'))}><i>☎</i> Daniel, on the call</div>
 <div class="dcol">
  <div class="dcard yes" {a('slide', cue(24, 'clearly accept'))}><span>Customer</span><b>“That price works. Let's do it.”</b></div>
  <div class="dcard acc" {a('slide', cue(24, 'accepts the estimate'))}><span>Daniel</span><div class="accbtn" {a('press', cue(24, 'himself'))}>Accept estimate</div><em {a('fade', cue(24, 'himself', lead=-.4))}>✓ Accepted by Daniel</em></div>
  <div class="dcard sean" {a('slide', cue(24, 'Shawn gets'))}><span>Notice to Shawn</span><b>Work up the invoice</b>
   <div class="ir" {a('rise', cue(24, 'Taxes'))}>Taxes</div><div class="ir" {a('rise', cue(24, 'shipping'))}>Shipping</div><div class="ir" {a('rise', cue(24, 'deposit'))}>Deposit for this build</div></div>
  <div class="tags"><span class="man" {a('pop', cue(24, 'For now'))}>Manual today</span><span class="auto" {a('pop', cue(24, 'next phase'))}>Automatic next phase</span></div>
 </div>
</section>''')

# ── 25 Parts only ─────────────────────────────────────────────
sc.append(f'''<section class="sc light" data-s="{S(25)},{E(25)}">
 {chip('Parts only', S(25, .5))}
 {shotbrowser(shots([('shop_c', S(25)), ('shop_d', cue(25, 'shopping cart'))]) + ring(BOX['shop_c']['add'], cue(25, 'just wants parts'), cue(25, 'shopping cart')) + ring({'x': .806, 'y': .015, 'w': .042, 'h': .075}, cue(25, 'shopping cart'), E(25) + 5)
   + cursor([(S(25, .6), .7, .5), (cue(25, 'just wants parts') + .4, *mid(BOX['shop_c']['add'])), (cue(25, 'shopping cart'), *mid(BOX['shop_c']['add']))]), 'wide2', 'dbldesign.com/shop', None)}
 <div class="fork2 f3" {a('rise', cue(25, 'nothing changes'))}><div class="fh">Parts only?</div><div class="fb">Nothing changes. Straight to the cart.</div><div class="fs" {a('rise', cue(25, 'full builds'))}>The estimate path is for full builds.</div></div>
</section>''')

