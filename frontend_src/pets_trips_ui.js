// Tierchen part 2 on the Tierchen page: tabs Ausflüge, 🎒 Rucksack and 📖 Album, plant beds under the garden,
// the postcard popup and the red NEU dots. pets_ui.js mixes these methods into its page (window.FPTRIPUI(helpers)).
// Every action goes to the server (family_planer/pet), which checks rules, prices and amounts.
(() => {
  const SOUV = { tannzapfen: ['🌲', 'wald', 1], fliegenpilz: ['🍄', 'wald', 1], buntes_blatt: ['🍁', 'wald', 1], spechtfeder: ['🪶', 'wald', 2], hirschkaefer: ['🪲', 'wald', 3],
    kiesel: ['🪨', 'see', 1], teichmuschel: ['🦪', 'see', 1], schilffloete: ['🎋', 'see', 1], libellenfluegel: ['🪽', 'see', 2], goldfischschuppe: ['🐟', 'see', 3],
    gipfelstein: ['⛰️', 'berge', 1], alpenrose: ['🌺', 'berge', 1], adlerfeder: ['🦅', 'berge', 1], kuhglocke: ['🔔', 'berge', 2], steinbockhorn: ['🐐', 'berge', 3],
    muschel: ['🐚', 'strand', 1], seestern: ['⭐', 'strand', 1], schneckenhaus: ['🐌', 'strand', 1], seeglas: ['🔷', 'strand', 2], bernstein: ['🟠', 'strand', 3],
    tropfstein: ['🧊', 'hoehle', 1], leuchtpilz: ['🍄', 'hoehle', 1], urzeitzahn: ['🦷', 'hoehle', 2], fossil: ['🦴', 'hoehle', 3], dracheneischale: ['🥚', 'hoehle', 3],
    kirschbluete: ['🌸', 'fruehling', 2], marienkaefer: ['🐞', 'fruehling', 2], sonnenhut: ['👒', 'sommer', 2], gluehwuermchen: ['✨', 'sommer', 2],
    kastanie: ['🌰', 'herbst', 2], drachenschnur: ['🪁', 'herbst', 2], eiszapfen: ['🧊', 'winter', 2], schneekugel: ['🔮', 'winter', 2] };
  const PLACES = ['wald', 'see', 'berge', 'strand', 'hoehle'];
  const SEASONS = ['fruehling', 'sommer', 'herbst', 'winter'];
  const PLACE_ICO = { wald: '🌲', see: '🏞️', berge: '⛰️', strand: '🏖️', hoehle: '🕳️', fruehling: '🌸', sommer: '☀️', herbst: '🍂', winter: '❄️' };
  const EMO = { holz: '🪵', steine: '🪨', moos: '🌿', sand: '⏳', s_walderdbeere: '🍓', s_seerose: '🪷', s_edelweiss: '🤍', s_sonnenblume: '🌻', s_kuerbis: '🎃', s_ananas: '🍍', s_kristall: '💠',
    kleeblatt: '🍀', bergkristall: '💎', drachenschuppe: '🐉', schatzkarte: '🗺️', flaschenpost: '🍾', osterei: '🥚', kitzelfeder: '🪶', honigwabe: '🍯', gluehglas: '🫙', kompass: '🧭', fernglas: '🔭', frisbee: '🥏', trampolin: '🤸', rutschbahn: '🛝', kuerbislaterne: '🏮', perle: '🦪', goldnugget: '🪙', nest: '🪺' };
  const PLANTS = ['sonnenblume', 'kuerbis', 'edelweiss', 'ananas', 'walderdbeere', 'kristall', 'seerose'];
  const SEED = (k) => `s_${k}`;
  const MAT = ['holz', 'steine', 'moos', 'sand'];
  const PFLEGE_NEW = ['kitzelfeder', 'osterei', 'bergkristall', 'kleeblatt', 'drachenschuppe', 'flaschenpost', 'gluehglas'];
  const GLOBAL_USE = ['kleeblatt', 'drachenschuppe', 'flaschenpost', 'honigwabe', 'gluehglas'];
  const PET_USE = ['kitzelfeder', 'osterei', 'bergkristall', 'frisbee', 'trampolin', 'rutschbahn'];
  const NEU_MS = 10 * 60 * 1000;
  const TX = {
    de: { tabs: { garten: 'Garten', tier: 'Tierchen', aus: 'Ausflüge', ruck: '🎒 Rucksack', album: '📖 Album' }, stat: '📊 Statistik',
      place: { wald: 'Wald', see: 'See', berge: 'Berge', strand: 'Strand', hoehle: 'Höhle', fruehling: 'Frühling', sommer: 'Sommer', herbst: 'Herbst', winter: 'Winter' },
      away: 'Unterwegs', noneAway: 'Gerade ist niemand unterwegs. Starte unten einen Ausflug.', finder: 'Finderlohn für Neues: +{n} ⭐', back: 'Zurück', neu: 'Neuer Ausflug', backIn: 'zurück in {n} Tagen', backTomorrow: 'kommt morgen zurück', backToday: 'kommt heute zurück',
      card: 'Postkarte ansehen', cardFrom: 'Postkarte von {n}', collect: 'Alles einsammeln', collected: '✓ Eingesammelt · die Karte liegt bei „📬 Alte Karten“', old: '📬 Alte Karten', oldNone: 'Noch keine Postkarten. Sie bleiben 2 Monate hier.',
      tomorrow: 'Heute ist schon ein Tierchen losgezogen. Morgen geht wieder ein neuer Ausflug.', full: 'Es sind schon 3 Tierchen unterwegs. Warte, bis eines zurück ist.', none: 'Ausflüge gehen ab Jungtier. Nur Tierchen im Garten können los.',
      who: '1. Wer geht?', where: '2. Wohin?', long: '3. Wie lange?', others: 'Andere zeigen', fewer: 'Weniger zeigen', days: { 1: '1 Tag', 2: '2 Tage', 7: '1 Woche' }, onlyBig: 'nur Grosse', needMap: 'braucht die Schatzkarte', fits: 'passt zu {n}: 1 Ding mehr',
      pack: 'Proviant: {n} Futter + {n} Trinken (packt die App)', tools: '{t} geht mit', go: 'Los!', started: '{n} ist unterwegs! 🎒', homeAt: '{n} fühlt sich am liebsten hier: {p}',
      buy: 'Für Ausflüge ab 2 Tagen', buyBtn: '{n} kaufen · {p} ⭐', have: 'hast du',
      brought: 'Mitgebracht', grew: '+{n} gewachsen', newFind: 'NEU', toAlbum: '📖 Album', toRuck: '🎒 Rucksack', pts: '+{n} ⭐', egg: '🥚 Ein Ei aus einem Nest!',
      chips: { pflege: 'Pflege', pflanzen: 'Pflanzen', material: 'Material', deko: 'Deko & Spielzeug' }, achips: { tiere: 'Tiere', souv: 'Souvenirs', post: 'Postkarten' },
      matHint: 'Mit Material baust du bald die Lieblingsplätze im Garten. Höchstens 30 pro Sorte.', sell: 'Verkaufen · +{n} ⭐', plant: 'Pflanzen', planted: 'wächst schon im Garten', use: 'Benutzen', useFor: 'Für {n} benutzen', empty: 'Noch nichts da. Schick ein Tierchen auf einen Ausflug!',
      beds: 'Beete', ripe: '🧺 Ernten', grows: 'noch {n} Tage', noSeed: 'Samen findest du auf Ausflügen', addSeed: '+ Samen pflanzen', plantHint: 'Jede Pflanze wächst von allein und wird nach dem Ernten wieder reif.',
      harvest: { sonnenblume: '☀️ Sonnen-Krone: 3 Tage tragen deine Tierchen eine Krone.', kuerbis: '🏮 Kürbis-Laterne! Mit 3 Laternen gibt es ein Kürbis-Fest.', kuerbisFest: '🎃 Kürbis-Fest! Heute tragen alle Tierchen einen Partyhut.', edelweiss: '🤍 Glücks-Edelweiss: Der nächste Ausflug bringt sicher ein seltenes Souvenir.',
        ananas: '🍍 Ananas-Party! Alle Tierchen im Garten tanzen und sind fröhlich.', walderdbeere: '🍓 Goldene Erdbeere: Du darfst heute nochmals am Glücksrad drehen.', kristall: '🌈 Regenbogen-Glanz: 3 Tage glitzern deine Tierchen.', seerose: '🛶 Seerosen-Boot: Alle Tierchen im Garten machen eine Bootsfahrt und sind fröhlicher (+30 😊).', full: 'Dein Rucksack ist voll: {n} passt nicht mehr hinein.' },
      plantName: { sonnenblume: 'Sonnenblume', kuerbis: 'Kürbis', edelweiss: 'Edelweiss', ananas: 'Ananas', walderdbeere: 'Walderdbeere', kristall: 'Kristall-Blume', seerose: 'Seerose' },
      badges: 'Abzeichen', badgeTxt: 'Alle 5 Souvenirs vom {p}: +1 Ding bei jedem Ausflug dorthin.', badgeOf: '{a} von 5', rar: { 1: 'oft', 2: 'selten', 3: 'sehr selten' }, seasonTitle: 'Jahreszeiten', seasonHint: 'Jede Jahreszeit bringt 2 besondere Souvenirs.',
      trade: 'Tauschen: 3 Doppelte → 1 fehlendes', tradePick: 'Welches Souvenir möchtest du?', tradeDone: '✓ {n} ist jetzt in deinem Album.', know: 'Wusstest du?', count: 'Du hast {n}×', sold: '+{n} ⭐', notYet: 'Noch nicht gefunden',
      used: '✓ Benutzt', done: '✓', neuDot: 'NEU', err: { too_young: 'Dafür ist das Tierchen noch zu jung.', not_home: 'Nur Tierchen im Garten können auf Ausflug.', busy: 'Das Tierchen ist schon unterwegs.', no_map: 'Für die Höhle brauchst du die Schatzkarte.', too_many: 'Es sind schon 3 Tierchen unterwegs.', one_a_day: 'Heute ist schon ein Tierchen losgezogen.', no_food: 'Zu wenig Futter oder Trinken für den Proviant.', bad_trip: 'Dieser Ausflug geht nicht.', trips_off: 'Ausflüge sind ausgeschaltet.', not_back: 'Das Tierchen ist noch unterwegs.', collected: 'Schon eingesammelt.', no_trip: 'Diesen Ausflug gibt es nicht mehr.', no_dupes: 'Dafür hast du zu wenig Doppelte.', bad_trade: 'Dieses Souvenir kann man nicht tauschen.', not_sellable: 'Das kann man nicht verkaufen.', not_for_sale: 'Das gibt es nicht zu kaufen.', have_it: 'Das hast du schon.', planted: 'Diese Pflanze wächst schon.', not_ripe: 'Noch nicht reif.', no_plant: 'Diese Pflanze wächst noch nicht.', away: 'Das Tierchen ist unterwegs.', not_needed: 'Das braucht es gerade nicht.', bag_full: 'Dein Rucksack ist voll. Die Flaschenpost bleibt, bis wieder Platz ist.' },
      know_x: {} },
    en: { tabs: { garten: 'Garden', tier: 'Pet', aus: 'Trips', ruck: '🎒 Backpack', album: '📖 Album' }, stat: '📊 Statistics',
      place: { wald: 'Forest', see: 'Lake', berge: 'Mountains', strand: 'Beach', hoehle: 'Cave', fruehling: 'Spring', sommer: 'Summer', herbst: 'Autumn', winter: 'Winter' },
      away: 'Away', noneAway: 'Nobody is away right now. Start a trip below.', finder: 'Finder\'s reward for new things: +{n} ⭐', back: 'Back', neu: 'New trip', backIn: 'back in {n} days', backTomorrow: 'back tomorrow', backToday: 'back today',
      card: 'Show postcard', cardFrom: 'Postcard from {n}', collect: 'Collect everything', collected: '✓ Collected · the card is in “📬 Old cards”', old: '📬 Old cards', oldNone: 'No postcards yet. They stay here for 2 months.',
      tomorrow: 'A pet already left today. A new trip is possible tomorrow.', full: '3 pets are away already. Wait until one is back.', none: 'Trips start from young pets. Only pets in the garden can go.',
      who: '1. Who goes?', where: '2. Where to?', long: '3. How long?', others: 'Show others', fewer: 'Show fewer', days: { 1: '1 day', 2: '2 days', 7: '1 week' }, onlyBig: 'only big ones', needMap: 'needs the treasure map', fits: 'fits {n}: 1 thing more',
      pack: 'Provisions: {n} food + {n} drinks (the app packs them)', tools: '{t} goes along', go: 'Go!', started: '{n} is on the way! 🎒', homeAt: '{n} likes this place best: {p}',
      buy: 'For trips from 2 days', buyBtn: 'Buy {n} · {p} ⭐', have: 'you have it',
      brought: 'Brought home', grew: '+{n} growth', newFind: 'NEW', toAlbum: '📖 Album', toRuck: '🎒 Backpack', pts: '+{n} ⭐', egg: '🥚 An egg from a nest!',
      chips: { pflege: 'Care', pflanzen: 'Plants', material: 'Material', deko: 'Decoration & toys' }, achips: { tiere: 'Animals', souv: 'Souvenirs', post: 'Postcards' },
      matHint: 'Soon you build the favourite places in the garden with material. At most 30 of each.', sell: 'Sell · +{n} ⭐', plant: 'Plant', planted: 'already grows in the garden', use: 'Use', useFor: 'Use for {n}', empty: 'Nothing here yet. Send a pet on a trip!',
      beds: 'Beds', ripe: '🧺 Harvest', grows: '{n} more days', noSeed: 'You find seeds on trips', addSeed: '+ Plant a seed', plantHint: 'Every plant grows by itself and is ripe again after the harvest.',
      harvest: { sonnenblume: '☀️ Sun crown: your pets wear a crown for 3 days.', kuerbis: '🏮 Pumpkin lantern! With 3 lanterns there is a pumpkin party.', kuerbisFest: '🎃 Pumpkin party! All pets wear a party hat today.', edelweiss: '🤍 Lucky edelweiss: the next trip surely brings a rare souvenir.',
        ananas: '🍍 Pineapple party! All pets in the garden dance and are happy.', walderdbeere: '🍓 Golden strawberry: you may spin the wheel once more today.', kristall: '🌈 Rainbow shine: your pets sparkle for 3 days.', seerose: '🛶 Water lily boat: all pets in the garden go on a boat ride and are happier (+30 😊).', full: 'Your backpack is full: {n} does not fit any more.' },
      plantName: { sonnenblume: 'Sunflower', kuerbis: 'Pumpkin', edelweiss: 'Edelweiss', ananas: 'Pineapple', walderdbeere: 'Wild strawberry', kristall: 'Crystal flower', seerose: 'Water lily' },
      badges: 'Badges', badgeTxt: 'All 5 souvenirs of the {p}: +1 thing on every trip there.', badgeOf: '{a} of 5', rar: { 1: 'common', 2: 'rare', 3: 'very rare' }, seasonTitle: 'Seasons', seasonHint: 'Every season brings 2 special souvenirs.',
      trade: 'Swap: 3 duplicates → 1 missing', tradePick: 'Which souvenir do you want?', tradeDone: '✓ {n} is in your album now.', know: 'Did you know?', count: 'You have {n}×', sold: '+{n} ⭐', notYet: 'Not found yet',
      used: '✓ Used', done: '✓', neuDot: 'NEW', err: { too_young: 'The pet is too young for this.', not_home: 'Only pets in the garden can go on a trip.', busy: 'The pet is already away.', no_map: 'You need the treasure map for the cave.', too_many: '3 pets are away already.', one_a_day: 'A pet already left today.', no_food: 'Not enough food or drinks for the provisions.', bad_trip: 'This trip is not possible.', trips_off: 'Trips are switched off.', not_back: 'The pet is still away.', collected: 'Already collected.', no_trip: 'This trip is gone.', no_dupes: 'You do not have enough duplicates.', bad_trade: 'You cannot swap this souvenir.', not_sellable: 'You cannot sell this.', not_for_sale: 'This is not for sale.', have_it: 'You have it already.', planted: 'This plant already grows.', not_ripe: 'Not ripe yet.', no_plant: 'This plant does not grow yet.', away: 'The pet is away.', not_needed: 'It does not need this now.', bag_full: 'Your backpack is full. The message in a bottle stays until there is room.' },
      know_x: {} },
  };
  // souvenir names and a short fact ("Wusstest du?") per souvenir: [de name, de fact, en name, en fact]
  const SN = {
    tannzapfen: ['Tannzapfen', 'Tannzapfen schliessen sich bei Regen und gehen bei Sonne auf.', 'Fir cone', 'Fir cones close when it rains and open in the sun.'],
    fliegenpilz: ['Fliegenpilz', 'Der Fliegenpilz ist schön, aber giftig. Nur anschauen!', 'Fly agaric', 'The fly agaric is pretty but poisonous. Only look at it!'],
    buntes_blatt: ['Buntes Blatt', 'Im Herbst sieht man die gelben und roten Farben, weil das Grün verschwindet.', 'Colourful leaf', 'In autumn the green goes away, so you see the yellow and red.'],
    spechtfeder: ['Spechtfeder', 'Ein Specht klopft bis zu 20-mal in der Sekunde an den Baum.', 'Woodpecker feather', 'A woodpecker knocks up to 20 times a second on a tree.'],
    hirschkaefer: ['Hirschkäfer', 'Der Hirschkäfer ist einer der grössten Käfer Europas.', 'Stag beetle', 'The stag beetle is one of the biggest beetles in Europe.'],
    kiesel: ['Glatter Kiesel', 'Das Wasser hat den Stein über viele Jahre rund und glatt geschliffen.', 'Smooth pebble', 'The water made this stone round and smooth over many years.'],
    teichmuschel: ['Teichmuschel', 'Eine Teichmuschel filtert jeden Tag viel Wasser und macht den See sauber.', 'Pond mussel', 'A pond mussel filters lots of water every day and keeps the lake clean.'],
    schilffloete: ['Schilfflöte', 'Aus hohlem Schilf kann man eine kleine Flöte schnitzen.', 'Reed flute', 'You can carve a small flute out of hollow reed.'],
    libellenfluegel: ['Libellenflügel', 'Libellen können sogar rückwärts fliegen.', 'Dragonfly wing', 'Dragonflies can even fly backwards.'],
    goldfischschuppe: ['Goldfisch-Schuppe', 'An den Ringen einer Fischschuppe sieht man, wie alt der Fisch ist.', 'Goldfish scale', 'The rings on a fish scale show how old the fish is.'],
    gipfelstein: ['Gipfelstein', 'Auf hohen Bergen ist die Luft dünner und kälter.', 'Summit stone', 'On high mountains the air is thinner and colder.'],
    alpenrose: ['Alpenrose', 'Die Alpenrose blüht im Sommer hoch oben in den Bergen.', 'Alpine rose', 'The alpine rose blooms in summer high up in the mountains.'],
    adlerfeder: ['Adlerfeder', 'Ein Adler sieht eine Maus noch aus über einem Kilometer Höhe.', 'Eagle feather', 'An eagle can see a mouse from more than one kilometre high.'],
    kuhglocke: ['Kuhglocke', 'Mit der Glocke findet der Bauer seine Kühe auf der Alp.', 'Cow bell', 'With the bell the farmer finds his cows on the alp.'],
    steinbockhorn: ['Steinbock-Horn', 'An den Ringen am Horn kann man das Alter des Steinbocks zählen.', 'Ibex horn', 'You can count the age of an ibex by the rings on its horn.'],
    muschel: ['Muschel', 'Hältst du eine Muschel ans Ohr, hörst du ein Rauschen wie vom Meer.', 'Shell', 'Hold a shell to your ear and you hear a sound like the sea.'],
    seestern: ['Seestern', 'Verliert ein Seestern einen Arm, wächst er wieder nach.', 'Starfish', 'When a starfish loses an arm, it grows back.'],
    schneckenhaus: ['Schneckenhaus', 'Das Haus wächst mit der Schnecke mit.', 'Snail shell', 'The shell grows together with the snail.'],
    seeglas: ['Seeglas', 'Seeglas war einmal eine Flasche. Die Wellen haben es weich geschliffen.', 'Sea glass', 'Sea glass was once a bottle. The waves made it soft and smooth.'],
    bernstein: ['Bernstein', 'Bernstein ist uraltes, hart gewordenes Baumharz – Millionen Jahre alt.', 'Amber', 'Amber is old tree resin that turned to stone millions of years ago.'],
    tropfstein: ['Tropfstein', 'Ein Tropfstein wächst nur etwa 1 Zentimeter in 100 Jahren.', 'Dripstone', 'A dripstone grows only about 1 centimetre in 100 years.'],
    leuchtpilz: ['Leuchtpilz', 'Manche Pilze leuchten im Dunkeln ganz von allein.', 'Glowing mushroom', 'Some mushrooms glow in the dark all by themselves.'],
    urzeitzahn: ['Urzeit-Zahn', 'Haie verlieren im Leben tausende Zähne – darum findet man so viele.', 'Ancient tooth', 'Sharks lose thousands of teeth in their life – so you find many.'],
    fossil: ['Fossil', 'Ein Fossil zeigt ein Tier oder eine Pflanze, die vor sehr langer Zeit gelebt hat.', 'Fossil', 'A fossil shows an animal or plant that lived a very long time ago.'],
    dracheneischale: ['Drachenei-Schale', 'Hier ist einmal ein kleiner Drache geschlüpft. Pssst!', 'Dragon egg shell', 'A little dragon hatched here once. Shhh!'],
    kirschbluete: ['Kirschblüte', 'Aus jeder Kirschblüte kann eine Kirsche werden.', 'Cherry blossom', 'Every cherry blossom can become a cherry.'],
    marienkaefer: ['Marienkäfer', 'Ein Marienkäfer frisst jeden Tag viele Blattläuse.', 'Ladybird', 'A ladybird eats many aphids every day.'],
    sonnenhut: ['Sonnenhut', 'Ein Hut schützt im Sommer vor zu viel Sonne.', 'Sun hat', 'A hat protects you from too much sun in summer.'],
    gluehwuermchen: ['Glühwürmchen', 'Glühwürmchen leuchten, um einander in der Nacht zu finden.', 'Firefly', 'Fireflies glow to find each other at night.'],
    kastanie: ['Kastanie', 'Aus Kastanien kann man lustige Tierchen basteln.', 'Chestnut', 'You can make funny animals out of chestnuts.'],
    drachenschnur: ['Drachenschnur', 'Im Herbst ist es windig – perfekt zum Drachensteigen.', 'Kite string', 'Autumn is windy – perfect for flying a kite.'],
    eiszapfen: ['Eiszapfen', 'Ein Eiszapfen wächst, wenn Schnee schmilzt und wieder gefriert.', 'Icicle', 'An icicle grows when snow melts and freezes again.'],
    schneekugel: ['Schneekugel', 'Keine Schneeflocke sieht genau gleich aus wie eine andere.', 'Snow globe', 'No snowflake looks exactly like another one.'],
  };

  window.FPTRIPUI = (H) => {
    const { esc, call, fmt, L, svgOf, titleOf, toast, modal, errMsg } = H;
    const T = (lang) => TX[lang === 'en' ? 'en' : 'de'];
    const sName = (k, en) => (SN[k] ? SN[k][en ? 2 : 0] : k);
    const sFact = (k, en) => (SN[k] ? SN[k][en ? 3 : 1] : '');
    const ico = (k, n) => { const I = L().ICO; const GA = L().GARDEN; if (GA && GA.has(k)) return `<span class="eico" style="width:${n}px;height:${n}px;background:none">${GA.thing(k, n)}</span>`; const key = k.startsWith('lf_') ? k.slice(3) : k; return I.ICO[key] ? I.icoB(key, n) : `<span class="eico" style="width:${n}px;height:${n}px;font-size:${Math.round(n * 0.6)}px">${EMO[k] || (SOUV[k] || ['❓'])[0]}</span>`; };
    const dayDiff = (a, b) => Math.round((new Date(`${a}T12:00:00`) - new Date(`${b}T12:00:00`)) / 864e5);
    const terr = (tt, t, e) => tt.err[String((e && e.code) || '').replace(/^pet_/, '')] || errMsg(t, e);
    // red NEU dots: things collected in the last 10 minutes (and special wheel prizes), until they are tapped
    const neuKey = (pid) => `fp_neu_${pid}`;
    const neuGet = (pid) => { try { const o = JSON.parse(localStorage.getItem(neuKey(pid)) || '{}'); const now = Date.now(); return Object.fromEntries(Object.entries(o).filter(([, ts]) => now - ts < NEU_MS)); } catch (e) { return {}; } };
    const neuSet = (pid, o) => { try { localStorage.setItem(neuKey(pid), JSON.stringify(o)); } catch (e) { /* private mode */ } };
    const markNew = (pid, ids) => { const o = neuGet(pid); ids.forEach((k) => { o[k] = Date.now(); }); neuSet(pid, o); };
    window.__fpMarkNew = markNew;
    window.__fpIco = ico;
    const findsOf = (trip, en, t) => (trip.finds || []).map((f) => {
      if (f.t === 'souv') return { k: f.id, e: (SOUV[f.id] || ['❓'])[0], n: sName(f.id, en), dest: 'souv' };
      if (f.t === 'pts') return { k: f.id, e: EMO[f.id] || '⭐', n: `${f.id === 'perle' ? (en ? 'Pearl' : 'Perle') : (en ? 'Gold nugget' : 'Goldnugget')} ${fmt(T(en ? 'en' : 'de').pts, { n: f.n })}`, dest: 'pts' };
      if (f.t === 'egg') return { k: 'nest', e: '🪺', n: T(en ? 'en' : 'de').egg, dest: 'egg' };
      return { k: f.id, e: EMO[f.id] || '🎁', n: t.it[f.id] || f.id, dest: f.t === 'mat' ? 'mat' : 'ruck' };
    });

    const CSS = `.chips{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 10px}.chips button{min-height:40px;padding:6px 14px;border-radius:999px;border:1px solid var(--fp-line,#2f3541);background:var(--fp-bg3,#2c323d);color:var(--fp-text,#eef1f5);font:600 13.5px system-ui;cursor:pointer;position:relative}.chips button.on{background:#69C350;border-color:#69C350;color:#10200c}
    .dot{position:absolute;top:-4px;right:-4px;min-width:16px;height:16px;padding:0 4px;border-radius:9px;background:#E53935;color:#fff;font:700 10.5px/16px system-ui;text-align:center}.tabs button{position:relative}
    .eico{display:inline-flex;align-items:center;justify-content:center;border-radius:50%;background:var(--fp-bg3,#262a33);border:1px solid var(--fp-line,#3a404c);line-height:1}
    .trow{display:flex;align-items:center;gap:12px;margin:0 0 8px}.trow .tp{width:56px;height:56px;flex:none}.trow .tp svg{width:100%;height:100%}.trow .tt{flex:1;min-width:0}.trow b{display:block;font:700 15px system-ui}.trow small{color:var(--fp-text2,#9aa3b2);font-size:13px}
    .pick{display:grid;grid-template-columns:repeat(auto-fill,minmax(104px,1fr));gap:8px;margin:0 0 10px}.pick button{min-height:44px;padding:8px;border-radius:12px;border:2px solid var(--fp-line,#2f3541);background:var(--fp-bg3,#2c323d);color:var(--fp-text,#eef1f5);font:600 13.5px system-ui;cursor:pointer;display:flex;flex-direction:column;align-items:center;gap:4px}.pick button.on{border-color:#69C350;background:color-mix(in srgb,#69C350 18%,var(--fp-bg3,#2c323d))}.pick button:disabled{opacity:.45;cursor:default}.pick .pp{width:54px;height:54px}.pick .pp svg{width:100%;height:100%}.pick small{font-size:11.5px;color:var(--fp-text2,#9aa3b2);text-align:center}
    .bigico{font-size:26px;line-height:1}.go2{width:100%;min-height:48px;font-size:15px}.lead2{margin:0 0 8px;font:600 14px system-ui}
    .beds{display:grid;grid-template-columns:repeat(auto-fill,minmax(96px,1fr));gap:8px}.bed{display:flex;flex-direction:column;align-items:center;gap:4px;padding:8px 6px;border-radius:12px;background:var(--fp-bg3,#2c323d);border:2px solid transparent;color:var(--fp-text,#eef1f5);font:600 12.5px system-ui;cursor:pointer;min-height:44px}.bed svg{width:72px;height:80px;overflow:visible}.bed.ripe{border-color:#F5C542;background:color-mix(in srgb,#F5C542 18%,var(--fp-bg3,#2c323d))}.bed.empty{opacity:.75;border-style:dashed;border-color:var(--fp-line,#2f3541)}.bed small{color:var(--fp-text2,#9aa3b2);font-size:11.5px;text-align:center}.bed .rb{background:#F5C542;color:#2a1e00;border-radius:999px;padding:4px 10px;font:700 12.5px system-ui}
    .medals{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:6px;margin:0 0 10px}.medal{display:flex;flex-direction:column;align-items:center;gap:2px;padding:6px 2px;border-radius:12px;background:var(--fp-bg3,#2c323d);font:600 11.5px system-ui;text-align:center}.medal .m{width:40px;height:40px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:20px;background:var(--fp-bg1,#555);filter:grayscale(1);opacity:.55;border:3px solid var(--fp-line,#777)}.medal.on .m{background:radial-gradient(circle at 35% 30%,#fff3b0,#F5C542 60%,#c99a1c);filter:none;opacity:1;border-color:#fff8d6;box-shadow:0 0 10px #F5C54266}.medal small{color:var(--fp-text2,#9aa3b2)}
    .sv{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:6px}.sv button{position:relative;display:flex;flex-direction:column;align-items:center;gap:2px;padding:8px 2px;border-radius:12px;border:1px solid var(--fp-line,#2f3541);background:var(--fp-bg3,#2c323d);color:var(--fp-text,#eef1f5);font:600 11.5px system-ui;cursor:pointer;min-height:44px}.sv .se{font-size:26px;line-height:1.1}.sv .unk .se{filter:brightness(0) opacity(.35)}.sv .r3{box-shadow:inset 0 0 0 2px #B58CFF}.sv .r2{box-shadow:inset 0 0 0 2px #4FA3E0}.sv i{font-style:normal;font-size:11px;color:var(--fp-text2,#9aa3b2)}
    .hc{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}.hc span{display:flex;align-items:center;gap:6px;padding:6px 10px;border-radius:10px;background:var(--fp-bg3,#2c323d);font:600 13px system-ui}.hc span.new{box-shadow:inset 0 0 0 2px #F5C542}.hc small{color:var(--fp-text2,#9aa3b2);font-size:11.5px}
    .cardbtn{width:100%;display:flex;align-items:center;gap:10px;text-align:left;padding:10px 12px;border-radius:12px;border:2px solid #F5C542;background:color-mix(in srgb,#F5C542 14%,var(--fp-bg2,#1b1f27));color:var(--fp-text,#eef1f5);font:700 14.5px system-ui;cursor:pointer;min-height:48px;margin:0 0 8px}.cardbtn.old{border-color:var(--fp-line,#2f3541);background:var(--fp-bg3,#2c323d);font-weight:600}
    .rthing{position:relative}.rthing .nd{position:absolute;top:3px;right:3px;padding:0 5px;height:16px;border-radius:9px;background:#E53935;color:#fff;font:800 9.5px/16px system-ui;letter-spacing:.04em}`;
    const POP_CSS = `.pcw{display:flex;flex-direction:column;gap:10px;max-width:min(92vw,1100px)}.pcw .cv{width:min(86vw,calc(64vh * 1000 / 620));max-width:100%}.pcw .cv.pt{width:min(86vw,calc(58vh * 600 / 1000))}.pcw .cv svg{width:100%;height:auto;display:block;border-radius:6px}.hc{display:flex;flex-wrap:wrap;gap:6px}.hc span{display:flex;align-items:center;gap:6px;padding:6px 10px;border-radius:10px;background:#2c323d;color:#eef1f5;font:600 13px system-ui}.hc span.new{box-shadow:inset 0 0 0 2px #F5C542}.hc small{color:#9aa3b2;font-size:11.5px}.pcol{min-height:48px;border:0;border-radius:12px;background:#69C350;color:#10200c;font:700 15px system-ui;cursor:pointer;padding:0 18px}.hdone{color:#a7dc93;font:600 14px system-ui}.sell2{min-height:44px;border-radius:10px;border:1px solid #3a404c;background:#2c323d;color:#eef1f5;font:700 13.5px system-ui;cursor:pointer;padding:0 14px;margin:4px 6px 0 0}.fact{background:#262a33;border-radius:12px;padding:10px 12px;margin:8px 0;font-size:14.5px}.big{font-size:56px;text-align:center;line-height:1.2}.pk{display:grid;grid-template-columns:repeat(auto-fill,minmax(88px,1fr));gap:6px}.pk button{min-height:64px;border-radius:12px;border:1px solid #3a404c;background:#2c323d;color:#eef1f5;font:600 12px system-ui;cursor:pointer;display:flex;flex-direction:column;align-items:center;gap:2px}.pk .se{font-size:24px}`;

    const methods = {
      _tt() { return T((this._snap() || {}).lang); },
      _en() { return (this._snap() || {}).lang === 'en'; },
      _neu() { return neuGet(this._pid); },
      _markNew(ids) { markNew(this._pid, ids); },
      _seenNeu(k) { const o = neuGet(this._pid); if (o[k]) { delete o[k]; neuSet(this._pid, o); } },
      _tabDots(st) {
        const neu = Object.keys(this._neu());
        const ruck = neu.filter((k) => !SOUV[k]).length; const album = neu.filter((k) => SOUV[k]).length;
        const back = (st.trips || []).filter((x) => x.finds && !x.done).length; const ripe = Object.values(st.plants || {}).filter((p) => p.ripe).length;
        return { garten: ripe, aus: back, ruck, album };
      },
      // ---------------------------------------------------------------- Ausflüge
      _aus(s, t, pr, st) {
        const tt = this._tt(); const en = this._en(); const today = st.today || ''; const trips = st.trips || [];
        const pet = (id) => st.pets[id] || {};
        const awayL = trips.filter((x) => !x.finds); const backL = trips.filter((x) => x.finds && !x.done);
        const when = (x) => { const d = dayDiff(x.back, today); return d <= 0 ? tt.backToday : d === 1 ? tt.backTomorrow : fmt(tt.backIn, { n: d }); };
        const row = (x, extra) => `<div class="trow"><span class="tp">${svgOf(x.pet, pet(x.pet))}</span><span class="tt"><b>${esc(titleOf(pet(x.pet), t))}</b><small>${PLACE_ICO[x.place]} ${esc(tt.place[x.place])} · ${esc(tt.days[x.days])}</small></span>${extra}</div>`;
        let h = '';
        if (backL.length) h += `<div class="tile" style="--pc:#F5C542"><div class="sec">${esc(tt.back)}</div>${backL.map((x) => `<button class="cardbtn" data-pcard="${esc(x.id)}"><span class="bigico">✉️</span><span style="flex:1">${esc(fmt(tt.cardFrom, { n: titleOf(pet(x.pet), t) }))}<br><small style="font-weight:500">${PLACE_ICO[x.place]} ${esc(tt.place[x.place])}</small></span><span>›</span></button>`).join('')}</div>`;
        h += `<div class="tile" style="--pc:#4FA3E0"><div class="sec">${esc(tt.away)} · ${awayL.length}/3</div>${awayL.length ? awayL.map((x) => row(x, `<small>${esc(when(x))}</small>`)).join('') : `<p class="hint">${esc(tt.noneAway)}</p>`}</div>`;
        h += `<div class="tile" style="--pc:#69C350"><div class="sec">${esc(tt.neu)}</div>${this._newTrip(t, tt, st, en, today)}</div>`;
        const old = trips.filter((x) => x.done);
        h += `<details class="tile" style="--pc:#9aa3b2"><summary class="okb" style="list-style:none;display:inline-block">${esc(tt.old)} (${old.length})</summary><div style="margin-top:10px">${old.length ? old.slice().reverse().map((x) => `<button class="cardbtn old" data-pcard="${esc(x.id)}"><span class="bigico">📬</span><span style="flex:1">${esc(fmt(tt.cardFrom, { n: titleOf(pet(x.pet), t) }))}<br><small>${PLACE_ICO[x.place]} ${esc(tt.place[x.place])} · ${esc(x.done)}</small></span></button>`).join('') : `<p class="hint">${esc(tt.oldNone)}</p>`}</div></details>`;
        return h;
      },
      _newTrip(t, tt, st, en, today) {
        if (st.trips_on === false) return `<p class="hint">${esc(tt.err.trips_off)}</p>`;
        if ((st.away || []).length >= 3) return `<p class="hint">${esc(tt.full)}</p>`;
        if (st.trip_day === today) return `<p class="hint">${esc(tt.tomorrow)}</p>`;
        const awaySet = new Set(st.away || []); const busy = new Set((st.trips || []).filter((x) => !x.done).map((x) => x.pet));
        const ok = (st.home || []).filter((k) => (st.pets[k] || {}).step >= 2 && !awaySet.has(k) && !busy.has(k));
        if (!ok.length) return `<p class="hint">${esc(tt.none)}</p>`;
        const n = this._nt || (this._nt = {});
        const list = n.more ? ok : (st.suggest || []).filter((k) => ok.includes(k)).concat(ok).filter((k, i, a) => a.indexOf(k) === i).slice(0, 3);
        if (!ok.includes(n.pet)) n.pet = list[0];
        const p = st.pets[n.pet] || {}; const big = p.step >= 3; const map = !!(st.inv || {}).schatzkarte;
        if (!n.days || (n.days === 7 && !big)) n.days = big ? 2 : 1;
        if (!n.place || (n.place === 'hoehle' && !map)) n.place = 'wald';
        const tools = n.days >= 2 ? ['kompass', 'fernglas'].filter((k) => (st.inv || {})[k]).map((k) => t.it[k] || k) : [];
        const food = (st.inv || {}).futter || 0; const drink = (st.inv || {}).wasser || 0; const can = food >= n.days && drink >= n.days;
        const buy = ['kompass', 'fernglas'].map((k) => ((st.inv || {})[k] ? `<span class="okb" style="opacity:.7">${EMO[k]} ${esc(t.it[k] || k)}: ${esc(tt.have)}</span>` : `<button class="okb" data-tbuy="${k}">${EMO[k]} ${esc(fmt(tt.buyBtn, { n: t.it[k] || k, p: (st.prices || {})[k] || '' }))}</button>`)).join(' ');
        return `<p class="lead2">${esc(tt.who)}</p><div class="pick">${list.map((k) => `<button data-tpet="${esc(k)}" class="${k === n.pet ? 'on' : ''}" aria-pressed="${k === n.pet}"><span class="pp">${svgOf(k, st.pets[k])}</span>${esc(titleOf(st.pets[k], t))}</button>`).join('')}</div>
          ${ok.length > 3 ? `<button class="okb" data-tmore style="margin:0 0 10px">${esc(n.more ? tt.fewer : tt.others)}</button>` : ''}
          <p class="lead2">${esc(tt.where)}</p><div class="pick">${PLACES.map((k) => `<button data-tplace="${k}" class="${k === n.place ? 'on' : ''}" aria-pressed="${k === n.place}" ${k === 'hoehle' && !map ? 'disabled' : ''}><span class="bigico">${PLACE_ICO[k]}</span>${esc(tt.place[k])}${k === 'hoehle' && !map ? `<small>${esc(tt.needMap)}</small>` : ''}</button>`).join('')}</div>
          <p class="lead2">${esc(tt.long)}</p><div class="pick">${[1, 2, 7].map((d) => `<button data-tdays="${d}" class="${d === n.days ? 'on' : ''}" aria-pressed="${d === n.days}" ${d === 7 && !big ? 'disabled' : ''}>${esc(tt.days[d])}${d === 7 ? `<small>${esc(tt.onlyBig)}</small>` : ''}</button>`).join('')}</div>
          <p class="hint">🎒 ${esc(fmt(tt.pack, { n: n.days }))}${tools.length ? ` · ${esc(fmt(tt.tools, { t: tools.join(' + ') }))}` : ''}</p>
          ${can ? '' : `<p class="hint" style="color:#FF8A3D">⚠️ ${esc(tt.err.no_food)}</p>`}
          <button class="okb green go2" data-tgo ${can && !this._tbusy ? '' : 'disabled'} style="margin-top:10px">${this._tbusy ? '…' : esc(tt.go)}</button>
          <p class="hint" style="margin-top:12px">${esc(tt.buy)}</p><div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:6px">${buy}</div>`;
      },
      async _cardPop(tripId) {
        const s = this._snap(); const st = s.pets[this._pid]; const t = this._t(); const tt = this._tt(); const en = this._en();
        const trip = (st.trips || []).find((x) => x.id === tripId); if (!trip || !trip.finds) return;
        const pet = st.pets[trip.pet] || { kind: 'fuchs', step: 2 }; const pr = (s.persons || []).find((p) => p.id === this._pid) || {};
        const fs = findsOf(trip, en, t); const fund = fs.filter((f) => f.dest === 'souv').concat(fs.filter((f) => f.dest !== 'souv')).map((f) => [f.e, f.n, f.dest === 'souv' ? 'souv' : f.dest === 'mat' ? 'mat' : 'ruck']);
        const portrait = window.innerWidth / Math.max(1, window.innerHeight) < 0.85;
        try { await L().CARD.fonts(); } catch (e) { /* fonts are optional */ }
        let svg = '';
        try { svg = L().CARD.svg({ seed: trip.seed, ort: trip.place, kind: pet.kind || 'fuchs', step: pet.step || 2, name: pet.nick || titleOf(pet, t), kid: pr.name || '', fund, portrait, lang: en ? 'en' : 'de', south: !!(s.season || {}).south }); } catch (e) { svg = ''; }
        const chips = () => `${fs.map((f) => { const nw = trip.done ? false : f.dest === 'souv' && !(st.souv || {})[f.k]; return `<span class="${nw ? 'new' : ''}">${f.e} ${esc(f.n)}<small>${f.dest === 'souv' ? (nw ? esc(tt.newFind) : esc(tt.toAlbum)) : f.dest === 'pts' || f.dest === 'egg' ? '' : esc(tt.toRuck)}</small></span>`; }).join('')}${trip.grow ? `<span>📏 ${esc(fmt(tt.grew, { n: trip.grow }))}</span>` : ''}`;
        const reward = trip.done ? 0 : fs.filter((f, i) => f.dest === 'souv' && !(st.souv || {})[f.k] && fs.findIndex((g) => g.k === f.k) === i).reduce((a, f) => a + ({ 1: 10, 2: 30, 3: 80 }[(SOUV[f.k] || [0, 0, 2])[2]] || 0), 0);
        const html = `<style>${POP_CSS}</style><div class="pcw"><div class="cv ${portrait ? 'pt' : ''}">${svg}</div><div class="sec">${esc(tt.brought)}</div><div class="hc">${chips()}</div>${reward ? `<p class="hint">⭐ ${esc(fmt(tt.finder, { n: reward }))}</p>` : ''}${trip.done ? `<p class="hdone">${esc(tt.collected)}</p>` : `<button class="pcol" data-col>${esc(tt.collect)}</button><p class="hdone" hidden>${esc(tt.collected)}</p>`}</div>`;
        modal(fmt(tt.cardFrom, { n: titleOf(pet, t) }), html, (root) => {
          const b = root.querySelector('[data-col]'); if (!b) return;
          b.addEventListener('click', async () => {
            b.disabled = true; b.textContent = '…';
            try {
              const res = await call(this._store, this._pid, 'collect', { trip: trip.id });
              markNew(this._pid, (res.finds || []).filter((f) => f.t === 'souv' || f.t === 'item' || f.t === 'mat').map((f) => f.id));
              b.remove(); root.querySelector('.hdone').hidden = false;
              if (res.pts) toast(root.querySelector('.box') || root, fmt(tt.pts, { n: res.pts }));
              this.update();
            } catch (e) { b.disabled = false; b.textContent = tt.collect; toast(root.querySelector('.box') || root, terr(tt, t, e)); }
          });
        }, '#F5C542', { solid: true });
      },
      // ---------------------------------------------------------------- Rucksack
      _ruck(t, st) {
        const tt = this._tt(); const chip = this._rchip || 'pflege'; const inv = st.inv || {}; const neu = this._neu(); const dots = (ks) => ks.filter((k) => neu[k]).length;
        const fav = Object.keys(inv).filter((k) => k.startsWith('lf_')).sort();
        const G = { pflege: ['futter', 'wasser', 'keks', 'energy', 'seife', 'happy', ...fav, ...PFLEGE_NEW, 'wachs_s', 'wachs_m', 'wachs_l', 'glitzerpille'],
          pflanzen: [...PLANTS.map(SEED), 'honigwabe'], material: MAT,
          deko: [...Object.keys(inv).filter((k) => L().GARDEN && L().GARDEN.has(k)), 'ball', 'wolle', 'blasen', 'buerste', 'kissen', 'laterne', 'frisbee', 'trampolin', 'rutschbahn', 'kuerbislaterne', 'kompass', 'fernglas', 'schatzkarte', 'sternenstein', 'weitblick', 'zauberspiegel', 'traumkristall', 'regenbogenfeder'] };
        const chips = `<div class="chips">${Object.keys(G).map((k) => { const n = dots(G[k]); return `<button data-rchip="${k}" class="${k === chip ? 'on' : ''}" aria-pressed="${k === chip}">${esc(tt.chips[k])}${n ? `<span class="dot">${n}</span>` : ''}</button>`; }).join('')}</div>`;
        const ids = G[chip].filter((k) => chip === 'material' || chip === 'pflanzen' || inv[k] || ['futter', 'wasser'].includes(k));
        const things = ids.length ? `<div class="things">${ids.map((k) => `<button class="thing rthing ${inv[k] ? '' : 'none'}" data-rinfo="${esc(k)}">${k === 'futter' ? L().ICO.icoB(L().ICO.FOOD[(st.pets[st.active] || {}).kind] || 'apfel', 34) : ico(k, 34)}<b>${esc(t.it[k] || k)}</b><span class="tg"></span><i>${inv[k] || 0}×</i>${neu[k] ? `<span class="nd">${esc(tt.neuDot)}</span>` : ''}</button>`).join('')}</div>` : `<p class="hint">${esc(tt.empty)}</p>`;
        const hint = chip === 'material' ? `<p class="hint">${esc(tt.matHint)}</p>` : chip === 'pflanzen' ? `<p class="hint">${esc(tt.plantHint)}</p>` : '';
        return `${chips}<div class="tile" style="--pc:${{ pflege: '#69C350', pflanzen: '#8BC34A', material: '#A1704A', deko: '#4FA3E0' }[chip]}">${things}${hint}</div>`;
      },
      _rinfo(k) {
        const s = this._snap(); const st = s.pets[this._pid]; const t = this._t(); const tt = this._tt(); const inv = st.inv || {};
        this._seenNeu(k);
        const isNew = k.startsWith('lf_') || EMO[k];
        if (!isNew) { this._info(k); return; }
        const x = (t.info.x || {})[k] || ['', '', '']; const have = inv[k] || 0; const act = st.pets[st.active] || {};
        const plantK = PLANTS.find((p) => SEED(p) === k);
        let btn = '';
        if (have && plantK) btn = (st.plants || {})[plantK] ? `<p class="hint">✓ ${esc(tt.planted)}</p>` : `<button class="pcol" data-ract="plant">${esc(tt.plant)}</button>`;
        else if (have && GLOBAL_USE.includes(k)) btn = `<button class="pcol" data-ract="use">${esc(tt.use)}</button>`;
        else if (have && (PET_USE.includes(k) || k.startsWith('lf_')) && act.step > 0) btn = `<button class="pcol" data-ract="use">${esc(fmt(tt.useFor, { n: titleOf(act, t) }))}</button>`;
        const sell = have && (MAT.includes(k) || plantK) ? `<button class="sell2" data-ract="sell">${esc(fmt(tt.sell, { n: 2 }))}</button>` : '';
        const html = `<style>${POP_CSS}</style><div class="big">${ico(k, 64)}</div><p class="fact">${esc(x[0])}</p>${x[1] ? `<p><b>✨ ${esc(t.info.eff)}:</b> ${esc(x[1])}</p>` : ''}${x[2] ? `<p class="hint">${esc(t.info.from)}: ${esc(x[2])}</p>` : ''}<p class="hint">${esc(t.info.have)} ${have}×</p><div>${btn} ${sell}</div><p class="res hint"></p>`;
        modal(t.it[k] || k, html, (root, close) => {
          root.querySelectorAll('[data-ract]').forEach((b) => b.addEventListener('click', async () => {
            const a = b.dataset.ract; b.disabled = true;
            try {
              let r;
              if (a === 'plant') r = await call(this._store, this._pid, 'plant', { kind: plantK });
              else if (a === 'sell') r = await call(this._store, this._pid, 'sell', { item: k });
              else r = await call(this._store, this._pid, 'use', { item: k, pet: st.active });
              root.querySelector('.res').textContent = a === 'sell' ? fmt(tt.sold, { n: (r && r.pts) || 2 }) : tt.used;
              this.update(); setTimeout(close, 1200);
            } catch (e) { b.disabled = false; root.querySelector('.res').textContent = terr(tt, t, e); }
          }));
        }, '#69C350');
      },
      // ---------------------------------------------------------------- Album
      _album(s, t, st) {
        const tt = this._tt(); const en = this._en(); const chip = this._achip || 'tiere'; const neu = this._neu();
        const nSouv = Object.keys(neu).filter((k) => SOUV[k]).length;
        const chips = `<div class="chips">${Object.keys(tt.achips).map((k) => `<button data-achip="${k}" class="${k === chip ? 'on' : ''}" aria-pressed="${k === chip}">${esc(tt.achips[k])}${k === 'souv' && nSouv ? `<span class="dot">${nSouv}</span>` : ''}</button>`).join('')}</div>`;
        if (chip === 'tiere') return chips + this._coll(s, t, st);
        if (chip === 'post') {
          const done = (st.trips || []).filter((x) => x.finds).slice().reverse();
          return `${chips}<div class="tile" style="--pc:#F5C542">${done.length ? done.map((x) => `<button class="cardbtn ${x.done ? 'old' : ''}" data-pcard="${esc(x.id)}"><span class="bigico">${x.done ? '📬' : '✉️'}</span><span style="flex:1">${esc(fmt(tt.cardFrom, { n: titleOf(st.pets[x.pet] || {}, t) }))}<br><small>${PLACE_ICO[x.place]} ${esc(tt.place[x.place])}${x.done ? ` · ${esc(x.done)}` : ''}</small></span></button>`).join('') : `<p class="hint">${esc(tt.oldNone)}</p>`}</div>`;
        }
        const have = st.souv || {}; const bad = new Set(st.badges || []);
        const medals = `<div class="sec">${esc(tt.badges)}</div><div class="medals">${PLACES.map((p) => { const a = Object.keys(SOUV).filter((k) => SOUV[k][1] === p && have[k]).length; return `<div class="medal ${bad.has(p) ? 'on' : ''}" title="${esc(fmt(tt.badgeTxt, { p: tt.place[p] }))}"><span class="m">${PLACE_ICO[p]}</span>${esc(tt.place[p])}<small>${esc(fmt(tt.badgeOf, { a }))}</small></div>`; }).join('')}</div>`;
        const grid = (keys) => `<div class="sv">${keys.map((k) => { const c = have[k] || 0; return `<button class="${c ? '' : 'unk'} r${SOUV[k][2]} rthing" data-souv="${esc(k)}" aria-label="${esc(c ? sName(k, en) : tt.notYet)}"><span class="se">${SOUV[k][0]}</span>${c ? esc(sName(k, en)) : '?'}<i>${c ? `${c}×` : esc(tt.rar[SOUV[k][2]])}</i>${neu[k] ? `<span class="nd">${esc(tt.neuDot)}</span>` : ''}</button>`; }).join('')}</div>`;
        const dup = (p) => Object.keys(SOUV).filter((k) => SOUV[k][1] === p).reduce((n, k) => n + Math.max(0, (have[k] || 0) - 1), 0);
        const miss = (p) => Object.keys(SOUV).filter((k) => SOUV[k][1] === p && !have[k] && SOUV[k][2] < 3);
        const places = PLACES.map((p) => `<div class="tile" style="--pc:${bad.has(p) ? '#F5C542' : '#4FA3E0'}"><div class="sec">${PLACE_ICO[p]} ${esc(tt.place[p])}</div>${grid(Object.keys(SOUV).filter((k) => SOUV[k][1] === p))}${dup(p) >= 3 && miss(p).length ? `<button class="okb" data-trade="${p}" style="margin-top:8px">🔁 ${esc(tt.trade)}</button>` : ''}</div>`).join('');
        const seas = `<div class="tile" style="--pc:#E36BD2"><div class="sec">${esc(tt.seasonTitle)}</div><p class="hint" style="margin:0 0 8px">${esc(tt.seasonHint)}</p>${grid(SEASONS.flatMap((x) => Object.keys(SOUV).filter((k) => SOUV[k][1] === x)))}</div>`;
        return chips + medals + places + seas;
      },
      _souvInfo(k) {
        const st = this._snap().pets[this._pid]; const t = this._t(); const tt = this._tt(); const en = this._en(); const c = (st.souv || {})[k] || 0;
        this._seenNeu(k);
        if (!c) { toast(this.shadowRoot.querySelector('.card') || this.shadowRoot, `${SOUV[k][0]} ${tt.notYet} · ${tt.place[SOUV[k][1]]} · ${tt.rar[SOUV[k][2]]}`); return; }
        const price = { 1: 1, 2: 5, 3: 15 }[SOUV[k][2]];
        const html = `<style>${POP_CSS}</style><div class="big">${SOUV[k][0]}</div><p class="hint" style="text-align:center">${PLACE_ICO[SOUV[k][1]]} ${esc(tt.place[SOUV[k][1]])} · ${esc(tt.rar[SOUV[k][2]])} · ${esc(fmt(tt.count, { n: c }))}</p><div class="fact"><b>💡 ${esc(tt.know)}</b><br>${esc(sFact(k, en))}</div>${c > 1 ? `<button class="sell2" data-sell>${esc(fmt(tt.sell, { n: price }))}</button>` : ''}<p class="res hint"></p>`;
        modal(sName(k, en), html, (root) => {
          const b = root.querySelector('[data-sell]'); if (!b) return;
          b.addEventListener('click', async () => { b.disabled = true; try { await call(this._store, this._pid, 'sell', { item: k }); root.querySelector('.res').textContent = fmt(tt.sold, { n: price }); this.update(); } catch (e) { root.querySelector('.res').textContent = terr(tt, t, e); } });
        }, '#4FA3E0');
      },
      _trade(place) {
        const st = this._snap().pets[this._pid]; const t = this._t(); const tt = this._tt(); const en = this._en(); const have = st.souv || {};
        const miss = Object.keys(SOUV).filter((k) => SOUV[k][1] === place && !have[k] && SOUV[k][2] < 3);
        const html = `<style>${POP_CSS}</style><p class="hint">${esc(tt.tradePick)}</p><div class="pk">${miss.map((k) => `<button data-want="${esc(k)}"><span class="se">${SOUV[k][0]}</span>${esc(sName(k, en))}<small>${esc(tt.rar[SOUV[k][2]])}</small></button>`).join('')}</div><p class="res hint"></p>`;
        modal(tt.trade, html, (root, close) => {
          root.querySelectorAll('[data-want]').forEach((b) => b.addEventListener('click', async () => {
            root.querySelectorAll('[data-want]').forEach((x) => { x.disabled = true; });
            try { await call(this._store, this._pid, 'trade', { place, item: b.dataset.want }); markNew(this._pid, [b.dataset.want]); root.querySelector('.res').textContent = fmt(tt.tradeDone, { n: sName(b.dataset.want, en) }); this.update(); setTimeout(close, 1200); } catch (e) { root.querySelector('.res').textContent = terr(tt, t, e); root.querySelectorAll('[data-want]').forEach((x) => { x.disabled = false; }); }
          }));
        }, '#4FA3E0');
      },
      // ---------------------------------------------------------------- plant beds under the garden
      _beds(st) {
        const tt = this._tt(); const inv = st.inv || {}; const P = L().PLANTS; const days = st.plant_days || {};
        const pl = st.plants || {}; const shown = PLANTS.filter((k) => pl[k] || inv[SEED(k)]);
        if (!shown.length) return `<p class="hint">🌱 ${esc(tt.noSeed)}</p>`;
        const bed = (k) => {
          const p = pl[k];
          if (!p) return `<button class="bed empty" data-rinfo="${SEED(k)}"><svg viewBox="-45 -112 90 120">${P ? P.svg(k, 1) : ''}</svg>${esc(tt.plantName[k])}<small>${esc(tt.addSeed)}</small></button>`;
          const need = (days[k] || 5) * (p.n ? 0.55 : 1); const stage = p.ripe ? 5 : Math.max(1, Math.min(4, 1 + Math.floor((p.g / need) * 4)));
          const left = Math.max(1, Math.ceil(need - p.g));
          return `<button class="bed ${p.ripe ? 'ripe' : ''}" ${p.ripe ? `data-harvest="${k}"` : `data-bedinfo="${k}"`} aria-label="${esc(tt.plantName[k])}"><svg viewBox="-45 -112 90 120">${P ? P.svg(k, stage) : ''}</svg>${esc(tt.plantName[k])}${p.ripe ? `<span class="rb">${esc(tt.ripe)}</span>` : `<small>${esc(fmt(tt.grows, { n: left }))}</small>`}</button>`;
        };
        return `<div class="sec" style="margin-top:10px">🌱 ${esc(tt.beds)}</div><div class="beds">${shown.map(bed).join('')}</div>`;
      },
      async _harvest(k, btn) {
        const t = this._t(); const tt = this._tt(); if (btn) btn.disabled = true;
        try { const r = await call(this._store, this._pid, 'harvest', { kind: k }); toast(this.shadowRoot.querySelector('.card') || this.shadowRoot, (r && r.fest ? tt.harvest.kuerbisFest : tt.harvest[k]) + (r && r.full ? ` ${fmt(tt.harvest.full, { n: t.it[r.full] || r.full })}` : '')); this.update(); } catch (e) { if (btn) btn.disabled = false; toast(this.shadowRoot.querySelector('.card') || this.shadowRoot, terr(tt, t, e)); }
      },
      async _tripGo() {
        const t = this._t(); const tt = this._tt(); const n = this._nt || {}; const st = this._snap().pets[this._pid];
        if (this._tbusy || !n.pet) return; this._tbusy = true; this._render();
        try { await call(this._store, this._pid, 'trip', { pet: n.pet, place: n.place, days: n.days }); this._tbusy = false; this._nt = null; toast(this.shadowRoot.querySelector('.card') || this.shadowRoot, fmt(tt.started, { n: titleOf(st.pets[n.pet] || {}, t) })); this.update(); } catch (e) { this._tbusy = false; this._render(); toast(this.shadowRoot.querySelector('.card') || this.shadowRoot, terr(tt, t, e)); }
      },
      // clicks of part 2; true = handled
      _tripClick(q) {
        let b;
        if ((b = q('[data-rchip]'))) { this._rchip = b.dataset.rchip; this._render(); return true; }
        if ((b = q('[data-achip]'))) { this._achip = b.dataset.achip; this._render(); return true; }
        if ((b = q('[data-rinfo]'))) { this._rinfo(b.dataset.rinfo); return true; }
        if ((b = q('[data-souv]'))) { this._souvInfo(b.dataset.souv); return true; }
        if ((b = q('[data-trade]'))) { this._trade(b.dataset.trade); return true; }
        if ((b = q('[data-pcard]'))) { this._cardPop(b.dataset.pcard); return true; }
        if ((b = q('[data-harvest]'))) { this._harvest(b.dataset.harvest, b); return true; }
        if ((b = q('[data-bedinfo]'))) { const tt = this._tt(); toast(this.shadowRoot.querySelector('.card') || this.shadowRoot, `${tt.plantName[b.dataset.bedinfo]}: ${tt.harvest[b.dataset.bedinfo]}`); return true; }
        if ((b = q('[data-tpet]'))) { (this._nt = this._nt || {}).pet = b.dataset.tpet; this._render(); return true; }
        if ((b = q('[data-tplace]'))) { (this._nt = this._nt || {}).place = b.dataset.tplace; this._render(); return true; }
        if ((b = q('[data-tdays]'))) { (this._nt = this._nt || {}).days = Number(b.dataset.tdays); this._render(); return true; }
        if (q('[data-tmore]')) { this._nt = this._nt || {}; this._nt.more = !this._nt.more; this._render(); return true; }
        if (q('[data-tgo]')) { this._tripGo(); return true; }
        if ((b = q('[data-tbuy]'))) { const t = this._t(); const tt = this._tt(); b.disabled = true; call(this._store, this._pid, 'buy', { item: b.dataset.tbuy }).then(() => this.update()).catch((e) => { b.disabled = false; toast(this.shadowRoot.querySelector('.card') || this.shadowRoot, terr(tt, t, e)); }); return true; }
        return false;
      },
    };
    return { methods, css: CSS, tabs: (lang) => T(lang).tabs, stat: (lang) => T(lang).stat };
  };
})();
