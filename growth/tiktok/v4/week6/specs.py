# Week 6 v4 (from 2026-12-28): two new concepts for New Year, each with its own look.
#  12-28 "2027 in one word" for each sign: black + gold type, real NASA eclipse photos (public domain) for the Aug 2 2027 eclipse.
#        Words follow the real 2027 sky: Saturn in Aries all year, Jupiter in Leo until late July then Virgo, Uranus in Gemini,
#        annular eclipse in Aquarius (Feb 6), total eclipse in Leo (Aug 2, 6 min 23 s over Luxor, longest on land until 2114).
#  12-29 "how each sign replies to 'happy new year'": chat screenshots (you send it, the sign answers).
# usage: python specs.py -> week6/<date>.json + <date>.label ; node ../render.mjs <json> <out> ; python ../enqueue.py <root> week6 <date>
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
REAL = 'file:///' + os.path.abspath(os.path.join(HERE, '..', '..', 'assets', 'real')).replace('\\', '/') + '/'
posts = {}
GOLD = "#E6C27A"
BG = """<div style="position:absolute;inset:0;background:radial-gradient(ellipse 90% 70% at 50% 30%,#1b1712 0%,#0a0908 70%)"></div>"""
def cover():
    return {"bg": {"color": "#000"}, "html": f"""<div style="position:absolute;inset:0;background:url({REAL}w3/nye_2.jpg) 50% 50%/cover"></div>
      <div style="position:absolute;inset:0;background:linear-gradient(rgba(0,0,0,.35),rgba(0,0,0,.70))"></div>
      <div style="position:absolute;left:0;right:0;top:560px;text-align:center;color:#fff">
        <div style="font:500 200px/1 Gar;color:{GOLD};letter-spacing:6px">2027</div>
        <div style="font:500 92px/1.15 Gar;margin-top:30px">in one word</div>
        <div style="font:400 54px/1.3 GarI;margin-top:40px;color:#eee">for each sign</div></div>
      <div style="position:absolute;left:0;right:0;top:1520px;text-align:center;font:700 46px/1 TT;color:#fff">find your sign 👉</div>"""}
def trio(items):
    rows = "".join(f"""<div style="margin:0 0 92px">
        <div style="font:400 40px/1 TT;letter-spacing:8px;color:#bdb3a2;text-transform:uppercase">{s}</div>
        <div style="font:500 112px/1.05 Gar;color:{GOLD};margin-top:18px">{w}</div>
        <div style="font:400 44px/1.3 GarI;color:#efe9df;margin-top:14px">{line}</div></div>""" for s, w, line in items)
    return {"bg": {"color": "#000"}, "html": BG + f"""<div style="position:absolute;left:110px;right:90px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center">{rows}</div>"""}
SIGNS = [
 ("aries", "rebuild", "saturn sits on your sign all year. slow, real, yours."),
 ("taurus", "release", "you finally let go of what you outgrew"),
 ("gemini", "reinvention", "uranus in your sign: new you, no warning"),
 ("cancer", "abundance", "money and self-worth get louder"),
 ("leo", "spotlight", "jupiter + a total eclipse in your sign. it's your year."),
 ("virgo", "breakthrough", "jupiter arrives in july and doors open"),
 ("libra", "commitment", "someone, or something, asks for forever"),
 ("scorpio", "glow-up", "new routines, new body, new energy"),
 ("sagittarius", "adventure", "a trip, a course, a leap of faith"),
 ("capricorn", "home", "roots, family, a place that feels like you"),
 ("aquarius", "destiny", "an eclipse in your sign in february starts it"),
 ("pisces", "freedom", "the heavy years are behind you"),
]
def eclipse():
    return {"bg": {"color": "#000"}, "html": f"""<div style="position:absolute;left:-200px;right:-200px;top:310px;height:1300px;background:url({REAL}nasa/AFRC2017-0233-006.jpg) 50% 50%/auto 1300px no-repeat;-webkit-mask-image:radial-gradient(circle at 50% 50%,#000 30%,transparent 62%);mask-image:radial-gradient(circle at 50% 50%,#000 30%,transparent 62%)"></div>
      <div style="position:absolute;left:0;right:0;top:250px;text-align:center;color:#fff">
        <div style="font:400 40px/1 TT;letter-spacing:8px;color:#bdb3a2">AUGUST 2, 2027</div>
        <div style="font:500 84px/1.15 Gar;color:{GOLD};margin-top:28px">total solar eclipse<br>in leo</div></div>
      <div style="position:absolute;left:100px;right:100px;top:1330px;text-align:center;color:#efe9df;font:400 48px/1.35 GarI">6 minutes 23 seconds of darkness<br>over Luxor, Egypt.<br>the longest on land until 2114.</div>
      <div style="position:absolute;left:0;right:0;top:1800px;text-align:center;color:#8d867b;font:400 28px/1 TT">photo: NASA (2017 total eclipse)</div>"""}
def end():
    return {"bg": {"color": "#000"}, "html": BG + f"""<div style="position:absolute;left:0;right:0;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;color:#fff">
      <div style="font:500 86px/1.2 Gar">which word<br>did you get?</div>
      <div style="font:400 50px/1.4 GarI;color:#cfc7b9;margin-top:50px">screenshot it for january 1st</div>
      <div style="font:500 56px/1.35 Gar;color:{GOLD};margin-top:200px">DM me SUSSA 🔮<br><span style="font:400 42px/1.4 GarI;color:#efe9df">for your free reading</span></div></div>"""}
posts["2026-12-28"] = ({
  "caption": "2027 in one word for your sign ✨ screenshot it\nDM me SUSSA for your free reading 🔮\n\n#zodiac #astrology #2027 #newyear #horoscope",
  "slides": [cover(), trio(SIGNS[0:3]), trio(SIGNS[3:6]), trio(SIGNS[6:9]), trio(SIGNS[9:12]), eclipse(), end()]},
  "TEST 12 · YENİ YIL: \"2027 in one word\" her burç için. Kapak (gerçek havai fişek fotoğrafı) + 4 slaytta 3'er burç (siyah zemin, altın büyük kelime) + gerçek bilgi slaytı + CTA.\n"
  "Kelimeler 2027'nin gerçek gökyüzüne dayanıyor: Satürn bütün yıl Koç'ta, Jüpiter temmuz sonuna kadar Aslan'da sonra Başak'ta, Uranüs İkizler'de, 6 Şubat halkalı tutulma Kova'da, 2 Ağustos tam güneş tutulması Aslan'da (Luxor üzerinde 6 dk 23 sn, 2114'e kadar karada en uzun).\n"
  "Görseller: Pixabay havai fişek + NASA kamu malı 2017 tutulma fotoğrafı (slaytta 'photo: NASA' yazıyor).\n"
  "Ses: sakin, umut veren trend bir parça (yılbaşı / yeni başlangıç).\n"
  "Sabit yorum: \"comment your word and let's check it next december 👇\"")

REPLIES = [
 ("aries", ["HAPPY NEW YEAR!!! 🎉🎉", "2027 is MINE", "ok what are we doing tonight"]),
 ("taurus", ["happy new year 🥂", "can't talk, eating"]),
 ("gemini", ["HNY!!", "wait who is this", "jk 😭 love u", "ok listen i have 4 new year's plans"]),
 ("cancer", ["happy new year 🥹💛", "i'm so glad you're in my life", "sorry i'm crying a little"]),
 ("leo", ["thank you 💅", "did you see my post"]),
 ("virgo", ["happy new year!", "you sent this at 12:03 btw"]),
 ("libra", ["happy new year love 💕", "should i text my ex back or not"]),
 ("scorpio", ["thanks.", "i remember what you did in march"]),
 ("sagittarius", ["happy new year from the airport ✈️", "don't ask"]),
 ("capricorn", ["thanks, you too", "my 2027 plan has 3 phases"]),
 ("aquarius", ["new year is just a social construct", "but happy new year 🛸"]),
 ("pisces", ["seen"]),
]
def chat(sign, msgs):
    m = [{"me": True, "t": "happy new year 🎉"}] + [{"me": False, "t": t} for t in msgs if not t == "seen"]
    sl = {"chat": {"name": sign, "time": "Jan 1, 12:00 AM", "msgs": m}, "t": [{"top": 1500, "s": f"{sign}", "k": "pl"}]}
    if msgs[0] == "seen": sl["html"] = '<div style="position:absolute;right:62px;top:612px;color:#8e8e93;font:500 30px/1 TT">Read 2:47 AM</div>'
    return sl
posts["2026-12-29"] = ({
  "caption": "texting each sign 'happy new year' 😭 #9 every time\nDM me SUSSA for your free reading 🔮\n\n#zodiac #astrology #zodiacsigns #newyear #zodiacmemes",
  "slides": [{"bg": {"color": "#000"}, "t": [{"top": 690, "s": "i texted each sign<br>“happy new year”", "k": "big"}, {"top": 1010, "s": "pisces never replied", "k": "smdk"}]}]
            + [chat(s, m) for s, m in REPLIES]
            + [{"bg": {"color": "#000"}, "t": [{"top": 650, "s": "which one is<br>your best friend? 👇", "k": "big"}, {"top": 1000, "s": "send this to them", "k": "smdk"}, {"top": 1400, "s": "DM me SUSSA 🔮 for your free reading", "k": "sm"}]}]},
  "TEST 13 · MİZAH / SOHBET EKRANI: \"i texted each sign happy new year\". Her slaytta senin mesajın (happy new year 🎉) ve burcun cevabı; burç kişiliğine göre kısa, tanıdık şakalar. Balık burcu cevap vermiyor (\"seen 2:47 AM\"), kapakta da bunun ipucu var. Kapak + 12 sohbet + CTA.\n"
  "Görsel: markasız koyu mesajlaşma ekranı (2am texts postuyla aynı motor, 4 hafta sonra tekrar ölçmek için).\n"
  "Ses: komik, ritmik trend bir parça.\n"
  "Sabit yorum: \"which sign leaves you on read? 👀\"")

for key, (spec, label) in posts.items():
    json.dump(spec, open(os.path.join(HERE, key + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(os.path.join(HERE, key + ".label"), "w", encoding="utf-8").write(label + "\n")
print(len(posts), "specs")
