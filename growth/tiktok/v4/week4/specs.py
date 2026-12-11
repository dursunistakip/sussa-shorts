# Week 4 v4 (from 2026-12-11): sequels of the viral reference formats the owner sent on 2026-12-04.
# Copy the FORMAT, never their text or pictures. AIC CC0 portraits in assets/real/w3 (credits.json).
# usage: python specs.py -> week4/<date>.json + <date>.label ; then render.mjs + enqueue.py as in week 3
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
W3 = 'w3/'
posts = {}

# ------------------------------------------------------------------ 12-11  a man's birth month (sequel of TEST 8)
months = [
 ("January", "man_2", "Looks cold. Isn't. He just doesn't waste words on people who won't stay. Works like the world depends on him, and for his family it usually does. He'll never say it first, but he proves it every day."),
 ("February", "man_5", "The smartest guy in the room who acts like he isn't. Needs his space, then wonders why you gave it to him. Falls for minds, not faces. If he sends you a song, that's a love letter."),
 ("March", "man_1", "A soft heart hidden behind jokes. Remembers the little thing you said months ago. Gets hurt easily and never shows it. He doesn't want a perfect woman, just one who stays."),
 ("April", "man_13", "Says what he thinks, thinks about it later. Competitive about everything, even board games. Angry fast, over it faster. When he loves you, the whole world knows."),
 ("May", "man_6", "Slow to fall, impossible to lose. Good food, good music, one woman. He'll build you a home with his own hands. Just don't rush him, and never lie to him."),
 ("June", "yman_11", "Funny, curious, never quiet. Talks to everyone, opens up to almost no one. Changes his mind three times a day, but never about you. Keep up with him and he's yours."),
 ("July", "man_14", "Protects the people he loves like a guard dog. Moody, sweet, still close to his mother. Remembers your bad day and shows up with food. Wants a family more than he admits."),
 ("August", "man_8", "Walks in like he owns the place, and somehow everyone lets him. Generous with his time, money and compliments. Needs to be admired, gives back twice. Hurt his pride and the door closes."),
 ("September", "man_11", "Notices the one thing you hoped he wouldn't. Plans everything, even the surprise. A quiet critic and a loyal partner. He shows love by fixing your problems before you ask."),
 ("October", "man_9", "Charming without trying, and he knows it. Hates fights, still wins every debate. Dresses well, smells better. Falls for beauty, stays for peace."),
 ("November", "man_16", "Says little, sees everything. Loves deeply, trusts slowly. If he lets you in, you get all of him. Betray him and you get nothing. Not even a goodbye."),
 ("December", "man_12", "Can't sit still. Plans a trip at midnight, leaves at dawn. Honest to the point of rude. Make him laugh, give him his freedom, and he'll always come back."),
]
SH = "text-shadow:0 0 3px rgba(0,0,0,.9),0 2px 14px rgba(0,0,0,.7)"
def month_slide(m, img, txt):
    return {"bg": {"img": W3 + img + ".jpg", "pos": "50% 25%", "dim": .42},
            "html": f"""<div style="position:absolute;left:80px;right:80px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;text-align:center;color:#fff;font-family:TT;{SH}">
              <div style="font:600 58px/1.2 TT;margin-bottom:56px">{m}</div><div style="font:600 56px/1.32 TT">{txt}</div></div>"""}
COVER = "man_15"
posts["2026-12-11"] = ({
  "caption": "a man's birth month says everything about him 💫\nDM me SUSSA for your free reading 🔮\n\n#birthmonth #zodiac #astrology #horoscope #zodiacsigns",
  "slides": [{"bg": {"img": W3 + COVER + ".jpg", "pos": "50% 25%", "dim": .3},
              "html": f"""<div style="position:absolute;left:80px;right:80px;top:820px;text-align:center;color:#fff;font:600 64px/1.25 TT;{SH}">A man's birth month<br>says everything about him.</div>"""}]
            + [month_slide(*m) for m in months]
            + [{"bg": {"img": W3 + COVER + ".jpg", "pos": "50% 25%", "blur": 10, "dim": .55},
                "html": f"""<div style="position:absolute;left:80px;right:80px;top:640px;text-align:center;color:#fff;{SH}">
                  <div style="font:700 70px/1.2 TT">what month<br>is he? 👇</div><div style="font:500 46px/1.4 TT;margin-top:50px">tag him and see if he agrees 😏</div>
                  <div style="font:600 50px/1.35 TT;margin-top:120px">DM me SUSSA 🔮<br>for your free reading</div></div>"""}]},
  "TEST 8b · VİRAL FORMAT DEVAMI: \"a man's birth month\" (Destiny Matrix doğum ayı formatının erkek versiyonu; kadın versiyonu 12-04'te paylaşıldı). Kapak + 12 ay + yorum/CTA karesi. Görseller: AIC kamu malı erkek portreleri. Metinler bizim.\n"
  "Ses: ticari kütüphaneden yavaş, duygusal bir parça (kadın versiyonundakine benzer).\n"
  "Sabit yorum: \"ladies, does his month match? tell me in the comments 👀\"")

for key, (spec, label) in posts.items():
    json.dump(spec, open(os.path.join(HERE, key + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(os.path.join(HERE, key + ".label"), "w", encoding="utf-8").write(label + "\n")
print(len(posts), "specs")
