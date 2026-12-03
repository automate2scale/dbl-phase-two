const { seg, eo, eio, eob, lerp, TextFx } = kit;
kit.scene('first-domino', {
  init(kit) {
    this.chain = W.chain(kit, 'fd-ch', 980, 900, 4, 120, 1.35, 90);
    kit.stage.append(kit.h('<div class="ground"><div class="air"></div><div class="fd-cam" style="position:absolute;inset:0">' +
      '<svg class="art" viewBox="0 0 1920 1080">' + W.shop(kit, 71, 900) +
      '<ellipse class="fd-pool" cx="860" cy="904" rx="300" ry="50" style="fill:color-mix(in srgb, var(--glow) 40%, transparent)"/>' + this.chain.markup +
      '<g class="fd-hero" transform="translate(960 900)">' + W.domino('fd-hd', 160, 360, true) + '</g>' +
      '<g class="fd-ring" transform="translate(830 640)"><circle r="30" style="fill:none;stroke:var(--second);stroke-width:6"/><circle r="12" style="fill:var(--second)"/></g></svg>' +
      '<div class="tag fd-tag" style="left:880px;top:430px;transform:translateX(-50%);font-size:40px;background:var(--main);border-color:var(--glow);text-align:center;white-space:normal;width:360px">Prices + Build Configurator</div></div>' +
      '<div class="beam" style="left:620px"></div><div class="edge"></div><div class="calm" style="height:45%"></div>' +
      '<div class="words" style="left:110px;top:110px;width:700px"><p class="kicker fd-k">Phase II</p><h2 class="line fd-a" style="font-size:88px">That’s the first domino.</h2></div>' +
      '<div class="words" style="left:110px;bottom:90px;width:1500px"><h2 class="line fd-b" style="font-size:66px">Put prices on the website, and let buyers build their own truck.</h2></div></div>'));
    const q = (s) => kit.stage.querySelector(s);
    this.chain.bind(kit.stage);
    this.cam = new kit.Camera(q('.fd-cam'));
    this.cam.set([{ t: 0, cx: 900, cy: 620, z: 1.25 }, { t: 9, cx: 960, cy: 600, z: 1.1, ease: eio }]);
    Object.assign(this, { hero: q('.fd-hero'), ring: q('.fd-ring'), tag: q('.fd-tag'), pool: q('.fd-pool'), k: q('.fd-k'), a: q('.fd-a'), b: q('.fd-b') });
  },
  render(t) {
    this.cam.apply(t);
    this.chain.render(t, 99, 1);
    const tap = seg(t, 6.6, 7.0), tip = eio(seg(t, 7.0, 7.9));
    const wob = t < 7 ? 0.5 * Math.sin(t * 1.2) : lerp(0, 9, tip) + 2 * Math.sin(Math.PI * seg(t, 7, 7.5));
    this.hero.setAttribute('transform', 'translate(960 900) rotate(' + wob.toFixed(2) + ')');
    const tt = seg(t, 5.8, 6.6);
    this.ring.setAttribute('transform', 'translate(' + lerp(700, 830, eio(tt)).toFixed(1) + ' ' + lerp(560, 640, eio(tt)).toFixed(1) + ') scale(' + (1 - 0.25 * Math.sin(Math.PI * tap)).toFixed(3) + ')');
    this.ring.style.opacity = eo(tt) * (1 - seg(t, 7.6, 8.1));
    this.tag.style.opacity = eo(seg(t, 0.8, 1.3));
    this.tag.style.transform = 'translateX(-50%) rotate(' + (wob * 0.6).toFixed(2) + 'deg) translateY(' + lerp(20, 0, eo(seg(t, 0.8, 1.3))) + 'px)';
    this.pool.style.opacity = 0.7 + 0.3 * Math.sin(t * 1.8);
    this.k.style.opacity = eo(seg(t, 0, 0.4));
    TextFx.fadeFromRight(this.a, t, -0.4);
    TextFx.fadeFromRight(this.b, t, 1.8);
  },
});
