// Worker renderu: node render.js page.html FPS W H "a:b:out.mp4,c:d:out2.mp4"  |  "stills:1,4.5:prefix"
const puppeteer = require('/home/claude/tools/node_modules/puppeteer-core');
const { spawn } = require('child_process');
(async () => {
  const [, , page, FPS, W, H, jobs] = process.argv;
  const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: true,
    args: ['--no-sandbox', '--allow-file-access-from-files', '--disable-gpu', '--hide-scrollbars', '--font-render-hinting=none', '--disable-dev-shm-usage'] });
  const pg = await b.newPage();
  await pg.setViewport({ width: +W, height: +H, deviceScaleFactor: 1 });
  pg.on('pageerror', e => { console.error('PAGE ERROR', e.message); process.exitCode = 2; });
  await pg.goto('file://' + page, { waitUntil: 'load' });
  await pg.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.images].map(i => i.decode().catch(() => {}))); });
  await pg.waitForFunction('window.READY===true', { timeout: 20000 });
  const cdp = await pg.target().createCDPSession();
  const shot = async () => Buffer.from((await cdp.send('Page.captureScreenshot', { format: 'jpeg', quality: 92, optimizeForSpeed: true })).data, 'base64');
  if (jobs.startsWith('stills:')) {
    const [, ts, prefix] = jobs.split(':');
    for (const t of ts.split(',')) { await pg.evaluate(t => setT(t), +t); require('fs').writeFileSync(`${prefix}_${t}.jpg`, await shot()); }
    await b.close(); return;
  }
  for (const job of jobs.split(',')) {
    const [a, z, out] = job.split(':');
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', FPS, '-i', '-',
      '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '28', '-pix_fmt', 'yuv420p', '-g', String(FPS * 2), '-an', out], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let f = +a; f < +z; f++) {
      await pg.evaluate(t => setT(t), f / +FPS);
      const buf = await shot();
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    }
    ff.stdin.end();
    const code = await new Promise(r => ff.on('close', r));
    if (code) { console.error('ffmpeg', code); process.exit(1); }
    process.stdout.write(`seg ${out.split('/').pop()} ok\n`);
  }
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
