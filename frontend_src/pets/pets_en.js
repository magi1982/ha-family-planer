// English texts for the pet graphics (window.FPPETS_EN): kinds, forms, looks, foods and the short messages while caring.
// The names in the evolution tree stay German inside: the server stores them and the tree finds a pet by its stored name
// (tree.js pathOf). So texts are only translated at the moment they are shown, never before they are sent.
(() => {
  const KIND = {
    // the same in both languages, needed for the names of the lines ("Glut-Panda")
    Panda: 'Panda', Hamster: 'Hamster', Otter: 'Otter', Axolotl: 'Axolotl', Pony: 'Pony', Koala: 'Koala', Flamingo: 'Flamingo', Tiger: 'Tiger',
    Pegasus: 'Pegasus', Kitsune: 'Kitsune', Yeti: 'Yeti', Nessie: 'Nessie', Wolpertinger: 'Wolpertinger',
    Fuchs: 'Fox', Katze: 'Cat', Hund: 'Dog', Hase: 'Rabbit', Igel: 'Hedgehog', Waschbär: 'Raccoon', Erdmännchen: 'Meerkat',
    Eichhörnchen: 'Squirrel', Maus: 'Mouse', Einhorn: 'Unicorn', Frosch: 'Frog', Eidechse: 'Lizard', Chamäleon: 'Chameleon',
    Drache: 'Dragon', Eule: 'Owl', Pinguin: 'Penguin', Ente: 'Duck', Papagei: 'Parrot', Biene: 'Bee', Marienkäfer: 'Ladybird',
    Schmetterling: 'Butterfly', Reh: 'Deer', Faultier: 'Sloth', Robbe: 'Seal', Biber: 'Beaver', Fledermaus: 'Bat',
    Kolibri: 'Hummingbird', Phönix: 'Phoenix', Greif: 'Griffin'
  };
  // first half of the names of the lines ("Glut-Fuchs" -> "Ember fox")
  const PRE = {
    Glut: 'Ember', Flammen: 'Flame', Lava: 'Lava', Tau: 'Dew', Wellen: 'Wave', Ozean: 'Ocean', Mond: 'Moon', Schatten: 'Shadow',
    Galaxie: 'Galaxy', Moos: 'Moss', Wald: 'Forest', Urwald: 'Jungle', Zucker: 'Sugar', Feen: 'Fairy', Zauber: 'Magic', Wolken: 'Cloud',
    Sternen: 'Star', Himmels: 'Sky', Frost: 'Frost', Eis: 'Ice', Polar: 'Polar', Leucht: 'Glowing'
  };
  // special colours ("Goldfell-Katze" -> "Golden cat")
  const SKIN = {
    Gold: 'Golden', Silber: 'Silver', Kristall: 'Crystal', Feuer: 'Fire', Galaxie: 'Galaxy', Schatten: 'Shadow', Neon: 'Neon',
    Smaragd: 'Emerald', 'Rosé-Gold': 'Rose gold', Lava: 'Lava', Opal: 'Opal', Regenbogen: 'Rainbow'
  };
  const COLOUR = {
    Rotfuchs: 'Red fox', Silberfuchs: 'Silver fox', Polarfuchs: 'Arctic fox', 'Grau getigert': 'Grey tabby',
    'Rot getigert': 'Ginger tabby', Schwarz: 'Black', Braun: 'Brown', Hellbraun: 'Light brown', Schneeweiss: 'Snow white',
    Schoko: 'Chocolate', Natur: 'Natural', Hell: 'Light', Nacht: 'Night', Grau: 'Grey', Rötlich: 'Reddish', Silber: 'Silver',
    Klassisch: 'Classic', 'Roter Panda': 'Red panda', Dunkel: 'Dark', Rot: 'Red', Regenbogen: 'Rainbow', Pastell: 'Pastel',
    Grün: 'Green', Blau: 'Blue', Rosa: 'Pink', Gelb: 'Yellow', Türkis: 'Turquoise', Waldkauz: 'Tawny owl', Schneeeule: 'Snowy owl',
    Kaiser: 'Emperor', Zwergpinguin: 'Little penguin', Felsen: 'Rockhopper', 'Blau-gelb': 'Blue and yellow', 'Weisses Reh': 'White deer',
    Schimmel: 'White horse', Rappe: 'Black horse', Moos: 'Moss', Lila: 'Purple', 'Weisser Tiger': 'White tiger', Weiss: 'White',
    Rosé: 'Rose', Feuer: 'Fire', Eis: 'Ice', Schnee: 'Snow', Eisblau: 'Ice blue'
  };
  const LOOK = {
    Goldschein: 'Golden glow', Eisschein: 'Icy glow', Rosaschein: 'Pink glow', Regenbogenschein: 'Rainbow glow',
    Funkenwirbel: 'Swirling sparks', 'Herzchen-Wolke': 'Cloud of hearts', Sternenkranz: 'Ring of stars', Flammenkranz: 'Ring of flames',
    'Glut-Mähne': 'Ember mane', 'Blätter-Mähne': 'Leafy mane', 'Eis-Kragen': 'Ice collar', 'Wasser-Flossen': 'Water fins',
    'Mond-Schein': 'Moonglow', 'Sonnen-Kranz': 'Sun crown', 'Zucker-Horn': 'Sugar horn', 'Pilz-Hut': 'Mushroom hat',
    'Riesen-Blüte': 'Giant flower', 'Sternschnuppen-Schweif': 'Shooting star tail', 'Wolken-Schweif': 'Cloud tail',
    Engelsflügel: 'Angel wings', Drachenflügel: 'Dragon wings', Schmetterlingsflügel: 'Butterfly wings', Feuerflügel: 'Fire wings',
    Pfauenfächer: 'Peacock fan', Kristallzacken: 'Crystal spikes', 'Extra-langer Schwanz': 'Extra long tail',
    'Drei Schwänze': 'Three tails', Flammenschwanz: 'Flame tail', 'Mega-Mähne': 'Mega mane', Stachelfrisur: 'Spiky hair',
    Lockenpracht: 'Lots of curls', Federhaube: 'Feather crest', 'Tukan-Schnabel': 'Toucan beak', Adlerschnabel: 'Eagle beak',
    Säbelzähne: 'Sabre teeth', Widderhörner: 'Ram horns', Kristallhorn: 'Crystal horn', Riesengeweih: 'Giant antlers',
    Elfenohren: 'Elf ears', 'Fleck ums Auge': 'Eye patch', 'zweifarbiges Gesicht': 'Two-coloured face',
    'Blitz auf der Backe': 'Lightning on the cheek', 'Herz auf der Backe': 'Heart on the cheek',
    'Mond auf der Stirn': 'Moon on the forehead', Flügelchen: 'Little wings', Löwenmähne: 'Lion mane', Feenflügel: 'Fairy wings',
    'Fell-Tolle': 'Fluffy quiff', Locke: 'Curl', 'Wuschel-Kamm': 'Shaggy crest', Flauschbacken: 'Fluffy cheeks',
    'Stern auf der Stirn': 'Star on the forehead', Sommersprossen: 'Freckles', Flecken: 'Spots', Streifen: 'Stripes',
    'weisse Söckchen': 'White socks', Glitzerfell: 'Glitter fur', Hörnchen: 'Little horns', Geweih: 'Antlers'
  };
  const ABIL = {
    'Blümchen-Spur': 'Flower trail', 'Pilze ploppen': 'Popping mushrooms', 'Kristalle wachsen': 'Growing crystals',
    'Feuer-Fussspuren': 'Fiery footprints', 'Glitzer-Pfoten': 'Glitter paws', Blätterwirbel: 'Swirling leaves',
    Funkenspur: 'Trail of sparks', 'Herzchen-Spur': 'Trail of hearts', 'Musik-Spur': 'Trail of music', Seifenblasen: 'Bubbles',
    Schneegestöber: 'Snow flurry', 'Regenbogen-Spur': 'Rainbow trail', 'Blitz vom Himmel': 'Lightning from the sky',
    Sternschnuppen: 'Shooting stars', 'Schmetterlinge folgen': 'Butterflies follow', 'eigene Regenwolke': 'Its own rain cloud'
  };
  const SPECIAL = {
    Regenbogenflug: 'Rainbow flight', Feuerkreis: 'Ring of fire', Sturzflug: 'Nosedive', Fuchsfeuer: 'Foxfire',
    Schneestampfer: 'Snow stomp', Riesenwelle: 'Giant wave', 'Hasensprung-Flug': 'Hop and fly', Mäuselsprung: 'Mouse pounce',
    Vorwärtssalto: 'Front flip', 'Stöckchen holen': 'Fetch', Riesensprung: 'Giant leap', 'Kugel-Roller': 'Ball roll',
    'Futter waschen': 'Washing food', Purzelbaum: 'Somersault', 'Wache stehen': 'On guard', 'Nuss vergraben': 'Burying a nut',
    'Backen stopfen': 'Stuffing its cheeks', 'Flitz-Zickzack': 'Zigzag dash', Regenbogensprung: 'Rainbow jump',
    'Auf dem Rücken treiben': 'Floating on its back', Zungenschlag: 'Tongue flick', 'Blubber-Lachen': 'Bubbly laugh',
    Liegestütze: 'Push-ups', Farbwechsel: 'Colour change', 'Feuer spucken': 'Breathing fire', 'Kopf drehen': 'Head turn',
    Bauchrutscher: 'Belly slide', 'Quak-Flatter': 'Quack and flap', Plappern: 'Chatter', Schwänzeltanz: 'Waggle dance',
    Glückskäfer: 'Lucky ladybird', Flügelglanz: 'Shining wings', Bocksprünge: 'Leaps', 'Galopp-Runde': 'Gallop',
    'Kuschel-Nickerchen': 'Cuddly nap', 'Zeitlupen-Winken': 'Slow wave', Klatschen: 'Clapping', 'Holz knabbern': 'Gnawing wood',
    'Flamingo-Ballett': 'Flamingo ballet', Ultraschall: 'Ultrasound', 'Schwirr-Stopp': 'Hover stop', Brüllen: 'Roar'
  };
  const FOOD = {
    Apfel: 'Apple', Beeren: 'Berries', Fisch: 'Fish', Knochen: 'Bone', Karotte: 'Carrot', Bambus: 'Bamboo', Nuss: 'Nut', Körner: 'Seeds',
    Käse: 'Cheese', Grille: 'Cricket', Wurm: 'Worm', Chili: 'Chilli', Nektar: 'Nectar', Blatt: 'Leaf', Zweig: 'Twig', Garnele: 'Shrimp',
    Fleisch: 'Meat'
  };
  const PLACE = {
    Wiese: 'Meadow', Blumen: 'Flowers', Pfosten: 'Post', Ast: 'Branch', Flug: 'Air', Dach: 'Roof', Baum: 'Tree', Stein: 'Sun stone',
    Napf: 'Food bowl', Teichrand: 'Pond edge', Teich: 'Pond', Huegel: 'Sand hill'
  };
  const TREE = {
    Ei: 'Egg', Jung: 'Young', Gross: 'Grown', gross: 'grown', Endform: 'Final form', Spezialfarbe: 'Special colour', Schein: 'Glow',
    'neue Form': 'new form', Legende: 'Legend', 'ab 30': 'from 30', 'ab 150': 'from 150', 'ab 450': 'from 450', 'ab 800': 'from 800',
    'ab 1750': 'from 1750', 'ab 30 Wachstum': 'from 30 growth', 'ab 150 Wachstum – Farbe wählen': 'from 150 growth – choose a colour',
    'ab 450 Wachstum': 'from 450 growth', 'ab 450 Wachstum – wird gross': 'from 450 growth – grows up',
    'ab 450 Wachstum + 1 Entwicklungs-Pille': 'from 450 growth + 1 evolution pill', 'ab 1150 Wachstum': 'from 1150 growth',
    'ab 800 Wachstum – neue Form': 'from 800 growth – new form',
    'ab 1750 Wachstum + 1 Entwicklungs-Pille': 'from 1750 growth + 1 evolution pill', '??? – noch geheim': '??? – still secret',
    'Mit dem': 'With the', 'Weitblick-Kristall': 'far-sight crystal',
    'siehst du 1 Stunde lang den ganzen Baum.': 'you can see the whole tree for 1 hour.', 'So bekommt man es:': 'How to get it:',
    '⚡ Fähigkeit:': '⚡ Ability:', 'Feuer-Linie': 'Fire line', 'Wasser-Linie': 'Water line', 'Nacht-Linie': 'Night line',
    'Wald-Linie': 'Forest line', 'Zauber-Linie': 'Magic line', 'Himmels-Linie': 'Sky line', 'Frost-Linie': 'Frost line'
  };
  const CARE = {
    Hunger: 'Food', Durst: 'Drink', Energie: 'Energy', Laune: 'Mood', '+ Satt 🍎': '+ Full 🍎', '+ Durst gelöscht 💧': '+ Not thirsty 💧',
    'ENERGIE VOLL! ⚡': 'FULL OF ENERGY! ⚡', 'Wieder fröhlich!': 'Happy again!', 'Eine ganze Stufe!': 'A whole step!',
    'Neue Farbe gewählt!': 'New colour chosen!', 'Wunsch-Ei!': 'Wish egg!',
    'Ganzer Baum sichtbar – 1 Stunde!': 'Whole tree visible – 1 hour!', 'Verwandelt!': 'Transformed!',
    'Pille bereit – jetzt ⭐ Entwickeln!': 'Pill ready – now ⭐ evolve!', 'Spezialfarbe!': 'Special colour!',
    'Ist jetzt ein Jungtier!': 'Is a young one now!', 'Ist jetzt gross!': 'Is grown up now!', 'Geschlüpft!': 'Hatched!',
    '+ Laune 😄': '+ Mood 😄', 'Glänzt! ✨': 'Shiny! ✨', 'Sauber! 🫧': 'Clean! 🫧', 'Ausgeschlafen ⚡': 'Well rested ⚡',
    'Entwickelt!': 'Evolved!'
  };
  const ALL = Object.assign(Object.create(null), COLOUR, LOOK, ABIL, SPECIAL, FOOD, PLACE, KIND, TREE, CARE);
  const low = (s) => s.charAt(0).toLowerCase() + s.slice(1);
  // stored names are cut after 24 characters: the last word may only be the start of a longer one
  const whole = (tab, w) => tab[w] || (w.length > 4 && tab[Object.keys(tab).find((k) => k.startsWith(w))]) || '';
  // names of the tree: "Glut-Fuchs", "Leucht-Mond-Fuchs", "Goldfell-Katze", "Rotfuchs · Flauschbacken"
  const form = (s) => {
    if (s.includes(' · ')) { const [a, b] = s.split(' · '); return `${ALL[a] || a} · ${low(whole(LOOK, b) || b)}`; }
    const w = s.split('-'); if (w.length < 2) return '';
    const kind = whole(KIND, w[w.length - 1]); if (!kind) return '';
    const skin = w.slice(0, -1).join('-').match(/^(.+?)(fell|feder|haut)$/);
    const pre = skin && SKIN[skin[1]] ? [SKIN[skin[1]]] : w.slice(0, -1).map((x) => (x === 'Leucht' ? 'Glowing' : PRE[x]));
    return pre.every(Boolean) ? [pre[0], ...pre.slice(1).map(low), low(kind)].join(' ') : '';
  };
  let on = false;
  window.FPPETS_EN = {
    use(lang) { on = lang === 'en'; },
    tr(s) {
      const x = String(s == null ? '' : s); if (!on || !x) return x;
      if (ALL[x]) return ALL[x];
      if (x.startsWith('Spezialfarbe ')) { const c = x.slice(13); return `Special colour ${low(SKIN[c] || c)}`; }
      return form(x) || x;
    },
  };
})();
