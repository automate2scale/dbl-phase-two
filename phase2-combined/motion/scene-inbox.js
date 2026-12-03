const { seg, eo, eio, eob, lerp, TextFx } = kit;
kit.scene('inbox', {
  init(kit) {
    const r = kit.rng(77);
    this.mail = Array.from({ length: 24 }, (_, i) => ({ side: i % 2, at: 0.4 + i * 0.2, sx: 1380 + (r() - 0.5) * 200, wob: r() * 6, slot: Math.floor(i / 2) }));
    const tray = (x, cls) => '<g class="' + cls + '" transform="translate(' + x + ' 900)"><path d="M-170 -10 L-150 60 H150 L170 -10 Z" style="fill:var(--steel-lo)"/><rect x="-180" y="-20" width="360" height="16" rx="6" style="fill:var(--steel-hi)"/></g>';
    kit.stage.append(kit.h('<div class="ground"><div class="air"></div><div class="ib-cam" style="position:absolute;inset:0">' +
      '<svg class="art" viewBox="0 0 1920 1080">' + W.shop(kit, 51, 960) + tray(1180, 'ib-tA') + tray(1600, 'ib-tB') +
      '<g class="ib-mail">' + this.mail.map((m, i) => '<g class="ib-m' + i + '">' + W.envelope('ib-e' + i) + '</g>').join('') + '</g></svg>' +
      '<div class="tag" style="left:1180px;top:975px;transform:translateX(-50%);background:var(--main);border-color:var(--main)">Daniel</div>' +
      '<div class="tag" style="left:1600px;top:975px;transform:translateX(-50%)">Everyone else</div>' +
      '<div class="tag ib-bub" style="left:1020px;top:170px;font-size:56px;padding:22px 38px;border-radius:28px;background:var(--second);color:var(--night);border-color:var(--second)">“I haven’t heard back.”</div></div>' +
      '<div class="edge"></div><div class="calm" style="width:55%;height:100%"></div>' +
      '<div class="words" style="left:110px;top:200px;width:800px"><p class="kicker ib-k">The inbox</p><h2 class="line ib-l" style="font-size:80px">Half of our customer email lands on Daniel.</h2><p class="sub ib-s">And the number-one complaint isn’t the product.</p></div></div>'));
    const q = (s) => kit.stage.querySelector(s);
    this.cam = new kit.Camera(q('.ib-cam'));
    this.cam.set([{ t: 0, cx: 1100, cy: 540, z: 1.02 }, { t: 11, cx: 1180, cy: 520, z: 1.1, ease: eio }]);
    this.mail.forEach((m, i) => { m.el = q('.ib-m' + i); });
    Object.assign(this, { bub: q('.ib-bub'), k: q('.ib-k'), l: q('.ib-l'), s: q('.ib-s') });
  },
  render(t) {
    this.cam.apply(t);
    this.mail.forEach((m) => {
      const p = eio(seg(t, m.at, m.at + 1.1)), tx = m.side ? 1600 : 1180, ty = 880 - m.slot * 14;
      const x = lerp(m.sx, tx, p), y = lerp(-60, ty, p) + (p < 1 ? 10 * Math.sin(t * 3 + m.wob) : 0);
      m.el.setAttribute('transform', 'translate(' + x.toFixed(1) + ' ' + y.toFixed(1) + ') rotate(' + (lerp(18 - m.wob * 6, (m.slot % 3 - 1) * 4, p)).toFixed(1) + ') scale(1.5)');
      m.el.style.opacity = t < m.at ? 0 : 1;
    });
    const b = seg(t, 6.6, 7.2);
    this.bub.style.opacity = eo(b);
    this.bub.style.transform = 'translateY(' + (lerp(30, 0, eo(b)) + 3 * Math.sin(t * 1.6)) + 'px) scale(' + lerp(0.8, 1, eob(b, 1.8)) + ')';
    this.k.style.opacity = eo(seg(t, 0, 0.5));
    TextFx.fadeFromRight(this.l, t, 0.3);
    TextFx.fadeFromRight(this.s, t, 4.4);
  },
});
