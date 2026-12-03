const { seg, eo, eio, eob, lerp, TextFx } = kit;
kit.scene('end-card', {
  init(kit) {
    const fallen = [[300, 60], [520, 74], [760, 90], [1040, 110]].map(([x, w], i) => '<g transform="translate(' + x + ' 930) rotate(88)">' + W.domino('ec-f' + i, w, w * 2.1, i === 0) + '</g>').join('');
    kit.stage.append(kit.h('<div class="ground"><div class="air"></div><div class="ec-cam" style="position:absolute;inset:0">' +
      '<svg class="art" viewBox="0 0 1920 1080">' + W.shop(kit, 131, 930) +
      '<ellipse cx="1500" cy="934" rx="380" ry="56" style="fill:color-mix(in srgb, var(--glow) 26%, transparent)"/>' +
      '<g transform="translate(1520 930) scale(1.3)">' + W.desk('ec-desk') + '</g>' + fallen +
      '<g class="ec-big" transform="translate(1200 930) rotate(88)">' + W.domino('ec-bd', 150, 320, true) + '</g></svg></div>' +
      '<div class="beam" style="left:1240px"></div><div class="edge"></div>' +
      '<div class="ec-scrim" style="position:absolute;inset:0;background:radial-gradient(70% 70% at 32% 40%, color-mix(in srgb, var(--night) 90%, transparent) 40%, transparent)"></div>' +
      '<div class="words ec-a" style="left:110px;top:200px;width:1200px"><h2 class="line" style="font-size:84px">We’re not chasing a hundred fixes.</h2><p class="sub" style="font-size:46px">We’re tipping the one domino that knocks over the rest.</p></div>' +
      '<div class="words ec-b" style="left:110px;top:170px;width:1300px"><p class="kicker">DBL Design · Phase II</p><h1 class="line ec-t" style="font-size:170px">Tip the first domino.</h1><p class="sub ec-s" style="font-size:50px;color:var(--second)">Build it. Price it. Then talk to Daniel.</p>' +
      '<div class="ec-u" style="height:10px;width:520px;border-radius:5px;background:var(--main);transform-origin:left"></div></div></div>'));
    const q = (s) => kit.stage.querySelector(s);
    this.cam = new kit.Camera(q('.ec-cam'));
    this.cam.set([{ t: 0, cx: 1060, cy: 600, z: 1.08 }, { t: 10, cx: 1100, cy: 580, z: 1.0, ease: eio }]);
    Object.assign(this, { a: q('.ec-a'), b: q('.ec-b'), aL: q('.ec-a .line'), aS: q('.ec-a .sub'), t: q('.ec-t'), s: q('.ec-s'), u: q('.ec-u'), k: q('.ec-b .kicker') });
  },
  render(t) {
    this.cam.apply(t);
    this.a.style.opacity = 1 - eo(seg(t, 4.0, 4.4));
    TextFx.fadeFromRight(this.aL, t, -0.4);
    TextFx.fadeFromRight(this.aS, t, 1.4);
    this.b.style.opacity = t < 4.3 ? 0 : 1;
    this.k.style.opacity = eo(seg(t, 4.3, 4.8));
    TextFx.fadeFromRight(this.t, t, 4.5);
    this.s.style.opacity = eo(seg(t, 5.8, 6.3));
    this.u.style.transform = 'scaleX(' + eio(seg(t, 6.2, 7.0)) + ')';
    this.b.style.transform = 'translateY(' + (-2 * Math.max(0, t - 5)).toFixed(2) + 'px)';
  },
});
