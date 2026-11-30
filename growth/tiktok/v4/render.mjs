// TikTok v4 (2026-11-30): one generic slide engine so every day can test a different CONCEPT and a different LOOK
// (museum paintings, chat screenshots, NASA night photos, antique star atlases, museum objects, real app screens...).
// All pictures are real, free material: CC0 museum images, NASA public domain, our own app captures.
// spec: { caption, slides: [ { bg: {img|color, pos, fit, dim, blur}, t: [{top, s, k}], label: {title, artist, date, src},
//         chat: {name, sub, msgs: [{me, t}]}, html } ] }
// text kinds k: box (white TikTok box), dk (dark box), sm / smdk (smaller), pl (plain white with shadow), big, plsm
// usage: node growth/tiktok/v4/render.mjs <spec.json> <outDir>  ->  01.png .. NN.png (1080x1920) + caption.txt
import fs from "fs"; import path from "path";
import { createRequire } from "module"; import { fileURLToPath } from "url";
const require = createRequire("D:/tools/pwnode/package.json"); const { chromium } = require("playwright-core");
const HERE = path.dirname(fileURLToPath(import.meta.url)), ASSETS = path.join(HERE, "../assets/real");
const url = (p) => "file:///" + path.resolve(p).replace(/\\/g, "/");
const [specFile, outDir] = process.argv.slice(2);
const spec = JSON.parse(fs.readFileSync(specFile, "utf8")); fs.mkdirSync(outDir, { recursive: true });
const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/&lt;br>/g, "<br>");
const spans = (s) => esc(s).split("<br>").map((l) => `<span>${l}</span>`).join("<br>");

const CSS = `
@font-face{font-family:TT;src:url(${url(path.join(HERE, "../fonts/TikTokSans.ttf"))});font-weight:300 900;font-stretch:75% 150%}
@font-face{font-family:Gar;src:url(${url(path.join(HERE, "../fonts/tr/EBGaramond-normal-latin.woff2"))})}
@font-face{font-family:GarI;src:url(${url(path.join(HERE, "../fonts/tr/EBGaramond-italic-latin.woff2"))})}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1920px;overflow:hidden;background:#000}
.s{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:TT}
.bg{position:absolute;inset:0;background-repeat:no-repeat}
.dim{position:absolute;inset:0}
.t{position:absolute;left:70px;right:70px;text-align:center}
.box span{background:#fff;color:#121212;font:650 54px/1.46 TT;padding:5px 20px;border-radius:12px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.sm span{font-size:44px}
.dk span{background:rgba(0,0,0,.7);color:#fff}
.pl{color:#fff;font:800 52px/1.25 TT;text-shadow:0 0 3px rgba(0,0,0,.85),0 2px 12px rgba(0,0,0,.6)}
.big{color:#fff;font:800 90px/1.08 TT;text-shadow:0 0 3px rgba(0,0,0,.85),0 2px 12px rgba(0,0,0,.6)}
.cr span{background:rgba(0,0,0,.55);color:#fff;font:600 24px/1.5 TT;padding:3px 12px;border-radius:8px}
.plsm{color:#fff;font:700 34px/1.3 TT;text-shadow:0 0 3px rgba(0,0,0,.9),0 2px 10px rgba(0,0,0,.6)}
.lab{position:absolute;left:60px;bottom:150px;max-width:620px;background:#f4f1ea;color:#222;padding:18px 24px;border-radius:4px;
  box-shadow:0 6px 24px rgba(0,0,0,.45);font:400 28px/1.3 Gar}
.lab b{display:block;font:400 32px/1.2 GarI}.lab small{display:block;margin-top:6px;font:500 20px/1.2 TT;color:#666;letter-spacing:.5px}
/* chat screenshot (dark messenger look, no brand marks) */
.ch{position:absolute;inset:0;background:#000;font-family:-apple-system,"Segoe UI",TT,sans-serif}
.ch .hd{height:330px;padding-top:130px;text-align:center;background:#1c1c1e;border-bottom:1px solid #333}
.ch .av{width:120px;height:120px;margin:0 auto;border-radius:50%;background:linear-gradient(#a8a8b0,#7d7d86);color:#fff;font:600 60px/120px TT}
.ch .nm{margin-top:14px;color:#fff;font:500 40px/1 TT}.ch .nm small{color:#8e8e93;font-size:26px}
.ch .ms{padding:60px 40px;display:flex;flex-direction:column;gap:20px}
.ch .tm{align-self:center;color:#8e8e93;font:500 30px/1 TT;margin:14px 0}
.ch .b{max-width:820px;padding:26px 36px;border-radius:50px;font:400 52px/1.28 TT;color:#fff}
.ch .b.o{align-self:flex-start;background:#26252a}.ch .b.m{align-self:flex-end;background:#0a84ff}
`;

function slideHtml(sl) {
  let h = "";
  const bg = sl.bg || {};
  if (bg.img || bg.color) {
    const img = bg.img ? `background-image:url(${url(path.join(ASSETS, bg.img))});` : "";
    h += `<div class="bg" style="${img}background-color:${bg.color || "#000"};background-size:${bg.fit || "cover"};background-position:${bg.pos || "50% 50%"};${bg.blur ? `filter:blur(${bg.blur}px);transform:scale(1.06);` : ""}"></div>`;
    if (bg.dim) h += `<div class="dim" style="background:rgba(0,0,0,${bg.dim})"></div>`;
    if (bg.grad) h += `<div class="dim" style="background:${bg.grad}"></div>`;
  }
  if (sl.pic) {   // a framed picture hanging on the slide (museum wall / object on black), whole image, never cropped
    const p = sl.pic, frame = p.frame === false ? "" : "border:14px solid #2a2118;outline:3px solid #6b5636;";
    h += `<div style="position:absolute;left:0;right:0;top:${p.top || 560}px;height:${p.h || 900}px;display:flex;align-items:center;justify-content:center">
      <img src="${url(path.join(ASSETS, p.img))}" style="max-width:${p.w || 920}px;max-height:${p.h || 900}px;${frame}border-radius:${p.radius || 0}px;box-shadow:0 30px 60px rgba(0,0,0,${p.shadow ?? .6})"></div>`;
  }
  for (const q of sl.pics || []) {   // several pictures placed freely: {img, x, y, w, h, radius, label}
    h += `<img src="${url(path.join(ASSETS, q.img))}" style="position:absolute;left:${q.x}px;top:${q.y}px;width:${q.w}px;height:${q.h}px;object-fit:cover;border-radius:${q.radius ?? 24}px;box-shadow:0 20px 50px rgba(0,0,0,.55)">`;
    if (q.label) h += `<div class="big" style="position:absolute;left:${q.x}px;width:${q.w}px;top:${q.y + q.h + 30}px;text-align:center">${esc(q.label)}</div>`;
  }
  if (sl.chat) {
    const c = sl.chat;
    h += `<div class="ch"><div class="hd"><div class="av">${esc(c.name[0].toUpperCase())}</div><div class="nm">${esc(c.name)} <small>›</small></div></div><div class="ms">`
      + (c.time ? `<div class="tm">${esc(c.time)}</div>` : "")
      + c.msgs.map((m) => m.tm ? `<div class="tm">${esc(m.tm)}</div>` : `<div class="b ${m.me ? "m" : "o"}">${esc(m.t)}</div>`).join("") + `</div></div>`;
  }
  for (const x of sl.t || []) {
    const k = x.k || "box", cls = { box: "box", dk: "box dk", sm: "box sm", smdk: "box sm dk", pl: "pl", big: "big", plsm: "plsm", cr: "cr" }[k];
    const body = ["box", "dk", "sm", "smdk", "cr"].includes(k) ? spans(x.s) : esc(x.s);
    h += `<div class="t ${cls}" style="top:${x.top}px;${x.left != null ? `left:${x.left}px;` : ""}${x.right != null ? `right:${x.right}px;` : ""}${x.align ? `text-align:${x.align};` : ""}">${body}</div>`;
  }
  if (sl.label) h += `<div class="lab"><b>${esc(sl.label.title)}</b>${esc(sl.label.artist || "")}${sl.label.date ? ", " + esc(sl.label.date) : ""}<small>${esc(sl.label.src || "")}</small></div>`;
  if (sl.html) h += sl.html;
  return `<div class="s">${h}</div>`;
}

const b = await chromium.launch({ executablePath: "C:/Users/isadu/AppData/Local/ms-playwright/chromium-1243/chrome-win64/chrome.exe" });
const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
for (const [i, sl] of spec.slides.entries()) {
  const f = path.join(outDir, "_tmp.html");
  fs.writeFileSync(f, `<!doctype html><html><head><meta charset="utf-8"><style>${CSS}</style></head><body>${slideHtml(sl)}</body></html>`);
  await pg.goto(url(f)); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(150);
  await pg.screenshot({ path: path.join(outDir, `${String(i + 1).padStart(2, "0")}.png`) });
}
await b.close(); fs.rmSync(path.join(outDir, "_tmp.html"), { force: true });
fs.writeFileSync(path.join(outDir, "caption.txt"), spec.caption + "\n");
console.log(path.basename(outDir), spec.slides.length, "slides");
