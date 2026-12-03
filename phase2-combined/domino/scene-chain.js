const { seg, eo, eio, eob, lerp, TextFx } = kit;
const CH_TAGS = ['Fewer “how much?” calls', 'Fewer “what fits?” emails', 'Every lead captured, even if they don’t book', 'Follow-up sequence + monthly newsletter keep them warm', 'Order updates, payment links and install guides take after-sale calls off Daniel', 'Daniel’s time goes to serious buyers and bigger deals'];
kit.scene('chain', {
  init(kit) {
    this.chain = W.chain(kit, 'ch-ch', 200, 880, 6, 110, 1.22, 330);
    this.times = this.chain.list.map((_, i) => 1.5 + i * 1.45 * Math.pow(1.08, i));
    const L = this.chain.list;
    const tags = L.map((d, i) => '<div class="tag ch-t" style="left:' + (d.x - d.w / 2) + 'px;top:' + (880 - d.h - 40) + 'px;transform:translate(-50%,-100%);white-space:normal;width:' + (i === 5 ? 560 : 440) + 'px;text-align:center;font-size:' + (i === 5 ? 44 : 34) + 'px;' + (i === 5 ? 'background:var(--main);border-color:var(--glow)' : '') + '">' + CH_TAGS[i] + '</div>').join('');
    const far = L[L.length - 1].x + 600;
    kit.stage.append(kit.h('<div class="ground"><div class="air"></div><div class="ch-cam" style="position:absolute;left:0;top:0;width:' + far + 'px;height:1080px">' +
      '<svg class="art" style="width:' + far + 'px" viewBox="0 0 ' + far + ' 1080">' + [0, 1920, 3840].filter(o => o < far).map(o => '<g transform="translate(' + o + ' 0)">' + W.shop(kit, 101 + o, 880) + '</g>').join('') +
      L.map(d => '<ellipse cx="' + (d.x - d.w / 2) + '" cy="884" rx="' + (d.w * 1.6) + '" ry="' + (d.w * 0.25) + '" style="fill:color-mix(in srgb, var(--glow) 26%, transparent)"/>').join('') + this.chain.markup + '</svg>' + tags + '</div>' +
      '<div class="edge"></div><div class="words" style="left:110px;top:70px;width:900px"><h2 class="line ch-a" style="font-size:72px">And then the rest fall.</h2></div></div>'));
    const q = (s) => kit.stage.querySelector(s);
    this.chain.bind(kit.stage);
    this.cam = new kit.Camera(q('.ch-cam'));
    const keys = [{ t: 0, cx: 760, cy: 600, z: 1.0 }];
    this.times.forEach((tt, i) => { keys.push({ t: tt + 0.2, cx: L[i].x + 380, cy: 600 - i * 18, z: 1 - i * 0.04, ease: eio }); });
    keys.push({ t: 16, cx: L[5].x + 80, cy: 520, z: 0.86, ease: eio });
    this.cam.set(keys);
    Object.assign(this, { tags: [...kit.stage.querySelectorAll('.ch-t')], a: q('.ch-a') });
  },
  render(t) {
    this.cam.apply(t);
    this.chain.render(t, 1.5, 1.45);
    this.tags.forEach((el, i) => { const p = seg(t, this.times[i] + 0.25, this.times[i] + 0.75); el.style.opacity = eo(p); el.style.transform = 'translate(-50%,-100%) translateY(' + lerp(30, 0, eob(p, 1.5)) + 'px)'; });
    this.a.parentElement.style.opacity = 1 - eo(seg(t, 3.4, 3.9));
    TextFx.fadeFromRight(this.a, t, -0.4);
  },
});
