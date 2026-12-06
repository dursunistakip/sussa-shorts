# Week 3 v4 (2026-12-07 .. 12-12): the six horoscope carousel formats that went viral for other accounts (owner's
# screenshots 2026-12-04), rebuilt with our own words and free real pictures: AIC CC0 paintings and statues,
# Pixabay photos (Pixabay licence). Copy the FORMAT, never their text, pictures or celebrity photos.
# usage: python specs.py  ->  week3/<date>.json + <date>.label ; then render.mjs + enqueue.py as in week 2
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
W3 = 'w3/'
def U(p): return 'file:///' + os.path.join(ROOT, 'assets', 'real', p).replace('\\', '/')
FONT = 'file:///' + os.path.join(ROOT, 'fonts', 'tr').replace('\\', '/')
STYLE = f"""<style>@font-face{{font-family:Fr;src:url({FONT}/fraunces-latin.woff2)}}
.gl{{font-family:'Segoe UI Symbol','DejaVu Sans',sans-serif}}
.stroke{{color:#fff;-webkit-text-stroke:10px #000;paint-order:stroke fill}}</style>"""
GLYPH = dict(zip("aries taurus gemini cancer leo virgo libra scorpio sagittarius capricorn aquarius pisces".split(),
                 "♈ ♉ ♊ ♋ ♌ ♍ ♎ ♏ ♐ ♑ ♒ ♓".split()))
def g(sign): return GLYPH[sign.lower()] + '︎'
posts = {}

# ------------------------------------------------------------------ 12-07  birth month (Destiny Matrix format)
# full-bleed dark painting, white TikTok text with shadow in the middle: month on one line, 4-5 sentences under it
months = [
 ("January", "lady_1", "The quiet queen. A soft heart hidden behind a cold first look. Few people get past her walls, but the ones who do never want to leave. She forgives once. Never twice."),
 ("February", "lady_8", "Too smart for small talk. She reads people in seconds and pretends she didn't notice. Loves deeply, but on her own terms. They call her complicated. She just has no time for nonsense."),
 ("March", "lady_2", "The dreamer with an iron spine. Gentle with everyone, ruthless with herself. She feels everything twice as hard and still shows up smiling. The one everyone calls at 3am."),
 ("April", "yw_0", "Fire in a pretty dress. Starts the argument, wins it, then buys you dinner. Gets bored easily, stays loyal forever. Life with her is never quiet and never boring."),
 ("May", "yw_11", "Soft voice, hard limits. She builds a beautiful life slowly and protects it fiercely. Spoils the people she loves. Cross her once and you'll learn what her patience really costs."),
 ("June", "girl_1", "Two women in one body: the life of the party and the girl crying in the car after it. Talks to strangers like old friends. Her mind never stops, and neither does her charm."),
 ("July", "port_2", "The heart of every family she joins. Remembers your birthday, your coffee order and your ex's name. Gives too much, then wonders why she's tired. She deserves the love she gives."),
 ("August", "lady_4", "Born to be looked at. She walks into a room and the energy changes. Generous, dramatic, impossible to ignore. She doesn't chase. She attracts."),
 ("September", "yw_5", "She notices everything: the lie in your voice, the stain on your shirt, the thing you didn't say. Hard to impress, harder to fool. Once she's yours, she fixes your whole life."),
 ("October", "port_3", "Charm is her weapon. Everyone thinks she's sweet, and she is, until she isn't. Can't stand rudeness or cheap behaviour. Falls in love with a vibe, stays for the mind."),
 ("November", "yw_8", "The most dangerous kind of quiet. She knows your secrets before you tell them. Loves with her whole soul and remembers everything. Betray her and you simply stop existing."),
 ("December", "yw_12", "Freedom in human form. Laughs the loudest, leaves the earliest, comes back with stories. Hates being told what to do. The only cage she accepts is one she built herself."),
]
def month_slide(m, img, txt):
    return {"bg": {"img": W3 + img + ".jpg", "pos": "50% 25%", "dim": .42},
            "html": STYLE + f"""<div style="position:absolute;left:80px;right:80px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;text-align:center;color:#fff;font-family:TT;text-shadow:0 0 3px rgba(0,0,0,.9),0 2px 14px rgba(0,0,0,.7)">
              <div style="font:600 58px/1.2 TT;margin-bottom:56px">{m}</div><div style="font:600 56px/1.32 TT">{txt}</div></div>"""}
posts["2026-12-07"] = ({
  "caption": "a woman's birth month says everything about her 💫\n\n💫💫💫 #birthmonth #zodiac #astrology #horoscope #zodiacsigns",
  "slides": [{"bg": {"img": W3 + "yw_7.jpg", "pos": "50% 30%", "dim": .3},
              "html": STYLE + """<div style="position:absolute;left:80px;right:80px;top:820px;text-align:center;color:#fff;font:600 64px/1.25 TT;text-shadow:0 0 3px rgba(0,0,0,.9),0 2px 14px rgba(0,0,0,.7)">A woman's birth month<br>says everything about her.</div>"""}]
            + [month_slide(*m) for m in months]
            + [{"bg": {"img": W3 + "yw_7.jpg", "pos": "50% 30%", "blur": 10, "dim": .55},
                "html": STYLE + """<div style="position:absolute;left:80px;right:80px;top:700px;text-align:center;color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.7)">
                  <div style="font:700 70px/1.2 TT">which month<br>are you? 👇</div><div style="font:500 44px/1.4 TT;margin-top:60px">your exact birthday tells even more.<br>free birth chart in the Sussa app<br>(link in bio)</div></div>"""}]},
  "TEST 8 · VİRAL FORMAT KOPYASI: doğum ayı (Destiny Matrix, 829 bin beğeni). Kapak + 12 ay + yorum/CTA karesi. Görseller: AIC kamu malı tablolar.\n"
  "Ses: ticari kütüphaneden yavaş, duygusal, kadın vokalli bir parça.\n"
  "Sabit yorum (paylaştıktan sonra kendi yorumun olarak yaz ve sabitle): \"tell me your month and I'll tell you if it's accurate 👀\"")

# ------------------------------------------------------------------ 12-08  12-sign lists (Vanesa / kherally format)
BGS = ["port_6", "lady_0", "yw_4", "port_16", "port_9", "lady_6", "yw_2", "port_1", "lady_14", "port_8"]
def list_bg(i): return {"img": W3 + BGS[i % len(BGS)] + ".jpg", "blur": 14, "dim": .72, "pos": "50% 40%"}
def sign_rows(rows, top=440, lh=96, size=44):
    h = ""
    for i, (s, d) in enumerate(rows):
        h += f"""<div style="position:absolute;left:150px;right:90px;top:{top + i * lh}px;color:#fff;font:400 {size}px/1.2 TT;white-space:nowrap">
          <span class="gl" style="display:inline-block;width:70px;font-size:{size + 8}px;color:#e9dcc0">{g(s)}</span><b style="font-weight:800">{s.capitalize()}</b>{(' <span style="opacity:.9">– ' + d + '</span>') if d else ''}</div>"""
    return h
def title(t, top=210, size=62): return f"""<div style="position:absolute;left:70px;right:70px;top:{top}px;text-align:center;color:#fff;font:700 {size}px/1.15 Fr">{t}</div>"""
def rank(t, signs, best, worst, i):
    rows = sign_rows([(s, "") for s in signs], top=500, lh=92, size=46)
    rows = rows.replace("left:150px", "left:520px")
    arrow = f"""<div style="position:absolute;left:150px;top:520px;color:#f3b6c8;font:italic 600 50px/1 Fr">{best}</div>
      <div style="position:absolute;left:450px;top:520px;bottom:300px;width:6px;background:#f3b6c8;border-radius:3px"></div>
      <div style="position:absolute;left:436px;top:500px;color:#f3b6c8;font:700 46px/1 TT">▲</div><div style="position:absolute;left:436px;top:1585px;color:#f3b6c8;font:700 46px/1 TT">▼</div>
      <div style="position:absolute;left:150px;top:1560px;color:#f3b6c8;font:italic 600 50px/1 Fr">{worst}</div>"""
    return {"bg": list_bg(i), "html": STYLE + title(t, 230, 76) + arrow + rows}
def lst(t, rows, i): return {"bg": list_bg(i), "html": STYLE + title(t) + sign_rows(rows)}
def pairs(t, items, i):
    h = STYLE + title(t)
    for k, (q, s) in enumerate(items):
        col, row = k % 2, k // 2
        h += f"""<div style="position:absolute;left:{110 + col * 450}px;width:420px;top:{450 + row * 290}px;color:#fff">
          <div style="font:400 42px/1.25 TT;opacity:.9">{q}:</div><div style="font:800 46px/1.3 TT;margin-top:8px">{s}</div></div>"""
    return {"bg": list_bg(i), "html": h}
L = [
 rank("Best to worst<br>at keeping a secret", "scorpio capricorn virgo cancer taurus aquarius pisces libra aries leo sagittarius gemini".split(), "Vault", "Told everyone", 0),
 lst("I checked my birth chart,<br>turns out I'm 100% …", [("aries", "main character, no script"), ("taurus", "a snack"), ("gemini", "two group chats about each other"), ("cancer", "the mom friend"), ("leo", "iconic, obviously"), ("virgo", "a to-do list with legs"), ("libra", "indecisive but cute"), ("scorpio", "a red flag you'd still date"), ("sagittarius", "on a plane somewhere"), ("capricorn", "CEO of being tired"), ("aquarius", "an alien on vacation"), ("pisces", "crying to a song from 2016")], 1),
 pairs("Most likely to …", [("Text their ex at 2am", "Pisces, Libra, Cancer"), ("Start a business", "Capricorn, Aries, Leo"), ("Forget your birthday", "Sagittarius, Aquarius"), ("Win every argument", "Scorpio, Gemini, Aries"), ("Cry at an ad", "Cancer, Pisces, Taurus"), ("Plan the whole trip", "Virgo, Capricorn"), ("Get lost on the trip", "Sagittarius, Gemini"), ("Leave you on read", "Aquarius, Scorpio, Taurus")], 2),
 lst("Zodiac signs and<br>things they do a lot", [("aries", "start fights"), ("taurus", "nap"), ("gemini", "change their mind"), ("cancer", "check on you"), ("leo", "take selfies"), ("virgo", "reorganise"), ("libra", "ask for opinions"), ("scorpio", "stalk (quietly)"), ("sagittarius", "make plans"), ("capricorn", "work"), ("aquarius", "overthink the universe"), ("pisces", "daydream")], 3),
 rank("Best to worst<br>at flirting", "leo libra scorpio gemini aries sagittarius taurus pisces aquarius cancer capricorn virgo".split(), "Smooth", "Panics", 4),
 lst("Each sign's<br>toxic trait", [("aries", "“i'm not mad” (mad)"), ("taurus", "holds a grudge for 7 years"), ("gemini", "screenshots everything"), ("cancer", "guilt trips, with love"), ("leo", "needs the last word"), ("virgo", "“just a suggestion”"), ("libra", "agrees with everyone"), ("scorpio", "tests you without telling you"), ("sagittarius", "disappears for a week"), ("capricorn", "schedules their feelings"), ("aquarius", "“i don't care” (cares)"), ("pisces", "dates who you could be")], 5),
 pairs("Who to call when …", [("You need advice", "Capricorn"), ("You need a ride at 3am", "Aries"), ("You need to vent", "Cancer"), ("You need a hype", "Leo"), ("You need a plan", "Virgo"), ("A secret must stay secret", "Scorpio"), ("You need to laugh", "Sagittarius"), ("You need an excuse", "Gemini")], 6),
 rank("Best to worst<br>at saying sorry", "libra cancer pisces taurus virgo sagittarius gemini aquarius capricorn aries scorpio leo".split(), "Instantly", "Never", 7),
 lst("How each sign<br>says “i love you”", [("aries", "“i'd fight for you”"), ("taurus", "feeds you"), ("gemini", "sends 40 memes"), ("cancer", "“text me when you're home”"), ("leo", "posts you"), ("virgo", "fixes your problems"), ("libra", "buys matching things"), ("scorpio", "remembers everything"), ("sagittarius", "“come with me”"), ("capricorn", "plans your future"), ("aquarius", "shares their playlist"), ("pisces", "writes you a poem")], 8),
 {"bg": list_bg(9), "html": STYLE + """<div style="position:absolute;left:80px;right:80px;top:650px;text-align:center;color:#fff">
   <div style="font:700 76px/1.15 Fr">which one is<br>so you? 👇</div><div style="font:500 44px/1.4 TT;margin-top:60px">send this to your group chat</div>
   <div style="font:500 36px/1.4 TT;margin-top:300px;opacity:.85">free daily horoscope: Sussa app · link in bio</div></div>"""},
]
posts["2026-12-08"] = ({"caption": "zodiac signs explained in 9 lists 📋 which one is so you?\n\n#zodiacsigns #zodiac #astrology #horoscope #zodiacmemes",
                        "slides": L},
  "TEST 9 · VİRAL FORMAT KOPYASI: tek karede 12 burç listeleri (Vanesa/kherally, 1 milyon beğeni, 187 bin kaydetme). 9 liste: 3 sıralama (tartışma çıkarır) + 4 liste + 2 eşleştirme + yorum karesi. Metinler bizim.\n"
  "Ses: ticari kütüphaneden hareketli, trend pop.\n"
  "Sabit yorum: \"which list was the most accurate for your sign? 👀\"")

# ------------------------------------------------------------------ 12-09  face / heart (nstenkka format)
# v2 (2026-12-06, owner: statues boring, heart pictures meant nothing): the joke is the CONTRAST. Face = a real
# expressive portrait (Pixabay), heart = one picture whose meaning lands instantly (kitten, volcano, shattered glass...).
FH = [("scorpio", "f_stare_11", "50% 40%", "h_kitten_6"),    # deadly stare / kittens in a blanket
      ("libra", "f_smile_1", "50% 20%", "h_glass_6"),         # perfect smile / shattered glass
      ("taurus", "f_calm_3", "50% 30%", "h_volcano_2"),       # calm coffee / erupting volcano
      ("aries", "f_fierce_1", "50% 30%", "h_puppy_0"),        # screaming boxer / puppy
      ("cancer", "f_cold_1", "50% 30%", "h_teddy_2"),         # tough sunglasses / lonely teddy
      ("gemini", "f_laugh_0", "50% 30%", "h_tornado_8|88% 50%"),      # party laugh / tornado
      ("leo", "f_glam_0", "50% 25%", "h_cub_5"),              # glam queen / tiny scared cub
      ("virgo", "f_judge_0", "50% 35%", "h_yarn_8"),          # judging you / a mess of tangled thoughts
      ("capricorn", "f_boss_7", "50% 25%", "h_fire_7"),       # stone-cold boss / warm fireplace
      ("aquarius", "f_blank_5", "50% 30%", "h_galaxy_6"),     # blank stare / a whole galaxy
      ("sagittarius", "f_wild_0", "50% 25%", "h_road_0"),     # loudest laugh / empty foggy road
      ("pisces", "f_dream_1", "50% 35%", "h_ocean_7")]        # soft dreamer / storm at sea
def fh(sign, face, fpos, heart):
    himg, hpos = (heart.split("|") + ["50% 50%"])[:2]   # "name|x% y%" sets the crop
    pic = lambda img, top, pos: f"""<img src="{U(W3 + 'fh2_' + img + '.jpg')}" style="position:absolute;left:500px;top:{top}px;width:520px;height:620px;object-fit:cover;object-position:{pos};border-radius:6px">"""
    lab = lambda t, top: f"""<div style="position:absolute;left:50px;width:440px;top:{top}px;color:#111;font:800 {60 if len(t) < 14 else 50}px/1.1 TT;white-space:nowrap">{t} :</div>"""
    return {"bg": {"color": "#fbfbfa"}, "html": STYLE + lab(sign.capitalize() + " face", 540) + pic(face, 240, fpos) + lab(sign.capitalize() + " heart", 1240) + pic(himg, 940, hpos)}
posts["2026-12-09"] = ({"caption": "Swipeee➡️✨\nthe face they show vs the heart they hide\nDM me SUSSA for your free reading 🔮\n\n#zodiacsigns #zodiac #horoscope #astrology #zodiacmemes",
                        "slides": [fh(*x) for x in FH]},
  "TEST 10 v2 · VİRAL FORMAT: \"X face / X heart\" (nstenkka, 472 bin). Espri zıtlıkta: yüz = ifadesi güçlü gerçek portre (Pixabay), kalp = anlamı anında okunan tek görsel (yavru kedi, volkan, kırık cam...). Kapak yok, ilk kare direkt Akrep.\n"
  "Ses: ticari kütüphaneden sakin, rüya gibi bir parça.\n"
  "Sabit yorum: \"be honest, which one is you? 👀\"")

# ------------------------------------------------------------------ 12-10  one-sign dossier (horoscopeboss format), Sagittarius season
SAG = "#3b2a5c"
def glowbox(inner, title_html, bg="linear-gradient(#e7d9f5,#cdb5ea)", fg="#1c1430"):
    return {"bg": {"color": "#cdb5ea"}, "html": STYLE + f"""<div style="position:absolute;inset:0;background:{bg}"></div>
      <div style="position:absolute;left:0;right:0;top:170px;text-align:center;color:{fg}">{title_html}</div>{inner}"""}
circle = lambda img, x, y, r, glow: f"""<div style="position:absolute;left:{x - r - 60}px;top:{y - r - 60}px;width:{2 * r + 120}px;height:{2 * r + 120}px;border-radius:50%;background:radial-gradient(circle,{glow} 45%,transparent 70%)"></div>
  <img src="{U(W3 + img + '.jpg')}" style="position:absolute;left:{x - r}px;top:{y - r}px;width:{2 * r}px;height:{2 * r}px;border-radius:50%;object-fit:cover">"""
trait = lambda t, x, y: f"""<div style="position:absolute;left:{x - 200}px;width:400px;top:{y}px;text-align:center;color:#1c1430;font:500 50px/1.12 Gar">{t}</div>"""
S = []
S.append({"bg": {"color": "#000"}, "html": STYLE + f"""
  <img src="{U(W3 + 'centaur_10.jpg')}" style="position:absolute;left:0;top:0;width:540px;height:960px;object-fit:cover;object-position:50% 45%">
  <img src="{U(W3 + 'trav_1.jpg')}" style="position:absolute;left:540px;top:0;width:540px;height:960px;object-fit:cover">
  <img src="{U(W3 + 'laugh_1.jpg')}" style="position:absolute;left:0;top:960px;width:540px;height:960px;object-fit:cover">
  <img src="{U(W3 + 'c_rio_0.jpg')}" style="position:absolute;left:540px;top:960px;width:540px;height:960px;object-fit:cover">
  <div style="position:absolute;left:560px;right:20px;top:860px;color:#fff;font:italic 600 34px/1.2 TT;text-shadow:0 0 4px #000,0 2px 10px #000">i'm not lost. i'm exploring.</div>
  <div style="position:absolute;left:0;right:0;top:885px;text-align:center;color:#fff;font:400 120px/1 Fr;text-shadow:0 0 6px rgba(0,0,0,.8),0 4px 24px rgba(0,0,0,.7)">Sagittarius girls</div>"""})
S.append(glowbox(circle("centaur_10", 540, 1000, 230, "rgba(255,255,255,.95)")
  + trait("brutally<br>honest", 540, 560) + trait("plans trips<br>at 3am", 230, 650) + trait("laughs at the<br>worst moments", 850, 650)
  + trait("lucky for<br>no reason", 190, 960) + trait("the funniest<br>in the group", 890, 960)
  + trait("commitment?<br>maybe later", 230, 1290) + trait("can't sit<br>still", 860, 1290) + trait("“loyal, in<br>my own way”", 540, 1420),
  f"""<div style="font:700 150px/1 Fr">Sagittarius</div>"""))
S.append(glowbox(circle("laugh_1", 290, 780, 190, "rgba(255,255,255,.95)") + circle("trav_1", 790, 780, 190, "rgba(20,10,40,.95)")
  + f"""<div style="position:absolute;left:90px;width:430px;top:1120px;color:#3b2a5c;font:600 48px/2 Gar">optimistic<br>generous<br>adventurous<br>makes everyone laugh</div>
     <div style="position:absolute;left:600px;width:420px;top:1120px;color:#120a20;font:700 48px/2 Gar">restless<br>tactless<br>ghosts when bored</div>""",
  f"""<div style="font:italic 400 110px/1 Fr">Two sides of Sagittarius</div>""".replace("110px", "96px")))
S.append({"bg": {"color": "#000"}, "html": STYLE + f"""
  <div style="position:absolute;left:0;top:0;width:540px;height:1920px;background:#efe3fa"></div><div style="position:absolute;left:540px;top:0;width:540px;height:1920px;background:#1b1228"></div>
  <div style="position:absolute;left:0;right:0;top:170px;text-align:center;font:400 140px/1 Fr;color:{SAG};clip-path:inset(0 540px 0 0)">Sagittarius</div>
  <div style="position:absolute;left:0;right:0;top:170px;text-align:center;font:400 140px/1 Fr;color:#efe3fa;clip-path:inset(0 0 0 540px)">Sagittarius</div>
  <img src="{U(W3 + 'trav_7.jpg')}" style="position:absolute;left:70px;top:430px;width:400px;height:520px;object-fit:cover;border-radius:12px">
  <img src="{U(W3 + 'archer_3.jpg')}" style="position:absolute;left:610px;top:430px;width:400px;height:520px;object-fit:cover;border-radius:12px;filter:grayscale(1) contrast(1.1)">
  <div style="position:absolute;left:60px;width:440px;top:1020px;color:{SAG}"><div style="font:400 64px/1 Fr;text-align:center;margin-bottom:30px">Strengths</div><div style="font:400 42px/1.5 Gar">- Fearless and curious<br>- Funny, never boring<br>- Honest to a fault<br>- Generous with time<br>- Makes friends anywhere<br>- Big-picture thinker</div></div>
  <div style="position:absolute;left:600px;width:440px;top:1020px;color:#efe3fa"><div style="font:400 64px/1 Fr;text-align:center;margin-bottom:30px">Weaknesses</div><div style="font:400 42px/1.5 Gar">- Impatient<br>- Says it before thinking<br>- Hates routines<br>- Overpromises<br>- Runs from drama</div></div>"""})
ons = ["spontaneous road trips", "deep talks about the universe", "someone who makes them laugh", "honesty, even when it hurts", "a passport full of stamps", "being given space", "inside jokes", "people who say “let's go”"]
offs = ["clingy texts", "“where are you?” x10", "boring routines", "fake people", "being told to calm down", "small minds", "jealousy", "cancelled plans"]
S.append({"bg": {"color": "#f3eefb"}, "html": STYLE + f"""<div style="position:absolute;inset:0;background:linear-gradient(135deg,#eef0fb,#f6e6f3)"></div>
  <div style="position:absolute;left:0;right:0;top:230px;text-align:center;color:#111;font:italic 500 130px/1 TT">✧ SAG ✧</div>
  <div style="position:absolute;left:40px;right:40px;top:500px;height:110px;background:#fff;display:flex;font:italic 500 62px/110px TT;color:#111"><div style="flex:1;text-align:center">TURN ONS</div><div style="flex:1;text-align:center">TURN OFFS</div></div>
  <div style="position:absolute;left:40px;width:500px;top:610px;height:900px;background:#e9e9ec;padding:50px 26px;font:italic 400 35px/1.25 TT;color:#222">{''.join('<div style="margin-bottom:48px">• ' + x + '</div>' for x in ons)}</div>
  <div style="position:absolute;left:540px;width:500px;top:610px;height:900px;background:#ded6ea;padding:50px 26px;font:italic 400 35px/1.25 TT;color:#222">{''.join('<div style="margin-bottom:48px">• ' + x + '</div>' for x in offs)}</div>"""})
S.append({"bg": {"img": W3 + "c_rio_3.jpg", "pos": "50% 50%", "dim": .35},
  "html": STYLE + """<div style="position:absolute;left:80px;right:80px;top:640px;text-align:center;color:#fff;text-shadow:0 0 3px rgba(0,0,0,.9),0 2px 14px rgba(0,0,0,.7)">
   <div style="font:400 90px/1 Fr;margin-bottom:60px">Sagittarius in love</div><div style="font:600 54px/1.35 TT">Falls fast. Says it first. Needs freedom to stay.<br><br>The one who gives her space gets her forever.</div></div>"""})
S.append(glowbox(f"""<div style="position:absolute;left:0;right:0;top:520px;text-align:center;color:#1c1430">
   <div style="font:italic 400 60px/1 Fr;margin-bottom:40px">easy match</div><div style="font:700 70px/1.5 TT"><span class="gl">{g('aries')}</span> Aries &nbsp; <span class="gl">{g('leo')}</span> Leo<br><span class="gl">{g('aquarius')}</span> Aquarius &nbsp; <span class="gl">{g('libra')}</span> Libra</div>
   <div style="font:italic 400 60px/1 Fr;margin:110px 0 40px">takes work</div><div style="font:700 70px/1.5 TT"><span class="gl">{g('virgo')}</span> Virgo &nbsp; <span class="gl">{g('pisces')}</span> Pisces</div>
   <div style="font:italic 400 60px/1 Fr;margin:110px 0 40px">chaotic but fun</div><div style="font:700 70px/1.5 TT"><span class="gl">{g('gemini')}</span> Gemini</div></div>""",
  """<div style="font:700 96px/1.1 Fr">Sagittarius<br>&amp; love matches</div>"""))
S.append({"bg": {"img": W3 + "trav_1.jpg", "pos": "50% 50%", "blur": 6, "dim": .5},
  "html": STYLE + """<div style="position:absolute;left:80px;right:80px;top:600px;text-align:center;color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.7)">
   <div style="font:400 64px/1.2 Fr">Sagittarius season<br>Nov 22 – Dec 21</div><div style="font:700 60px/1.3 TT;margin-top:70px">tag the sagittarius you'd<br>travel the world with 🏹</div>
   <div style="font:600 46px/1.4 TT;margin-top:300px">DM me “SUSSA” for your<br>free reading 🔮</div></div>"""})
posts["2026-12-10"] = ({"caption": "♐\nDM me SUSSA for your free reading 🔮\n\n#sagittarius #sagittariusseason #zodiacsigns #zodiac #horoscope",
                        "slides": S},
  "TEST 11 · VİRAL FORMAT KOPYASI: tek burç dosyası (horoscopeboss Leo, 600 bin beğeni, 40 bin paylaşım). Yay sezonu (22 Kas – 21 Ara) olduğu için Yay. Kolaj kapak, siluet etrafında özellikler, iki yüz, güçlü/zayıf, turn ons/offs, aşk, uyum, etiketle karesi.\n"
  "Ses: ticari kütüphaneden kendinden emin, havalı bir parça.\n"
  "Sabit yorum: \"sagittarius, is this accurate or are we lying? 🏹\"\nTutarsa: her burç sezonunda aynı dosya (Oğlak 22 Aralık'ta).")

# ------------------------------------------------------------------ 12-11  red / green / black flag (Signos_Edits format), B/W portraits
def flag(name, color, signs, imgs):
    grid = "".join(f"""<img src="{U(W3 + im + '.jpg')}" style="position:absolute;left:{12 + (k % 2) * 534}px;top:{12 + (k // 2) * 954}px;width:522px;height:942px;object-fit:cover;object-position:50% 25%;filter:grayscale(1) contrast(1.08)">""" for k, im in enumerate(imgs))
    fill = "#fff" if color == "#000" else color
    return {"bg": {"color": color}, "html": STYLE + grid + f"""
      <div style="position:absolute;left:0;right:0;top:880px;text-align:center;font:800 130px/1 TT;color:{fill};-webkit-text-stroke:9px {'#000' if color == '#000' else '#fff'};paint-order:stroke fill">{name}</div>
      <div class="stroke" style="position:absolute;left:60px;right:60px;top:1030px;text-align:center;font:800 58px/1.2 TT;-webkit-text-stroke:8px #000">{signs}</div>"""}
posts["2026-12-11"] = ({"caption": "which flag is your sign? 🚩🟩🏴\nDM me SUSSA for your free reading 🔮\n\n#zodiacsigns #redflags #greenflags #zodiac #horoscope",
  "slides": [flag("Red Flag", "#e53935", "GEMINI, SCORPIO<br>ARIES, LEO", ["port_1", "port_6", "lady_0", "yw_4"]),
             flag("Green Flag", "#22c55e", "CANCER, TAURUS<br>LIBRA, PISCES", ["yw_10", "yw_3", "port_8", "lady_14"]),
             flag("Black Flag", "#000", "CAPRICORN, AQUARIUS<br>SAGITTARIUS, VIRGO", ["yw_2", "port_13", "port_9", "lady_6"])]},
  "TEST 12 · VİRAL FORMAT KOPYASI: red / green / black flag (Signos_Edits, 950 bin beğeni, sadece 3 kare). Ünlü fotoğrafı yerine siyah-beyaz müze portreleri (AIC, kamu malı). Gruplar bizim, tartışma çıkarsın diye.\n"
  "Ses: ticari kütüphaneden dramatik, bas ağırlıklı bir parça.\n"
  "Sabit yorum: \"black flag means run 🏃‍♀️ do you agree with yours?\"")

# ------------------------------------------------------------------ 12-12  zodiac signs as cities (Pitbull-songs format), 2 photos per sign
CITIES = [("Aries", "New York", "loud, fast, never sleeps", "c_ny_0", "c_ny_5"), ("Taurus", "Paris", "good food, nice things, slow mornings", "c_paris_0", "c_paris_1"),
          ("Gemini", "Tokyo", "a hundred lives in one street", "c_tokyo_1", "c_tokyo_2"), ("Cancer", "Lisbon", "cosy, warm, feels like home", "c_lisbon_1", "c_lisbon_4"),
          ("Leo", "Los Angeles", "born for the spotlight", "c_la_4", "c_la_3"), ("Virgo", "Copenhagen", "clean, calm, everything works", "c_cph_1", "c_cph_0"),
          ("Libra", "Rome", "beauty on every corner", "c_rome_1", "c_rome_4"), ("Scorpio", "Prague", "dark, mysterious, unforgettable", "c_prague_2", "c_prague_4"),
          ("Sagittarius", "Rio de Janeiro", "the party never ends", "c_rio_0", "c_rio_3"), ("Capricorn", "London", "serious money, serious style", "c_london_2", "c_london_4"),
          ("Aquarius", "Reykjavik", "a different planet", "c_rvk_3", "c_rvk_4"), ("Pisces", "Venice", "a city that dreams on water", "c_venice_2", "c_venice_3")]
def city(i, sign, c, why, a, b):
    head = f"""<div class="stroke" style="position:absolute;left:0;right:0;top:120px;text-align:center;font:400 100px/1 Fr;-webkit-text-stroke:9px #000">signs as cities</div>""" if i == 0 else ""
    return {"bg": {"color": "#000"}, "html": STYLE + f"""
      <img src="{U(W3 + a + '.jpg')}" style="position:absolute;left:0;top:0;width:1080px;height:956px;object-fit:cover">
      <img src="{U(W3 + b + '.jpg')}" style="position:absolute;left:0;top:964px;width:1080px;height:956px;object-fit:cover">{head}
      <div style="position:absolute;left:30px;right:30px;top:0;height:1920px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center">
        <div class="stroke" style="font:italic 800 {min(96, int(1700 / (len(sign + c) + 5)))}px/1.05 TT;white-space:nowrap"><span class="gl">{g(sign)}</span> {sign} – {c}</div>
        <div class="stroke" style="margin-top:22px;font:italic 700 50px/1.2 TT;-webkit-text-stroke:7px #000">{why}</div></div>"""}
posts["2026-12-12"] = ({"caption": "zodiac signs as cities 🌍 which one would you move to?\nDM me SUSSA for your free reading 🔮\n\n#zodiacsigns #zodiac #horoscope #travel #astrology",
                        "slides": [city(i, *c) for i, c in enumerate(CITIES)]},
  "TEST 13 · VİRAL FORMAT KOPYASI: \"zodiac signs as X\" (Pitbull şarkıları, 673 bin). Ünlü yerine şehirler, her burca 2 gerçek fotoğraf (Pixabay), ortada konturlu italik yazı. Kapak yok, başlık ilk karenin tepesinde.\n"
  "Ses: ticari kütüphaneden yaz/seyahat havasında bir parça.\n"
  "Sabit yorum: \"which city would you swap yours for? ✈️\"")

for d, (spec, label) in posts.items():
    json.dump(spec, open(os.path.join(HERE, d + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(os.path.join(HERE, d + '.label'), 'w', encoding='utf-8').write(label + '\n')
    print(d, len(spec['slides']), 'slides')
