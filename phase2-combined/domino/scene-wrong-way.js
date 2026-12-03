const { seg, eo, eio, lerp, TextFx } = kit;
const WW_TAGS = ['Phone call', 'Email', 'How much?', 'What fits?', 'Order status'];
kit.scene('wrong-way', {
  init(kit) {
    this.chain = W.chain(kit, 'ww-ch', 380, 900, 5, 80, 1, 150);
    const tags = this.chain.list.map((d, i) => '<div class="tag ww-tag" style="left:' + (d.x - 40) + 'px;top:640px;transform:translateX(-50%)">' + WW_TAGS[i] + '</div>').join('');
    kit.stage.append(kit.h('<div class="ground"><div class="air"></div><div class="ww-cam" style="position:absolute;inset:0">' +
      '<svg class="art" viewBox="0 0 1920 1080">' + W.shop(kit, 5, 900) +
      '<ellipse cx="1640" cy="902" rx="340" ry="46" style="fill:color-mix(in srgb, var(--glow) 24%, transparent)"/>' +
      '<g transform="translate(1650 900)">' + W.desk('ww-desk') + '</g>' + W.rings('ww-rings', 1475, 728) +
      '<g class="ww-q" transform="translate(200 900)">' + W.domino('ww-qd', 80, 168, true) + '</g>' + this.chain.markup + '</svg>' + tags +
      '<div class="tag ww-q-tag" style="left:160px;top:640px;transform:translateX(-50%);border-color:var(--glow);color:var(--glow)">?</div>' +
      '<div class="tag ww-dan" style="left:1650px;top:480px;transform:translateX(-50%);font-size:40px;background:var(--main);border-color:var(--main)">Daniel</div></div>' +
      '<div class="beam" style="left:1380px"></div><div class="edge"></div>' +
      '<div class="words ww-a" style="left:110px;top:100px;width:1400px"><h2 class="line">At DBL, the dominoes have been falling in the wrong direction.</h2></div>' +
      '<div class="words ww-b" style="left:110px;top:100px;width:1400px"><h2 class="line">Every one of them lands on Daniel.</h2></div>' +
      '<div class="words ww-c" style="left:110px;top:100px;width:1300px"><p class="kicker">Phase II</p><h2 class="line">Find the one domino that knocks over the rest.</h2></div></div>'));
    const q = (s) => kit.stage.querySelector(s);
    this.chain.bind(kit.stage);
    this.cam = new kit.Camera(q('.ww-cam'));
    this.cam.set([{ t: 0, cx: 960, cy: 600, z: 1.02 }, { t: 8.4, cx: 1000, cy: 610, z: 1.06, ease: eio }, { t: 10, cx: 330, cy: 760, z: 2.0, ease: eio }, { t: 13, cx: 300, cy: 760, z: 2.1 }]);
    Object.assign(this, { tags: [...kit.stage.querySelectorAll('.ww-tag')], rings: q('.ww-rings'), lamp: q('.ww-desk-lamp'), dan: q('.ww-dan'), qtag: q('.ww-q-tag'), qd: q('.ww-q'),
      a: q('.ww-a'), b: q('.ww-b'), c: q('.ww-c'), aL: q('.ww-a .line'), bL: q('.ww-b .line'), cL: q('.ww-c .line') });
  },
  render(t) {
    this.cam.apply(t);
    this.chain.render(t, 2.6, 0.5);
    this.tags.forEach((el, i) => { const f = seg(t, 2.6 + i * 0.55, 3.4 + i * 0.55); el.style.opacity = 1 - 0.55 * f; el.style.marginTop = (f * 40) + 'px'; });
    const hit = seg(t, 5.2, 5.6);
    W.ringsRender(this.rings, t, hit);
    this.lamp.style.opacity = hit > 0 ? (Math.floor(t * 2.5) % 2 ? 1 : 0.35) : 0.35;
    this.dan.style.transform = 'translateX(-50%) scale(' + (1 + 0.08 * Math.sin(Math.PI * seg(t, 5.2, 5.8))) + ')';
    this.qtag.style.opacity = eo(seg(t, 9.4, 10.2));
    this.qd.setAttribute('transform', 'translate(200 900) scale(' + (1 + 0.015 * Math.sin(t * 2)) + ')');
    this.a.style.opacity = 1 - eo(seg(t, 4.6, 5.0));
    TextFx.fadeFromRight(this.aL, t, -0.4);
    this.b.style.opacity = t < 5 ? 0 : 1 - eo(seg(t, 8.5, 8.9));
    TextFx.fadeFromRight(this.bL, t, 5.1);
    this.c.style.opacity = t < 8.9 ? 0 : 1;
    TextFx.fadeFromRight(this.cL, t, 9.0);
  },
});
