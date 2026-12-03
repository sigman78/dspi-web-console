// Records a staged mock tour (Room, Tune, Program, Setup, back to Room) as a
// timestamped JPEG frame sequence (CDP screencast), the raw footage for the
// landing-page background video. Writes presses.json with each key press time.
// Usage: node scripts/promo/record.mjs <outDir>
import { spawn, execSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { chromium } from 'playwright-core';

const out = path.resolve(process.argv[2] ?? 'promo-frames');
const PORT = 5193;
const URL = `http://localhost:${PORT}/?mock`;
// The app's design size, rendered at 1920x1080 device pixels.
const W = 1440, H = 810, DPR = 4 / 3;
fs.mkdirSync(out, { recursive: true });

const vite = spawn(process.execPath, ['node_modules/vite/bin/vite.js', '--port', String(PORT), '--strictPort'], { stdio: 'ignore' });
const killVite = () => { try { execSync(`taskkill /T /F /PID ${vite.pid}`, { stdio: 'ignore' }); } catch { /* already gone */ } };
process.on('exit', killVite);

async function waitUp() {
  for (let i = 0; i < 120; i++) {
    try { if ((await fetch(URL)).ok) return; } catch { /* not up yet */ }
    await new Promise((r) => setTimeout(r, 500));
  }
  throw new Error('vite did not start');
}

try {
  await waitUp();
  const browser = await chromium.launch({ channel: 'msedge' });
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: DPR, colorScheme: 'dark' });
  await page.goto(URL, { timeout: 120_000 });
  // A cold Vite dep-optimizer pass reloads the page once; let it settle first.
  await page.waitForLoadState('networkidle');
  await page.waitForTimeout(4000);
  const stage = fs.readFileSync(path.join(import.meta.dirname, 'stage.js'), 'utf8');
  console.log(await page.evaluate(`(${stage.replace(/^\/\/.*\n/gm, '')})()`));
  await page.keyboard.press('Alt+Digit1');
  await page.mouse.move(W - 1, H - 1);
  await page.waitForTimeout(7000);

  const cdp = await page.context().newCDPSession(page);
  const stamps = [];
  cdp.on('Page.screencastFrame', async ({ data, metadata, sessionId }) => {
    const name = `f${String(stamps.length).padStart(5, '0')}.jpg`;
    stamps.push({ name, t: metadata.timestamp });
    fs.writeFileSync(path.join(out, name), Buffer.from(data, 'base64'));
    await cdp.send('Page.screencastFrameAck', { sessionId }).catch(() => {});
  });
  const go = (n) => page.keyboard.press(`Alt+Digit${n}`);
  const pick = async (label) => {
    try { await page.getByText(label, { exact: true }).first().click({ timeout: 1500 }); } catch { console.warn('no', label); }
    await page.mouse.move(W - 1, H - 1);
  };
  // Six 4 s shots; each key press leads its bar line by the page's render
  // delay, so the visible switch lands on the beat. [at, label, action];
  // the last entry only marks the end.
  const timeline = [
    [3.62, 'tune', () => go(2)],
    [7.88, 'tune-tweeter', () => pick('Tweeter L')],
    [11.92, 'program', () => go(3)],
    [15.9, 'setup', () => go(4)],
    [19.92, 'room', () => go(1)],
    [25.2, 'end', null],
  ];
  let wall0 = 0;
  const firstFrame = new Promise((r) => cdp.once('Page.screencastFrame', () => { wall0 = Date.now(); r(); }));
  await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 95, maxWidth: W * DPR, maxHeight: H * DPR, everyNthFrame: 1 });
  await firstFrame;
  const presses = [];
  for (const [at, label, act] of timeline) {
    const wait = wall0 + at * 1000 - Date.now();
    if (wait > 0) await page.waitForTimeout(wait);
    presses.push({ label, t: (Date.now() - wall0) / 1000 });
    if (act) await act();
  }
  fs.writeFileSync(path.join(out, 'presses.json'), JSON.stringify(presses, null, 2));
  await cdp.send('Page.stopScreencast');
  await browser.close();

  // ffmpeg concat list with per-frame durations, for a constant-rate re-time.
  const lines = ['ffconcat version 1.0'];
  stamps.forEach((s, i) => {
    const next = stamps[i + 1]?.t ?? s.t + 1 / 30;
    lines.push(`file ${s.name}`, `duration ${(next - s.t).toFixed(4)}`);
  });
  fs.writeFileSync(path.join(out, 'frames.ffconcat'), lines.join('\n') + '\n');
  const span = stamps.length ? stamps.at(-1).t - stamps[0].t : 0;
  console.log(`${stamps.length} frames over ${span.toFixed(2)} s (${(stamps.length / span).toFixed(1)} fps)`);
} finally {
  killVite();
}
