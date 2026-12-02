// Renders film.html frame by frame into ffmpeg, then muxes the narration.
const {chromium} = require('playwright'); const {spawn, execFileSync} = require('child_process'); const fs = require('fs');
const FPS = 30, tl = JSON.parse(fs.readFileSync('timeline.json')), N = Math.round(tl.total * FPS);
(async () => {
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', 'video-only.mp4'], {stdio: ['pipe', 'inherit', 'inherit']});
  const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 1920, height: 1080}});
  await p.goto('file://' + process.cwd() + '/film.html'); await p.evaluate(() => document.fonts.ready);
  for (let i = 0; i < N; i++) {
    await p.evaluate(t => render(t), i / FPS);
    const buf = await p.screenshot({type: 'jpeg', quality: 92});
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 300 === 0) console.log(`frame ${i}/${N}`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close();
  // narration: clip i starts at scene start + lead
  const args = ['-y', '-loglevel', 'error', '-i', 'video-only.mp4'];
  for (let i = 1; i <= tl.starts.length; i++) args.push('-i', `audio/s${i}.mp3`);
  const fc = [];
  for (let i = 0; i < tl.starts.length; i++) { const ms = Math.round((tl.starts[i] + tl.lead) * 1000); fc.push(`[${i + 1}:a]aresample=44100,aformat=channel_layouts=stereo,adelay=${ms}|${ms}[a${i}]`); }
  fc.push(`${[...Array(tl.starts.length).keys()].map(i => `[a${i}]`).join('')}amix=inputs=${tl.starts.length}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,apad,atrim=0:${tl.total.toFixed(3)}[aout]`);
  args.push('-filter_complex', fc.join(';'), '-map', '0:v', '-map', '[aout]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', 'dbl-build-and-price.mp4');
  execFileSync('ffmpeg', args, {stdio: 'inherit'});
  console.log('done', N, 'frames');
})();
