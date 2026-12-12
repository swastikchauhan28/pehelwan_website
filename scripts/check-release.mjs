import assert from 'node:assert/strict';
import { readFile, readdir, stat } from 'node:fs/promises';
import { join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = fileURLToPath(new URL('..', import.meta.url));
const output = resolve(root, 'dist');
async function filesAt(directory, relative = '') {
  const paths = [];
  for (const entry of await readdir(join(directory, relative), { withFileTypes: true })) {
    const name = join(relative, entry.name);
    assert(!entry.isSymbolicLink(), `Output symlink: ${name}`);
    if (entry.isDirectory()) paths.push(...await filesAt(directory, name));
    else paths.push(name);
  }
  return paths;
}
const outputFiles = await filesAt(output);
assert(outputFiles.every((name) => !/(^|[\\/])(?:docs|scripts|\.git|\.env|node_modules)([\\/.]|$)/.test(name)), 'Private source in release');
assert(!outputFiles.some((name) => /\.(?:md|py|mjs|cjs|zip|diff)$/.test(name)), 'Non-public artifact in release');

const sourceHtml = await readFile(join(root, 'index.html'), 'utf8');
const html = await readFile(join(output, 'index.html'), 'utf8');
assert.equal(html, sourceHtml.replace(/(["'])assets\//g, '$1redesign-assets/'), 'Homepage differs from reviewed source');
assert(html.includes('Talk to the team') && html.includes('About us'), 'Latest footer/CTA missing');
assert(!/https:\/\/www\.mamaapp\.live\/(?:contact|our-journey)/.test(html), 'About or use-case action leaves Pehelwan');
assert(html.includes('id="about"') && html.includes('id="discuss"'), 'Internal About or Discuss target missing');
assert(html.includes('action="https://formsubmit.co/ajax/updates@mamaapp.live"'), 'Approved form delivery endpoint missing');
assert(!html.includes('action="https://formsubmit.co/ajax/info@mamaapp.live"'), 'Old inaccessible inbox remains configured');
assert(!html.includes('id="interest-privacy"') && !html.includes('aria-describedby="interest-privacy"'), 'Removed form disclosure remains');
assert(html.includes('id="interest-form"') && html.includes('id="interest-feedback"'), 'Written interest form missing');
const interestForm = html.match(/<form\b[^>]*id="interest-form"[^>]*>[\s\S]*?<\/form>/)?.[0] ?? '';
assert(interestForm.includes('href="/privacy.html"') && interestForm.includes('href="/terms.html"'), 'Registration policy links missing');
assert(html.includes('rel="icon" href="redesign-assets/pehelwan-dark-badge-2026.png" type="image/png"'), 'Dark badge tab logo missing');
assert((html.match(/src="redesign-assets\/pehelwan-dark-badge-2026\.png"/g) || []).length === 2, 'Header and footer must use the dark badge');
assert(!html.includes('class="brand-credit"') && html.includes('aria-label="Pehelwan, back to top"'), 'Header company credit remains');
assert(!html.includes('pehelwan-circular-mark-2026.png') && !html.includes('pehelwan-mark-2026.jpeg') && !html.includes('pehelwan-logo.jpeg') && !html.includes('pehelwan-favicon.svg'), 'Old logo remains visible');
assert(html.includes('https://pehelwan.live/redesign-assets/pehelwan-farm-utility-vehicle.png'), 'Wrong social image');
for (const name of ['privacy.html', 'terms.html']) {
  const legalPage = await readFile(join(output, name), 'utf8');
  assert(legalPage.includes('Shanik AG Private Limited') && legalPage.includes('href="/"'), `Incomplete legal page: ${name}`);
}
assert.equal((html.match(/<video\b/g) || []).length, 7, 'Missing video');
assert.deepEqual(await readFile(join(output, 'script.js')), await readFile(join(root, 'script.js')));

let references = 0;
for (const name of ['index.html', 'styles.css']) {
  const text = await readFile(join(output, name), 'utf8');
  const matches = name.endsWith('.html') ? text.matchAll(/\b(?:src|href|poster)="([^"]+)"/g) : text.matchAll(/url\(["']?([^"')]+)["']?\)/g);
  for (const match of matches) {
    const link = match[1];
    if (/^(?:#|https?:|tel:|mailto:|data:|\/\/)/.test(link)) continue;
    const path = link.split(/[?#]/)[0];
    assert((await stat(join(output, path))).isFile(), `Missing release reference: ${link}`);
    references++;
  }
}
let preserved = 0;
for (const name of await filesAt(join(root, 'public'))) {
  if (name === 'index.html') continue;
  assert.deepEqual(await readFile(join(output, name)), await readFile(join(root, 'public', name)), `Changed legacy file: ${name}`);
  preserved++;
}
for (const name of await filesAt(join(output, 'redesign-assets'))) {
  assert.deepEqual(await readFile(join(output, 'redesign-assets', name)), await readFile(join(root, 'assets', name)), `Changed redesigned asset: ${name}`);
}
console.log(`Release passed: ${references} local references, 7 videos, ${preserved} legacy files unchanged, no private source artifacts.`);
