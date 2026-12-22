// Copies the static site from the repository root into app/www, the folder Capacitor bundles into the iOS app.
// Only what the page serves goes in: the pages, the manifest, assets/ and fonts/ (the page reads the records from
// assets/institutions.js). The source data (institutions.json, data/), the report API (server/), the Worker, tools,
// tests and the reviewers' page (reports-admin.html) stay out.
import { cpSync, mkdirSync, rmSync, readdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const app = dirname(fileURLToPath(import.meta.url));
const root = join(app, '..');
const www = join(app, 'www');

const pages = readdirSync(root).filter((f) => f.endsWith('.html') && f !== 'reports-admin.html');
const files = [...pages, 'manifest.json'];
const dirs = ['assets', 'fonts'];

rmSync(www, { recursive: true, force: true });
mkdirSync(www);
for (const f of files) cpSync(join(root, f), join(www, f));
for (const d of dirs) cpSync(join(root, d), join(www, d), { recursive: true, filter: (src) => !src.endsWith('.DS_Store') });
console.log(`app/www: ${files.length} files, ${dirs.join(' and ')}`);
