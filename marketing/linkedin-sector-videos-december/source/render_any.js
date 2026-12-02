// node render_any.js <jobs.json> <sceneSpec> <music> <outdir>
// sceneSpec: "s0:2.5,s1:5.5,s4:5.5,s5:5.5,s6:6:last"
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs'), path = require('path');
const [jobsFile, spec, music, outdir] = process.argv.slice(2);
const jobs = JSON.parse(fs.readFileSync(jobsFile, 'utf8'));
const only = process.env.ONLY ? new RegExp(process.env.ONLY) : null;
const scenesOnly = process.env.SCENES ? process.env.SCENES.split(',') : null;
const FPS = 30;
const SC = spec.split(',').map(x => { const [id, d, last] = x.split(':'); return [id, +d, !last]; });
const TOT = SC.reduce((a, s) => a + s[1], 0);
function enc(out, off) {
  const tmp = out.replace(/\.mp4$/, '.part.mp4');
  const p = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
    '-loop', '1', '-framerate', String(FPS), '-i', path.join(__dirname, 'bar.png'),
    '-filter_complex', `[0:v][1:v]overlay=x='-w+w*(t+${off})/${TOT}':y=H-h:shortest=1,format=yuv420p`,
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', String(FPS), '-g', '60', tmp]);
  const done = new Promise((res, rej) => p.on('close', c => c === 0 ? (fs.renameSync(tmp, out), res()) : rej(new Error('ffmpeg ' + c + ' ' + out))));
  return { p, done };
}
function write(p, buf) { return new Promise(r => p.stdin.write(buf) ? r() : p.stdin.once('drain', r)); }
(async () => {
  const b = await chromium.launch();
  const page = await b.newPage({ viewport: { width: 1080, height: 1080 }, deviceScaleFactor: 1 });
  const errs = []; page.on('pageerror', e => errs.push(e.message));
  await page.goto('file://' + path.join(__dirname, 'template_sector.html'));
  for (const j of jobs) {
    if (only && !only.test(j.file)) continue;
    const t0 = Date.now();
    const out = path.join(outdir, j.file + '.mp4');
    const parts = path.join(outdir, 'parts', j.file);
    fs.mkdirSync(path.dirname(out), { recursive: true }); fs.mkdirSync(parts, { recursive: true });
    await page.evaluate(j => setup(j), j);
    let off = 0, shots = 0; const files = [];
    for (const [id, D, outro] of SC) {
      const f = path.join(parts, id + '.mp4');
      if (scenesOnly && !scenesOnly.includes(id) && fs.existsSync(f)) { files.push(f); off += D; continue; }
      const e = enc(f, off.toFixed(4));
      const n = Math.round(D * FPS);
      const end = await page.evaluate(([id, D, o]) => draw(id, 0, D, o), [id, D, outro]);
      let hold = null;
      for (let i = 0; i < n; i++) {
        const t = i / FPS;
        const still = t >= end && (!outro || t < D - 0.3 - 1e-6);
        let buf;
        if (still && hold) buf = hold;
        else {
          await page.evaluate(([id, t, D, o]) => draw(id, t, D, o), [id, t, D, outro]);
          buf = await page.screenshot({ type: 'jpeg', quality: 92 }); shots++;
          if (still) hold = buf;
        }
        await write(e.p, buf);
      }
      e.p.stdin.end(); await e.done; files.push(f); off += D;
    }
    await page.evaluate(() => draw('s0', 99, 200, false));
    await page.screenshot({ path: out.replace(/\.mp4$/, '.jpg'), type: 'jpeg', quality: 92 });
    const lst = path.join(parts, 'list.txt');
    fs.writeFileSync(lst, files.map(f => `file '${path.resolve(f)}'`).join('\n'));
    const tmp = out.replace(/\.mp4$/, '.part.mp4');
    const fade = Math.max(0, TOT - 1.5).toFixed(2);
    await new Promise((res, rej) => spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-i', path.join(__dirname, music),
      '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', `afade=t=out:st=${fade}:d=1.5`, '-c:a', 'aac', '-b:a', '160k', '-t', String(TOT), '-movflags', '+faststart', tmp])
      .on('close', c => c === 0 ? (fs.renameSync(tmp, out), res()) : rej(new Error('concat ' + c))));
    console.log(out, shots, 'shots', ((Date.now() - t0) / 1000).toFixed(1) + 's');
  }
  if (errs.length) console.log('page errors', errs);
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
