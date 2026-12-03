// Renders film.html in parallel chunks (node capture.js [workers]), joins them, then mixes narration + music.
// node capture.js mix  -> remix audio only, reusing video-only.mp4
const {chromium} = require('playwright'); const {spawn, execFileSync} = require('child_process'); const fs = require('fs');
const FPS = 30, tl = JSON.parse(fs.readFileSync('timeline.json')), N = Math.round(tl.total * FPS), OUT = 'DBL Phase II.mp4';
async function chunk(k, a, z, b) {
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', `part${k}.mp4`], {stdio: ['pipe', 'inherit', 'inherit']});
  const p = await b.newPage({viewport: {width: 1920, height: 1080}});
  await p.goto('file://' + process.cwd() + '/film.html'); await p.evaluate(() => document.fonts.ready);
  for (let i = a; i < z; i++) {
    await p.evaluate(t => render(t), i / FPS);
    const buf = await p.screenshot({type: 'jpeg', quality: 92});
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if ((i - a) % 600 === 0) console.log(`worker ${k}: ${i - a}/${z - a}`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await p.close();
}
(async () => {
  const mixOnly = process.argv[2] === 'mix', W = mixOnly ? 0 : +(process.argv[2] || 4);
  if (!mixOnly) {
  const step = Math.ceil(N / W), b = await chromium.launch();
  await Promise.all([...Array(W).keys()].map(k => chunk(k, k * step, Math.min(N, (k + 1) * step), b)));
  await b.close();
  fs.writeFileSync('parts.txt', [...Array(W).keys()].map(k => `file 'part${k}.mp4'`).join('\n'));
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', 'parts.txt', '-c', 'copy', 'video-only.mp4'], {stdio: 'inherit'});
  }
  const AUD = tl.audio || 'audio', NV = tl.starts.length;
  const args = ['-y', '-loglevel', 'error', '-i', 'video-only.mp4'];
  for (let i = 1; i <= tl.starts.length; i++) args.push('-i', `${AUD}/s${i}.mp3`);
  args.push('-i', 'music.wav');
  const fc = [];
  for (let i = 0; i < tl.starts.length; i++) { const ms = Math.round((tl.starts[i] + tl.lead) * 1000); fc.push(`[${i + 1}:a]aresample=44100,aformat=channel_layouts=stereo,adelay=${ms}|${ms}[a${i}]`); }
  fc.push(`${[...Array(NV).keys()].map(i => `[a${i}]`).join('')}amix=inputs=${NV}:normalize=0,apad,atrim=0:${tl.total.toFixed(3)},asplit=2[vo][key]`);
  fc.push(`[${NV + 1}:a]aformat=channel_layouts=stereo,volume=0.30,atrim=0:${tl.total.toFixed(3)}[mus]`);
  fc.push(`[mus][key]sidechaincompress=threshold=0.02:ratio=5:attack=25:release=450[duck]`);
  fc.push(`[vo][duck]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11[aout]`);
  args.push('-filter_complex', fc.join(';'), '-map', '0:v', '-map', '[aout]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', OUT);
  execFileSync('ffmpeg', args, {stdio: 'inherit'});
  if (!mixOnly) { for (let k = 0; k < W; k++) fs.unlinkSync(`part${k}.mp4`); fs.unlinkSync('parts.txt'); }
  console.log('done', N, 'frames');
})();
