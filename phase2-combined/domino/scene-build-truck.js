const { seg, eo, eio, eob, lerp, TextFx } = kit;
const BT_TRUCKS = ['Ford F-550', 'Chevy 5500', 'Ram 5500'];
const BT_PARTS = ['Super single wheels', 'Tires', 'Gears', 'Lift kit', 'Fender flares', 'Brakes'];
kit.scene('build-truck', {
  init(kit) {
    const opt = BT_TRUCKS.map((n, i) => '<div class="bt-o bt-o' + i + '" style="padding:12px 20px;border-radius:12px;font-size:30px;border:2px solid color-mix(in srgb, var(--accent) 40%, transparent)">' + n + '</div>').join('');
    const parts = BT_PARTS.map((n, i) => '<div class="bt-p bt-p' + i + '" style="display:flex;align-items:center;gap:16px;font-size:30px;height:54px"><span class="bt-c" style="width:34px;height:34px;border-radius:8px;border:3px solid var(--glow);display:inline-flex;align-items:center;justify-content:center"><svg width="24" height="24" viewBox="0 0 24 24"><path d="M4 12 l5 5 l11 -12" style="fill:none;stroke:var(--second);stroke-width:4;stroke-linecap:round"/></svg></span>' + n + '</div>').join('');
    kit.stage.append(kit.h('<div class="ground"><div class="air"></div><svg class="art" viewBox="0 0 1920 1080">' + W.shop(kit, 81, 1010) + '</svg>' +
      '<div class="bt-cam" style="position:absolute;inset:0"><div class="card" style="left:90px;top:200px;width:1740px;height:800px"></div>' +
      '<div style="position:absolute;left:130px;top:230px;font-size:28px;font-weight:700;letter-spacing:.14em;color:var(--glow)">BUILD MY TRUCK</div>' +
      '<svg class="art" viewBox="0 0 1920 1080"><ellipse class="bt-pool" cx="600" cy="832" rx="440" ry="50" style="fill:color-mix(in srgb, var(--glow) 30%, transparent)"/><g class="bt-truck" transform="translate(600 830) scale(.78)">' + W.truck('bt-t') + '</g></svg>' +
      '<div class="tag bt-fit" style="left:150px;top:300px;background:var(--main);border-color:var(--main)">✓ Only parts that fit a Ford F-550</div>' +
      '<div style="position:absolute;left:1150px;top:240px;width:620px;display:flex;flex-direction:column;gap:14px"><p style="margin:0;font-size:26px;color:var(--accent);font-weight:700">1. YOUR TRUCK</p><div style="display:flex;flex-wrap:wrap;gap:10px">' + opt + '</div>' +
      '<p style="margin:16px 0 0;font-size:26px;color:var(--accent);font-weight:700">2. PARTS THAT FIT</p>' + parts + '</div>' +
      '<div style="position:absolute;left:1150px;top:850px;width:620px;display:flex;justify-content:space-between;align-items:flex-end"><div><p style="margin:0;font-size:26px;color:var(--accent)">Running total · example build</p><p class="bt-total" style="margin:0;font-size:84px;font-weight:900;font-variant-numeric:tabular-nums;line-height:1">$18,400</p></div></div></div>' +
      '<div class="edge"></div>' +
      '<div class="words" style="left:110px;top:52px;width:1700px"><h2 class="line bt-a" style="font-size:64px">Pick your truck. See only the parts that fit.</h2></div>' +
      '<div class="words" style="left:110px;top:52px;width:1700px"><h2 class="line bt-b" style="font-size:64px">Build from a package or from scratch. Watch the price.</h2></div></div>'));
    const q = (s) => kit.stage.querySelector(s);
    this.cam = new kit.Camera(q('.bt-cam'));
    this.cam.set([{ t: 0, cx: 960, cy: 600, z: 1.0 }, { t: 16, cx: 980, cy: 610, z: 1.04, ease: eio }]);
    Object.assign(this, { opts: BT_TRUCKS.map((_, i) => q('.bt-o' + i)), parts: BT_PARTS.map((_, i) => q('.bt-p' + i)), truck: q('.bt-truck'), fit: q('.bt-fit'), total: q('.bt-total'),
      fw: q('.bt-t-fwi'), rw: q('.bt-t-rwi'), flR: q('.bt-t-flareR'), flF: q('.bt-t-flareF'), a: q('.bt-a'), b: q('.bt-b'), pool: q('.bt-pool') });
  },
  render(t) {
    this.cam.apply(t);
    const pick = seg(t, 2.2, 2.6);
    this.opts.forEach((el, i) => { const on = i === 0 && pick > 0; el.style.background = on ? 'var(--main)' : 'transparent'; el.style.opacity = i === 0 ? 1 : lerp(1, 0.35, pick); el.style.transform = on ? 'scale(' + (1 + 0.08 * Math.sin(Math.PI * pick)) + ')' : 'none'; });
    this.fit.style.opacity = eo(seg(t, 2.8, 3.3));
    const steps = BT_PARTS.map((_, i) => 6.4 + i * 1.05);
    this.parts.forEach((el, i) => { const p = seg(t, steps[i], steps[i] + 0.35); el.style.opacity = lerp(0.4, 1, eo(seg(t, 3.2, 3.8))) ; el.querySelector('.bt-c').style.background = p > 0 ? 'var(--main)' : 'transparent'; el.querySelector('svg').style.opacity = p; el.style.transform = 'translateX(' + (12 * Math.sin(Math.PI * p)) + 'px)'; });
    const done = steps.filter(s => t > s).length;
    this.total.style.opacity = done ? 1 : 0.35;
    kit.count(this.total, t, 6.4, 12.6, { from: 0 });
    const lift = eob(seg(t, steps[3], steps[3] + 0.6), 1.6) * 28;
    const spin = t * 40 * (done ? 1 : 0);
    this.truck.setAttribute('transform', 'translate(600 ' + (830 - lift).toFixed(1) + ') scale(.78)');
    this.fw.setAttribute('transform', 'rotate(' + spin.toFixed(1) + ')'); this.rw.setAttribute('transform', 'rotate(' + spin.toFixed(1) + ')');
    const fl = t > steps[4] ? 'var(--main)' : 'var(--night)';
    this.flR.style.fill = fl; this.flF.style.fill = fl;
    this.pool.style.opacity = 0.6 + 0.4 * (done / 6);
    this.a.parentElement.style.opacity = 1 - eo(seg(t, 5.6, 6.0));
    TextFx.fadeFromRight(this.a, t, -0.4);
    this.b.parentElement.style.opacity = t < 5.9 ? 0 : 1;
    TextFx.fadeFromRight(this.b, t, 6.0);
  },
});
