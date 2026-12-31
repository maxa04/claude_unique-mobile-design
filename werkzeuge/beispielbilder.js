// Erzeugt die Auswahltafeln für das geführte Setup: skills/unique-mobile-design/beispiele/*.jpg
// Einmalig: npm i playwright @fontsource/{space-grotesk,source-sans-3,nunito,lora,jetbrains-mono,bricolage-grotesque}
// Aufruf: FONTS=<node_modules/@fontsource> node werkzeuge/beispielbilder.js
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const ZIEL = path.join(__dirname, '..', 'skills', 'unique-mobile-design', 'beispiele');

const F = { grotesk: 'space-grotesk', humanistisch: 'source-sans-3', rund: 'nunito', serifen: 'lora', mono: 'jetbrains-mono', display: 'bricolage-grotesque' };
const schriften = Object.entries(F).map(([n, p]) => [400, 700].map(g =>
  `@font-face{font-family:${n};font-weight:${g};src:url(data:font/woff2;base64,${fs.readFileSync(`${process.env.FONTS}/${p}/files/${p}-latin-${g}-normal.woff2`).toString('base64')})}`).join('')).join('');

const CSS = schriften + `
*{box-sizing:border-box;margin:0;padding:0}
body{width:1200px;background:#e9e9ec;font-family:humanistisch;color:#1b1b1f;padding:28px}
h1{font-size:32px}h2{font-size:17px;font-weight:400;margin:4px 0 22px;color:#44444c}
.tafel{display:grid;grid-template-columns:repeat(4,1fr);gap:22px 20px}
figcaption{font-size:18px;font-weight:700;margin-bottom:8px}
.t{--grund:#f7f7f5;--flaeche:#fff;--text:#1b1b1f;--akzent:#4b4b57;--auf:#fff;--r:12px;
  height:430px;background:var(--grund);color:var(--text);border-radius:22px;padding:18px 16px;position:relative;overflow:hidden;display:flex;flex-direction:column;gap:10px}
.kopf{font-size:19px;font-weight:700}.zahl{font-size:48px;font-weight:700;line-height:1.1}.klein{font-size:13px;opacity:.75}
.z{background:var(--flaeche);border-radius:var(--r);padding:12px;display:flex;justify-content:space-between;font-size:15px;flex:none}
.knopf{margin-top:auto;background:var(--akzent);color:var(--auf);border-radius:var(--r);padding:14px;text-align:center;font-weight:700;flex:none}
.heldin{background:var(--akzent);color:var(--auf);border-radius:var(--r);padding:16px;flex:none}
.abs{position:absolute}
`;

// Ein neutraler Beispielschirm, an dem sich je Tafel nur eine Sache ändert.
const schirm = (stil = '', extra = '', zeilen = 3) => `<div class="t" style="${stil}">${extra}<div class="kopf">Heute</div>
<div class="heldin"><div class="zahl">24</div><div>von 30 erledigt</div></div>
${['Erster Eintrag|08:10', 'Zweiter Eintrag|12:30', 'Dritter Eintrag|17:45', 'Vierter Eintrag|18:00', 'Fünfter Eintrag|19:20', 'Sechster Eintrag|20:05'].slice(0, zeilen).map(z => `<div class="z"><span>${z.split('|')[0]}</span><b>${z.split('|')[1]}</b></div>`).join('')}
<div class="knopf">Hinzufügen</div></div>`;

const v = o => Object.entries(o).map(([k, w]) => `--${k}:${w}`).join(';') + ';';

const linie = (x, y, w, h, extra = '') => `<div class="abs" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;background:#4b4b57;${extra}"></div>`;
const box = (x, y, w, h, text = '', extra = '') => `<div class="abs" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;background:#fff;border:2px solid #4b4b57;border-radius:6px;display:flex;align-items:center;justify-content:center;font-size:13px;font-weight:700;${extra}">${text}</div>`;
const skizze = inhalt => `<div class="t" style="display:block">${inhalt}</div>`;
const dunkel = 'background:#4b4b57;color:#fff;';

const nav = art => {
  const orte = (stil, extra = '') => `<div class="abs" style="${stil};display:flex;justify-content:space-around;align-items:center;font-size:12px;font-weight:700;${extra}">${['Start', 'Liste', 'Profil'].map(o => `<span>${o}</span>`).join('')}</div>`;
  const inhalt = Array.from({ length: 4 }, (_, i) => box(16, 76 + i * 62, 200, 50)).join('');
  const k = '<div class="abs kopf" style="left:16px;top:18px">Heute</div>';
  const a = {
    'tableiste': k + inhalt + orte('left:0;right:0;bottom:0;height:56px', 'background:#4b4b57;color:#fff'),
    'leiste-mit-aktion': k + inhalt + orte('left:0;right:70px;bottom:0;height:56px', 'background:#fff') + box(188, 364, 56, 56, '+', dunkel + 'border-radius:28px;font-size:28px'),
    'blatt': k + inhalt + `<div class="abs" style="left:0;right:0;bottom:0;height:170px;background:#4b4b57;border-radius:22px 22px 0 0"></div>` + linie(110, 270, 40, 5, 'background:#fff') + orte('left:0;right:0;bottom:60px;height:56px', 'color:#fff'),
    'seitlich': k + Array.from({ length: 4 }, (_, i) => box(16, 76 + i * 62, 160, 50)).join('') + `<div class="abs" style="right:0;top:0;bottom:0;width:58px;background:#4b4b57;color:#fff;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:60px;font-size:12px;font-weight:700"><span>Start</span><span>Liste</span><span>Profil</span></div>`,
    'raeumlich': box(46, 60, 170, 250, 'Profil', 'opacity:.45') + box(30, 90, 180, 260, 'Liste', 'opacity:.7') + box(14, 124, 190, 270, 'Start') + '<div class="abs klein" style="left:16px;top:404px">Ebenen hintereinander</div>',
    'kopf': orte('left:0;right:0;top:0;height:60px', 'background:#4b4b57;color:#fff') + inhalt,
    'ohne-leiste': '<div class="abs kopf" style="left:16px;top:18px">Heute ▾</div>' + inhalt + box(16, 360, 200, 50, 'Alles über den Inhalt', dunkel),
  };
  return skizze(a[art]);
};

const anordnung = {
  'zeitachse': linie(40, 30, 4, 370) + [40, 130, 200, 330].map(y => box(28, y, 28, 28, '', 'border-radius:14px') + box(72, y - 4, 140, 40)).join(''),
  'raum-oder-grundriss': box(20, 40, 110, 140, 'Raum') + box(128, 40, 90, 90, 'Raum') + box(128, 128, 90, 190, 'Raum', dunkel) + box(20, 178, 110, 140, 'Raum') + box(20, 316, 198, 80, 'Flur'),
  'flaechen-nach-groesse': box(20, 40, 198, 190, 'Wichtig', dunkel) + box(20, 236, 122, 160, 'Mittel') + box(148, 236, 70, 92, 'Klein') + box(148, 334, 70, 62, ''),
  'kreis-oder-zifferblatt': box(24, 100, 190, 190, '24', 'border-radius:95px;border-width:16px;font-size:44px') + box(108, 70, 22, 40, '', dunkel) + box(40, 320, 160, 40),
  'tabelle-oder-register': box(20, 40, 198, 36, 'Name · Wert · Stand', dunkel) + Array.from({ length: 9 }, (_, i) => linie(20, 112 + i * 34, 198, 2) + linie(32, 94 + i * 34, 80, 8) + linie(170, 94 + i * 34, 36, 8)).join(''),
  'stapel-oder-faecher': box(50, 70, 150, 240, '', 'transform:rotate(14deg)') + box(46, 70, 150, 240, '', 'transform:rotate(5deg)') + box(34, 80, 160, 240, 'Oberste Karte', 'transform:rotate(-5deg)'),
  'typografische-liste': ['Morgens', 'Mittags', 'Abends'].map((t, i) => `<div class="abs" style="left:20px;top:${40 + i * 125}px"><div style="font:700 42px serifen">${t}</div><div class="klein">zwei Einträge offen</div></div>`).join(''),
  'karte-oder-leinwand': '<svg class="abs" style="left:0;top:0" width="240" height="430" fill="none" stroke="#4b4b57" stroke-width="4"><path d="M30 80 C120 60 70 200 180 190 S90 320 200 380M180 190 L220 90M118 130 L40 270"/></svg>' + [[18, 68], [168, 178], [188, 368], [208, 78], [28, 258]].map(([x, y]) => box(x, y, 24, 24, '', 'border-radius:12px')).join(''),
  'ein-objekt-im-mittelpunkt': box(30, 90, 180, 200, 'Das Ding', 'border-radius:90px 90px 24px 24px;font-size:18px') + box(60, 320, 120, 36, '24 Tage') + box(20, 374, 198, 36, 'Aktion', dunkel),
  'spalten-oder-bahnen': ['Offen', 'Läuft', 'Fertig'].map((t, i) => box(14 + i * 72, 40, 66, 30, t, dunkel) + Array.from({ length: 4 - i }, (_, j) => box(14 + i * 72, 78 + j * 66, 66, 58)).join('')).join(''),
  'gespraech-oder-satz': box(20, 50, 170, 60, 'Was steht an?') + box(60, 124, 160, 60, 'Drei Dinge.', dunkel) + '<div class="abs" style="left:20px;top:220px;width:200px;font:700 24px humanistisch">Du hast <u>24</u> von <u>30</u> erledigt.</div>' + box(20, 360, 198, 40, 'Antworten …'),
  'regal-oder-faecher-raster': [0, 1, 2].map(r => [0, 1, 2].map(s => box(20 + s * 68, 50 + r * 120 + (s % 2) * 20, 58, 90 - (s % 2) * 20, '', (r + s) % 3 === 0 ? dunkel : '')).join('') + linie(14, 144 + r * 120, 210, 8)).join(''),
};

// base64, damit die Anführungszeichen nicht das style-Attribut beenden
const rauschen = (f, m) => `url(data:image/svg+xml;base64,${Buffer.from(`<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='n'><feTurbulence baseFrequency='${f}' numOctaves='4'/><feColorMatrix values='${m}'/></filter><rect width='240' height='240' filter='url(#n)'/></svg>`).toString('base64')})`;

const material = {
  'lack': 'background:radial-gradient(120% 50% at 30% 12%,#ff8a70,#b3200f 45%,#4a0904)',
  'gebuerstetes-metall': 'background:repeating-linear-gradient(90deg,#ffffff30 0 1px,#0000 1px 3px),linear-gradient(135deg,#8e9499,#e8ebee 40%,#7d8388 70%,#c9ced2)',
  'glas': 'background:radial-gradient(circle at 15% 20%,#ff9d5c,#0000 45%),radial-gradient(circle at 90% 75%,#4f7bff,#0000 55%),#b9a7e8',
  'papier-oder-karton': `background:${rauschen(.8, '0 0 0 0 .35 0 0 0 0 .25 0 0 0 0 .1 0 0 0 .22 0')},#e9dcc0`,
  'stoff-oder-leder': 'background:repeating-linear-gradient(45deg,#ffffff14 0 2px,#0000 2px 5px),repeating-linear-gradient(-45deg,#00000030 0 2px,#0000 2px 5px),#2f4a63',
  'emaille-oder-keramik': 'background:linear-gradient(160deg,#dff0ea,#8fc7b5);box-shadow:inset 0 0 0 7px #f6f3ea,inset 0 0 0 10px #35574d',
  'gummi-oder-silikon': 'background:#ff6a3d;box-shadow:inset 0 10px 18px #ffffff55,inset 0 -14px 22px #00000035',
  'holz': 'background:repeating-linear-gradient(93deg,#0000 0 9px,#2a120540 10px 13px,#0000 14px 26px),linear-gradient(90deg,#7a4a2a,#9c6a40,#6b3c20)',
  'stein-oder-beton': `background:${rauschen(.06, '0 0 0 0 .2 0 0 0 0 .2 0 0 0 0 .2 0 0 0 .5 0')},#c4c2bd`,
  'licht-im-dunkeln': 'background:radial-gradient(circle at 50% 28%,#3f6bff99,#0000 55%),#05060c',
  'druckfarbe-oder-siebdruck': 'background:radial-gradient(#00000030 1.3px,#0000 1.6px) 0 0/8px 8px,linear-gradient(160deg,#ffd23f 55%,#ff5a47 55%)',
  'wasser-oder-nebel': 'background:radial-gradient(90% 40% at 20% 30%,#ffffffcc,#0000),radial-gradient(90% 50% at 90% 80%,#4d8f9ecc,#0000),#a9ccd3',
};
const platte = (extra) => `<div class="t" style="${extra};justify-content:flex-end"><div style="background:#fffffff0;color:#1b1b1f;border-radius:14px;padding:14px"><div class="zahl">24</div><div>von 30 erledigt</div></div></div>`;

const FARBEN = { rot: '#b3261e', orange: '#a84300', gelb: '#f2c200', gruen: '#1f6b3a', tuerkis: '#00696d', blau: '#1d4fbf', violett: '#5b2a86', pink: '#b01e68', braun: '#6b4226', unbunt: '#2b2b30' };

const TAFELN = {
  grund: ['Heller oder dunkler Grund?', {
    'hell-kuehl': v({ grund: '#eef2f7' }), 'hell-warm': v({ grund: '#f6efe2', flaeche: '#fffaf0' }), 'hell-neutral': v({ grund: '#f4f4f4' }),
    'dunkel': v({ grund: '#121317', flaeche: '#1f2128', text: '#f2f2f4', akzent: '#d5d5de', auf: '#121317' }),
    'farbig': v({ grund: '#2f4b9a', flaeche: '#3d5bb0', text: '#fff', akzent: '#ffd66b', auf: '#1b1b1f' }) }, s => schirm(s)],
  farbe: ['Welche Hauptfarbe?', Object.fromEntries(Object.entries(FARBEN).map(([n, f]) => [n, v({ akzent: f, auf: n === 'gelb' ? '#1b1b1f' : '#fff' })])), s => schirm(s)],
  form: ['Welche Formen?', {
    'kantig': v({ r: '0px' }), 'leicht-gerundet': v({ r: '10px' }), 'stark-gerundet': v({ r: '28px' }), 'organisch': v({ r: '30px 8px 34px 12px' }),
    'gezeichnet': v({ r: '18px 6px 22px 8px/8px 20px 6px 18px' }) }, (s, n) => n === 'gezeichnet'
      ? schirm(s).replace('<div class="t"', '<div class="t g"') : schirm(s)],
  tiefe: ['Wie viel Tiefe?', { 'flach': 'flach', 'geschichtet': 'geschichtet', 'plastisch': 'plastisch', 'raeumlich': 'raeumlich' },
    (s, n) => schirm(v({ grund: '#e6e7ec' }), `<style>.${n} .z{${{ flach: 'border-bottom:1px solid #0002;background:none;border-radius:0', geschichtet: 'box-shadow:0 2px 6px #0002', plastisch: 'background:linear-gradient(#fff,#dfe0e6);box-shadow:0 7px 0 #b9bac4,0 12px 14px #0003;margin-bottom:6px', raeumlich: 'box-shadow:0 22px 30px -8px #0006;transform:perspective(500px) rotateX(16deg)' }[n]}}.${n} .heldin{${{ flach: '', geschichtet: 'box-shadow:0 6px 14px #0003', plastisch: 'background:linear-gradient(#6a6a78,#3a3a45);box-shadow:inset 0 2px 0 #fff5,0 10px 0 #2a2a33;margin-bottom:10px', raeumlich: 'box-shadow:0 30px 34px -12px #0008;transform:perspective(500px) rotateX(20deg) scale(1.03)' }[n]}}</style>`).replace('<div class="t"', `<div class="t ${n}"`)],
  schrift: ['Welche Schrift?', Object.fromEntries(Object.keys(F).map(n => [n, `font-family:${n}`])), s => schirm(s)],
  dichte: ['Wie viel auf einmal?', { 'luftig': 1, 'mittel': 3, 'dicht': 6 }, (anzahl, n) => n === 'dicht'
    ? schirm('', '<style>.d .z{padding:5px 10px}.d .heldin{padding:8px 16px}.d .zahl{font-size:30px}</style>', 6).replace('<div class="t"', '<div class="t d"')
    : schirm(n === 'luftig' ? 'gap:30px' : '', '', anzahl)],
  navigation: ['Wie soll man sich bewegen?', Object.fromEntries(['tableiste', 'leiste-mit-aktion', 'blatt', 'seitlich', 'raeumlich', 'kopf', 'ohne-leiste'].map(n => [n, n])), (s) => nav(s)],
  anordnung: ['Wie ist die Startseite aufgebaut?', anordnung, s => skizze(s)],
  material: ['Woraus soll die Oberfläche sein?', material, s => platte(s)],
};

(async () => {
  fs.mkdirSync(ZIEL, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 600 } });
  for (const [achse, [titel, werte, zeichne]] of Object.entries(TAFELN)) {
    const karten = Object.entries(werte).map(([name, s], i) => `<figure><figcaption>${i + 1} · ${name}</figcaption>${zeichne(s, name)}</figure>`).join('');
    await p.setContent(`<style>${CSS}.g .z,.g .heldin,.g .knopf{border:2.5px solid #1b1b1f;box-shadow:3px 3px 0 #1b1b1f33}</style><h1>${titel}</h1><h2>Die Bilder zeigen nur diese eine Eigenschaft, nicht wie deine App aussehen wird.</h2><div class="tafel">${karten}</div>`);
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(ZIEL, `${achse}.jpg`), type: 'jpeg', quality: 78, fullPage: true });
    console.log(achse, Object.keys(werte).join(','));
  }
  await b.close();
})();
