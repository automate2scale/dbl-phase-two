"""Builds the email-safe Phase II proposal (inline styles, tables only) plus a plain-text version.
Usage: python3 build.py [cid]   -> proposal.html (logo src = a2s-logo.png, or cid:att0 when 'cid' is passed) and proposal.txt"""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
LOGO = 'cid:att0' if 'cid' in sys.argv else 'a2s-logo.png'

SERIF = "font-family:Georgia,'Times New Roman',serif"
SANS = "font-family:Arial,Helvetica,sans-serif"
INK, INK2, INK3, BLUE, NAVY, GREEN, PANEL, RULE = '#131C24', '#3E4C57', '#6C7C88', '#005B8E', '#003D70', '#388E00', '#EBEFF3', '#D7DEE4'

def p(t, size=15, color=INK2, extra=''):
    return f'<p style="margin:0 0 12px 0;{SERIF};font-size:{size}px;line-height:1.55;color:{color};{extra}">{t}</p>'

def bar(t):
    return (f'<tr><td bgcolor="{NAVY}" style="background-color:{NAVY};padding:10px 24px;{SANS};font-size:13px;font-weight:bold;'
            f'letter-spacing:1px;text-transform:uppercase;color:#FFFFFF">{t}</td></tr>')

def block(inner, pad='20px 24px 8px 24px', bg='#FFFFFF'):
    return f'<tr><td bgcolor="{bg}" style="background-color:{bg};padding:{pad}">{inner}</td></tr>'

def h3(t):
    return f'<p style="margin:6px 0 8px 0;{SANS};font-size:16px;font-weight:bold;color:{BLUE}">{t}</p>'

def ul(items):
    lis = ''.join(f'<li style="margin:0 0 6px 0">{i}</li>' for i in items)
    return f'<ul style="margin:0 0 12px 0;padding-left:20px;{SERIF};font-size:15px;line-height:1.5;color:{INK2}">{lis}</ul>'

def quote(t, who):
    return (f'<table width="100%" cellpadding="0" cellspacing="0" style="margin:4px 0 14px 0"><tr>'
            f'<td style="border-left:4px solid {GREEN};padding:8px 14px;{SERIF};font-size:15px;font-style:italic;line-height:1.5;color:{INK}">'
            f'&ldquo;{t}&rdquo;<br><span style="{SANS};font-size:12px;font-style:normal;color:{INK3}">{who}</span></td></tr></table>')

def table(head, rows, widths=None):
    th = ''.join(f'<td bgcolor="{PANEL}" style="background-color:{PANEL};padding:8px 10px;{SANS};font-size:12px;font-weight:bold;color:{NAVY};border-bottom:2px solid {RULE}"'
                 + (f' width="{widths[i]}"' if widths else '') + f'>{h}</td>' for i, h in enumerate(head))
    tr = ''
    for r in rows:
        tr += '<tr>' + ''.join(f'<td style="padding:8px 10px;{SANS};font-size:13px;line-height:1.45;color:{INK2};border-bottom:1px solid {RULE};vertical-align:top">{c}</td>' for c in r) + '</tr>'
    hd = f'<tr>{th}</tr>' if any(head) else ''
    return f'<table width="100%" cellpadding="0" cellspacing="0" style="border-collapse:collapse;margin:0 0 14px 0;border-top:1px solid {RULE}">{hd}{tr}</table>'

def option(name, price, terms, tag, body, rec=False):
    border = f'3px solid {GREEN}' if rec else f'1px solid {RULE}'
    badge = (f'<span style="display:inline-block;background-color:{GREEN};color:#FFFFFF;{SANS};font-size:11px;font-weight:bold;'
             f'padding:3px 8px;letter-spacing:1px">RECOMMENDED</span><br>') if rec else ''
    return (f'<table width="100%" cellpadding="0" cellspacing="0" style="margin:0 0 14px 0;border:{border}"><tr><td bgcolor="#FFFFFF" style="background-color:#FFFFFF;padding:14px 16px">'
            f'{badge}<p style="margin:6px 0 2px 0;{SANS};font-size:17px;font-weight:bold;color:{INK}">{name}</p>'
            f'<p style="margin:0 0 4px 0;{SANS};font-size:22px;font-weight:bold;color:{BLUE}">{price}</p>'
            f'<p style="margin:0 0 10px 0;{SANS};font-size:12px;color:{INK3}">{terms}</p>'
            f'<p style="margin:0 0 8px 0;{SERIF};font-size:15px;font-style:italic;color:{INK}">{tag}</p>{ul(body)}</td></tr></table>')

S = []
# header
S.append(f'<tr><td bgcolor="#FFFFFF" style="background-color:#FFFFFF;padding:24px 24px 10px 24px"><img src="{LOGO}" width="220" alt="Automate 2 Scale" style="display:block;width:220px;height:auto;border:0"></td></tr>')
S.append(f'<tr><td bgcolor="{NAVY}" style="background-color:{NAVY};padding:26px 24px">'
         f'<p style="margin:0 0 6px 0;{SANS};font-size:12px;letter-spacing:2px;text-transform:uppercase;color:#9CC3E0">Proposal for DBL Design</p>'
         f'<p style="margin:0 0 8px 0;{SANS};font-size:28px;font-weight:bold;line-height:1.2;color:#FFFFFF">Phase II: Price First, Run It in HighLevel</p>'
         f'<p style="margin:0;{SERIF};font-size:16px;line-height:1.5;color:#DCE8F2">Live in 30 days. Owned by Noah in 60.</p></td></tr>')

# letter
S.append(block(
    p('Daniel and Kelli,') +
    p('Kelli said it plainly: <i>&ldquo;Phase II is essential.&rdquo;</i> Daniel, you set the bar for how we get there: '
      '<i>&ldquo;not simply to increase revenue but to build a more efficient, profitable, and scalable business.&rdquo;</i> '
      'This proposal is built to that standard.') +
    p('You asked for the scope and cost of Phase II, the timeline, the deliverables you can measure, and the return. '
      'That is what follows. Two things make it different from a normal website project. It goes live in 30 days, not next quarter. '
      'And by day 60, Noah owns it. He runs it, trains the team on it and keeps it running without me in the middle.') +
    p('I know you are not making commitments until your 2027 review is done. This is written so it can sit inside that review: '
      'a fixed scope, a fixed price, and a start date you choose.') +
    p('Mark')))

# exec summary
S.append(bar('Executive summary'))
S.append(block(table(['', ''], [
    ['<b>Where you are</b>', 'Demand is strong: 359 inbound calls and 723 customer emails from 197 people in November. Phase I works: the phone tree keeps about 114 calls a month off Daniel, and customers booked 30 calls on their own.'],
    ['<b>What holds growth back</b>', 'Buyers can&rsquo;t see a price or what fits their truck, so those questions land on Daniel. More than 60% of the estimates he builds never convert, and we don&rsquo;t follow up to learn why.'],
    ['<b>What&rsquo;s available</b>', 'Move fit, price and the estimate online, and run every step after it through HighLevel. Daniel talks only to buyers who have seen the price and asked to move forward.'],
    ['<b>What I&rsquo;d do</b>', 'Build Phase II in 30 days, then spend 30 days making Noah its owner and trainer.'],
    ['<b>What it costs</b>', 'Recommended: <b style="color:#005B8E">$36,500</b> fixed, paid in three milestones. Two alternatives are on the investment page.'],
], ['30%', '70%'])))

# current state
S.append(bar('Where DBL is today'))
S.append(block(
    h3('What&rsquo;s working') +
    ul(['The CRM is live, and estimates and invoices are moving into it.',
        'The phone tree routes Shipping, Truck Updates and Support calls away from Daniel.',
        'Self-booking is working, and the deposit already triggers the inventory system so Ryan can order parts.',
        'The shopping cart integration with HighLevel and QuickBooks is about 80% complete.',
        'Noah is in the Systems Manager seat and running the weekly systems meeting. Phase II has an owner waiting for it.']) +
    h3('The honest picture') +
    ul(['About half of callers are asking &ldquo;What fits my truck?&rdquo; and estimates are built live on the phone.',
        'About a quarter of customer email asks for an ETA, an update or how to pay.',
        'Nearly every sale and escalation still runs through Daniel.',
        'Your team&rsquo;s current plan starts the configurator in Q1 2027 and targets launch in Q2. That leaves buyers without prices for another four to six months.']) +
    h3('What we don&rsquo;t know yet') +
    p('We don&rsquo;t have a clean count of estimates sent per month, the average order value of a build, or why estimates go quiet. '
      'Establishing those three numbers is a week-one deliverable. Every result below is measured against them.')))

# opportunity
S.append(bar('The opportunity'))
S.append(block(table(['Today', 'Gap', 'After Phase II'], [
    ['Price and fit questions go to Daniel', 'No prices or fitment on the website', 'Buyers pick their truck, see only parts that fit, and see the price'],
    ['Estimates built live on the phone', 'No self-serve estimate', 'The estimate is created online and lands in HighLevel with every line item'],
    ['Most estimates go quiet', 'No follow-up, no reason captured', 'Every lead is captured and followed up automatically'],
    ['Accept, invoice and payment handled by hand', 'No defined hand-off', 'Accept, Daniel approves, Shawn is notified, the invoice syncs to QuickBooks'],
    ['Daniel owns the process', 'No internal owner', 'Noah owns it, trains it and reports on it'],
]) + p('<b>The cost of waiting:</b> every month without prices online is another month of &ldquo;What fits my truck?&rdquo; calls landing on Daniel, and another month of estimates nobody follows up.')))

# priority problems
S.append(bar('Priority problems, ranked'))
S.append(block(table(['#', 'Problem', 'Evidence', 'Fix first because'], [
    ['1', 'No price or fit online', 'About half of callers ask what fits; estimates built on the phone', 'Everything downstream starts here'],
    ['2', 'Estimates don&rsquo;t convert, and we don&rsquo;t know why', 'More than 60% never convert; no follow-up', 'This is where revenue is already leaking'],
    ['3', 'Status-chasing email', 'About 1 in 4 customer emails asks for an ETA, an update or how to pay', 'Automated updates cut it without hiring'],
    ['4', 'Everything routes through Daniel', 'Sales and escalations still reach him', 'It caps growth at his hours'],
    ['5', 'No single owner for the system', 'Systems work only when someone owns them weekly', 'Without an owner, Phase II decays by spring'],
], ['6%', '26%', '38%', '30%'])))

# strategy
S.append(bar('The strategy'))
S.append(block(
    p('<b>Focus:</b> the front of the customer journey, from first click to accepted estimate. That is where Daniel&rsquo;s time goes and where buyers drop out.') +
    p('<b>Leverage:</b> what you already own. HighLevel, the store (about 138 products), QuickBooks, the phone tree and Noah&rsquo;s seat. Phase II connects them instead of adding new tools.') +
    p('<b>Foundation:</b> one owner. Noah is trained to run, teach and improve the system, so it doesn&rsquo;t depend on Daniel or on me.') +
    p('<b>What I&rsquo;m deliberately leaving alone:</b> paid ads, a site redesign beyond the build flow, and automatic acceptance of offline (phone) estimates. '
      'That last one stays manual in Phase II and is the first item for the next phase.')))

# what gets built
S.append(bar('What gets built'))
S.append(block(table(['Initiative', 'What you&rsquo;ll see', 'How we&rsquo;ll know it worked'], [
    ['<b>1. Build &amp; Price configurator</b>', 'Start your build: year, make, model, cab, drive. Only parts that fit, standard or scratch builds, live prices from the store, a running total.', 'Website-originated estimate requests, tracked weekly'],
    ['<b>2. Estimate gate and HighLevel hand-off</b>', 'Request form (name, email, phone, timeframe, comments), build review call booking, webhook into the contact and opportunity, estimate emailed, Daniel notified.', '100% of web estimates in HighLevel with line items'],
    ['<b>3. Accept-to-paid automation</b>', 'Accept, Daniel approves, Shawn notified to invoice, the pipeline moves itself through six stages, invoices sync to QuickBooks.', 'Days from estimate to invoice; invoice and payment sync errors'],
    ['<b>4. AI inbox, carts and follow-up</b>', 'Price questions routed to the cart, build questions to the configurator. Public and installer carts. Every lead captured and followed up.', 'Price and fit email reaching Daniel; estimate conversion rate'],
    ['<b>5. Train the trainer: Noah</b>', 'A documented curriculum and SOP library. Noah delivers the team training himself, with me observing, then is certified as system owner.', 'Noah certified by day 60; team training delivered by Noah'],
], ['28%', '44%', '28%'])))

# roadmap
S.append(bar('Roadmap'))
S.append(block(
    p('Day 1 is the day the agreement is signed and the first payment clears. If we start the week of January 4, 2027, the site goes live by February 3 and Noah is certified by March 5.') +
    table(['When', 'What happens'], [
        ['<b>Week 1</b>', 'Baselines set (estimates per month, average order value, conversion). Final price list and fitment data approved. Cart integration finished.'],
        ['<b>Week 2</b>', 'Configurator and estimate gate built. <b>Fastest visible win:</b> prices live on the public cart by day 14.'],
        ['<b>Week 3</b>', 'Pipeline, accept-to-invoice hand-off, QuickBooks sync, AI inbox routing, installer cart, follow-up sequence.'],
        ['<b>Week 4</b>', 'Team testing on real builds, fixes, launch. <b>Live by day 30.</b>'],
        ['<b>Days 31&ndash;45</b>', 'Hands-on support for issues. Weekly tuning from real buyer data. Noah&rsquo;s train-the-trainer sessions begin.'],
        ['<b>Days 46&ndash;60</b>', 'Noah runs the team training while I observe. First 30-day results report. <b>Noah certified as owner by day 60.</b>'],
    ], ['24%', '76%']) +
    p('Most of the first 30 days is building. The clarity comes in week one, when we put real numbers on what Phase II is changing.')))

# investment
S.append(bar('Investment'))
S.append(block(
    p('These are fixed prices for a fixed scope. A build like this, done on a 30-day timeline by someone who already knows your systems, typically runs $30,000 to $45,000 at market rates. Each option differs in how much ownership transfers to your team, not just in price.') +
    option('Option A: Launch', '$26,500', 'Fixed. 50% at start, 50% at go-live.',
           'For DBL if you want it live fast and plan to own it yourselves from day one.',
           ['Everything in initiatives 1&ndash;4, live by day 30',
            'SOP library and recorded walkthroughs for each role',
            'Two hand-off sessions with Noah',
            'Bug fixes for 14 days after launch; no tuning or training program']) +
    option('Option B: Launch + Train the Trainer', '$36,500', 'Fixed. 40% at start, 30% at go-live, 30% when Noah is certified.',
           'Phase II live in 30 days, and an internal owner who can run and teach it by day 60.',
           ['Everything in Option A',
            '30 days of hands-on support and weekly tuning from real buyer data',
            'Train-the-trainer program for Noah: eight working sessions, curriculum and certification checklist',
            'Noah delivers the team training; I observe and coach',
            '30-day results report against the week-one baselines'], rec=True) +
    option('Option C: Performance-Aligned', '$24,500 + 4% of web-originated revenue', 'Cash: 40% at start, 30% at go-live, 30% at certification. Performance fee for 12 months, capped at $30,000.',
           'Same scope as Option B, with part of my fee tied to results.',
           ['Everything in Option B',
            '4% of collected revenue from orders that start on the website, traced by source in HighLevel',
            'Counts only orders above the week-one baseline; reconciled monthly from HighLevel and QuickBooks',
            'Ends at 12 months or the $30,000 cap, whichever comes first']) +
    p('<b>My recommendation is Option B.</b> Your biggest risk isn&rsquo;t building Phase II. It&rsquo;s Phase II depending on one person after it&rsquo;s built. '
      'Option B is the only one that ends with Noah owning it. It costs $10,000 more than Option A, and that buys the 30 days of tuning and training that make the system stick.') +
    p('<b>Not included:</b> HighLevel, QuickBooks and hosting subscriptions; paid advertising; filming new product videos (we script them and use what you have); cleanup of historical QuickBooks records; automatic offline-estimate acceptance (next phase); and support after day 60, which we can quote separately.') +
    p('<b>Terms:</b> pricing holds for 30 days from the date of this proposal. The timeline starts when the agreement is signed, the first payment clears and the access and data below are in place.')))

# scope & next steps
S.append(bar('Scope, measures and next steps'))
S.append(block(
    h3('What I own') +
    ul(['The build, the integrations and the launch, delivered by me and the A2S team.',
        'Weekly progress updates in the systems meeting, and the 30-day results report.',
        'The train-the-trainer program and Noah&rsquo;s certification.']) +
    h3('What I need from DBL') +
    ul(['Approved prices, fitment data and standard builds by the end of week one.',
        'Decisions within two business days. Daniel approves pricing and the customer-facing flow; Noah approves process and SOPs.',
        'About four hours a week of Noah&rsquo;s time, and one hour a week of Daniel&rsquo;s.',
        'Admin access to HighLevel, the website, the store and QuickBooks.']) +
    h3('How we&rsquo;ll measure it') +
    table(['Measure', 'Baseline', 'Direction'], [
        ['Estimate conversion rate', 'Set in week one', 'Up'],
        ['Price and fit questions reaching Daniel', 'Set in week one', 'Down'],
        ['Web-originated estimate requests', 'About zero today', 'Up'],
        ['Days from accepted estimate to invoice', 'Set in week one', 'Down'],
        ['Estimates and invoices created in HighLevel', 'Set in week one', '100%'],
    ], ['48%', '30%', '22%']) +
    p('<b>What I don&rsquo;t control:</b> demand, pricing decisions, how fast the team answers buyers, and fulfilment. I&rsquo;m not guaranteeing a revenue number. '
      'I&rsquo;m committing to the build, the timeline, the training and an honest report against the baselines.') +
    p('<b>Ownership:</b> DBL owns the website content, workflows, data and SOPs we build. A2S keeps its general methods and templates.') +
    h3('Your 2027 questions') +
    p('Daniel, you also asked about department profitability, my role in 2027, and a long-term, profit-based arrangement. Those deserve their own document, so I&rsquo;ll send them separately before our dinner in the new year. This proposal covers Phase II only.') +
    h3('Next step') +
    p('Choose an option and a start date that fit your 2027 review. If January 4 works, the agreement needs to be signed by December 31 so we can finish week one&rsquo;s data work on time.')))

S.append(f'<tr><td bgcolor="{PANEL}" style="background-color:{PANEL};padding:14px 24px;{SANS};font-size:12px;color:{INK3}">Automate 2 Scale &middot; mark@automate2scale.io &middot; automate2scale.io</td></tr>')

html = (f'<table width="100%" cellpadding="0" cellspacing="0" bgcolor="#F3F5F7" style="background-color:#F3F5F7"><tr><td align="center" style="padding:20px 0">'
        f'<table width="640" cellpadding="0" cellspacing="0" style="width:640px;background-color:#FFFFFF;border:1px solid {RULE}">{"".join(S)}</table></td></tr></table>')
(HERE / 'proposal.html').write_text(html)

txt = """PHASE II PROPOSAL FOR DBL DESIGN
Price First, Run It in HighLevel. Live in 30 days. Owned by Noah in 60.

EXECUTIVE SUMMARY
- Where you are: 359 inbound calls and 723 customer emails in November. Phase I keeps about 114 calls a month off Daniel.
- What holds growth back: no price or fit online, so those questions land on Daniel. More than 60% of estimates never convert.
- What I'd do: build Phase II in 30 days, then make Noah its owner and trainer by day 60.
- Recommended investment: $36,500 fixed (Option B).

WHAT GETS BUILT
1. Build & Price configurator (truck first, only parts that fit, live store prices)
2. Estimate gate and HighLevel hand-off (form, review call, webhook, estimate emailed, Daniel notified)
3. Accept-to-paid automation (Daniel approves, Shawn invoices, pipeline moves itself, QuickBooks sync)
4. AI inbox, public and installer carts, lead follow-up
5. Train the trainer: Noah certified as system owner

ROADMAP
Week 1 baselines and data. Week 2 configurator; prices live on the cart by day 14. Week 3 automations. Week 4 testing and launch: live by day 30.
Days 31-60: support, tuning, Noah's train-the-trainer program; Noah certified by day 60.

INVESTMENT
Option A, Launch: $26,500 (50% at start, 50% at go-live)
Option B, Launch + Train the Trainer (recommended): $36,500 (40% at start / 30% at go-live / 30% at certification)
Option C, Performance-Aligned: $24,500 cash + 4% of web-originated revenue above baseline for 12 months, capped at $30,000

NEXT STEP
Choose an option and a start date. For a January 4 start, sign by December 31.

Mark Cupp, Automate 2 Scale
"""
(HERE / 'proposal.txt').write_text(txt)
print(len(html))
