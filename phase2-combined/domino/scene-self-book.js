const { seg, eo, eio, eob, lerp, TextFx } = kit;
const SB_DAYS = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri'];
const SB_SLOTS = [[0, 1], [0, 4], [1, 2], [1, 5], [2, 0], [2, 3], [3, 1], [3, 4], [4, 2], [4, 5]];
kit.scene('self-book', {
  init(kit) {
    const cw = 140, rh = 92, x0 = 1030, y0 = 330;
    const cells = SB_SLOTS.map(([d, r], i) => '<div class="sb-b' + i + '" style="position:absolute;left:' + (x0 + d * cw + 8) + 'px;top:' + (y0 + r * rh + 8) + 'px;width:' + (cw - 16) + 'px;height:' + (rh - 16) + 'px;border-radius:12px;background:var(--main);display:flex;align-items:center;justify-content:center"><svg width="40" height="40" viewBox="0 0 40 40"><path d="M9 21 l8 8 l15 -17" style="fill:none;stroke:var(--second);stroke-width:5;stroke-linecap:round;stroke-linejoin:round"/></svg></div>').join('');
    let grid = '';
    for (let r = 0; r <= 6; r++) grid += '<div style="position:absolute;left:' + x0 + 'px;top:' + (y0 + r * rh) + 'px;width:' + (cw * 5) + 'px;height:2px;background:color-mix(in srgb, var(--accent) 30%, transparent)"></div>';
    for (let d = 0; d <= 5; d++) grid += '<div style="position:absolute;left:' + (x0 + d * cw) + 'px;top:' + y0 + 'px;width:2px;height:' + (rh * 6) + 'px;background:color-mix(in srgb, var(--accent) 30%, transparent)"></div>';
    kit.stage.append(kit.h('<div class="ground"><div class="air"></div><div class="sb-cam" style="position:absolute;inset:0">' +
      '<svg class="art" viewBox="0 0 1920 1080">' + W.shop(kit, 12, 980) + '</svg>' +
      '<div class="card" style="left:980px;top:200px;width:800px;height:720px"></div>' +
      '<div style="position:absolute;left:1030px;top:226px;font-size:34px;font-weight:800">Calls with Daniel</div>' +
      SB_DAYS.map((d, i) => '<div style="position:absolute;left:' + (1030 + i * 140) + 'px;top:282px;width:140px;text-align:center;font-size:28px;font-weight:700;color:var(--accent)">' + d + '</div>').join('') + grid + cells +
      '<div class="sb-cursor" style="position:absolute;left:0;top:0;width:34px;height:34px"><svg width="34" height="34" viewBox="0 0 34 34"><path d="M4 2 L4 28 L11 21 L16 32 L21 30 L16 19 L26 19 Z" style="fill:var(--second);stroke:var(--night);stroke-width:2"/></svg></div></div>' +
      '<div class="edge"></div><div class="calm" style="width:55%;height:100%"></div>' +
      '<div class="words" style="left:110px;top:150px;width:780px"><p class="kicker sb-k">Phase I · Self-booking</p><h2 class="line sb-l">Then we added self-booking.</h2></div>' +
      '<div class="words" style="left:110px;bottom:120px;width:800px"><p class="big sb-n">10</p><p class="sub sb-s" style="font-size:42px">customers a week book their call with Daniel on their own. No back-and-forth.</p></div></div>'));
    const q = (s) => kit.stage.querySelector(s);
    this.cam = new kit.Camera(q('.sb-cam'));
    this.cam.set([{ t: 0, cx: 1300, cy: 560, z: 1.04 }, { t: 8, cx: 1360, cy: 560, z: 1.12, ease: eio }]);
    this.blocks = SB_SLOTS.map((_, i) => q('.sb-b' + i));
    this.pos = SB_SLOTS.map(([d, r]) => [1030 + d * 140 + 70, 330 + r * 92 + 46]);
    Object.assign(this, { cur: q('.sb-cursor'), k: q('.sb-k'), l: q('.sb-l'), n: q('.sb-n'), s: q('.sb-s') });
  },
  render(t) {
    this.cam.apply(t);
    this.blocks.forEach((el, i) => { const p = seg(t, 1.0 + i * 0.42, 1.4 + i * 0.42); el.style.opacity = p > 0 ? 1 : 0; el.style.transform = 'scale(' + eob(p, 1.7) + ')'; });
    const k = Math.min(9, Math.max(0, Math.floor((t - 0.6) / 0.42))), a = this.pos[Math.max(0, k)], b = this.pos[Math.min(9, k + 1)], f = eio(((t - 0.6) / 0.42) % 1);
    const cx = t < 0.6 ? 1700 : lerp(a[0], b[0], k >= 9 ? 0 : f), cy = t < 0.6 ? 860 : lerp(a[1], b[1], k >= 9 ? 0 : f);
    this.cur.style.transform = 'translate(' + (cx + 10).toFixed(1) + 'px,' + (cy + 10).toFixed(1) + 'px)';
    this.k.style.opacity = eo(seg(t, 0, 0.5));
    TextFx.fadeFromRight(this.l, t, 0.2);
    this.n.style.opacity = eo(seg(t, 2.4, 2.9));
    kit.count(this.n, t, 2.4, 4.6);
    TextFx.fadeFromRight(this.s, t, 3.0);
  },
});
