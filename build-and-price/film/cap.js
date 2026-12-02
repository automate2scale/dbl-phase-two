// Drives the local copy of the DBL prototype ("The new site") and saves real screens for the film.
// Hides the prototype's audit switcher and sample banner (capture only; the artifact itself is untouched).
const {chromium}=require('playwright');const fs=require('fs');
const W=1296,H=627,DSF=1.25,boxes={};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:W,height:H},deviceScaleFactor:DSF});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(800);
await p.click('button[data-go="home"]');await p.waitForTimeout(500);
await p.evaluate(()=>{const sw=document.querySelector('button[data-go="audit"]');let top=sw.closest('header,div');while(top.parentElement&&top.parentElement!==document.body&&top.parentElement.offsetHeight<90)top=top.parentElement;top.style.display='none';
 for(const e of document.querySelectorAll('body *')){if(e.children.length<3&&/^Prototype in the DBL Design brand/.test(e.textContent.trim())){let x=e;while(x.parentElement&&x.parentElement.offsetHeight<60&&x.parentElement!==document.body)x=x.parentElement;x.style.display='none';break}}
 document.documentElement.style.scrollBehavior='auto';const st=document.createElement('style');st.textContent='*{transition:none!important;animation:none!important;scroll-behavior:auto!important}';document.head.append(st)});
await p.waitForTimeout(300);
const box=async(sel)=>{const l=typeof sel==='string'?p.locator(sel).first():sel;const r=await l.boundingBox();return r&&{x:r.x/W,y:r.y/H,w:r.width/W,h:r.height/H}};
const shot=async(name,targets={})=>{await p.waitForTimeout(450);await p.screenshot({path:`cap/${name}.png`});boxes[name]={};for(const [k,s] of Object.entries(targets))boxes[name][k]=await box(s);console.log('shot',name,JSON.stringify(boxes[name]))};
const vis=(sel,txt)=>p.locator(sel+':visible',txt?{hasText:txt}:{}).first();
const tot=async()=>p.evaluate(()=>{const t=[...document.querySelectorAll('*')].find(e=>e.children.length===0&&e.textContent.trim()==='Estimated total');return t&&t.parentElement.textContent.replace(/\s+/g,' ')});
// 1 homepage
await shot('home',{nav:vis('nav button[data-go="build"], header button[data-go="build"]','Build & Price'),start:vis('.btn.btn-cta.btn-sm[data-go="build"]')});
// 2 your truck
await vis('.btn.btn-cta.btn-sm[data-go="build"]').click();await p.waitForTimeout(600);
await shot('truck_a',{make:vis('[data-act="make"]','Ford'),model:vis('[data-act="model"]','F-550')});
const yr=vis('[data-act="year"]');await yr.scrollIntoViewIfNeeded();
await p.evaluate(()=>window.scrollBy(0,140));
try{await yr.selectOption('2023')}catch(e){console.log('year not select',e.message.slice(0,80))}
await p.waitForTimeout(300);
await shot('truck_b',{year:vis('[data-act="year"]'),body:vis('[data-act="body"]'),drive:vis('[data-act="drive"]')});
console.log(await tot());
await p.evaluate(()=>window.scrollTo(0,0));
await vis('[data-act="next"]').click();await p.waitForTimeout(600);
// 3 build path
await shot('path_a',{});
await vis('[data-act="path"][data-v="ss"]').click();await p.waitForTimeout(500);
await shot('path_b',{ss:vis('[data-act="path"][data-v="ss"]')});console.log(await tot());
await p.evaluate(()=>window.scrollTo(0,0));
await vis('[data-act="next"]').click();await p.waitForTimeout(600);
// 4 wheels & tires
await shot('wt_a',{});
await vis('[data-act="qty"][data-v="5"]').click().catch(e=>console.log('qty',e.message.slice(0,60)));
const wh=vis('[data-act="wheel"]','2-piece Ford/Dodge, matte black');await wh.scrollIntoViewIfNeeded();await wh.click();await p.evaluate(()=>window.scrollBy(0,-120));
await shot('wt_b',{pick:wh});console.log(await tot());
const ti=vis('[data-act="tire"]','365/80R20');await ti.scrollIntoViewIfNeeded();await ti.click();await p.evaluate(()=>window.scrollBy(0,-120));
await shot('wt_c',{pick:ti});console.log(await tot());
await p.evaluate(()=>window.scrollTo(0,0));
await vis('[data-act="next"]').click();await p.waitForTimeout(600);
// 5 fenders & lift
const fe=vis('[data-act="fender"]','Gen 1 (2023+)');await fe.scrollIntoViewIfNeeded();await fe.click();await p.evaluate(()=>window.scrollBy(0,-120));
await shot('fl_a',{pick:fe});console.log(await tot());
const lf=vis('[data-act="lf"]');await lf.scrollIntoViewIfNeeded();const lfOn=await lf.evaluate(e=>e.getAttribute('aria-pressed')||e.className);console.log('lf',lfOn);await p.evaluate(()=>window.scrollBy(0,-120));
await shot('fl_b',{pick:lf});console.log(await tot());
await p.evaluate(()=>window.scrollTo(0,0));
await vis('[data-act="next"]').click();await p.waitForTimeout(600);
// 6 suspension & drivetrain
const fx=vis('[data-act="fox"]','Fox 2.5 external reservoir');await fx.scrollIntoViewIfNeeded();await fx.click();await p.evaluate(()=>window.scrollBy(0,-120));
await shot('sd_a',{pick:fx});console.log(await tot());
const br=vis('[data-act="multi"]','Dana 60, 6.17 ratio');await br.scrollIntoViewIfNeeded();await br.click();await p.evaluate(()=>window.scrollBy(0,-160));
await shot('sd_b',{pick:br});console.log(await tot());
const bk=vis('[data-act="multi"]','Severe-duty brake kit');await bk.scrollIntoViewIfNeeded();await p.evaluate(()=>window.scrollBy(0,-160));
await shot('sd_c',{pick:bk});
await p.evaluate(()=>window.scrollTo(0,0));
await vis('[data-act="next"]').click();await p.waitForTimeout(600);
// 7 accessories
const bu=vis('[data-act="multi"]','A2 Series Base front bumper');await bu.scrollIntoViewIfNeeded();await bu.click();await p.evaluate(()=>window.scrollBy(0,-120));
await shot('ac_a',{pick:bu});console.log(await tot());
await p.evaluate(()=>window.scrollTo(0,0));
await vis('[data-act="next"]').click();await p.waitForTimeout(600);
// 8 summary
await shot('sum_a',{});
await p.evaluate(()=>window.scrollBy(0,420));await shot('sum_b',{});
await p.evaluate(()=>window.scrollTo(0,0));
// 9 estimate drawer
await vis('[data-act="reserve"]').click();await p.waitForTimeout(900);
await shot('review_a',{});
const rv=await p.$$eval('h1,h2,h3,button,a,label,p',els=>els.filter(e=>e.offsetParent).map(e=>e.tagName+': '+e.textContent.trim().replace(/\s+/g,' ').slice(0,90)));console.log(rv.slice(0,60).join('\n'));
await p.evaluate(()=>window.scrollBy(0,500));await shot('review_b',{});
await p.evaluate(()=>window.scrollBy(0,500));await shot('review_c',{});
// shop parts + cart
await p.evaluate(()=>window.scrollTo(0,0));
await p.keyboard.press('Escape');await p.locator('button:visible',{hasText:'Cancel'}).first().click().catch(()=>{});await p.evaluate(()=>document.querySelector('button[data-go="shop"]').click());await p.waitForTimeout(900);
await shot('shop_a',{});
const sh=await p.$$eval('[data-act]',els=>els.filter(e=>e.offsetParent).map(e=>e.getAttribute('data-act')+'|'+e.textContent.trim().replace(/\s+/g,' ').slice(0,50)).filter(s=>!/^(step|color|shopcat-go|make|model|close)\|/.test(s)));console.log(sh.slice(0,40).join('\n'));
await p.evaluate(()=>window.scrollBy(0,380));await shot('shop_b',{});
const add=p.locator('[data-act="addone"]:visible').nth(1);
await add.scrollIntoViewIfNeeded();await p.evaluate(()=>window.scrollBy(0,-200));await shot('shop_c',{add:add});
await add.click();await p.waitForTimeout(900);await shot('shop_d',{});
await p.locator('.cartbtn').first().click();await p.waitForTimeout(800);await shot('drawer2',{});const co=vis('[data-act="checkout"]');console.log('checkout',await co.textContent());await shot('shop_d2',{co:co});
await co.click();await p.waitForTimeout(900);await shot('rv_a',{});
const t2=await p.$$eval('h1,h2,h3,button,a,li,p',els=>els.filter(e=>e.offsetParent).map(e=>e.tagName+': '+e.textContent.trim().replace(/\s+/g,' ').slice(0,90)));console.log(t2.slice(9,50).join('\n'));
await p.evaluate(()=>window.scrollBy(0,300));await shot('rv_b',{});
fs.writeFileSync('cap/boxes.json',JSON.stringify(boxes,null,1));
fs.writeFileSync('cap/boxes.json',JSON.stringify(boxes,null,1));
const dr=await p.$$eval('[data-act]',els=>els.filter(e=>e.offsetParent).map(e=>e.getAttribute('data-act')+'|'+e.textContent.trim().replace(/\s+/g,' ').slice(0,50)).filter(s=>!/^(step|color|shopcat-go|make|model)\|/.test(s)));console.log(dr.join('\n'));
await b.close();})();
