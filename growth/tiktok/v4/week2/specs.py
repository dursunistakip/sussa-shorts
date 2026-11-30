# Week 2 v4 (2026-12-01 .. 12-07): ONE slideshow a day, every day a different concept AND a different look, so we can
# see which concept TikTok picks up. Labels (Turkish, for the owner) name the concept being tested.
# Real sky from the app ephemeris (growth/sky-loader.mjs): venus is a morning star all month (~45 deg west of the sun),
# enters scorpio 12-04 ~09 utc until 01-07; mercury enters sagittarius 12-06; new moon in sagittarius 12-09 ~01 utc.
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
CRED = json.load(open(os.path.join(HERE, '..', '..', 'assets', 'real', 'art', 'credits.json'), encoding='utf-8'))
WALL = '#24201c'

def art(key, sign, joke, top_text=150):
    c = CRED[key]
    return {"bg": {"color": WALL, "grad": "radial-gradient(ellipse at 50% 45%, rgba(255,235,200,.10), rgba(0,0,0,.35) 70%)"},
            "pic": {"img": f"art/{key}.jpg", "top": 470, "h": 980, "w": 940},
            "t": [{"top": top_text, "s": sign, "k": "pl"}, {"top": top_text + 80, "s": joke, "k": "sm"}],
            "label": {"title": c["title"], "artist": c["artist"], "date": c["date"], "src": "ART INSTITUTE OF CHICAGO · PUBLIC DOMAIN"}}

posts = {}

# 1) concept: humour meme over REAL museum paintings
signs = [
 ("aic_111618", "aries", "“just asking a question”<br>in the group project"),
 ("aic_44065", "taurus", "after saying<br>“i'm not even hungry”"),
 ("aic_111657", "gemini", "gemini and the other gemini.<br>you never know who's coming today"),
 ("aic_497", "cancer", "when you mention<br>you skipped lunch"),
 ("aic_46388", "leo", "walking into a room<br>they've been in 400 times"),
 ("aic_14647", "virgo", "quietly redoing<br>the thing you “fixed”"),
 ("aic_11723", "libra", "“ready in 5 minutes”<br>(it's been an hour)"),
 ("aic_28868", "scorpio", "“i'll tell you later”<br>(they will not)"),
 ("aic_81503", "sagittarius", "on a “relaxing”<br>solo trip"),
 ("aic_80089", "capricorn", "their idea of<br>a fun weekend"),
 ("aic_267785", "aquarius", "explaining their theory<br>about the universe at 2am"),
 ("aic_133859", "pisces", "rereading<br>texts from 2019"),
]
hook = {"bg": {"img": "art/aic_11723.jpg", "fit": "cover", "pos": "35% 50%", "dim": .15},
        "t": [{"top": 230, "s": "the zodiac signs<br>as paintings from a real museum", "k": "box"}, {"top": 470, "s": "#8 is too real", "k": "smdk"}]}
outro = {"bg": {"img": "art/aic_111618.jpg", "fit": "cover", "pos": "50% 40%", "blur": 8, "dim": .45},
         "t": [{"top": 640, "s": "which one<br>is you?", "k": "big"}, {"top": 920, "s": "comment your sign 👇<br>send it to the friend who's virgo", "k": "sm"},
               {"top": 1400, "s": "sussa · tarot & horoscope", "k": "plsm"}]}
posts["2026-12-01"] = ({"caption": "the zodiac signs as paintings from a real museum 🖼️ which one is you? #zodiacsigns #astrology #arthistory #classicalart #zodiacmemes",
                        "slides": [hook] + [art(*s) for s in signs] + [outro]},
                       "TEST 1 · Mizah + gerçek müze tabloları: burçlar tablo olarak (Art Institute of Chicago, kamu malı)")

# 2) concept: relatable humour as CHAT SCREENSHOTS (no pictures at all)
def chat(name, msgs, time="Wed 2:07 AM"):
    sign = name.split()[0]
    return {"chat": {"name": sign, "time": time, "msgs": [{"me": m.startswith(">"), "t": m.lstrip(">")} for m in msgs]},
            "t": [{"top": 1500, "s": f"{sign} at 2am", "k": "pl"}]}
texts = [
 ("aries ♈", ["are you awake", "doesn't matter", "i'm coming over. we're fixing this tonight"]),
 ("taurus ♉", ["do you still have the pasta", "the leftover one", "asking for a friend. the friend is me"]),
 ("gemini ♊", ["ok don't be mad", "remember the thing i said i'd never tell anyone", "anyway", "voice note incoming"]),
 ("cancer ♋", ["did you get home safe", "you didn't text", ">i got home at 9", "ok good. i wasn't worried 🥺"]),
 ("leo ♌", ["be honest", "am i the main character", "don't answer. i know"]),
 ("virgo ♍", ["you spelled “definitely” wrong in your story", "i fixed it for you", "screenshot attached"]),
 ("libra ♎", ["should i text them", ">no", "but what if", "ok i texted them"]),
 ("scorpio ♏", ["who's alex", "the one who liked your photo from 2021", "just curious"]),
 ("sagittarius ♐", ["i booked a flight", ">to where??", "no idea yet. it was cheap"]),
 ("capricorn ♑", ["sorry, just finishing some emails", ">it's 2am", "exactly. quiet hours"]),
 ("aquarius ♒", ["what if dogs think we're the pets", "think about it", "goodnight"]),
 ("pisces ♓", ["this song is literally us", "🥲", "never mind i'm going to sleep", "i'm not going to sleep"]),
]
hook2 = {"bg": {"color": "#000"}, "t": [{"top": 700, "s": "texts each sign<br>sends at 2am", "k": "big"}, {"top": 980, "s": "#8 is a threat", "k": "smdk"}]}
outro2 = {"bg": {"color": "#000"}, "t": [{"top": 640, "s": "who's texting<br>you at 2am?", "k": "big"},
          {"top": 920, "s": "comment their sign 👇<br>and send this to them", "k": "sm"}, {"top": 1400, "s": "sussa · tarot & horoscope", "k": "plsm"}]}
posts["2026-12-02"] = ({"caption": "texts each zodiac sign sends at 2am 📱 who's texting you? #zodiacsigns #astrology #zodiacmemes #2am #astrologytiktok",
                        "slides": [hook2] + [chat(n, m) for n, m in texts] + [outro2]},
                       "TEST 2 · Mizah, sohbet ekranı formatı (görselsiz): her burcun gece 2'de attığı mesaj")

# 3) concept: REAL SKY EVENT you can go and see (NASA public-domain photos, our ephemeris for the date)
#    dec 5 ~05 utc: moon 0.4 deg from venus in longitude, both in scorpio; venus ~43 deg west of the sun (morning star)
def ph(img, texts, pos="50% 50%", fit="cover", dim=0, credit="photo: nasa", color="#000"):
    if img == "NHQ202605180001.jpg": color = "#0c2442"
    return {"bg": {"img": f"nasa/{img}", "pos": pos, "fit": fit, "dim": dim, "color": color},
            "t": texts + [{"top": 1750, "s": credit, "k": "plsm"}]}
posts["2026-12-03"] = ({"caption": "set an alarm for saturday 🌙✨ the moon and venus sit side by side before sunrise (dec 5) #venus #moon #astronomy #nightsky #astrology",
 "slides": [
  ph("NHQ202605180004.jpg", [{"top": 260, "s": "set an alarm<br>for saturday morning", "k": "box"},
                              {"top": 500, "s": "dec 5: the moon and venus sit side by side before sunrise", "k": "smdk"}], pos="50% 30%"),
  ph("NHQ202605180001.jpg", [{"top": 300, "s": "it looks like this", "k": "box"}, {"top": 1300, "s": "a real moon + venus pairing, photographed by nasa this may. venus is the dot on the left", "k": "plsm"}], fit="contain"),
  ph("NHQ202605180003.jpg", [{"top": 230, "s": "where to look", "k": "box"},
                              {"top": 360, "s": "east, about 1 hour before sunrise. a thin crescent moon and the brightest “star” right next to it", "k": "sm"}], pos="50% 40%", dim=.1),
  ph("venus_PIA23791.jpg", [{"top": 220, "s": "that “star” is venus", "k": "box"},
                             {"top": 1450, "s": "the brightest thing in the night sky after the moon. its clouds reflect most of the sunlight that hits them", "k": "sm"}],
     fit="contain", credit="mariner 10 · nasa / jpl"),
  ph("PIA14935.jpg", [{"top": 220, "s": "it's so bright, cassini saw it from saturn", "k": "box"}, {"top": 1450, "s": "the tiny bright dot between the rings is venus", "k": "smdk"}],
     fit="contain", credit="cassini · nasa / jpl / space science institute"),
  ph("PIA23899.jpg", [{"top": 160, "s": "and curiosity photographed it from mars", "k": "box"}], fit="contain", pos="50% 62%", credit="curiosity rover · nasa / jpl-caltech"),
  {"bg": {"img": "nasa/NHQ202605180001.jpg", "pos": "62% 50%", "blur": 6, "dim": .4},
   "t": [{"top": 520, "s": "on saturday both are in scorpio", "k": "pl"},
         {"top": 700, "s": "venus moves into scorpio on friday and stays until jan 7: love gets deeper and more honest", "k": "sm"},
         {"top": 1080, "s": "follow for what it means for your sign 💋<br>comment where you're watching from", "k": "sm"},
         {"top": 1500, "s": "sussa · tarot & horoscope", "k": "plsm"}]},
 ]}, "TEST 3 · Gerçek gökyüzü olayı (git ve gör): 5 Aralık sabahı Ay ile Venüs yan yana; NASA fotoğrafları")

# 4) concept: ASTROLOGY FORECAST by sign for a real transit, over real museum objects (the goddess herself, a scorpio coin)
MET = json.load(open(os.path.join(HERE, '..', '..', 'assets', 'real', 'met', 'credits.json'), encoding='utf-8'))
HOUSE = ['1st', '2nd', '3rd', '4th', '5th', '6th', '7th', '8th', '9th', '10th', '11th', '12th']
SIGNS = ["aries", "taurus", "gemini", "cancer", "leo", "virgo", "libra", "scorpio", "sagittarius", "capricorn", "aquarius", "pisces"]
venus_signs = [
    ("intimacy & shared money", "closeness gets deeper and more honest. talk about the thing you both avoid."),
    ("partners", "relationships take center stage. someone wants more commitment, or you finally ask for it."),
    ("daily life & health", "love shows up in small routines. coffee made for you, a walk together. take care of your body too."),
    ("romance & fun", "your flirty month. say yes to the date, the party, the creative thing you love."),
    ("home & family", "you want your nest cozy. host people, fix up your space, make peace at home if you can."),
    ("messages", "sweet words come easy. the message you're nervous to send lands better than you think."),
    ("money & self-worth", "you know your value now. treat yourself once, then put some money aside."),
    ("you", "venus in your sign until jan 7: you're magnetic. new look, new confidence."),
    ("rest & secrets", "feelings run quiet and deep. a secret crush or a private healing month."),
    ("friends", "your circle feels warm. a friend could become more, or a group plan brings someone new."),
    ("career", "people like working with you right now. charm opens doors. ask for the thing."),
    ("travel & big ideas", "you want something new: a trip, a class, someone from far away. follow the curiosity."),
]
def obj(key, top=110, h=640):
    return {"img": f"met/{key}.jpg", "top": top, "h": h, "w": 900, "frame": False}
def met_label(key, title=None, artist=None):
    c = MET[key]; return {"title": title or c["title"], "artist": artist if artist is not None else c["artist"], "date": c["date"], "src": "THE MET · PUBLIC DOMAIN"}
def sign_block(i, top):
    house = HOUSE[(7 - i) % 12]; t, x = venus_signs[i]
    return [{"top": top, "s": SIGNS[i], "k": "pl"}, {"top": top + 66, "s": f"your {house} house · {t}", "k": "plsm"}, {"top": top + 116, "s": x, "k": "smdk"}]
groups = [("met_195447", [0, 1, 2]), ("met_256241", [3, 4, 5]), ("met_854846", [6, 7, 8]), ("met_715011", [9, 10, 11])]
d4 = [{"bg": {"color": "#0d0c0b"}, "pic": obj("met_444868", 560, 760),
       "t": [{"top": 170, "s": "venus moves into scorpio today", "k": "box"}, {"top": 300, "s": "what it does to your love life until jan 7", "k": "smdk"}],
       "label": met_label("met_444868", "Silver coin with the sign of Scorpio", "India")}]
for key, idx in groups:
    blocks = []
    for j, i in enumerate(idx): blocks += sign_block(i, 790 + j * 350)
    d4.append({"bg": {"color": "#0d0c0b"}, "pic": obj(key, 80, 660), "t": blocks})
d4.append({"bg": {"img": "met/met_256241.jpg", "fit": "cover", "pos": "50% 35%", "blur": 7, "dim": .5},
           "t": [{"top": 600, "s": "save this<br>for the holidays 💋", "k": "big"},
                 {"top": 900, "s": "read your rising sign too, it often fits even better<br>comment your sun + rising 👇", "k": "sm"},
                 {"top": 1400, "s": "sussa · tarot & horoscope", "k": "plsm"}]})
posts["2026-12-04"] = ({"caption": "venus enters scorpio today: what it means for your love life until jan 7 💋 #venusinscorpio #astrology #horoscope #zodiacsigns #astrologytiktok",
                        "slides": d4}, "TEST 4 · Burç burç astroloji yorumu (gerçek transit: Venüs bugün Akrep'e geçiyor) + gerçek müze objeleri (Venüs heykelleri, akrep sikkesi)")

# 5) concept: EDUCATION led by our REAL APP SCREENS (does showing the product convert better?), flat brand colours
INK, SAND, RUST = "#1d1a2e", "#e9dfcf", "#a84f35"
def card(img, top, h, w=960): return {"img": f"app/{img}", "top": top, "h": h, "w": w, "frame": False, "radius": 34, "shadow": .35}
posts["2026-12-05"] = ({"caption": "your sun sign is only 1/3 of you: sun, moon and rising explained ☀️🌙⬆️ comment your big 3 #astrology #big3 #moonsign #risingsign #astrologytiktok",
 "slides": [
  {"bg": {"color": INK}, "t": [{"top": 520, "s": "your sun sign<br>is only 1/3 of you", "k": "big"}, {"top": 820, "s": "here's the other 2/3 (save this)", "k": "smdk"}],
   "pic": card("en_05_big3.png", 1000, 860, 560)},
  {"bg": {"color": SAND}, "t": [{"top": 260, "s": "1. sun = who you are", "k": "box"},
     {"top": 1150, "s": "your core: what drives you and what makes you proud. the sign everyone knows, from your birthday.", "k": "sm"}],
   "pic": card("big3_sun.png", 520, 520)},
  {"bg": {"color": INK}, "t": [{"top": 260, "s": "2. moon = how you feel", "k": "box"},
     {"top": 1150, "s": "how you react, what calms you down, what you need on a bad day. the moon changes sign every 2.5 days.", "k": "sm"}],
   "pic": card("big3_moon.png", 520, 520)},
  {"bg": {"color": SAND}, "t": [{"top": 260, "s": "3. rising = how you come across", "k": "box"},
     {"top": 1150, "s": "the first impression you give. it changes every 2 hours, so you need your birth time for this one.", "k": "sm"}],
   "pic": card("big3_rising.png", 520, 520)},
  {"bg": {"color": RUST}, "t": [{"top": 200, "s": "together they explain why two libras can feel nothing alike", "k": "box"}],
   "pic": card("en_07_natal.png", 560, 1180, 700)},
  {"bg": {"color": INK}, "t": [{"top": 520, "s": "how to find yours", "k": "pl"},
     {"top": 640, "s": "you need your birth date, time and city. any birth chart calculator works. we made a free one: the sussa app, link in bio", "k": "sm"},
     {"top": 1100, "s": "comment your big 3 👇<br>sun, moon, rising", "k": "box"}, {"top": 1500, "s": "sussa · tarot & horoscope", "k": "plsm"}]},
 ]}, "TEST 5 · Eğitim + gerçek uygulama ekranları (ürünü göstermek dönüşüm getiriyor mu?): büyük üçlü 60 saniyede")

# 6) concept: STORYTIME, myth + the real sky that acts it out (Durer 1515 star maps, The Met CC0; NASA/JPL images)
#    orion ~5.5h RA, scorpius ~16.5h RA: opposite sides of the sky. in december orion is up most of the night and
#    scorpius sits near the sun (sun in sagittarius next door), lost in its glare.
def nasa(img, texts, credit, pos="50% 50%", dim=.15):
    return {"bg": {"img": f"nasa/{img}", "pos": pos, "dim": dim}, "t": texts + [{"top": 1760, "s": credit, "k": "cr"}]}
def durer(img, texts, pos="50% 50%", fit="cover"):
    return {"bg": {"img": f"met/{img}", "pos": pos, "fit": fit, "color": "#efe6d2"},
            "t": texts + [{"top": 1760, "s": "albrecht dürer, star maps, 1515 · the met, public domain", "k": "cr"}]}
posts["2026-12-06"] = ({"caption": "why you'll never see orion and the scorpion in the sky together 🏹🦂 the myth the sky still acts out #orion #scorpio #mythology #astronomy #storytime",
 "slides": [
  nasa("PIA01322.jpg", [{"top": 300, "s": "why you'll never see orion and the scorpion in the sky at the same time", "k": "box"},
                        {"top": 650, "s": "an ancient story the sky still acts out", "k": "smdk"}], "the heart of the orion nebula · nasa / jpl-caltech / stsci", dim=.1),
  durer("durer_orion.jpg", [{"top": 230, "s": "orion was the greatest hunter in greek myth", "k": "dk"}, {"top": 1450, "s": "and he would not stop talking about it", "k": "smdk"}]),
  nasa("PIA05546_b.jpg", [{"top": 330, "s": "he bragged he would hunt down every animal on earth", "k": "box"}], "the stars of orion, photographed from mars · nasa / jpl"),
  durer("durer_scorpio.jpg", [{"top": 230, "s": "so the earth goddess sent the smallest hunter she had", "k": "dk"}, {"top": 1450, "s": "a scorpion", "k": "dk"}]),
  nasa("PIA13128.jpg", [{"top": 330, "s": "one sting.<br>the great hunter fell", "k": "box"}], "a star nursery in scorpius · nasa / jpl-caltech / wise"),
  durer("met_358366.jpg", [{"top": 150, "s": "zeus put them both in the sky, on opposite sides, so they could never fight again", "k": "smdk"}], fit="contain"),
  nasa("PIA14874.jpg", [{"top": 300, "s": "and the sky still plays it out", "k": "box"},
                        {"top": 1250, "s": "when the scorpion rises in the east, orion sinks in the west. they never share the sky.", "k": "sm"}], "dust in the constellation scorpius · nasa / jpl-caltech / wise"),
  {"bg": {"img": "nasa/PIA01322.jpg", "blur": 8, "dim": .5},
   "t": [{"top": 450, "s": "right now it's orion's season", "k": "pl"},
         {"top": 590, "s": "look up tonight: 3 bright stars in a row, his belt. the scorpion is hiding in the sun's glare.", "k": "sm"},
         {"top": 1000, "s": "follow for more stories written in the stars ✨<br>scorpios, anything to say? 😏", "k": "sm"},
         {"top": 1450, "s": "sussa · tarot & horoscope", "k": "plsm"}]},
 ]}, "TEST 6 · Hikâye anlatımı (mit + gerçek gökyüzü): Orion ve Akrep neden aynı anda görünmez; Dürer 1515 haritaları + NASA")

# 7) concept: INTERACTIVE PICK, but with real 2,000-3,000-year-old objects and their real meaning (The Met, CC0)
NAVY = "#0f1620"
A = [("met_566845", "an eye of horus amulet", "egypt, about 1080–664 bce", "egyptians wore it for protection and healing",
      "someone's energy has been draining you. this week, protect your peace: fewer explanations, firmer boundaries. not everyone gets access to you."),
     ("met_243490", "a gold snake ring", "rome, 1st century ce", "romans wore snakes as a sign of renewal: a snake sheds its skin and starts again",
      "you're shedding an old version of yourself. it feels uncomfortable because it's working. wednesday's new moon is your fresh start."),
     ("met_243567", "a gold ring with a red stone", "greece, 5th century bce", "a red stone the ancient world tied to courage and passion",
      "be brave about something you want: a person, a job, a big ask. the courage you need is already in you this week.")]
cover = {"bg": {"color": NAVY}, "t": [{"top": 200, "s": "pick one.<br>they're real and up to<br>3,000 years old", "k": "box"},
                                      {"top": 520, "s": "first instinct only", "k": "smdk"}],
         "pics": [{"img": f"met/{k}.jpg", "x": 40 + i * 340, "y": 760, "w": 320, "h": 420, "label": str(i + 1)} for i, (k, *_r) in enumerate(A)]}
reveals = []
for i, (k, what, where, meant, msg) in enumerate(A):
    reveals.append({"bg": {"color": NAVY}, "pics": [{"img": f"met/{k}.jpg", "x": 140, "y": 330, "w": 800, "h": 760}],
                    "t": [{"top": 150, "s": f"{i + 1}: {what}", "k": "box"}, {"top": 1120, "s": f"{where} · {meant}", "k": "plsm"},
                          {"top": 1260, "s": msg, "k": "sm"}, {"top": 1760, "s": "the metropolitan museum of art · public domain", "k": "cr"}]})
end7 = {"bg": {"color": NAVY}, "pics": [{"img": f"met/{k}.jpg", "x": 40 + i * 340, "y": 1080, "w": 320, "h": 420, "radius": 24} for i, (k, *_r) in enumerate(A)],
        "t": [{"top": 400, "s": "which one<br>did you pick?", "k": "big"}, {"top": 720, "s": "comment 1, 2 or 3 👇<br>and save it for wednesday's new moon", "k": "sm"},
              {"top": 1640, "s": "sussa · tarot & horoscope", "k": "plsm"}]}
posts["2026-12-07"] = ({"caption": "pick one: real 3,000-year-old amulets and your message for this week 🧿 #pickone #ancientegypt #history #newmoon #tarottok",
                        "slides": [cover] + reveals + [end7]},
                       "TEST 7 · Etkileşimli seçim, ama gerçek antik objelerle (Horus gözü, Roma yılan yüzüğü, Yunan kırmızı taşlı yüzük) ve tarihteki gerçek anlamları")

for key, (spec, label) in posts.items():
    json.dump(spec, open(os.path.join(HERE, key + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(os.path.join(HERE, key + ".label"), "w", encoding="utf-8").write(label + "\n")
print(len(posts), "specs")
