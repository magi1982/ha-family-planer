// Every pet name, form, look, food and care message has an English text, and German stays untouched.
// Names cut after 24 characters (as the server stores them) are translated too.
// Run: node tests/js/pets_en.js  (used by tests/test_pets_en.py)
const fs = require('fs'); const path = require('path');
const dir = path.join(__dirname, '../../frontend_src/pets');
global.window = {};
for (const f of ['pets_en', 'pets4', 'motion', 'tree', 'icons']) require(path.join(dir, `${f}.js`));
const { P4, FPTREE: TR, FPMOTION: M, FPICO: ICO, FPPETS_EN: EN } = window;
// words that are the same in both languages
const SAME = new Set(['Baby', 'Golden', 'Gold', 'Wild', 'Orange', 'Bigfoot', 'Start', 'Nest', 'Panda', 'Hamster', 'Otter', 'Axolotl', 'Pony', 'Koala', 'Flamingo',
  'Tiger', 'Pegasus', 'Kitsune', 'Yeti', 'Nessie', 'Wolpertinger']);
const names = new Set(); const feats = new Set();
for (const [k, name] of P4.LIST) {
  names.add(name);
  const walk = (nd) => { names.add(nd.name); names.add(String(nd.name).slice(0, 24)); (TR.feat(nd).match(/<i>.*?<\/i>/g) || []).forEach((x) => feats.add(x)); nd.kids.forEach(walk); };
  walk(TR.tree(k));
}
const texts = [...names, ...Object.values(TR.THEME_TXT), ...Object.values(TR.REQ), ...Object.values(TR.BADGE).map((b) => b[1]), ...Object.values(ICO.FNAME),
  ...Object.values(M.SPECIAL).map((s) => s.n), ...Object.values(M.ABIL).map((a) => a.n),
  ...Object.values(M.AB).flatMap((a) => Object.keys(a.fav || {}).slice(0, 2)).map((f) => f.charAt(0).toUpperCase() + f.slice(1)),
  ...[...fs.readFileSync(path.join(dir, 'care.js'), 'utf8').matchAll(/'([^'<>{}]*[A-ZÄÖÜ][a-zäöüA-ZÄÖÜ]{2,}[^'<>{}]*(?:!|[^\w\s'.()])[^'<>{}]*)'/g)].map((m) => m[1]).filter((x) => /[!😄🍎💧⚡✨🫧]/u.test(x))];
const bad = [];
const German = /[äöüÄÖÜ]|(^|[ -])(Glut|Tau|Mond|Moos|Zucker|Wolken|Leucht|Stern|Weiss|weiss|Fuchs|Katze|Hund|Hase|Maus|Drache|Eule|Ente|Biene|Reh|Robbe|der|die|das|auf|vom)($|[ -])/;
EN.use('de'); for (const x of texts) if (EN.tr(x) !== x) bad.push(`changed in German: ${x}`);
EN.use('en');
for (const x of texts) { const y = EN.tr(x); if ((y === x && !SAME.has(x)) || German.test(y)) bad.push(`no English text: ${x} -> ${y}`); }
for (const [k] of P4.LIST) { const walk = (nd) => { (TR.feat(nd).match(/<i>.*?<\/i>/g) || []).forEach((f) => { if (German.test(f) || feats.has(f) && f !== '<i>Horn</i>') bad.push(`look not translated: ${f}`); }); nd.kids.forEach(walk); }; walk(TR.tree(k)); }
// a pet stored with its German name is still found on its own way while the planer runs in English
const t = TR.tree('fuchs'); const nd = t.kids[0].kids[0];
if (nd && TR.nodeAt(t, TR.pathOf(t, { kind: 'fuchs', step: 2, name: String(nd.name).slice(0, 24) })).name !== nd.name) bad.push('way not found');
if (bad.length) { console.error([...new Set(bad)].slice(0, 40).join('\n')); console.error(`${bad.length} problems`); process.exit(1); }
console.log(`ok: ${new Set(texts).size} texts`);
