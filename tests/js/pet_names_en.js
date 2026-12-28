// Every German word the pet graphics can show has an English one (frontend_src/pets/names_en.js).
// Run: node tests/js/pet_names_en.js  (used by tests/test_pets_english.py)
const fs = require('fs'); const path = require('path');
const dir = path.join(__dirname, '../../frontend_src/pets');
global.window = {};
['names_en', 'pets4', 'tree', 'icons'].forEach((f) => require(path.join(dir, `${f}.js`)));
const { P4, FPTREE: TR, FPICO: ICO, FPEN: EN } = window; const missing = new Set(); let n = 0;
const need = (s) => { if (s == null || s === '') return; n += 1; if (EN.find(String(s)) == null) missing.add(s); };
P4.LIST.forEach(([k, name]) => { need(name); const walk = (nd) => { need(nd.name); need(TR.REQ[nd.kind]); nd.kids.forEach(walk); }; walk(TR.tree(k)); });
[P4.MORPH_TXT, P4.UNDER_TXT, P4.BACK_TXT, P4.AURA_TXT, P4.TRAIT_TXT, TR.THEME_TXT, ICO.FNAME].forEach((o) => Object.values(o).forEach(need));
Object.values(P4.SKIN).forEach((x) => need(x[0])); Object.values(TR.BADGE).forEach((x) => need(x[1]));
// texts written straight into the code: messages of the care scene, column heads, moves, abilities, speech bubbles
const words = (file, re) => { const src = fs.readFileSync(path.join(dir, file), 'utf8'); for (const m of src.matchAll(re)) if (/[A-Za-zäöüÄÖÜ]{3,}/.test(m[1])) need(m[1]); };
words('care.js', /this\.(?:msg|fx)\('([^']+)'/g); words('care.js', /evolve\([^;]*?, '([^']+)'\)/g); words('care.js', /E\('([^']+)'\)/g); words('tree.js', /\bE\('([^']+)'\)/g);
const list = (src, name) => (new RegExp(`const ${name} = \\[([^\\]]*)\\]`).exec(src) || ['', ''])[1].match(/'[^']*'/g).map((x) => x.slice(1, -1));
const tree = fs.readFileSync(path.join(dir, 'tree.js'), 'utf8'); [...list(tree, 'COLS'), ...list(tree, 'COLREQ')].forEach(need);
words('motion.js', /\{ n: '([^']+)', (?:t|every):/g); words('motion.js', /bubble\('([^']+)'/g);
const motion = fs.readFileSync(path.join(dir, 'motion.js'), 'utf8');
new Set([...motion.matchAll(/fav: \{([^}]*)\}/g)].flatMap((m) => m[1].split(',').map((x) => x.split(':')[0].trim()))).forEach((f) => need(f === 'huegel' ? 'Hügel' : f[0].toUpperCase() + f.slice(1)));
if (missing.size) { console.log(`no English for: ${[...missing].join(' | ')}`); process.exit(1); }
// German stays German, English is only used when the page says so
if (EN.tr('Fuchs') !== 'Fuchs') throw new Error('German changed');
window.__fpLang = 'en';
const same = { Fuchs: 'Fox', 'Glut-Fuchs': 'Ember Fox', 'Leucht-Wellen-Ente II': 'Glowing Wave Duck II', 'Rosé-Goldfell-Katze': 'Rose gold-fur Cat', 'Silberfuchs · Locke': 'Silver fox · Curl', 'Ein eigener Name': 'Ein eigener Name', 'my-pet': 'my-pet' };
Object.entries(same).forEach(([de, en]) => { if (EN.tr(de) !== en) throw new Error(`${de} -> ${EN.tr(de)} instead of ${en}`); });
console.log(`${n} words ok`);
