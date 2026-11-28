// Turkish TikTok slideshows for the two TR accounts (2026-11-28). Each account has its own look so the two never resemble
// each other (or the EN account):
//   sussa2 "tarot masası": real 1909 Rider-Waite-Smith cards on dark burgundy velvet, candle-warm light, EB Garamond in cream
//   sussa3 "burç defteri": bright rough-linen page, Fraunces headlines in ink, Plus Jakarta body, a thin gold rule, no cards
// Pictures are real material only (PD card scans, CC0 Poly Haven surfaces, NASA PD photos) through v3/scene.py; no paid API.
// usage: node growth/tiktok/tr/render_tr.mjs <spec.json> <outDir>  ->  01.png .. NN.png (1080x1920) + caption.txt + label.txt
import fs from "fs"; import path from "path"; import { execFileSync } from "child_process";
import { createRequire } from "module"; import { fileURLToPath } from "url";
const require = createRequire("D:/tools/pwnode/package.json"); const { chromium } = require("playwright-core");
const HERE = path.dirname(fileURLToPath(import.meta.url));
const url = (p) => "file:///" + path.resolve(p).replace(/\\/g, "/");
const [specFile, outDir] = process.argv.slice(2);
const spec = JSON.parse(fs.readFileSync(specFile, "utf8")); fs.mkdirSync(outDir, { recursive: true });
const TAROT = JSON.parse(fs.readFileSync("D:/AppStudio/Apps/Sussa3/web/data/tarot.json", "utf8"));
const cardTr = (n) => TAROT[n].t.tr.name;
const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;");
const br = (s) => esc(s).replace(/\n/g, "<br>");
const F = (f) => url(path.join(HERE, "../fonts/tr", f));
const LATIN = "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2212";
const EXT = "U+0100-0130,U+0132-02BA,U+02BD-02C5,U+1E00-1EFF";
const face = (fam, file, ext, w, style = "normal") =>
  `@font-face{font-family:${fam};src:url(${F(file)});font-weight:${w};font-style:${style};unicode-range:${LATIN}}` +
  `@font-face{font-family:${fam};src:url(${F(ext)});font-weight:${w};font-style:${style};unicode-range:${EXT}}`;
let seed = spec.seed || 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const jit = (a) => +((rnd() * 2 - 1) * a).toFixed(2);

const BASE = `*{box-sizing:border-box;margin:0;padding:0}html,body{width:1080px;height:1920px;overflow:hidden}
.s{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000 center/cover no-repeat}`;

// ------------------------------------------------------------------ sussa2: pick a pile on velvet
const CSS2 = face("G", "EBGaramond-normal-latin.woff2", "EBGaramond-normal-latin-ext.woff2", "400 800")
  + face("G", "EBGaramond-italic-latin.woff2", "EBGaramond-italic-latin-ext.woff2", "400 800", "italic") + BASE + `
.t{position:absolute;left:80px;right:80px;text-align:center;color:#F5EAD3;font-family:G;text-shadow:0 2px 18px rgba(0,0,0,.75),0 0 3px rgba(0,0,0,.6)}
.k{font:600 34px/1 G;letter-spacing:.32em;text-transform:uppercase;color:#E2C98F}
.h{font:600 118px/1.0 G}
.h2{font:500 62px/1.12 G;font-style:italic}
.p{font:500 47px/1.38 G}
.n{position:absolute;width:160px;margin-left:-80px;text-align:center;color:#F5EAD3;font:500 96px/1 G;text-shadow:0 2px 16px rgba(0,0,0,.85)}
.cn{font:italic 500 40px/1.3 G;color:#E2C98F}
.rule{position:absolute;left:390px;width:300px;height:2px;background:linear-gradient(90deg,transparent,#E2C98F,transparent)}
.veil{position:absolute;left:0;right:0;bottom:0;height:900px;background:linear-gradient(180deg,rgba(20,4,8,0) 0%,rgba(20,4,8,.78) 38%,rgba(20,4,8,.9) 100%)}
.top{position:absolute;left:0;right:0;top:0;height:560px;background:linear-gradient(0deg,rgba(20,4,8,0) 0%,rgba(20,4,8,.7) 100%)}`;

function deste(p) {
  const base = { tex: "velvet", light: p.light || [540, 760], warm: 1.15, spread: 0.95, floor: 0.30, seed: p.seed || 5 };
  const xs = [215, 540, 865];
  const piles = xs.map((x) => ({ type: "pile", x, y: 1080 + jit(16), w: 250, rot: jit(6), n: 10 }));
  const out = [];
  out.push({ plate: { ...base, items: piles }, html: `<div class="top"></div>`
    + `<div class="t k" style="top:250px">${esc(p.kicker)}</div><div class="rule" style="top:310px"></div>`
    + `<div class="t h" style="top:360px">${br(p.hook)}</div><div class="t h2" style="top:${p.hook.includes("\n") ? 620 : 510}px">${br(p.sub)}</div>`
    + xs.map((x, i) => `<div class="n" style="left:${x}px;top:1340px">${["I", "II", "III"][i]}</div>`).join("")
    + `<div class="t p" style="top:1560px;font-size:40px;opacity:.92">${esc(p.pickNote)}</div>` });
  p.piles.forEach((pile, i) => {
    const cs = pile.cards;
    const items = cs.map((c, j) => ({ type: "card", n: c, x: 540 + (j - 1) * 255, y: 690 + Math.abs(j - 1) * 34, w: 300, rot: (j - 1) * 9 + jit(2) }));
    items.push(items.splice(1, 1)[0]);
    out.push({ plate: { ...base, light: [540, 640], seed: base.seed + i + 1, items }, html: `<div class="top" style="height:330px"></div><div class="veil"></div>`
      + `<div class="t k" style="top:120px">Deste ${["I", "II", "III"][i]}</div>`
      + `<div class="t h2" style="top:175px;font-size:66px">${esc(pile.title)}</div>`
      + `<div class="t cn" style="top:1170px">${esc(cs.map(cardTr).join("  ·  "))}</div><div class="rule" style="top:1245px"></div>`
      + `<div class="t p" style="top:1290px">${br(pile.text)}</div>` });
  });
  out.push({ plate: { ...base, items: piles, blur: 8, dim: 0.45 }, html: `<div class="t k" style="top:560px">${esc(p.kicker)}</div><div class="rule" style="top:620px"></div>`
    + `<div class="t h" style="top:680px;font-size:96px">${br(p.outro)}</div><div class="t h2" style="top:${p.outro.includes("\n") ? 920 : 820}px;font-size:54px">${br(p.cta)}</div>`
    + `<div class="t k" style="top:1500px;font-size:28px;letter-spacing:.4em">sussa · tarot &amp; burç</div>` });
  return { css: CSS2, slides: out };
}

// ------------------------------------------------------------------ sussa3: a sign list on a linen page
const CSS3 = face("FR", "fraunces-latin.woff2", "fraunces-latin-ext.woff2", "100 900") + face("JK", "jakarta-latin.woff2", "jakarta-latin-ext.woff2", "200 800") + BASE + `
.c{position:absolute;left:96px;right:96px;color:#231C2E}
.ey{font:700 30px/1 JK;letter-spacing:.28em;text-transform:uppercase;color:#8A6428}
.hd{font:600 128px/1.0 FR;letter-spacing:-.01em}
.sb{font:500 48px/1.4 JK;color:#4A4257}
.gold{position:absolute;left:96px;width:140px;height:3px;background:#B98A3E}
.it{position:absolute;left:96px;right:96px}
.it .nm{font:600 80px/1 FR;color:#231C2E}
.it .dt{font:700 27px/1 JK;letter-spacing:.2em;text-transform:uppercase;color:#9A7434;margin-left:18px;vertical-align:10px}
.it .tx{font:500 47px/1.42 JK;color:#3A3346;margin-top:26px}
.it .tx b{font-weight:700;color:#231C2E}
.ph{position:absolute;right:96px;width:470px;height:610px;border-radius:200px 200px 14px 14px;background:center/cover no-repeat;box-shadow:0 18px 40px rgba(35,28,46,.25)}
.ft{position:absolute;left:96px;right:96px;bottom:130px;font:700 28px/1 JK;letter-spacing:.3em;text-transform:uppercase;color:#8A6428}
.pg{position:absolute;right:96px;bottom:120px;font:700 28px/1 JK;color:#8A6428;letter-spacing:.1em}`;
const SIGN_TR = [["Koç", "21 Mar – 19 Nis"], ["Boğa", "20 Nis – 20 May"], ["İkizler", "21 May – 20 Haz"], ["Yengeç", "21 Haz – 22 Tem"], ["Aslan", "23 Tem – 22 Ağu"],
  ["Başak", "23 Ağu – 22 Eyl"], ["Terazi", "23 Eyl – 22 Eki"], ["Akrep", "23 Eki – 21 Kas"], ["Yay", "22 Kas – 21 Ara"], ["Oğlak", "22 Ara – 19 Oca"],
  ["Kova", "20 Oca – 18 Şub"], ["Balık", "19 Şub – 20 Mar"]];

function liste(p) {
  const page = (s) => ({ tex: "paper", light: [380, 300], warm: 1.0, spread: 1.8, floor: 0.9, seed: s, tilt: false });
  const out = [];
  const photo = url(path.join(HERE, "../assets/real", p.photo || "moon/NHQ202110190011.jpg"));
  out.push({ plate: page(41), html: `<div class="ph" style="top:250px;background-image:url(${photo});background-position:${p.photoPos || "center"}"></div>`
    + `<div class="c ey" style="top:300px;right:540px">${esc(p.kicker)}</div><div class="gold" style="top:360px"></div>`
    + `<div class="c hd" style="top:960px">${br(p.hook)}</div><div class="c sb" style="top:${960 + 128 * (p.hook.split("\n").length) + 50}px">${br(p.sub)}</div>`
    + `<div class="ft">sussa · burç defteri</div>` });
  const per = 3, pages = Math.ceil(p.items.length / per);
  for (let i = 0; i < p.items.length; i += per) {
    out.push({ plate: page(42 + i), html: `<div class="c ey" style="top:150px">${esc(p.kicker)}</div><div class="gold" style="top:205px"></div>`
      + p.items.slice(i, i + per).map((it, j) => `<div class="it" style="top:${330 + j * 500}px"><span class="nm">${SIGN_TR[it.sign][0]}</span><span class="dt">${SIGN_TR[it.sign][1]}</span>`
        + `<div class="tx"><b>${esc(it.bold)}</b> ${esc(it.text)}</div></div>`).join("")
      + `<div class="ft">sussa · burç defteri</div><div class="pg">${i / per + 1} / ${pages}</div>` });
  }
  out.push({ plate: page(49), html: `<div class="c ey" style="top:640px">${esc(p.kicker)}</div><div class="gold" style="top:700px"></div>`
    + `<div class="c hd" style="top:760px;font-size:120px">${br(p.outro)}</div><div class="c sb" style="top:${760 + 122 * p.outro.split("\n").length + 60}px">${br(p.cta)}</div>`
    + `<div class="ft">sussa · burç defteri</div>` });
  return { css: CSS3, slides: out };
}

const { css, slides } = spec.format === "deste" ? deste(spec) : liste(spec);
const plates = slides.map((s, i) => ({ ...s.plate, out: path.join(outDir, `_plate${i}.png`) }));
const pj = path.join(outDir, "_plates.json"); fs.writeFileSync(pj, JSON.stringify(plates));
execFileSync("python", [path.join(HERE, "../v3/scene.py"), pj], { stdio: "inherit" });
const b = await chromium.launch({ executablePath: "C:/Users/isadu/AppData/Local/ms-playwright/chromium-1243/chrome-win64/chrome.exe" });
const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
for (const [i, s] of slides.entries()) {
  const f = path.join(outDir, "_tmp.html");
  fs.writeFileSync(f, `<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>${css}</style></head><body><div class="s" style="background-image:url(${url(plates[i].out)})">${s.html}</div></body></html>`);
  await pg.goto(url(f)); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(150);
  await pg.screenshot({ path: path.join(outDir, `${String(i + 1).padStart(2, "0")}.png`) });
}
await b.close();
for (const f of fs.readdirSync(outDir)) if (f.startsWith("_")) fs.rmSync(path.join(outDir, f), { force: true });
fs.writeFileSync(path.join(outDir, "caption.txt"), spec.caption.trim() + "\n");
fs.writeFileSync(path.join(outDir, "label.txt"), (spec.label || "") + "\n");
console.log(path.basename(outDir), slides.length, "slides");
