const { seg, eo, eio, eob, lerp, TextFx } = kit;
const ES_CHIPS = ['Fit', 'Cost', 'Timeline', 'Availability'];
kit.scene('estimate', {
  init(kit) {
    kit.stage.append(kit.h('<div class="ground"><div class="air"></div><div class="es-cam" style="position:absolute;inset:0">' +
      '<svg class="art" viewBox="0 0 1920 1080">' + W.shop(kit, 91, 800) +
      '<ellipse cx="1220" cy="804" rx="600" ry="70" style="fill:color-mix(in srgb, var(--glow) 34%, transparent)"/>' +
      '<g class="es-truck" transform="translate(1220 800) scale(1.05)">' + W.truck('es-t', 'var(--main)') + '</g></svg>' +
      '<div class="tag es-label" style="left:820px;top:200px;font-size:34px">Your build · Ford F-550 · example subtotal <b>$18,400</b></div>' +
      '<div class="es-btns" style="position:absolute;left:760px;top:880px;display:flex;gap:28px"><span class="pill ghost es-b1" style="font-size:36px;padding:20px 38px">Request My Estimate</span><span class="pill es-b2" style="font-size:36px;padding:20px 38px">Confirm My Build with Daniel</span></div>' +
      '<div class="es-chips" style="position:absolute;left:760px;top:990px;display:flex;gap:18px">' + ES_CHIPS.map(c => '<span class="tag es-c" style="position:static">' + c + '</span>').join('') + '</div>' +
      '<div class="es-cursor" style="position:absolute;left:0;top:0"><svg width="44" height="44" viewBox="0 0 34 34"><path d="M4 2 L4 28 L11 21 L16 32 L21 30 L16 19 L26 19 Z" style="fill:var(--second);stroke:var(--night);stroke-width:2"/></svg></div></div>' +
      '<div class="edge"></div><div class="calm" style="width:42%;height:100%"></div>' +
      '<div class="words" style="left:110px;top:200px;width:620px"><h2 class="line es-a" style="font-size:76px">Built and priced before they ever call.</h2><p class="sub es-s">Then one step: request an estimate and confirm the build with Daniel.</p></div></div>'));
    const q = (s) => kit.stage.querySelector(s);
    this.cam = new kit.Camera(q('.es-cam'));
    this.cam.set([{ t: 0, cx: 1100, cy: 560, z: 1.0 }, { t: 7, cx: 1120, cy: 640, z: 1.03, ease: eio }, { t: 12, cx: 1160, cy: 700, z: 1.08, ease: eio }]);
    Object.assign(this, { truck: q('.es-truck'), label: q('.es-label'), b1: q('.es-b1'), b2: q('.es-b2'), chips: [...kit.stage.querySelectorAll('.es-c')], cur: q('.es-cursor'), a: q('.es-a'), s: q('.es-s'), fw: q('.es-t-fwi'), rw: q('.es-t-rwi') });
  },
  render(t) {
    this.cam.apply(t);
    this.truck.setAttribute('transform', 'translate(1220 ' + (800 - 3 * Math.sin(t * 1.2)).toFixed(2) + ') scale(' + (1.05 + 0.01 * t).toFixed(3) + ')');
    this.label.style.opacity = eo(seg(t, 0.4, 0.9));
    [this.b1, this.b2].forEach((el, i) => { const p = seg(t, 3.6 + i * 0.3, 4.1 + i * 0.3); el.style.opacity = eo(p); el.style.display = 'inline-block'; el.style.transform = 'translateY(' + lerp(24, 0, eo(p)) + 'px) scale(' + (i === 1 ? 1 - 0.06 * Math.sin(Math.PI * seg(t, 7.0, 7.3)) : 1) + ')'; });
    const m = eio(seg(t, 5.8, 7.0));
    this.cur.style.transform = 'translate(' + lerp(1750, 1360, m).toFixed(1) + 'px,' + lerp(1040, 920, m).toFixed(1) + 'px)';
    this.cur.style.opacity = eo(seg(t, 5.6, 6.0)) * (1 - seg(t, 8.0, 8.4));
    this.b2.style.boxShadow = t > 7.0 ? '0 0 0 ' + (8 * eo(seg(t, 7.0, 7.6))).toFixed(1) + 'px color-mix(in srgb, var(--glow) 45%, transparent)' : 'none';
    this.chips.forEach((el, i) => { const p = seg(t, 7.6 + i * 0.3, 8.1 + i * 0.3); el.style.opacity = eo(p); el.style.transform = 'translateY(' + lerp(20, 0, eo(p)) + 'px)'; });
    TextFx.fadeFromRight(this.a, t, -0.4);
    TextFx.fadeFromRight(this.s, t, 3.4);
  },
});
