const { seg, eo, eio, lerp, TextFx } = kit;
Object.assign(W, {
  // A flying envelope or a call icon, drawn around (0,0).
  envelope(cls) { return '<g class="' + cls + '"><rect x="-34" y="-22" width="68" height="44" rx="5" style="fill:var(--second)"/><path d="M-34 -20 L0 6 L34 -20" style="fill:none;stroke:var(--accent);stroke-width:4"/></g>'; },
  handset(cls) { return '<g class="' + cls + '"><circle r="34" style="fill:var(--main)"/><path d="M-14 -16 q-6 18 8 30 q10 8 20 4 l4 -8 l-10 -6 l-6 4 q-8 -6 -10 -14 l4 -6 l-6 -10 z" style="fill:var(--second)"/></g>'; },
});
kit.scene('one-desk', {
  init(kit) {
    const r = kit.rng(11);
    this.fly = Array.from({ length: 16 }, (_, i) => ({ kind: i % 2, y: 260 + r() * 520, at: r() * 7, sp: 0.9 + r() * 0.6, wob: r() * 6 }));
    kit.stage.append(kit.h('<div class="ground"><div class="air"></div><div class="od-cam" style="position:absolute;inset:0">' +
      '<svg class="art" viewBox="0 0 1920 1080">' + W.shop(kit, 8, 900) +
      '<ellipse cx="1400" cy="904" rx="520" ry="60" style="fill:color-mix(in srgb, var(--glow) 22%, transparent)"/>' +
      '<g transform="translate(1400 900) scale(1.9)">' + W.desk('od-desk') + '</g>' + W.rings('od-rings', 1060, 572) +
      '<g class="od-fly">' + this.fly.map((f, i) => '<g class="od-f' + i + '">' + (f.kind ? W.envelope('od-e' + i) : W.handset('od-h' + i)) + '</g>').join('') + '</g></svg>' +
      '<div class="od-screen" style="position:absolute;left:1350px;top:318px;width:380px;text-align:center"><p style="margin:0;font-size:26px;font-weight:700;letter-spacing:.12em;color:var(--glow)">INBOX</p><p class="od-n" style="margin:0;font-size:96px;font-weight:900;font-variant-numeric:tabular-nums">421</p></div></div>' +
      '<div class="beam" style="left:1150px"></div><div class="edge"></div><div class="calm"></div>' +
      '<div class="words" style="left:110px;bottom:120px;width:900px"><p class="kicker od-k">Where we started</p><h2 class="line od-l">Every call and every email went to one person.</h2><p class="sub od-s">Daniel.</p></div></div>'));
    const q = (s) => kit.stage.querySelector(s);
    this.cam = new kit.Camera(q('.od-cam'));
    this.cam.set([{ t: 0, cx: 1100, cy: 580, z: 1.05 }, { t: 8, cx: 1200, cy: 560, z: 1.16, ease: eio }]);
    this.fly.forEach((f, i) => { f.el = q('.od-f' + i); });
    Object.assign(this, { rings: q('.od-rings'), n: q('.od-n'), k: q('.od-k'), l: q('.od-l'), s: q('.od-s') });
  },
  render(t) {
    this.cam.apply(t);
    W.ringsRender(this.rings, t, 1);
    this.fly.forEach((f) => {
      const p = ((t * f.sp * 0.35 + f.at / 7) % 1), x = lerp(-80, 1300, p), y = lerp(f.y, 600, p * p) + 14 * Math.sin(t * 2 + f.wob);
      f.el.setAttribute('transform', 'translate(' + x.toFixed(1) + ' ' + y.toFixed(1) + ') scale(' + lerp(1.1, 0.5, p).toFixed(3) + ')');
      f.el.style.opacity = p < 0.1 ? p * 10 : p > 0.9 ? (1 - p) * 10 : 1;
    });
    kit.count(this.n, t, 0.6, 5.5, { from: 120 });
    this.k.style.opacity = eo(seg(t, 0.1, 0.6));
    TextFx.fadeFromRight(this.l, t, 0.5);
    this.s.style.opacity = eo(seg(t, 4.4, 4.9));
    this.s.style.transform = 'translateX(' + lerp(30, 0, eo(seg(t, 4.4, 4.9))) + 'px)';
  },
});
