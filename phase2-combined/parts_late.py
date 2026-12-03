
# ── 26 The payoff: the rest fall ──
t_free = cue(26, 'That frees him'); t_goal = cue(26, 'growth goals')
bars = [18, 27, 38, 52, 70, 100]
sc.append(f'''<section class="sc navy" data-s="{S(26)},{E(26)}">
 <div class="domw" {a('out', t_free - .4)}>{dom('chain', S(26), t_free + .2)}</div>
 {partlbl(26, *PARTS_AT[26])}
 <div class="grpB" {a('rise', t_free - .2)}>
  <div class="eyebrow top">What changes for Daniel</div>
  <div class="dfocus">{photo('daniel', 'dbig')}<div class="folder" {a('pop', cue(26, 'enterprise'))}><b>Enterprise deals</b><span>Daniel's focus</span></div></div>
  <div class="counter c2"><span>Inbox</span><b {a('num', t_free + .3, f"{t_free + 2.0}:47:4")}>47</b></div>
  <div class="pay p3" {a('pop', cue(26, 'takes work off'))}><b>Less work everywhere</b><span>Off Daniel, and off the whole company</span></div>
  <div class="chart"><div class="bars">{''.join(f'<i style="height:{h}%" {a("growy", t_free + .6 + k * .35 if k < 5 else t_goal - .3)}></i>' for k, h in enumerate(bars))}</div>
   <div class="goal" {a('pop', t_goal)}>Growth goals</div><div class="cl">Reached much faster</div></div>
 </div>
</section>''')

# ── 27 One Daniel + end card ──
t_one, t_auto = cue(27, 'one Daniel'), cue(27, 'automations can handle')
t_imp2, t_asset, t_iow = cue(27, 'improve every aspect'), cue(27, 'most valuable asset'), cue(27, 'In other words')
t_end = round(E(27) - 5.2, 3)
autos = [('Price questions', 'The website'), ('Estimates', 'HighLevel, automatically'), ('Invoices', 'Shawn + QuickBooks'), ('Follow-up', 'Automated sequences')]
sc.append(f'''<section class="sc navy" data-s="{S(27)},{E(27)}">
 <div class="grpA" {a('inout', S(27, .3), t_iow - .3)}>
  <div class="eyebrow top">The primary constraint</div>
  <div class="oned">{photo('daniel', 'dbig')}<div class="asset" {a('stamp', t_asset)}>Most valuable asset</div></div>
  <div class="onehd" {a('rise', t_one)}>We only have one Daniel.</div>
  <div class="autos">{''.join(f'<div class="au" {a("slide", t_auto + k * .35)}><b>{x}</b><i>→</i><span>{y}</span></div>' for k, (x, y) in enumerate(autos))}</div>
  <div class="caption2" {a('rise', t_imp2)}>Automations improve every step of the client journey.</div>
 </div>
 <div class="domw2" {a('fade', t_iow - .3)}>{dom('end-card', t_iow - .3, t_end)}</div>
 <div class="endcard" {a('fade', t_end)}>
  <div class="logobox" {a('lion', t_end + .4)}><img src="{LOGO}"></div>
  <div class="hd ph2" {a('rise', t_end + 1.0)}>DBL Design · Phase II</div>
  <div class="pw" {a('rise', t_end + 1.6)}>Powered by Automate2Scale</div>
 </div>
</section>''')
