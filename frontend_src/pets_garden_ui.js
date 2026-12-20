// Tierchen part 3 on the Tierchen page: the daily wish, the family wish tree, the 5 homes ("Lieblingsplätze"),
// decorations in the garden and the shop tab. pets_ui.js mixes these methods into its page (window.FPGARDENUI(helpers)).
// The browser only sends what the child wants; the server checks prices, stars, material, places and drops.
(() => {
  const PLACES = ['teich', 'kletter', 'stein', 'wiese', 'hoehle'];
  const PICO = { teich: '🪷', kletter: '🌳', stein: '🥚', wiese: '🐰', hoehle: '🐉' };
  const MICO = { holz: '🪵', steine: '🪨', moos: '🌿', sand: '⏳' };
  const TOYS = ['ball', 'wolle', 'blasen', 'buerste', 'kissen', 'laterne', 'frisbee', 'trampolin', 'rutschbahn'];
  const TOY_EMO = { frisbee: '🥏', trampolin: '🤸', rutschbahn: '🛝' };
  const TX = {
    de: { tab: '🛒 Laden',
      wish: { line: '💭 {n} wünscht sich heute {w}.', done: '✓ {n} hat sich riesig über den Wunsch gefreut!', go: 'Hingehen', yay: '💭 Wunsch erfüllt! {n} hüpft vor Freude.',
        w: { spielen: 'zu spielen', essen: 'etwas zu essen', trinken: 'etwas zu trinken', baden: 'ein Bad', leckerli: 'ein Leckerli' },
        me: { spielen: 'Ich möchte spielen!', essen: 'Ich habe Hunger auf etwas Feines!', trinken: 'Ich möchte etwas trinken!', baden: 'Ich möchte baden!', leckerli: 'Ich möchte ein Leckerli!' }, thanks: 'Juhuu, danke!', hint: 'Wunsch' },
      tree: { title: '🌳 Wunschbaum der Familie', stage: 'Stufe {s} von 10', full: 'Der Wunschbaum ist gross! Jeden Monat mit Ämtli gibt es eine goldene Frucht.',
        how: 'Ämtli = 2 💧 · Pflegen = 1 💧. Alle Kinder giessen zusammen.', today: 'Heute gegossen', gift: '🎁 Bei Stufe {s} bekommt jedes Kind: {i}',
        claim: '🎁 Abholen', got: '🎁 Du hast bekommen: {i}', fruit: 'goldene Frucht +{n} ⭐', none: 'noch nichts' },
      pl: { title: '🏡 Lieblingsplätze', hint: 'Hier wohnen deine Tierchen. Jede Stufe = 1 Platz mehr. Gebaut wird mit Material von Ausflügen.',
        name: { teich: 'Teich', kletter: 'Kletterbaum', stein: 'Sonnenstein', wiese: 'Hasenhügel', hoehle: 'Höhle' },
        what: { teich: 'Für Schwimmer · weniger Durst', kletter: 'Für Flieger und Kletterer', stein: 'Kinderstube: Eier wachsen schneller', wiese: 'Für Bodentiere · weniger Hunger', hoehle: 'Für Drachen und Fabelwesen · ab und zu 1 Stein' },
        build: 'Bauen · {c} {m}', up: 'Ausbauen · {c} {m}', have: 'Du hast {h}', done: '✓ Fertig gebaut', lives: 'Wohnt hier: {n}', empty: 'Noch niemand da', built: '🔨 Gebaut! Stufe {s}.' },
      deco: { title: '🪴 Deko im Garten', move: 'Verschieben', store: 'Wegräumen', put: 'Aufstellen', tap: '{n}: Tippe auf eine grüne Stelle oder zieh es mit dem Finger hin.', cancel: 'Abbrechen',
        placed: '✓ {n} steht jetzt im Garten.', stored: '✓ {n} ist im Rucksack.', putIn: '🏡 Im Garten aufstellen' },
      shop: { offer: '✨ Angebot der Woche', left: 'noch {n} Tage', left1: 'nur noch heute', season: 'Nur diese Woche!', off: '20 % günstiger', buy: 'Kaufen · {p} ⭐', craft: 'Basteln · {m}',
        miss: 'Dir fehlen {n} ⭐', chips: { spiel: 'Spielzeug', garten: 'Garten', aus: 'Ausflüge', mehr: 'Mehr' }, emptyAll: 'Alles gekauft! Nächste Woche gibt es neue Deko.',
        none: 'Hier hast du schon alles.', bought: '✓ {n} gekauft!', boughtDeco: '✓ {n} steht jetzt im Garten. Im Garten-Tab kannst du es verschieben.', more: 'Verkaufen kannst du im 🎒 Rucksack (Material, Samen) und im 📖 Album (Doppelte).',
        craftHint: 'Basteln = mit Material statt ⭐.', care: 'Pflege', trip: 'Für Ausflüge' },
      err: { no_material: 'Dafür hast du zu wenig Material.', built: 'Das ist schon fertig gebaut.', bad_place: 'Diesen Platz gibt es nicht.', bad_spot: 'Dort geht es nicht. Such eine freie grüne Stelle.',
        nothing_to_claim: 'Im Moment gibt es nichts abzuholen.', bag_full: 'Dein Rucksack ist voll. Das Geschenk wartet, bis wieder Platz ist.', shop_off: 'Der Laden ist ausgeschaltet.', tree_off: 'Der Wunschbaum ist ausgeschaltet.', no_points: 'Dafür hast du zu wenig ⭐.',
        have_it: 'Das hast du schon.', not_for_sale: 'Das gibt es gerade nicht zu kaufen.', no_item: 'Das hast du nicht.' } },
    en: { tab: '🛒 Shop',
      wish: { line: '💭 Today {n} wishes {w}.', done: '✓ {n} loved that the wish came true!', go: 'Go there', yay: '💭 Wish came true! {n} hops with joy.',
        w: { spielen: 'to play', essen: 'something to eat', trinken: 'something to drink', baden: 'a bath', leckerli: 'a treat' },
        me: { spielen: 'I want to play!', essen: 'I fancy something to eat!', trinken: 'I want a drink!', baden: 'I want a bath!', leckerli: 'I want a treat!' }, thanks: 'Yay, thank you!', hint: 'Wish' },
      tree: { title: '🌳 Family wish tree', stage: 'Stage {s} of 10', full: 'The wish tree is big! Every month with chores there is a golden fruit.',
        how: 'Chore = 2 💧 · care = 1 💧. All children water it together.', today: 'Watered today', gift: '🎁 At stage {s} every child gets: {i}',
        claim: '🎁 Pick up', got: '🎁 You got: {i}', fruit: 'golden fruit +{n} ⭐', none: 'nothing yet' },
      pl: { title: '🏡 Favourite places', hint: 'Your pets live here. Every stage = room for 1 more. You build with material from trips.',
        name: { teich: 'Pond', kletter: 'Climbing tree', stein: 'Sun stone', wiese: 'Bunny hill', hoehle: 'Cave' },
        what: { teich: 'For swimmers · less thirst', kletter: 'For fliers and climbers', stein: 'Nursery: eggs grow faster', wiese: 'For ground animals · less hunger', hoehle: 'For dragons and fable pets · now and then 1 stone' },
        build: 'Build · {c} {m}', up: 'Upgrade · {c} {m}', have: 'You have {h}', done: '✓ Fully built', lives: 'Lives here: {n}', empty: 'Nobody here yet', built: '🔨 Built! Stage {s}.' },
      deco: { title: '🪴 Decoration in the garden', move: 'Move', store: 'Put away', put: 'Put up', tap: '{n}: tap a green spot or drag it there with your finger.', cancel: 'Cancel',
        placed: '✓ {n} stands in the garden now.', stored: '✓ {n} is in the backpack.', putIn: '🏡 Put it in the garden' },
      shop: { offer: '✨ Offer of the week', left: '{n} days left', left1: 'only today', season: 'This week only!', off: '20 % cheaper', buy: 'Buy · {p} ⭐', craft: 'Craft · {m}',
        miss: 'You need {n} ⭐ more', chips: { spiel: 'Toys', garten: 'Garden', aus: 'Trips', mehr: 'More' }, emptyAll: 'You have everything! Next week there is new decoration.',
        none: 'You have everything here.', bought: '✓ Bought {n}!', boughtDeco: '✓ {n} stands in the garden now. Move it in the garden tab.', more: 'Sell things in the 🎒 backpack (material, seeds) and in the 📖 album (duplicates).',
        craftHint: 'Craft = with material instead of ⭐.', care: 'Care', trip: 'For trips' },
      err: { no_material: 'You do not have enough material.', built: 'This is fully built already.', bad_place: 'This place does not exist.', bad_spot: 'Not there. Find a free green spot.',
        nothing_to_claim: 'There is nothing to pick up right now.', bag_full: 'Your backpack is full. The present waits until there is room.', shop_off: 'The shop is switched off.', tree_off: 'The wish tree is switched off.', no_points: 'You do not have enough ⭐.',
        have_it: 'You have this already.', not_for_sale: 'This is not for sale right now.', no_item: 'You do not have this.' } },
  };
  // the grown wish tree is a big drawing: draw it once per stage and season
  const TREE_SVG = new Map();
  // measured size per stage (getBBox): the small tree is not lost in a big empty box, the big one is never cut
  const TREE_BOX = [0, [188, 63], [206, 100], [232, 114], [261, 163], [285, 218], [307, 268], [327, 301], [382, 341], [405, 378], [429, 388]];
  const treeFit = (svg, s) => { const [w, h] = TREE_BOX[Math.max(1, Math.min(10, s))]; const W = Math.max(300, w + 24); const H = Math.max(170, h) + 16; return svg.replace(/viewBox="[^"]*" width="\d+" height="\d+"/, `viewBox="${-W / 2} ${24 - H} ${W} ${H}" width="${W}" height="${H}"`); };

  window.FPGARDENUI = (H) => {
    const { esc, call, fmt, L, titleOf, modal, errMsg } = H;
    const T = (lang) => TX[lang === 'en' ? 'en' : 'de'];
    const gerr = (g, t, e) => g.err[String((e && e.code) || '').replace(/^pet_/, '')] || errMsg(t, e);
    const seaOf = (iso) => { const m = Number(String(iso || '').slice(5, 7)) || new Date().getMonth() + 1; return m >= 3 && m <= 5 ? 'fruehling' : m <= 8 && m >= 6 ? 'sommer' : m >= 9 && m <= 11 ? 'herbst' : 'winter'; };
    const pic = (k, n) => {
      const G = L() && L().GARDEN; if (G && G.has(k)) return `<span class="gpic" style="width:${n}px;height:${n}px">${G.thing(k, n)}</span>`;
      const I = L() && L().ICO; if (I && I.ICO[k]) return I.icoB(k, n);
      return `<span class="gpic emo" style="width:${n}px;height:${n}px;font-size:${Math.round(n * 0.62)}px">${TOY_EMO[k] || '🎁'}</span>`;
    };
    // garden things have very different sizes (a sled is flat, a lighthouse is tall): fit each picture to what is drawn
    const fit = (root) => root.querySelectorAll('.gpic svg:not([data-fit])').forEach((v) => {
      try { const b = v.getBBox(); if (!b.width) return; const m = Math.max(b.width, b.height) * 1.14; v.setAttribute('viewBox', `${b.x + b.width / 2 - m / 2} ${b.y + b.height / 2 - m / 2} ${m} ${m}`); v.setAttribute('data-fit', '1'); } catch (e) { /* not drawn yet */ }
    });
    const mats = (m) => Object.entries(m || {}).map(([k, n]) => `${n} ${MICO[k] || k}`).join(' ');
    // the message sits on the page body: a new snapshot redraws the card and must not wipe it away
    const say = (text) => { const d = document.createElement('div'); d.setAttribute('role', 'status'); d.textContent = text;
      Object.assign(d.style, { position: 'fixed', left: '50%', top: '38%', transform: 'translateX(-50%)', zIndex: '9500', background: '#11141a', color: '#fff', border: '1px solid #F5C542', borderRadius: '12px', padding: '12px 16px', font: '600 15px system-ui', maxWidth: '90vw', textAlign: 'center', boxShadow: '0 6px 24px rgba(0,0,0,.6)' });
      document.body.appendChild(d); setTimeout(() => d.remove(), 3200); };
    const glass = (frac, gold) => {
      const h = Math.round(70 * Math.max(0, Math.min(1, frac)));
      return `<svg viewBox="0 0 60 92" width="60" height="92" aria-hidden="true"><path d="M8 6 h44 l-4 78 q-1 6 -7 6 h-22 q-6 0 -7 -6z" fill="#ffffff14" stroke="#9fd3f5" stroke-width="3"/><clipPath id="gq"><path d="M10 8 h40 l-4 76 q-1 4 -5 4 h-22 q-4 0 -5 -4z"/></clipPath><rect x="0" y="${88 - h}" width="60" height="${h}" fill="${gold ? '#FFC83D' : '#4FB3E8'}" clip-path="url(#gq)"/>${h > 6 ? `<path d="M10 ${88 - h} q10 -4 20 0 t20 0" stroke="#ffffff99" stroke-width="2" fill="none" clip-path="url(#gq)"/>` : ''}<path d="M30 ${Math.max(14, 80 - h)} q-7 9 0 13 q7 -4 0 -13z" fill="#fff" opacity=".8"/></svg>`;
    };
    const CSS = `.twish{position:absolute;top:34px;left:50%;transform:translateX(-50%);z-index:3;max-width:88%;padding:8px 14px;border-radius:16px;background:#fff;color:#2a2340;font:700 14.5px system-ui;box-shadow:0 4px 14px #0006;animation:twin .35s ease-out}.twish::after{content:'';position:absolute;left:50%;bottom:-9px;margin-left:-9px;border:9px solid transparent;border-bottom:0;border-top-color:#fff}.twish.yay{background:#69C350;color:#10200c}.twish.yay::after{border-top-color:#69C350}@keyframes twin{from{opacity:0;transform:translate(-50%,8px)}}@media (prefers-reduced-motion:reduce){.twish{animation:none}}.thing.wishme{border-color:#B58CFF;box-shadow:0 0 0 2px #B58CFF,0 0 14px #B58CFF88}.thing.wishme::before{content:'💭';position:absolute;left:4px;top:2px;font-size:15px}.gwish{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin:0 0 8px;padding:8px 12px;border-radius:12px;background:color-mix(in srgb,#B58CFF 16%,var(--fp-bg1,#232831));border:1px solid color-mix(in srgb,#B58CFF 45%,transparent);font:600 14px system-ui;color:var(--fp-text,#eef1f5)}.gwish span{flex:1;min-width:180px}.gwish.done{background:color-mix(in srgb,#69C350 14%,var(--fp-bg1,#232831));border-color:color-mix(in srgb,#69C350 45%,transparent)}
.gx{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:10px}@media (max-width:760px){.gx{grid-template-columns:1fr}}
.gx .tile{margin:0}.wtr{display:grid;grid-template-columns:minmax(0,1.2fr) auto minmax(0,1fr);gap:10px;align-items:center}@media (max-width:520px){.wtr{grid-template-columns:1fr auto}.wtr .wti{grid-column:1/-1}}
.wtr .wts svg{width:100%;height:auto;max-height:200px;display:block}.wtr .wtg{display:flex;flex-direction:column;align-items:center;gap:2px;font:700 12px system-ui;color:var(--fp-text2,#9aa3b2)}
.wti{display:flex;flex-direction:column;gap:6px;font-size:13px;color:var(--fp-text,#eef1f5)}.wti .kids{display:flex;flex-wrap:wrap;gap:4px}.wti .kids span{background:var(--fp-bg3,#2c323d);border-radius:999px;padding:3px 9px;font:600 12.5px system-ui}
.gbtn{min-height:44px;border-radius:12px;border:0;background:#69C350;color:#10200c;font:800 14px system-ui;cursor:pointer;padding:0 16px}.gbtn[disabled]{background:var(--fp-bg3,#2c323d);color:var(--fp-text2,#9aa3b2);cursor:default}
.gbtn.sec2{background:var(--fp-bg3,#2c323d);color:var(--fp-text,#eef1f5);border:1px solid var(--fp-line,#2f3541)}.gbtn.sec2[disabled]{opacity:.5}.gbtn.gold{background:#F5C542;color:#141414}
.gpl{display:flex;flex-direction:column;gap:8px}.gpr{display:grid;grid-template-columns:40px minmax(0,1fr) auto;gap:10px;align-items:center;padding:8px;border-radius:12px;background:var(--fp-bg1,#232831);border:1px solid var(--fp-line,#2f3541)}
.gpr .pi{font-size:26px;text-align:center}.gpr b{font:700 14px system-ui;display:flex;align-items:center;gap:6px}.gpr small{display:block;color:var(--fp-text2,#9aa3b2);font-size:12px;line-height:1.3}
.dots3{display:inline-flex;gap:3px}.dots3 i{width:9px;height:9px;border-radius:50%;background:var(--fp-bg3,#2c323d);border:1px solid var(--fp-line,#3a404c)}.dots3 i.on{background:#69C350;border-color:#69C350}
.gpr .ga{display:flex;flex-direction:column;align-items:flex-end;gap:2px}.gpr .ga small{text-align:right}@media (max-width:520px){.gpr{grid-template-columns:34px minmax(0,1fr)}.gpr .ga{grid-column:1/-1;align-items:stretch}.gpr .ga small{text-align:left}}
.gdk{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px}.gdk>div{display:flex;flex-direction:column;align-items:center;gap:4px;padding:8px;border-radius:12px;background:var(--fp-bg1,#232831);border:1px solid var(--fp-line,#2f3541);text-align:center;font:700 13px system-ui}.gdk .row2{display:flex;flex-wrap:wrap;justify-content:center;gap:6px}.gdk .gbtn{min-height:44px;padding:0 10px;font-size:12.5px}
.gpic{display:inline-flex;align-items:center;justify-content:center}.gpic svg{width:100%;height:100%}
.gplace{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin:0 0 8px;padding:8px 12px;border-radius:12px;background:color-mix(in srgb,#F5C542 18%,var(--fp-bg1,#232831));border:1px solid #F5C542;font:700 14px system-ui}.gplace span{flex:1}
.gw{position:relative}.govl{position:absolute;z-index:900;cursor:crosshair;touch-action:none}.govl>svg{width:100%;height:100%;display:block}.dghost{position:absolute;pointer-events:none;transform:translate(-50%,-92%);transition:filter .15s;display:none}.dghost .gpic{display:block;width:100%!important;height:100%!important;background:none!important;border:0!important}.dghost .gpic svg{width:100%;height:100%}.dghost::after{content:'';position:absolute;left:15%;right:15%;bottom:-6%;height:16%;border-radius:50%;background:#69C350;opacity:.55;z-index:-1}.dghost.no{filter:grayscale(.6) opacity(.75)}.dghost.no::after{background:#ff5252}@keyframes gpulse{0%,100%{opacity:.25}50%{opacity:.45}}.govl .okz{animation:gpulse 1.6s ease-in-out infinite}@media (prefers-reduced-motion:reduce){.govl .okz{animation:none}}
.shop-off{display:grid;grid-template-columns:auto minmax(0,1fr);gap:14px;align-items:center}.shop-off .gpic{background:color-mix(in srgb,#F5C542 16%,var(--fp-bg1,#232831));border-radius:18px}.shop-off h3{margin:0 0 2px;font:800 18px system-ui}.shop-off .when{display:inline-block;font:700 12.5px system-ui;background:#F5C542;color:#141414;border-radius:6px;padding:2px 8px}.shop-off .acts2{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}
.sgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px}.sitem{display:flex;flex-direction:column;align-items:center;gap:4px;padding:10px 8px;border-radius:12px;background:var(--fp-bg1,#232831);border:1px solid var(--fp-line,#2f3541);text-align:center}.sitem b{font:700 13.5px system-ui}.sitem small{color:var(--fp-text2,#9aa3b2);font-size:12px;min-height:15px}.sitem .gbtn{width:100%;min-height:44px;font-size:13px;white-space:nowrap;padding:0 8px}.chips button{min-height:44px}`;

    const methods = {
      _gt() { return T((this._snap() || {}).lang); },
      _fitPics() { if (this.shadowRoot) fit(this.shadowRoot); },
      _wishDone(r) {
        if (!r || !r.wish) return; const st = this._snap().pets[this._pid]; const p = st && st.pets[r.wish];
        this._hopAt = Date.now(); this._yay = { pet: r.wish, t: Date.now() };
        // on the pet tab the pet itself says thank you (a bubble over it); elsewhere a short note
        const big = this._tab === 'tier' && this.shadowRoot && this.shadowRoot.querySelector('.tile.big');
        if (big && st.active === r.wish) { const old = big.querySelector('.twish'); if (old) old.remove(); const d = document.createElement('div'); d.className = 'twish yay'; d.setAttribute('role', 'status'); d.textContent = `💖 ${this._gt().wish.thanks}`; big.appendChild(d); return; }
        if (p) say(fmt(this._gt().wish.yay, { n: titleOf(p, this._t()) }));
      },
      // the wish as a speech bubble over the pet on the pet tab (and a mark on the care buttons that fulfil it)
      _wishBubble(st, id) {
        const g = this._gt(); const w = (st.garden || {}).wish; const y = this._yay;
        if (y && y.pet === id && Date.now() - y.t < 6000) return `<div class="twish yay" role="status">💖 ${esc(g.wish.thanks)}</div>`;
        if (!w || w.pet !== id || w.done) return '';
        return `<div class="twish" role="status">💭 ${esc(g.wish.me[w.what] || '')}</div>`;
      },
      _wishWhat(st, id) { const w = (st.garden || {}).wish; return w && w.pet === id && !w.done ? w.what : null; },
      // ---------------------------------------------------------------- garden tab: wish line on top
      _wishLine(st) {
        const g = this._gt(); const w = (st.garden || {}).wish; const p = w && st.pets[w.pet]; if (!p) return '';
        const n = esc(titleOf(p, this._t()));
        if (w.done) return `<div class="gwish done"><span>${fmt(esc(g.wish.done), { n })}</span></div>`;
        return `<div class="gwish"><span>${fmt(esc(g.wish.line), { n, w: esc(g.wish.w[w.what] || w.what) })}</span><button class="gbtn sec2" data-mk="${esc(w.pet)}">${esc(g.wish.go)}</button></div>`;
      },
      _placeBar() {
        if (!this._placeItem) return ''; const g = this._gt(); const t = this._t();
        return `<div class="gplace" role="status"><span>${esc(fmt(g.deco.tap, { n: t.it[this._placeItem] || this._placeItem }))}</span><button class="gbtn sec2" data-gcancel>${esc(g.deco.cancel)}</button></div>`;
      },
      // ---------------------------------------------------------------- garden tab: tiles under the beds
      _gardenMore(s, st) {
        return `<div class="gx">${this._treeTile(s, st)}${this._placesTile(st)}</div>${this._decoTile(st)}`;
      },
      _treeTile(s, st) {
        const tr = st.tree; if (!st.tree_on || !tr) return ''; const g = this._gt(); const t = this._t(); const sea = seaOf(st.today);
        const key = `${tr.stage}|${sea}`; const G = L() && L().GARDEN;
        if (G && !TREE_SVG.has(key)) TREE_SVG.set(key, treeFit(G.tree(tr.stage, sea, 260), tr.stage));
        const full = tr.next == null; const frac = full ? 1 : (tr.drops - tr.prev) / Math.max(1, tr.next - tr.prev);
        const names = Object.fromEntries((s.persons || []).map((p) => [p.id, p.name]));
        const kids = Object.entries(tr.today || {}).map(([pid, n]) => `<span>${esc(names[pid] || '?')} 💧${Number(n) || 0}</span>`).join('');
        const nextG = Object.keys(tr.gifts || {}).map(Number).filter((k) => k > tr.stage).sort((a, b) => a - b)[0];
        const gift = nextG ? `<p class="hint" style="margin:0">${esc(fmt(g.tree.gift, { s: nextG, i: (tr.gifts[nextG] || []).map((k) => t.it[k] || k).join(', ') }))}</p>` : '';
        const can = (tr.open || []).length || tr.fruit;
        return `<div class="tile" style="--pc:#F5C542"><div class="sec">${esc(g.tree.title)}</div><div class="wtr"><div class="wts">${TREE_SVG.get(key) || ''}</div>
          <div class="wtg">${glass(frac, full)}<span>${esc(fmt(g.tree.stage, { s: tr.stage }))}</span></div>
          <div class="wti"><b>${esc(g.tree.today)}</b><div class="kids">${kids || `<span>${esc(g.tree.none)}</span>`}</div>${full ? `<p class="hint" style="margin:0">${esc(g.tree.full)}</p>` : gift}
          ${can ? `<button class="gbtn gold" data-claim>${esc(g.tree.claim)}</button>` : ''}</div></div><p class="hint">${esc(g.tree.how)}</p></div>`;
      },
      _placesTile(st) {
        const gd = st.garden; if (!gd) return ''; const g = this._gt(); const t = this._t(); const inv = st.inv || {};
        const rows = PLACES.map((p) => {
          const lv = (gd.places || {})[p] || 0; const m = (gd.place_mat || {})[p]; const c = (gd.cost || [])[lv]; const h = inv[m] || 0;
          const who = ((gd.residents || {})[p] || []).filter((k) => st.pets[k] && st.pets[k].step > 0).map((k) => titleOf(st.pets[k], t));
          const dots = `<span class="dots3" aria-label="${lv}/3">${[1, 2, 3].map((i) => `<i class="${i <= lv ? 'on' : ''}"></i>`).join('')}</span>`;
          const act = lv >= 3 ? `<small>${esc(g.pl.done)}</small>` : `<button class="gbtn sec2" data-build="${p}" ${h < c ? 'disabled' : ''}>${esc(fmt(lv ? g.pl.up : g.pl.build, { c, m: `${MICO[m] || ''} ${t.it[m] || m}` }))}</button><small>${esc(fmt(g.pl.have, { h: `${h} ${MICO[m] || ''}` }))}</small>`;
          return `<div class="gpr"><span class="pi" aria-hidden="true">${PICO[p]}</span><div><b>${esc(g.pl.name[p])} ${dots}</b><small>${esc(g.pl.what[p])}</small>${lv && p !== 'stein' ? `<small>${esc(who.length ? fmt(g.pl.lives, { n: who.join(', ') }) : g.pl.empty)}</small>` : ''}</div><div class="ga">${act}</div></div>`;
        }).join('');
        return `<div class="tile" style="--pc:#A1704A"><div class="sec">${esc(g.pl.title)}</div><p class="hint" style="margin:0 0 8px">${esc(g.pl.hint)}</p><div class="gpl">${rows}</div></div>`;
      },
      _decoTile(st) {
        const gd = st.garden || {}; const G = L() && L().GARDEN; const g = this._gt(); const t = this._t();
        const placed = Object.keys(gd.deco || {}); const loose = Object.keys(st.inv || {}).filter((k) => G && G.has(k) && st.inv[k] > 0);
        if (!placed.length && !loose.length) return '';
        const card = (k, inG) => `<div>${pic(k, 56)}<span>${esc(t.it[k] || k)}</span><div class="row2">${inG ? `<button class="gbtn sec2" data-gmove="${esc(k)}">${esc(g.deco.move)}</button><button class="gbtn sec2" data-gstore="${esc(k)}">${esc(g.deco.store)}</button>` : `<button class="gbtn" data-gmove="${esc(k)}">${esc(g.deco.put)}</button>`}</div></div>`;
        return `<div class="tile" style="--pc:#4FA3E0;margin-top:10px"><div class="sec">${esc(g.deco.title)}</div><div class="gdk">${loose.map((k) => card(k, false)).join('')}${placed.map((k) => card(k, true)).join('')}</div></div>`;
      },
      // placing a decoration: a layer over the garden shows where it may stand; a tap sends the spot to the server
      _placeOverlay(gw, st) {
        if (!this._placeItem) return; const gd = st.garden || {};
        const ref = gw.querySelector('svg[viewBox="0 0 1000 520"]'); if (!ref) return;
        const a = gw.getBoundingClientRect(); const r = ref.getBoundingClientRect(); if (!r.width) return;
        // only numbers go into the drawing (the zones come from the server)
        const [gx0, gy0, gx1, gy1] = (gd.ground || [20, 300, 980, 505]).map((v) => Number(v) || 0);
        const zones = (gd.zones || []).map((z) => z.slice(1, 5).map((v) => Number(v) || 0));
        // the server sends the green garden as rectangles (narrow strips already left out); only that is shown
        const fr = (gd.free || []).map((z) => z.slice(0, 4).map((v) => Number(v) || 0));
        const free = fr.length ? (x, y) => fr.some(([x0, y0, x1, y1]) => x >= x0 && x <= x1 && y >= y0 && y <= y1)
          : (x, y) => x >= gx0 && x <= gx1 && y >= gy0 && y <= gy1 && !zones.some(([x0, y0, x1, y1]) => x >= x0 && x <= x1 && y >= y0 && y <= y1);
        const greens = (fr.length ? fr : [[gx0, gy0, gx1, gy1]]).map(([x0, y0, x1, y1]) => `<rect x="${x0}" y="${y0}" width="${x1 - x0}" height="${y1 - y0}"/>`).join('');
        const o = document.createElement('div'); o.className = 'govl';
        Object.assign(o.style, { left: `${r.left - a.left}px`, top: `${r.top - a.top}px`, width: `${r.width}px`, height: `${r.height}px` });
        // green = free (gently pulsing), red = taken; the rest of the picture only a little darker
        o.innerHTML = `<svg viewBox="0 0 1000 520" preserveAspectRatio="none" aria-hidden="true"><defs><mask id="gfm"><rect width="1000" height="520" fill="#fff"/><g fill="#000" stroke="#000" stroke-width="10" stroke-linejoin="round">${greens}</g></mask></defs><rect width="1000" height="520" fill="#000" opacity=".38" mask="url(#gfm)"/><g class="okz" fill="#69C350" stroke="#69C350" stroke-width="10" stroke-linejoin="round">${greens}</g></svg><div class="dghost">${pic(this._placeItem, 80)}</div>`;
        const gh = o.querySelector('.dghost'); const sz = Math.max(44, Math.round(r.width * 0.085)); Object.assign(gh.style, { width: `${sz}px`, height: `${sz}px` });
        const at = (ev) => { const b = o.getBoundingClientRect(); return [Math.round((ev.clientX - b.left) / b.width * 1000), Math.round((ev.clientY - b.top) / b.height * 520), ev.clientX - b.left, ev.clientY - b.top]; };
        const show = (ev) => { const [x, y, px, py] = at(ev); gh.style.display = 'block'; gh.style.left = `${px}px`; gh.style.top = `${py}px`; gh.classList.toggle('no', !free(x, y)); };
        let down = false;
        o.addEventListener('pointerdown', (ev) => { down = true; try { o.setPointerCapture(ev.pointerId); } catch (e) { /* old browser */ } show(ev); });
        o.addEventListener('pointermove', (ev) => { if (down || ev.pointerType === 'mouse') show(ev); });
        o.addEventListener('pointerleave', () => { if (!down) gh.style.display = 'none'; });
        o.addEventListener('pointercancel', () => { down = false; gh.style.display = 'none'; });
        o.addEventListener('pointerup', (ev) => { ev.stopPropagation(); if (!down) return; down = false; const [x, y] = at(ev);
          if (!free(x, y)) { say(gerr(this._gt(), this._t(), { code: 'bad_spot' })); return; } this._placeAt(x, y); });
        o.addEventListener('click', (ev) => ev.stopPropagation());
        gw.appendChild(o); fit(o);
      },
      async _placeAt(x, y) {
        const k = this._placeItem; if (!k || this._gbusy) return; const g = this._gt(); const t = this._t(); this._gbusy = true;
        try { await call(this._store, this._pid, 'deco', { item: k, x, y }); this._placeItem = null; say(fmt(g.deco.placed, { n: t.it[k] || k })); this.update(); } catch (e) { say(gerr(g, t, e)); }
        this._gbusy = false;
      },
      _decoInfo(k) {
        const st = this._snap().pets[this._pid]; const t = this._t(); const g = this._gt(); const x = ((t.info || {}).x || {})[k] || ['', '', ''];
        const html = `<style>.gpic{display:inline-flex}.gpic svg{width:100%;height:100%}.gbtn{min-height:48px;border-radius:12px;border:0;background:#69C350;color:#10200c;font:800 15px system-ui;cursor:pointer}</style><div style="text-align:center">${pic(k, 110)}</div><p style="font-size:14.5px">${esc(x[0])}</p>${x[2] ? `<p class="hint">${esc(x[2])}</p>` : ''}<p class="hint">${esc(((t.info || {}).have) || '')} ${(st.inv || {})[k] || 0}×</p><button class="gbtn" data-put style="width:100%">${esc(g.deco.putIn)}</button>`;
        modal(t.it[k] || k, html, (root, close) => { fit(root); root.querySelector('[data-put]').addEventListener('click', () => { close(); this._startPlace(k); }); }, '#4FA3E0');
      },
      _startPlace(k) {
        this._placeItem = k; this._tab = 'garten'; this._sub = null; this._render();
        const gw = this.shadowRoot.querySelector('.gw'); if (gw && gw.scrollIntoView) gw.scrollIntoView({ block: 'center', behavior: 'smooth' });
      },
      // ---------------------------------------------------------------- shop tab
      _laden(s, t, st) {
        const g = this._gt(); const shop = (st.garden || {}).shop || {}; const pts = st.pts || 0; const chip = this._schip || 'spiel'; const inv = st.inv || {};
        const btn = (k, p, mat) => {
          const buy = p > pts ? `<button class="gbtn" disabled>${esc(fmt(g.shop.buy, { p }))}</button><small>${esc(fmt(g.shop.miss, { n: p - pts }))}</small>` : `<button class="gbtn" data-buy="${esc(k)}">${esc(fmt(g.shop.buy, { p }))}</button>`;
          const ok = mat && Object.entries(mat).every(([m, n]) => (inv[m] || 0) >= n);
          return buy + (mat ? `<button class="gbtn sec2" data-buy="${esc(k)}" data-craft ${ok ? '' : 'disabled'}>${esc(fmt(g.shop.craft, { m: mats(mat) }))}</button>` : '');
        };
        const off = shop.offer;
        const top = off ? `<div class="tile" style="--pc:#F5C542"><div class="sec">${esc(g.shop.offer)}</div><div class="shop-off">${pic(off.item, 96)}<div><h3>${esc(t.it[off.item] || off.item)}</h3><span class="when">${esc(off.days <= 1 ? g.shop.left1 : fmt(g.shop.left, { n: off.days }))} · ${esc(off.season ? g.shop.season : g.shop.off)}</span><div class="acts2">${btn(off.item, off.price, off.mat)}</div></div></div></div>` : '';
        const chips = `<div class="chips">${Object.entries(g.shop.chips).map(([k, n]) => `<button data-schip="${k}" class="${k === chip ? 'on' : ''}" aria-pressed="${k === chip}">${esc(n)}</button>`).join('')}</div>`;
        const item = (k, p, mat) => `<div class="sitem">${pic(k, 60)}<b>${esc(t.it[k] || k)}</b>${btn(k, p, mat)}</div>`;
        const offK = off && off.item;
        let list = [];
        if (chip === 'spiel') list = TOYS.filter((k) => (shop.toys || {})[k] != null && k !== offK).map((k) => item(k, shop.toys[k]));
        else if (chip === 'garten') list = Object.entries(shop.deco || {}).filter(([k]) => k !== offK).sort((a, b) => a[1].price - b[1].price).map(([k, v]) => item(k, v.price, v.mat));
        else if (chip === 'aus') list = Object.entries(shop.trip || {}).map(([k, p]) => item(k, p));
        else list = Object.entries(shop.care || {}).map(([k, p]) => item(k, p));
        const none = !off && !Object.keys(shop.toys || {}).length && !Object.keys(shop.deco || {}).length;
        const hint = chip === 'garten' ? `<p class="hint">${esc(g.shop.craftHint)}</p>` : chip === 'mehr' ? `<p class="hint">${esc(g.shop.more)}</p>` : '';
        return `${top}${none ? `<p class="hint">${esc(g.shop.emptyAll)}</p>` : ''}${chips}<div class="tile" style="--pc:#4FA3E0">${list.length ? `<div class="sgrid">${list.join('')}</div>` : `<p class="hint">${esc(g.shop.none)}</p>`}${hint}</div>`;
      },
      async _buy(k, craft, b) {
        const g = this._gt(); const t = this._t(); if (b) b.disabled = true;
        try {
          await call(this._store, this._pid, 'buy', craft ? { item: k, craft: true } : { item: k });
          const G = L() && L().GARDEN; say(fmt(G && G.has(k) ? g.shop.boughtDeco : g.shop.bought, { n: t.it[k] || k }));
          if (this._markNew && !(G && G.has(k))) this._markNew([k]); this.update();
        } catch (e) { if (b) b.disabled = false; say(gerr(g, t, e)); }
      },
      async _gAct(action, extra, b, ok) {
        const g = this._gt(); const t = this._t(); if (b) b.disabled = true;
        try { const r = await call(this._store, this._pid, action, extra); if (ok) say(ok(r)); if (action === 'claim' && this._markNew) this._markNew((r && r.items) || []); this.update(); } catch (e) { if (b) b.disabled = false; say(gerr(g, t, e)); }
      },
      // clicks of part 3; true = handled
      _gardenClick(q) {
        let b; const g = this._gt(); const t = this._t();
        if ((b = q('[data-schip]'))) { this._schip = b.dataset.schip; this._render(); return true; }
        if ((b = q('[data-buy]'))) { this._buy(b.dataset.buy, b.hasAttribute('data-craft'), b); return true; }
        if ((b = q('[data-build]'))) { this._gAct('build', { place: b.dataset.build }, b, (r) => fmt(g.pl.built, { s: (r && r.stage) || '' })); return true; }
        if ((b = q('[data-claim]'))) {
          this._gAct('claim', {}, b, (r) => fmt(g.tree.got, { i: [...((r && r.items) || []).map((k) => t.it[k] || k), ...(r && r.pts ? [fmt(g.tree.fruit, { n: r.pts })] : [])].join(', ') })); return true;
        }
        if ((b = q('[data-gmove]'))) { this._startPlace(b.dataset.gmove); return true; }
        if ((b = q('[data-gstore]'))) { const k = b.dataset.gstore; this._gAct('deco', { item: k, store: true }, b, () => fmt(g.deco.stored, { n: t.it[k] || k })); return true; }
        if (q('[data-gcancel]')) { this._placeItem = null; this._render(); return true; }
        if ((b = q('[data-rinfo]'))) { const G = L() && L().GARDEN; if (G && G.has(b.dataset.rinfo)) { this._decoInfo(b.dataset.rinfo); return true; } }
        return false;
      },
    };
    return { methods, css: CSS, tab: (lang) => T(lang).tab };
  };
})();
