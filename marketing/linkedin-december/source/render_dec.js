const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');
const jobs = require('./jobs_dec.json');
const FPS = 30;
const scenesOnly = process.env.SCENES ? process.env.SCENES.split(',') : null;
const SC = [['s0', 2.5, true], ['s1', 5.0, true], ['sa', 5.5, true], ['s4', 5.5, true], ['s5', 6.0, true], ['s3', 6.0, true], ['s6', 6.0, false]];
const TOT = SC.reduce((a, s) => a + s[1], 0);
function enc(out, off) {
  const tmp = out.replace(/\.mp4$/, '.part.mp4');
  const p = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
    '-loop', '1', '-framerate', String(FPS), '-i', 'bar.png',
    '-filter_complex', `[0:v][1:v]overlay=x='-w+w*(t+${off})/${TOT}':y=H-h:shortest=1,format=yuv420p`,
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', String(FPS), '-g', '60', tmp]);
  const done = new Promise((res, rej) => p.on('close', c => c === 0 ? (fs.renameSync(tmp, out), res()) : rej(new Error('ffmpeg ' + c + ' ' + out))));
  return { p, done };
}
function write(p, buf) { return new Promise(r => p.stdin.write(buf) ? r() : p.stdin.once('drain', r)); }
(async () => {
  const b = await chromium.launch();
  const page = await b.newPage({ viewport: { width: 1080, height: 1080 }, deviceScaleFactor: 1 });
  await page.goto('file://' + __dirname + '/template_dec.html');
  for (const j of jobs) {
    const t0 = Date.now();
    const out = path.join('lout', j.file + '.mp4');
    fs.mkdirSync(path.dirname(out), { recursive: true });
    fs.mkdirSync(path.join('parts_dec', j.file), { recursive: true });
    await page.evaluate(j => setup(j), j);
    let off = 0, shots = 0; const files = [];
    for (const [id, D, outro] of SC) {
      const f = path.join('parts_dec', j.file, id + '.mp4');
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
    const lst = path.join('parts_dec', j.file, 'list.txt');
    fs.writeFileSync(lst, files.map(f => `file '${path.resolve(f)}'`).join('\n'));
    const tmp = out.replace(/\.mp4$/, '.part.mp4');
    await new Promise((res, rej) => spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-i', 'music_launch2.m4a', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart', tmp])
      .on('close', c => c === 0 ? (fs.renameSync(tmp, out), res()) : rej(new Error('concat ' + c))));
    console.log(out, shots, 'shots', ((Date.now() - t0) / 1000).toFixed(1) + 's');
  }
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
