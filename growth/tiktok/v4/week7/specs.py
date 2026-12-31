# Week 7 v4 (2026-12-31): two posts built on the "how feeds rank" framework (saves, shares, replies > likes; first frame in 2 s).
#  12-31 TEST 14 DEBATE STANCE: "Scorpio is NOT the most toxic sign" -> attack a consensus, never a person; 3 exhibits,
#        NOT GUILTY stamp, then 3 playful "real suspects" so other signs come to defend themselves in the comments.
#        Look: real dramatic portrait cover (Pixabay nf_eyes_3) + cream court-document pages, Fraunces + red stamp.
#  01-01 TEST 15 SAVE-WORTHY REFERENCE + RELATIONSHIP BRIDGE: "how to apologize to each sign" as a phone Notes screenshot.
#        Utility (save), share to a partner (DM), reaches couples/relationship viewers beyond astrology.
#        CTA test: no DM CTA in this caption, only on the last slide.
# usage: python specs.py ; node ../render.mjs <date>.json <out>/<date> ; python ../enqueue.py <out> . <date>
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
REAL = 'file:///' + os.path.abspath(os.path.join(HERE, '..', '..', 'assets', 'real')).replace('\\', '/') + '/'
FONTS = 'file:///' + os.path.abspath(os.path.join(HERE, '..', '..', 'fonts', 'tr')).replace('\\', '/') + '/'
FR = f"<style>@font-face{{font-family:Fr;src:url({FONTS}fraunces-latin.woff2);font-weight:100 900}}@font-face{{font-family:Jk;src:url({FONTS}jakarta-latin.woff2);font-weight:200 800}}</style>"
posts = {}

# ------------------------------------------------------------------ TEST 14 debate stance
INK, RED, CREAM = "#1d1a17", "#b3261e", "#efe8dc"
SH = "text-shadow:0 0 3px rgba(0,0,0,.9),0 3px 18px rgba(0,0,0,.7)"
def cover_a():
    return {"bg": {"color": "#000"}, "html": FR + f"""<div style="position:absolute;inset:0;background:url({REAL}w3/nf_eyes_3.jpg) 0% 50%/cover"></div>
      <div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,0) 30%,rgba(0,0,0,.55) 60%)"></div>
      <div style="position:absolute;left:470px;right:50px;top:330px;color:#fff;{SH}">
        <div style="display:inline-block;background:#fff;color:#111;font:700 40px/1 TT;padding:13px 20px;border-radius:10px;text-shadow:none">unpopular opinion</div>
        <div style="font:700 104px/1.02 Fr;margin-top:34px">Scorpio<br>is <span style="color:#ff5a4f">not</span> the<br>most toxic<br>sign.</div>
        <div style="font:600 44px/1.25 TT;margin-top:44px">and i have<br>evidence 🧾 →</div></div>"""}
def page(inner):
    return {"bg": {"color": CREAM}, "html": FR + f"""<div style="position:absolute;inset:0;background:{CREAM}"></div>
      <div style="position:absolute;inset:50px;border:3px solid {INK};opacity:.85"></div>
      <div style="position:absolute;left:110px;right:110px;top:140px;display:flex;justify-content:space-between;font:600 30px/1 Jk;letter-spacing:5px;color:{INK}">
        <span>THE CASE OF SCORPIO</span><span>FILE 08</span></div>
      <div style="position:absolute;left:110px;right:110px;top:190px;height:2px;background:{INK}"></div>{inner}"""}
def exhibit(letter, claim, proof):
    return page(f"""<div style="position:absolute;left:110px;right:110px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;color:{INK}">
      <div style="font:700 40px/1 Jk;letter-spacing:8px;color:{RED}">EXHIBIT {letter}</div>
      <div style="font:700 112px/1.04 Fr;margin-top:40px">{claim}</div>
      <div style="font:italic 400 58px/1.3 Fr;margin-top:50px;color:#3b352f">{proof}</div></div>""")
def verdict():
    return page(f"""<div style="position:absolute;left:0;right:0;top:520px;text-align:center;color:{INK}">
      <div style="font:600 40px/1 Jk;letter-spacing:8px">VERDICT</div></div>
      <div style="position:absolute;left:120px;right:120px;top:760px;height:330px;transform:rotate(-9deg);border:12px solid {RED};border-radius:18px;
        display:flex;align-items:center;justify-content:center;color:{RED};font:800 150px/1 Jk;letter-spacing:6px;opacity:.9">NOT GUILTY</div>
      <div style="position:absolute;left:110px;right:110px;top:1330px;text-align:center;color:#3b352f;font:italic 400 60px/1.3 Fr">honest, intense, loyal.<br>that's not toxic. that's rare.</div>""")
def turn():
    return {"bg": {"color": "#0d0b0a"}, "html": FR + f"""<div style="position:absolute;left:100px;right:100px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;text-align:center;color:#fff">
      <div style="font:700 110px/1.05 Fr">so who <span style="color:#ff5a4f">is</span><br>the most toxic?</div>
      <div style="font:italic 400 56px/1.3 Fr;color:#cfc6b8;margin-top:50px">the real suspects<br>(please don't come for me)</div></div>"""}
def suspect(n, sign, glyph, charge):
    return {"bg": {"color": "#0d0b0a"}, "html": FR + f"""<div style="position:absolute;left:110px;right:110px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;color:#fff">
      <div style="font:700 44px/1 Jk;letter-spacing:8px;color:#ff5a4f">SUSPECT #{n}</div>
      <div style="font:700 150px/1 Fr;margin-top:36px">{sign}</div>
      <div style="height:3px;background:#3a332d;margin:56px 0"></div>
      <div style="font:600 34px/1 Jk;letter-spacing:6px;color:#9d948a">CHARGE</div>
      <div style="font:italic 400 64px/1.3 Fr;margin-top:24px;color:#efe9df">{charge}</div></div>"""}
def end_a():
    return {"bg": {"color": "#0d0b0a"}, "html": FR + f"""<div style="position:absolute;left:90px;right:90px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;color:#fff">
      <div style="font:700 104px/1.08 Fr">defend your sign<br>in the comments 👇</div>
      <div style="font:italic 400 56px/1.35 Fr;color:#cfc6b8;margin-top:60px">send this to a Scorpio<br>who's been framed</div>
      <div style="font:600 50px/1.4 TT;color:#ff8a80;margin-top:190px">DM me SUSSA 🔮<br><span style="font:400 40px/1.4 TT;color:#efe9df">for your free reading</span></div></div>"""}
posts["2026-12-31"] = ({
  "caption": "scorpio has been framed for years. so who's really #1? 👇\nDM me SUSSA for your free reading 🔮\n\n#zodiac #scorpio #astrology #zodiacsigns #unpopularopinion",
  "slides": [cover_a(),
             exhibit("A", "They tell you<br>the truth.", "even when it hurts.<br>you always know where you stand."),
             exhibit("B", "The “revenge”<br>is a myth.", "they don't plot anything.<br>they just remember who stayed."),
             exhibit("C", "Loyal to<br>the bone.", "once you're in, you're in for life."),
             verdict(), turn(),
             suspect(3, "Gemini", "♊", "“we need to talk.”<br>goes offline for 3 days."),
             suspect(2, "Libra", "♎", "“i'm fine with whatever.”<br>was not fine with whatever."),
             suspect(1, "Virgo", "♍", "forgives you.<br>brings it up again in 2031."),
             end_a()]},
  "TEST 14 · TARTIŞMA (net görüş): \"Scorpio is NOT the most toxic sign\". Herkesin kabul ettiği bir kanıya itiraz ediyor, kimseye hakaret yok. Kapak (gerçek portre, 2 saniyede okunur) + 3 delil (krem mahkeme belgesi görünümü) + kırmızı NOT GUILTY damgası + \"asıl şüpheliler\" (İkizler, Terazi, Başak; şakacı) + son slayt.\n"
  "Amaç: yorumda savunma (her burç kendini savunmaya gelir) + paylaşma (\"send this to a Scorpio who's been framed\"). En iyi savunma yorumuna videolu yanıt verilebilir.\n"
  "Görsel: Pixabay lisanslı portre (credits.json: nf_eyes_3). Metinler bizim.\n"
  "Ses: gergin / dramatik trend bir parça (mahkeme, gerilim).\n"
  "Sabit yorum: \"ok scorpios, you're welcome. who's YOUR #1? 👇\"")

# ------------------------------------------------------------------ TEST 15 save-worthy reference as a Notes screenshot
NOTE_FONT = "-apple-system,'Segoe UI',TT,sans-serif"
def notes(body, date="December 31, 2026 at 9:41 PM"):
    return {"bg": {"color": "#fff"}, "html": f"""<div style="position:absolute;inset:0;background:#fff;font-family:{NOTE_FONT};color:#111">
      <div style="position:absolute;left:44px;top:120px;color:#e0a100;font:500 50px/1 {NOTE_FONT}">‹ Notes</div>
      <div style="position:absolute;right:50px;top:116px;color:#e0a100;font:500 50px/1 {NOTE_FONT};letter-spacing:34px">⋯</div>
      <div style="position:absolute;left:0;right:0;top:250px;text-align:center;color:#8e8e93;font:400 32px/1 {NOTE_FONT}">{date}</div>
      <div style="position:absolute;left:70px;right:70px;top:330px">{body}</div></div>"""}
def sign_block(glyph, sign, say, never):
    return f"""<div style="margin-bottom:120px">
      <div style="font:700 88px/1.1 {NOTE_FONT}">{glyph} {sign}</div>
      <div style="font:400 62px/1.35 {NOTE_FONT};margin-top:34px">✅ {say}</div>
      <div style="font:400 62px/1.35 {NOTE_FONT};margin-top:24px;color:#444">❌ never: {never}</div></div>"""
APOLOGY = [
 ("♈", "Aries", "say it fast: “you were right, i was wrong.” then move on", "make them wait for it"),
 ("♉", "Taurus", "show it: their favorite food, a calm evening together", "rush them to “get over it”"),
 ("♊", "Gemini", "talk it out and answer every single question", "the silent treatment"),
 ("♋", "Cancer", "name how it made them feel, then hug them", "“you're overreacting”"),
 ("♌", "Leo", "apologize in person and look them in the eye", "laugh it off in front of others"),
 ("♍", "Virgo", "say exactly what you'll do differently next time", "a vague “sorry if you were upset”"),
 ("♎", "Libra", "calm voice, both sides heard, then make peace", "raising your voice"),
 ("♏", "Scorpio", "the whole truth, every detail", "a half-truth. they will know"),
 ("♐", "Sagittarius", "own it in one minute, then do something fun", "a two-hour lecture"),
 ("♑", "Capricorn", "own it, show the plan, then stay consistent", "promises you won't keep"),
 ("♒", "Aquarius", "give them space first, then talk it through", "an emotional ambush"),
 ("♓", "Pisces", "soft words, or write it down for them", "a cold one-word reply"),
]
cover_b = notes(f"""<div style="font:700 116px/1.1 {NOTE_FONT};margin-top:140px">how to apologize<br>to each sign</div>
  <div style="font:400 70px/1.4 {NOTE_FONT};margin-top:70px;color:#333">save this before<br>your next fight 📌</div>
  <div style="font:400 62px/1.45 {NOTE_FONT};margin-top:130px;color:#8e8e93">✅ what works<br>❌ what makes it worse</div>
  <div style="font:600 58px/1 {NOTE_FONT};margin-top:170px;color:#111">find your person's sign →</div>""")
end_b = notes(f"""<div style="font:700 110px/1.15 {NOTE_FONT};margin-top:170px">save this 📌<br>you'll need it</div>
  <div style="font:400 68px/1.4 {NOTE_FONT};margin-top:80px;color:#333">send it to the one who<br>owes you an apology 👀</div>
  <div style="font:400 62px/1.45 {NOTE_FONT};margin-top:130px;color:#333">which sign is the hardest<br>to apologize to?</div>
  <div style="font:600 56px/1.4 {NOTE_FONT};margin-top:170px;color:#e0a100">DM me SUSSA 🔮<br>for your free reading</div>""")
posts["2027-01-01"] = ({
  "caption": "how to apologize to each sign 🤍 save this, you'll need it\n\n#zodiac #astrology #relationships #zodiacsigns #couples",
  "slides": [cover_b] + [notes(sign_block(*APOLOGY[i]) + sign_block(*APOLOGY[i + 1])) for i in range(0, 12, 2)] + [end_b]},
  "TEST 15 · KAYDETMELİK REHBER + İLİŞKİ KİTLESİ: \"how to apologize to each sign\". Telefon Notlar uygulaması ekran görüntüsü görünümü (TikTok'ta doğal duran, hiç denemediğimiz bir görünüm). Kapak + 6 slaytta 2'şer burç (✅ ne işe yarar / ❌ ne kötüleştirir) + son slayt.\n"
  "Amaç: kaydetme (\"save this before your next fight\") + partnere/arkadaşa gönderme. Burç meraklısı olmayan ilişki/çift kitlesine de ulaşabilir.\n"
  "CTA testi: açıklamada DM SUSSA YOK, sadece son slaytta. Paylaşma ve kaydetme oranını CTA'lı postlarla karşılaştıracağız.\n"
  "Görsel: fotoğraf yok, tamamen yazı. Metinler bizim.\n"
  "Ses: sakin, tatlı trend bir parça (lo-fi / soft).\n"
  "Sabit yorum: \"which sign is the hardest to apologize to? 👇\"")

for key, (spec, label) in posts.items():
    json.dump(spec, open(os.path.join(HERE, key + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(os.path.join(HERE, key + ".label"), "w", encoding="utf-8").write(label + "\n")
print(len(posts), "specs")
