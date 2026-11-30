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

for key, (spec, label) in posts.items():
    json.dump(spec, open(os.path.join(HERE, key + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(os.path.join(HERE, key + ".label"), "w", encoding="utf-8").write(label + "\n")
print(len(posts), "specs")
