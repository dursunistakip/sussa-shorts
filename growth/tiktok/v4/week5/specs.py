# Week 5 v4 (from 2026-12-14): formats from the viral references the owner sent on 2026-12-13
# (love-story couples triptych, minimalist paper pair lists, trope series, rankings, party lists, 3-group lines, sign girls).
# Copy the FORMAT, never their text or pictures. Photos: Pixabay licence (assets/real/w3, credits.json).
# usage: python specs.py -> week5/<date>.json + <date>.label ; then render.mjs + enqueue.py as in week 3
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
W3 = 'w3/'
ASSET = 'file:///' + os.path.abspath(os.path.join(HERE, '..', '..', 'assets', 'real', 'w3')).replace('\\', '/') + '/'
posts = {}

# ------------------------------------------------------------------ 12-13  zodiac couples as love stories (ref: "zodiac signs as love stories", 132K likes)
# One warm sunset scene cut into 3 bands on every slide; only the words change: her sign / one line / his sign.
BANDS = [("cpl2_1", "50% 62%", 0), ("cpl_16", "50% 45%", 0), ("cpl_17", "62% 70%", 1)]   # 3rd flipped so he stands on the right, under "<sign> man"
OUT = "text-shadow:0 0 2px #000,0 0 2px #000,0 0 4px #000,0 3px 14px rgba(0,0,0,.65)"
def triptych(top="", mid="", bot="", mid_size=68):
    h = ""
    for i, (img, pos, flip) in enumerate(BANDS):
        h += f"""<div style="position:absolute;left:0;right:0;top:{i * 640}px;height:640px;background:url({ASSET}{img}.jpg) {pos}/cover no-repeat;{'transform:scaleX(-1);' if flip else ''}"></div>"""
    # one colour grade over all three bands so they read as one film, plus thin dark seams like a contact strip
    h += """<div style="position:absolute;inset:0;background:linear-gradient(rgba(255,150,40,.10),rgba(120,50,0,.18));mix-blend-mode:multiply"></div>
            <div style="position:absolute;inset:0;background:rgba(0,0,0,.12)"></div>
            <div style="position:absolute;left:0;right:0;top:638px;height:5px;background:#0d0906"></div>
            <div style="position:absolute;left:0;right:0;top:1278px;height:5px;background:#0d0906"></div>"""
    if top: h += f"""<div style="position:absolute;left:80px;top:250px;color:#fff;font:800 68px/1.1 TT;{OUT}">{top}</div>"""
    if mid: h += f"""<div style="position:absolute;left:90px;right:90px;top:640px;height:640px;display:flex;align-items:center;justify-content:center;text-align:center;color:#fff;font:800 {mid_size}px/1.22 TT;{OUT}">{mid}</div>"""
    if bot: h += f"""<div style="position:absolute;right:80px;top:1560px;text-align:right;color:#fff;font:800 68px/1.1 TT;{OUT}">{bot}</div>"""
    return {"bg": {"color": "#000"}, "html": h}
couples = [
 ("leo woman", "she wants the spotlight,<br>he wants her all to himself", "scorpio man"),
 ("pisces woman", "she believes in fate,<br>he makes the plans", "capricorn man"),
 ("aries woman", "two fires,<br>one very loud love", "leo man"),
 ("virgo woman", "she fixes everything,<br>he feels everything", "cancer man"),
 ("sagittarius woman", "she's always leaving,<br>he's always home", "taurus man"),
 ("aquarius woman", "best friends first,<br>lovers by accident", "gemini man"),
 ("cancer woman", "deep water,<br>deeper loyalty", "scorpio man"),
 ("libra woman", "she wants peace,<br>he brings the chaos", "aries man"),
 ("capricorn woman", "she's the anchor,<br>he's the ocean", "pisces man"),
 ("gemini woman", "3am talks that<br>never really end", "libra man"),
 ("scorpio woman", "opposites who<br>can't stay away", "taurus man"),
 ("taurus woman", "slow love,<br>built to last", "virgo man"),
]
posts["2026-12-13"] = ({
  "caption": "you checked their sign first, didn't you 🫠\nDM me SUSSA for your free reading 🔮\n\n#zodiac #astrology #zodiaccouples #compatibility #lovestory",
  "slides": [triptych(mid="zodiac couples<br>as love stories", mid_size=84)]
            + [triptych(*c) for c in couples]
            + [triptych(top="tag your person 💌", mid="which couple<br>are you two? 👇", bot="DM me SUSSA 🔮<br><span style='font-size:48px'>for your free reading</span>")]},
  "TEST 10 · VİRAL FORMAT: \"zodiac signs as love stories\" (referans 132K beğeni, 17K kayıt). Her slaytta aynı gün batımı sahnesi 3 banda bölünmüş: üstte kadının burcu, ortada tek cümle, altta erkeğin burcu. 12 kadın burcunun hepsi bir kez geçiyor, herkes kendini buluyor. Kapak + 12 çift + CTA.\n"
  "Görseller: Pixabay lisanslı gerçek fotoğraflar (film karesi yok). Metinler bizim.\n"
  "Ses: yavaş, romantik ve trend olan bir parça (ör. sinematik piyano/indie aşk şarkısı).\n"
  "Sabit yorum: \"which couple should I do next? drop your signs 👇\"")

# ------------------------------------------------------------------ 12-14  pair lists on paper (ref: TOXIC MATCH / TWIN FLAMES, 209K likes, 20.6K shares)
# Pairs follow real aspect geometry so astrology people can't call it random: squares = toxic, trines = twin flames,
# quincunx = endless drama, sextiles = soulmates, oppositions = can't stay away.
PAPER = f"""<div style="position:absolute;inset:0;background:url({ASSET}paper_7.jpg) 50% 50%/cover"></div>
  <div style="position:absolute;inset:0;background:radial-gradient(ellipse 120% 90% at 70% 40%,rgba(255,255,255,0) 40%,rgba(60,55,50,.28) 100%)"></div>
  <div style="position:absolute;inset:0;background:linear-gradient(115deg,rgba(40,35,30,.22) 0%,rgba(0,0,0,0) 38%)"></div>"""
def paper(title, pairs, note=""):
    rows = "".join(f"<div>{a} &amp; {b}</div>" for a, b in pairs)
    size = 66 if len(pairs) > 8 else 74
    return {"bg": {"color": "#ddd"}, "html": PAPER + f"""
      <div style="position:absolute;left:0;right:0;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;align-items:center">
        <div style="text-align:left;color:#1b1a18;font-family:Gar">
          <div style="font:500 76px/1 Gar;letter-spacing:2px;margin-bottom:70px">{title}</div>
          <div style="font:400 {size}px/1.3 Gar">{rows}</div>
          {f'<div style="font:400 40px/1.3 GarI;color:#55504a;margin-top:50px">{note}</div>' if note else ''}
        </div></div>"""}
TOXIC = [("Aries", "Cancer"), ("Taurus", "Leo"), ("Gemini", "Virgo"), ("Cancer", "Libra"), ("Leo", "Scorpio"), ("Virgo", "Sagittarius"),
         ("Libra", "Capricorn"), ("Scorpio", "Aquarius"), ("Sagittarius", "Pisces"), ("Capricorn", "Aries"), ("Aquarius", "Taurus"), ("Pisces", "Gemini")]
TWIN = [("Aries", "Leo"), ("Taurus", "Virgo"), ("Gemini", "Libra"), ("Cancer", "Scorpio"), ("Leo", "Sagittarius"), ("Virgo", "Capricorn"),
        ("Libra", "Aquarius"), ("Scorpio", "Pisces"), ("Sagittarius", "Aries"), ("Capricorn", "Taurus"), ("Aquarius", "Gemini"), ("Pisces", "Cancer")]
DRAMA = [("Aries", "Virgo"), ("Taurus", "Libra"), ("Gemini", "Scorpio"), ("Cancer", "Sagittarius"), ("Leo", "Capricorn"), ("Virgo", "Aquarius"),
         ("Libra", "Pisces"), ("Scorpio", "Aries"), ("Sagittarius", "Taurus"), ("Capricorn", "Gemini"), ("Aquarius", "Cancer"), ("Pisces", "Leo")]
SOUL = [("Aries", "Gemini"), ("Taurus", "Cancer"), ("Gemini", "Leo"), ("Cancer", "Virgo"), ("Leo", "Libra"), ("Virgo", "Scorpio"),
        ("Libra", "Sagittarius"), ("Scorpio", "Capricorn"), ("Sagittarius", "Aquarius"), ("Capricorn", "Pisces"), ("Aquarius", "Aries"), ("Pisces", "Taurus")]
AWAY = [("Aries", "Libra"), ("Taurus", "Scorpio"), ("Gemini", "Sagittarius"), ("Cancer", "Capricorn"), ("Leo", "Aquarius"), ("Virgo", "Pisces")]
END = {"bg": {"color": "#ddd"}, "html": PAPER + """
  <div style="position:absolute;left:0;right:0;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;color:#1b1a18">
    <div style="font:500 80px/1.2 Gar">which list<br>are you two on?</div>
    <div style="font:400 50px/1.4 GarI;color:#55504a;margin-top:60px">send it to them 👀</div>
    <div style="font:500 54px/1.35 Gar;margin-top:170px">DM me SUSSA 🔮<br><span style="font:400 42px/1.4 GarI">for your free reading</span></div></div>"""}
posts["2026-12-14"] = ({
  "caption": "which list are you two on? 👀\nDM me SUSSA for your free reading 🔮\n\n#zodiac #astrology #compatibility #zodiacsigns #twinflame",
  "slides": [paper("TOXIC MATCH", TOXIC), paper("TWIN FLAMES", TWIN), paper("ENDLESS DRAMA", DRAMA),
             paper("SOULMATES", SOUL), paper("CAN'T STAY AWAY", AWAY, "opposite signs, same pull"), END]},
  "TEST 11 · VİRAL FORMAT: kâğıt üstünde çift listeleri (referans 209K beğeni, 20.6K paylaşım, en yüksek paylaşım oranı). Kapak yok, ilk slayt direkt TOXIC MATCH. Sonra TWIN FLAMES, ENDLESS DRAMA, SOULMATES, CAN'T STAY AWAY + CTA.\n"
  "Çiftler gerçek açılara göre: kare = toxic, üçgen = twin flames, quincunx = drama, sekstil = soulmates, karşıt = can't stay away. Astroloji bilen yorumcular 'rastgele' diyemez.\n"
  "Görsel: Pixabay lisanslı kâğıt dokusu + ışık/gölge. Metinler bizim.\n"
  "Ses: sakin ama gerilimli trend bir parça.\n"
  "Sabit yorum: \"tag the one you're toxic with 😭\"")

import sys; sys.path.insert(0, HERE)
from posts_b import build
posts.update(build(ASSET))

for key, (spec, label) in posts.items():
    json.dump(spec, open(os.path.join(HERE, key + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(os.path.join(HERE, key + ".label"), "w", encoding="utf-8").write(label + "\n")
print(len(posts), "specs")
