import { copyFile, lstat, mkdir, readFile, readdir, realpath, rm, writeFile } from 'node:fs/promises';
import { basename, dirname, extname, join, resolve, sep } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = await realpath(fileURLToPath(new URL('..', import.meta.url)));
const output = resolve(root, 'dist');
const assetsRoot = join(root, 'assets');
const extensions = new Set(['.html', '.css', '.js', '.svg', '.png', '.jpg', '.jpeg', '.webp', '.webm', '.mp4', '.txt', '.xml']);

// Only this fixed generated directory may be cleared, never an alternate/symlinked target.
if (dirname(output) !== root || basename(output) !== 'dist') throw new Error('Unexpected release directory');
const previous = await lstat(output).catch((error) => {
  if (error.code !== 'ENOENT') throw error;
  return null;
});
if (previous) {
  if (!previous.isDirectory() || previous.isSymbolicLink() || await realpath(output) !== output) {
    throw new Error('Release output must be a regular directory within this checkout');
  }
  await rm(output, { recursive: true });
}
await mkdir(output);

// Only the existing static tree is public; never copy source scripts, docs or credentials.
async function copyStaticTree(source, destination) {
  await mkdir(destination, { recursive: true });
  for (const entry of await readdir(source, { withFileTypes: true })) {
    if (entry.name.startsWith('.') || entry.isSymbolicLink()) throw new Error(`Unsupported public entry: ${entry.name}`);
    const from = join(source, entry.name);
    const to = join(destination, entry.name);
    if (entry.isDirectory()) await copyStaticTree(from, to);
    else if (entry.isFile() && extensions.has(extname(entry.name))) await copyFile(from, to);
    else throw new Error(`Unsupported public file: ${entry.name}`);
  }
}
await copyStaticTree(join(root, 'public'), output);

const requiredAssets = new Set();
function namespaceAssets(text) {
  return text.replace(/(["'])assets\/([^"'?#]+)([?#][^"']*)?\1/g, (_, quote, name, suffix = '') => {
    requiredAssets.add(name);
    return `${quote}redesign-assets/${name}${suffix}${quote}`;
  });
}
for (const name of ['index.html', 'styles.css']) {
  const content = namespaceAssets(await readFile(join(root, name), 'utf8'));
  await writeFile(join(output, name), content);
}
await copyFile(join(root, 'script.js'), join(output, 'script.js'));

for (const name of requiredAssets) {
  const source = resolve(assetsRoot, name);
  if (!source.startsWith(assetsRoot + sep) || await realpath(source) !== source || !(await lstat(source)).isFile()) {
    throw new Error(`Invalid release asset: ${name}`);
  }
  const destination = join(output, 'redesign-assets', name);
  await mkdir(dirname(destination), { recursive: true });
  await copyFile(source, destination);
}
console.log(`Built redesigned homepage with ${requiredAssets.size} assets; legacy routes preserved in dist/.`);
