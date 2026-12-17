import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const webDir = path.resolve(__dirname, '..');
const distDir = path.join(webDir, 'dist');
const docsDir = path.resolve(webDir, '..', 'docs');

if (!fs.existsSync(distDir)) {
  throw new Error(`Build directory not found: ${distDir}`);
}

const protectedEntries = new Set(['fundamentos-computacao', 'guia-c']);

// Clean only generated root build artifacts in docs/ without touching protected subdirectories
for (const entry of ['assets', 'data', 'wasm']) {
  const target = path.join(docsDir, entry);
  if (fs.existsSync(target)) {
    fs.rmSync(target, { recursive: true, force: true });
  }
}

for (const item of fs.readdirSync(distDir)) {
  if (protectedEntries.has(item)) continue;
  const src = path.join(distDir, item);
  const dest = path.join(docsDir, item);
  fs.cpSync(src, dest, { recursive: true, force: true });
}

console.log(`Published ${distDir} -> ${docsDir} (preserved: ${Array.from(protectedEntries).join(', ')})`);
