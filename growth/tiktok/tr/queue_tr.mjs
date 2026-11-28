// Sends the Turkish TikTok posts to the TR team's Telegram group, each account into its own forum topic.
//   queue layout: growth/tiktok/tr/queue/<YYYY-MM-DD>_<account>/  (01.jpg.., caption.txt, label.txt), account = sussa2 | sussa3
//   env: TELEGRAM_TR_TOKEN, TELEGRAM_TR_CHAT, TELEGRAM_TR_TOPICS ('{"sussa2":4,"sussa3":2}'), optional QUEUE_DATE=YYYY-MM-DD
//   or:  node queue_tr.mjs --dir <folder> --account sussa2   (send one folder now, e.g. a trial post)
// No generation and no paid API: posts are written and rendered ahead of time with render_tr.mjs.
import fs from "fs"; import path from "path"; import { fileURLToPath } from "url";
const HERE = path.dirname(fileURLToPath(import.meta.url));
const Q = path.join(HERE, "queue");
const token = process.env.TELEGRAM_TR_TOKEN, chat = process.env.TELEGRAM_TR_CHAT;
const topics = JSON.parse(process.env.TELEGRAM_TR_TOPICS || "{}");
if (!token || !chat) throw new Error("TELEGRAM_TR_TOKEN / TELEGRAM_TR_CHAT missing");
const api = (m) => `https://api.telegram.org/bot${token}/${m}`;
const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const arg = (k) => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : null; };

async function call(method, init, tries = 4) {
  for (let i = 0; ; i++) {
    const r = await (await fetch(api(method), init)).json();
    if (r.ok) return r;
    if (i >= tries || !(r.parameters?.retry_after || r.error_code >= 500)) throw new Error(`${method}: ${r.description}`);
    await new Promise((res) => setTimeout(res, 1000 * (r.parameters?.retry_after || 5)));
  }
}
const msg = (thread, text) => call("sendMessage", { method: "POST", headers: { "content-type": "application/json" },
  body: JSON.stringify({ chat_id: chat, message_thread_id: thread, text, parse_mode: "HTML" }) });
async function album(thread, dir) {
  const files = fs.readdirSync(dir).filter((f) => /^\d+\.(jpg|png)$/.test(f)).sort();
  for (let k = 0; k < files.length; k += 10) {                    // Telegram albums hold at most 10 items
    const part = files.slice(k, k + 10), fd = new FormData();
    fd.append("chat_id", chat); fd.append("message_thread_id", String(thread));
    fd.append("media", JSON.stringify(part.map((f, i) => ({ type: "photo", media: `attach://p${i}` }))));
    part.forEach((f, i) => fd.append(`p${i}`, new Blob([fs.readFileSync(path.join(dir, f))], { type: f.endsWith(".png") ? "image/png" : "image/jpeg" }), f));
    await call("sendMediaGroup", { method: "POST", body: fd });
  }
  return files.length;
}
async function send(dir, account, title) {
  const thread = topics[account]; if (!thread) throw new Error(`no topic for ${account}`);
  const read = (f) => fs.existsSync(path.join(dir, f)) ? fs.readFileSync(path.join(dir, f), "utf8").trim() : "";
  await msg(thread, `<b>${esc(title)}</b>${read("label.txt") ? "\n" + esc(read("label.txt")) : ""}`);
  const n = await album(thread, dir);
  await msg(thread, `<code>${esc(read("caption.txt"))}</code>`);
  console.log("sent", account, path.basename(dir), n, "slides");
}

if (arg("--dir")) {
  await send(arg("--dir"), arg("--account"), arg("--title") || "Deneme gönderisi");
} else {
  const day = process.env.QUEUE_DATE || new Date().toISOString().slice(0, 10);
  const sentFile = path.join(Q, "sent.json");
  const sent = fs.existsSync(sentFile) ? JSON.parse(fs.readFileSync(sentFile, "utf8")) : {};
  const todays = fs.existsSync(Q) ? fs.readdirSync(Q).filter((d) => d.startsWith(day + "_")).sort() : [];
  for (const d of todays) {
    if (sent[d]) { console.log("already sent", d); continue; }
    const account = d.slice(11);
    await send(path.join(Q, d), account, `${day} · ${account === "sussa2" ? "Sussa 2" : "Sussa 3"}`);
    sent[d] = new Date().toISOString();
  }
  for (const account of Object.keys(topics)) {                      // warn once per account when its queue has run dry
    const left = fs.existsSync(Q) ? fs.readdirSync(Q).filter((d) => d.endsWith("_" + account) && d.slice(0, 10) >= day).length : 0;
    if (!left && !sent[`empty_${account}_${day}`]) { await msg(topics[account], "Kuyruk bitti: bu hesabın yeni gönderileri hazırlanmalı."); sent[`empty_${account}_${day}`] = true; }
  }
  fs.mkdirSync(Q, { recursive: true }); fs.writeFileSync(sentFile, JSON.stringify(sent, null, 1));
}
