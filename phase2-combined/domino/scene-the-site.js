const { seg, eo, eio, eob, lerp, TextFx } = kit;
const TS_TILES = ['Super single wheels', 'Tires', 'Lift kits', 'Fender flares'];
Object.assign(W, {
  // A browser window frame for the DBL site, as HTML. Inner content goes in its body.
  browser(cls, x, y, w, h, body) {
    return '<div class="' + cls + '" style="position:absolute;left:' + x + 'px;top:' + y + 'px;width:' + w + 'px;height:' + h + 'px;border-radius:20px;overflow:hidden;background:var(--second);box-shadow:0 40px 120px rgba(0,0,0,.6)">' +
      '<div style="height:56px;background:color-mix(in srgb, var(--accent) 40%, var(--second));display:flex;align-items:center;gap:12px;padding:0 22px"><i style="width:16px;height:16px;border-radius:50%;background:var(--accent)"></i><i style="width:16px;height:16px;border-radius:50%;background:var(--accent)"></i><i style="width:16px;height:16px;border-radius:50%;background:var(--accent)"></i>' +
      '<span style="margin-left:20px;padding:6px 20px;border-radius:999px;background:var(--second);color:var(--ground);font-size:24px">dbldesign.com</span></div>' + body + '</div>';
  },
});
kit.scene('the-site', {
  init(kit) {
    const tiles = TS_TILES.map((n, i) => '<div class="ts-tile" style="position:absolute;left:' + (40 + i * 300) + 'px;top:330px;width:270px;height:300px;border-radius:14px;background:color-mix(in srgb, var(--accent) 22%, var(--second))">' +
      '<div style="height:170px;margin:14px;border-radius:10px;background:linear-gradient(160deg, var(--ground), var(--paint))"></div><p style="margin:0 18px;font-size:26px;font-weight:700;color:var(--ground)">' + n + '</p>' +
      '<span class="ts-q" style="position:absolute;left:18px;bottom:16px;padding:6px 16px;border-radius:8px;background:var(--ground);color:var(--second);font-size:28px;font-weight:800">$ ?</span></div>').join('');
    const body = '<div style="position:absolute;left:0;top:56px;right:0;height:240px;background:linear-gradient(120deg, var(--ground), color-mix(in srgb, var(--main) 60%, var(--ground)))"><p style="margin:60px 0 0 40px;font-family:var(--display, var(--sans, system-ui, sans-serif));font-size:64px;font-weight:900;color:var(--second)">SEVERE DUTY CONVERSIONS</p></div>' + tiles;
    kit.stage.append(kit.h('<div class="ground"><div class="air"></div><svg class="art" viewBox="0 0 1920 1080">' + W.shop(kit, 61, 1000) + '</svg>' +
      '<div class="ts-cam" style="position:absolute;inset:0">' + W.browser('ts-win', 700, 170, 1240, 700, body) +
      '<div class="pill ts-call" style="position:absolute;left:1200px;top:900px;font-size:40px;padding:20px 40px">☎  Call Daniel</div></div>' +
      '<div class="edge"></div><div class="calm" style="width:45%;height:100%"></div>' +
      '<div class="words" style="left:110px;top:180px;width:560px"><h2 class="line ts-a" style="font-size:72px">Our website doesn’t show a price.</h2><h2 class="line ts-b" style="font-size:72px">Or what fits.</h2><p class="sub ts-c">So every buyer has one option.</p></div></div>'));
    const q = (s) => kit.stage.querySelector(s);
    this.cam = new kit.Camera(q('.ts-cam'));
    this.cam.set([{ t: 0, cx: 1320, cy: 520, z: 1.0 }, { t: 6.6, cx: 1340, cy: 560, z: 1.05, ease: eio }, { t: 8, cx: 1400, cy: 860, z: 1.5, ease: eio }, { t: 10, cx: 1410, cy: 870, z: 1.55 }]);
    Object.assign(this, { qs: [...kit.stage.querySelectorAll('.ts-q')], tiles: [...kit.stage.querySelectorAll('.ts-tile')], call: q('.ts-call'), a: q('.ts-a'), b: q('.ts-b'), c: q('.ts-c') });
  },
  render(t) {
    this.cam.apply(t);
    this.tiles.forEach((el, i) => { const p = seg(t, 0.2 + i * 0.15, 0.7 + i * 0.15); el.style.opacity = eo(p); el.style.transform = 'translateY(' + lerp(30, 0, eo(p)) + 'px)'; });
    this.qs.forEach((el, i) => { const p = seg(t, 2.2 + i * 0.25, 2.6 + i * 0.25); el.style.transform = 'scale(' + (1 + 0.25 * Math.sin(Math.PI * p)) + ')'; el.style.background = p > 0 ? 'var(--main)' : 'var(--ground)'; });
    const c = seg(t, 6.6, 7.2);
    this.call.style.opacity = eo(c);
    this.call.style.transform = 'scale(' + (lerp(0.7, 1, eob(c, 1.8)) * (1 + 0.04 * Math.sin(t * 3))).toFixed(3) + ')';
    TextFx.fadeFromRight(this.a, t, -0.4);
    TextFx.fadeFromRight(this.b, t, 2.2);
    TextFx.fadeFromRight(this.c, t, 4.4);
  },
});
