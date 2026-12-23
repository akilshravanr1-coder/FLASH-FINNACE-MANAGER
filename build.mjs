// build.mjs — Vercel build for Nova.
// Fetches the app from this repository (raw.githubusercontent, jsDelivr fallback,
// payload-guarded) and vendors ALL critical assets (React, Tailwind, Chart.js,
// Google Fonts) into public/ so the live site loads ONLY from Vercel's CDN.
// Visitor browsers no longer need GitHub/unpkg/Google reachability, and there is
// no document.write launcher layer anymore.
// If the app fetch fails, this script exits non-zero → the build fails →
// Vercel keeps the previous deployment serving (safe fallback).
import { writeFileSync, mkdirSync } from 'node:fs';

const REPO = 'akilshravanr1-coder/FLASH-FINNACE-MANAGER';
const BRANCH = 'arena/139e3c8b-flash-finnace-manager';
const PIN = '69a1159d8b1e354c8f4f99957aeae9a30a7a1e3b'; // jsDelivr fallback commit (clean accounts + tutorials + photos)
const UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36';

async function text(url, ua) {
  const r = await fetch(url, {
    headers: ua ? { 'user-agent': ua } : undefined,
    redirect: 'follow',
    cache: 'no-store',
  });
  if (!r.ok) throw new Error('HTTP ' + r.status);
  return r.text();
}

mkdirSync('public', { recursive: true });

// 1) The app itself — hard requirement.
let html = null;
const appSources = [
  'https://raw.githubusercontent.com/' + REPO + '/' + BRANCH + '/index.html',
  'https://cdn.jsdelivr.net/gh/' + REPO + '@' + PIN + '/index.html',
];
for (const src of appSources) {
  try {
    const t = await text(src);
    if (t.includes('nova-auth') && t.includes('ReactDOM')) {
      html = t;
      console.log('APP_OK ' + src);
      break;
    }
    console.error('APP_BAD_PAYLOAD ' + src);
  } catch (e) {
    console.error('APP_FETCH_FAIL ' + src + ' ' + e.message);
  }
}
if (!html) {
  console.error('FATAL: could not fetch the app from any source');
  process.exit(1);
}

// 2) Vendor critical scripts — best effort; on failure the CDN url stays in place.
const vendor = [
  ['https://unpkg.com/react@18/umd/react.production.min.js', 'vendor/react.js'],
  ['https://unpkg.com/react-dom@18/umd/react-dom.production.min.js', 'vendor/react-dom.js'],
  ['https://cdn.tailwindcss.com', 'vendor/tailwind.js'],
  ['https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.umd.min.js', 'vendor/chart.js'],
];
mkdirSync('public/vendor', { recursive: true });
let vOK = 0;
for (const [url, dest] of vendor) {
  try {
    const t = await text(url, UA);
    if (t.length < 2000) throw new Error('too small: ' + t.length);
    writeFileSync('public/' + dest, t);
    html = html.split(url).join('/' + dest);
    vOK++;
    console.log('VENDOR_OK ' + dest + ' ' + t.length);
  } catch (e) {
    console.error('VENDOR_FAIL ' + url + ' ' + e.message);
  }
}

// 3) Fonts — best effort; page falls back to system fonts if this fails.
const fontsCss =
  'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap';
try {
  let css = await text(fontsCss, UA);
  const urls = [...new Set(css.match(/https:\/\/fonts\.gstatic\.com\/[^\s)'"]+/g) || [])];
  mkdirSync('public/vendor/fonts', { recursive: true });
  let fOK = 0;
  for (const u of urls) {
    try {
      const r = await fetch(u, { headers: { 'user-agent': UA } });
      if (!r.ok) throw new Error('HTTP ' + r.status);
      const buf = Buffer.from(await r.arrayBuffer());
      const name = 'f' + fOK + '-' + (u.split('/').pop() || 'x').replace(/[^A-Za-z0-9._-]/g, '_');
      writeFileSync('public/vendor/fonts/' + name, buf);
      css = css.split(u).join('/vendor/fonts/' + name);
      fOK++;
    } catch (e) {
      console.error('FONT_FAIL ' + u + ' ' + e.message);
    }
  }
  writeFileSync('public/vendor/fonts.css', css);
  html = html.split(fontsCss).join('/vendor/fonts.css');
  html = html.split('<link rel="preconnect" href="https://fonts.googleapis.com">').join('');
  html = html.split('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>').join('');
  console.log('FONTS_OK ' + fOK + '/' + urls.length);
} catch (e) {
  console.error('FONTS_CSS_FAIL ' + e.message);
}

writeFileSync('public/index.html', html);
console.log('DONE bytes=' + html.length + ' vendored=' + vOK + '/' + vendor.length);
