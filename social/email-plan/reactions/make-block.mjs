// Usage: node make-block.mjs --slug memoirs-of-a-geisha --title "Memoirs of a Geisha" --author "Arthur Golden" --isbn 9780679781585 --cover https://... --post https://... [> out.html]
import { readFileSync } from 'node:fs';
const a = {};
for (let i = 2; i < process.argv.length; i += 2) a[process.argv[i].replace(/^--/, '')] = process.argv[i + 1] || '';
if (!/^[a-z0-9-]{1,80}$/.test(a.slug || '')) { console.error('--slug is required (a-z, 0-9, hyphens)'); process.exit(1); }
const e = encodeURIComponent;
const v = { SLUG: a.slug, TITLE: e(a.title || ''), AUTHOR: e(a.author || ''), ISBN: e(a.isbn || ''), COVER: e(a.cover || ''), POSTURL: e(a.post || '') };
let s = readFileSync(new URL('./block.html', import.meta.url), 'utf8');
for (const k in v) s = s.split('{' + k + '}').join(v[k]);
process.stdout.write(s);
