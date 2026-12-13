# Week 5 part B (12-15 .. 12-20), imported by specs.py. Same rules: our own words, Pixabay photos (credits.json).
SH = "text-shadow:0 0 2px #000,0 0 3px #000,0 3px 16px rgba(0,0,0,.7)"
SOFT = "text-shadow:0 2px 14px rgba(0,0,0,.55)"
CTA_LINE = "DM me SUSSA 🔮"
SIGNS = ["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo", "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"]


def build(ASSET):
    P = {}
    bgi = lambda img, pos="50% 50%", extra="": f"""<div style="position:absolute;inset:0;background:url({ASSET}{img}.jpg) {pos}/cover no-repeat;{extra}"></div>"""

    # -------------------------------------------------------------- 12-15  Scorpio + romance tropes (ref: Pathetic Pink, 123K)
    def trio(top, mid, bot, mid_size=78):
        h = f"""<div style="position:absolute;left:0;right:0;top:0;height:640px;background:url({ASSET}hands_2.jpg) 50% 55%/cover;filter:grayscale(1) contrast(1.08)"></div>
          <div style="position:absolute;left:0;right:0;top:640px;height:640px;background:url({ASSET}eye_11.jpg) 50% 45%/cover"></div>
          <div style="position:absolute;left:0;right:0;top:1280px;height:640px;background:url({ASSET}hands_4.jpg) 50% 50%/cover;filter:grayscale(1) contrast(1.08)"></div>
          <div style="position:absolute;inset:0;background:rgba(0,0,0,.18)"></div>
          <div style="position:absolute;left:0;right:0;top:420px;text-align:center;color:#fff;font:700 92px/1 TT;{SH}">{top}</div>
          <div style="position:absolute;left:70px;right:70px;top:640px;height:640px;display:flex;align-items:center;justify-content:center;text-align:center;color:#fff;font:800 {mid_size}px/1.15 TT;{SH}">{mid}</div>
          <div style="position:absolute;left:0;right:0;top:1340px;text-align:center;color:#fff;font:700 92px/1.05 TT;{SH}">{bot}</div>"""
        return {"bg": {"color": "#000"}, "html": h}
    tropes = [("Enemies to Lovers", "Leo"), ("Slow Burn", "Capricorn"), ("Love at First Sight", "Pisces"), ("Fake Dating", "Gemini"),
              ("Second Chance Romance", "Taurus"), ("He Falls First", "Cancer"), ("Forbidden Love", "Aquarius"), ("Childhood Friends to Lovers", "Virgo"),
              ("“Who Did This to You?”", "Aries"), ("Grumpy x Sunshine", "Sagittarius"), ("Love Triangle", "Libra"), ("Touch Her and Die", "Scorpio")]
    P["2026-12-15"] = ({
      "caption": "which sign combo fits the trope best? 👀 tell me which sign I should do next\nDM me SUSSA for your free reading 🔮\n\n#zodiac #scorpio #romancetropes #booktok #astrology",
      "slides": [trio("Scorpio", "as romance<br>tropes 📖", "part 1", 96)]
                + [trio("Scorpio", t, s) for t, s in tropes]
                + [trio("Scorpio", "which trope<br>are you two? 👇", f"{CTA_LINE}<div style='font:600 46px/1.4 TT;margin-top:10px'>for your free reading</div>", 84)]},
      "TEST 12 · VİRAL FORMAT: burç + romantik kitap klişesi + partner (referans Pathetic Pink 123K beğeni, 19K kayıt). Akrep her slaytta üstte sabit, ortada klişe, altta partner. 12 partner burcun hepsi bir kez. Kapak + 12 + CTA.\n"
      "Seri: yorumlarda en çok istenen burçla part 2 gelir (açıklama bunu soruyor).\n"
      "Görseller: Pixabay lisanslı (siyah-beyaz eller + renkli göz yakın planı). Metinler bizim.\n"
      "Ses: dramatik, romantik bir trend parça.\n"
      "Sabit yorum: \"which sign should be next? most liked comment wins 👇\"")

    # -------------------------------------------------------------- 12-16  rankings compilation (ref: Vanesa 1M / best to worst kisser)
    def rank(img, pos, dim, small, big, accent, items, top_lab, bot_lab, big_font="GarI"):
        rows = "".join(f"""<div style="display:flex;gap:26px;align-items:baseline"><span style="width:58px;text-align:right;font:600 36px/1 TT;color:{accent}">{i + 1}</span><span>{s}</span></div>""" for i, s in enumerate(items))
        return {"bg": {"color": "#000"}, "html": bgi(img, pos) + f"""<div style="position:absolute;inset:0;background:rgba(0,0,0,{dim})"></div>
          <div style="position:absolute;left:0;right:0;top:170px;text-align:center;color:#fff;{SOFT}">
            <div style="font:700 50px/1 TT;letter-spacing:6px">{small}</div>
            <div style="font:400 140px/1.05 {big_font};color:{accent};margin-top:14px">{big}</div></div>
          <div style="position:absolute;left:250px;top:560px;color:#fff;{SOFT}">
            <div style="font:italic 500 36px/1 TT;color:{accent};margin:0 0 26px 84px">{top_lab} ↑</div>
            <div style="font:700 58px/1.3 TT">{rows}</div>
            <div style="font:italic 500 36px/1 TT;color:{accent};margin:26px 0 0 84px">{bot_lab} ↓</div></div>"""}
    def likely(img, pos, dim, title, groups):
        cells = "".join(f"""<div style="margin-bottom:46px"><div style="font:500 40px/1.2 TT;opacity:.9">{q}</div><div style="font:800 46px/1.25 TT;margin-top:6px">{a}</div></div>""" for q, a in groups)
        return {"bg": {"color": "#000"}, "html": bgi(img, pos) + f"""<div style="position:absolute;inset:0;background:rgba(0,0,0,{dim})"></div>
          <div style="position:absolute;left:0;right:0;top:200px;text-align:center;color:#fff;font:400 112px/1 GarI;{SOFT}">Most likely to…</div>
          <div style="position:absolute;left:110px;right:110px;top:430px;column-count:2;column-gap:70px;color:#fff;{SOFT}">{cells}</div>"""}
    P["2026-12-16"] = ({
      "caption": "where did your sign land? 👀\nDM me SUSSA for your free reading 🔮\n\n#zodiac #astrology #zodiacsigns #horoscope #ranking",
      "slides": [
        rank("lips_8", "50% 40%", .55, "BEST TO WORST", "kisser", "#ff6b86",
             ["Scorpio", "Taurus", "Leo", "Pisces", "Libra", "Aries", "Cancer", "Sagittarius", "Gemini", "Capricorn", "Aquarius", "Virgo"], "best", "worst"),
        likely("smoke_2", "50% 50%", .45, "", [
            ("Fall first", "Cancer, Pisces, Libra"), ("Text you at 3am", "Gemini, Scorpio, Sagittarius"), ("Forget your birthday", "Aquarius, Sagittarius, Gemini"),
            ("Cry at a movie", "Pisces, Cancer, Taurus"), ("Plan the whole trip", "Virgo, Capricorn"), ("Start the drama", "Aries, Leo, Scorpio"),
            ("Check your ex's profile", "Scorpio, Gemini, Virgo"), ("Marry rich", "Taurus, Capricorn, Libra")]),
        rank("night_7", "50% 50%", .5, "BEST TO WORST AT", "texting back", "#ffd27a",
             ["Virgo", "Capricorn", "Cancer", "Libra", "Taurus", "Leo", "Scorpio", "Pisces", "Aries", "Gemini", "Sagittarius", "Aquarius"], "replies in 2 minutes", "left you on read in 2019"),
        rank("smoke_9", "50% 50%", .35, "MOST TO LEAST", "jealous", "#8fb6ff",
             ["Scorpio", "Taurus", "Cancer", "Leo", "Aries", "Pisces", "Virgo", "Capricorn", "Libra", "Gemini", "Sagittarius", "Aquarius"], "checks who liked your photo", "didn't notice you left"),
        {"bg": {"color": "#000"}, "html": bgi("smoke_2") + f"""<div style="position:absolute;inset:0;background:rgba(0,0,0,.5)"></div>
          <div style="position:absolute;left:80px;right:80px;top:640px;text-align:center;color:#fff;{SOFT}">
            <div style="font:400 104px/1.1 GarI">where did<br>your sign land?</div><div style="font:600 48px/1.4 TT;margin-top:40px">comment it 👇</div>
            <div style="font:700 58px/1.35 TT;margin-top:150px">{CTA_LINE}<br><span style="font:500 44px TT">for your free reading</span></div></div>"""}]},
      "TEST 13 · VİRAL FORMAT: sıralama derlemesi (referans Vanesa 1M beğeni, 187K kayıt). 4 farklı görünüm: best to worst kisser, most likely to…, texting back, jealous + CTA. Sıralamalar ve cümleler bizim (başka hesabın grafiği yok).\n"
      "Görseller: Pixabay lisanslı (dudak, duman, yağmurlu cam).\n"
      "Ses: hızlı, eğlenceli trend parça.\n"
      "Sabit yorum: \"Virgo in last place for kissing… defend yourselves 😭\"")

    # -------------------------------------------------------------- 12-17  signs at the holidays (ref: YourZodiac lists, seasonal)
    def holiday(img, pos, dim, title, lines):
        rows = "".join(f"""<div style="margin:0 0 16px"><b style="color:#ffd88a;font-weight:800">{s}:</b> {t}</div>""" for s, t in zip(SIGNS, lines))
        return {"bg": {"color": "#000"}, "html": bgi(img, pos, "filter:blur(2px);transform:scale(1.03)") + f"""<div style="position:absolute;inset:0;background:rgba(10,6,2,{dim})"></div>
          <div style="position:absolute;left:0;right:0;top:150px;text-align:center"><span style="background:#fff;color:#121212;font:800 56px/1.5 TT;padding:8px 26px;border-radius:14px;-webkit-box-decoration-break:clone">{title}</span></div>
          <div style="position:absolute;left:80px;right:70px;top:340px;color:#fff;font:600 44px/1.3 TT;{SOFT}">{rows}</div>"""}
    P["2026-12-17"] = ({
      "caption": "which one is you at the party? 🎄\nDM me SUSSA for your free reading 🔮\n\n#zodiac #astrology #christmas #newyearseve #zodiacsigns",
      "slides": [
        holiday("party_1", "50% 50%", .55, "the signs at the holiday party 🎄", [
          "first on the dance floor, last to leave", "found the snack table and stayed there", "knows everyone's gossip by 9pm", "in the kitchen helping the host",
          "best outfit, and everyone said it", "quietly fixing the playlist", "took 40 photos of the tree", "in the corner, reading everyone's energy",
          "brought 6 people nobody invited", "networking. at a party.", "deep talk with the host's cat", "crying at the ugly sweater contest"]),
        holiday("party_0", "50% 50%", .6, "the signs opening presents 🎁", [
          "ripped it open in 2 seconds", "guessed it by the weight", "“wait what is it” ×5", "keeps the wrapping paper",
          "needs everyone to watch", "noticed the price tag you missed", "loves it. (doesn't.)", "knows exactly how much effort you put in",
          "already planning to return it for a trip", "“you really didn't have to” (you did)", "opens yours last, on purpose", "cries over the card"]),
        holiday("nye_2", "50% 40%", .5, "the signs at 11:59pm on NYE ✨", [
          "already kissed someone at 11:58", "one more plate before midnight", "filming the countdown for 4 apps", "texting their mom “happy new year”",
          "on the table, counting down the loudest", "checking the clock is actually right", "looking for someone to kiss", "thinking about one person. not here.",
          "wrong time zone, celebrated early", "writing 2027 goals in the notes app", "outside, looking at the stars", "emotional about the whole year"]),
        holiday("nye_6", "50% 50%", .55, "the signs' new year's resolution 🥂", [
          "be patient (until january 3)", "spend less (buys a candle)", "finish one thing (starts five)", "stop texting the ex",
          "be humble (impossible)", "relax (makes a plan to relax)", "make decisions (can't pick one)", "let it go (won't)",
          "save money for travel", "work less (lies)", "reply to messages", "sleep before 3am"]),
        {"bg": {"color": "#000"}, "html": bgi("party_1", "50% 50%", "filter:blur(6px);transform:scale(1.06)") + f"""<div style="position:absolute;inset:0;background:rgba(10,6,2,.55)"></div>
          <div style="position:absolute;left:80px;right:80px;top:660px;text-align:center;color:#fff;{SOFT}">
            <div style="font:800 76px/1.2 TT">which one is you? 👇</div><div style="font:600 48px/1.4 TT;margin-top:30px">tag your party friend 🎄</div>
            <div style="font:700 58px/1.35 TT;margin-top:150px">{CTA_LINE}<br><span style="font:500 44px TT">for your free reading</span></div></div>"""}]},
      "TEST 14 · SEZON FORMATI: 12 burç mizah listeleri, tatil temalı (referans YourZodiac 85K + derlemeler). Parti, hediye açma, 23:59 yılbaşı, yılbaşı kararları + CTA. Hepsi bizim cümleler.\n"
      "Görseller: Pixabay lisanslı parti ve yılbaşı fotoğrafları.\n"
      "Ses: neşeli yılbaşı trend parçası.\n"
      "Sabit yorum: \"I'm the Scorpio in the corner and I'm not sorry 😌 which one are you?\"")

    # -------------------------------------------------------------- 12-18  three groups, poetic (ref: "prettiest smiles hide the darkest secrets")
    def groups(img, pos, trios):
        g = "".join(f"""<div style="margin-bottom:110px"><div style="font:800 50px/1.25 TT;letter-spacing:1px">{h}</div>
                       <div style="font:500 58px/1.3 Gar;color:#c9d8ff;margin-top:22px">{'  ·  '.join(s)}</div></div>""" for h, s in trios)
        return {"bg": {"color": "#000"}, "html": bgi(img, pos) + f"""<div style="position:absolute;inset:0;background:rgba(3,8,25,.55)"></div>
          <div style="position:absolute;left:80px;right:80px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;text-align:center;color:#fff;{SOFT}">{g}</div>"""}
    P["2026-12-18"] = ({
      "caption": "which one hit too close? 🥲\nDM me SUSSA for your free reading 🔮\n\n#zodiac #astrology #zodiacsigns #horoscope #deepthoughts",
      "slides": [
        groups("smoke_9", "50% 50%", [("THE QUIETEST ONES<br>NOTICE THE MOST", ["Virgo", "Scorpio", "Capricorn", "Pisces"]),
                                     ("THE LOUDEST LAUGHS HIDE<br>THE HEAVIEST HEARTS", ["Aries", "Gemini", "Leo", "Sagittarius"]),
                                     ("THE SOFTEST HEARTS BUILT<br>THE HARDEST WALLS", ["Taurus", "Cancer", "Libra", "Aquarius"])]),
        groups("smoke_11", "60% 50%", [("THEY FORGIVE,<br>BUT NEVER FORGET", ["Scorpio", "Taurus", "Cancer", "Leo"]),
                                      ("THEY LOVE THE HARDEST<br>AND SAY IT THE LEAST", ["Virgo", "Aquarius", "Capricorn", "Aries"]),
                                      ("THEY GIVE EVERYTHING<br>AND ASK FOR NOTHING", ["Pisces", "Libra", "Gemini", "Sagittarius"])]),
        groups("smoke_3", "50% 50%", [("THE STRONGEST ONES<br>CRY ALONE", ["Leo", "Capricorn", "Scorpio", "Aries"]),
                                     ("THE KINDEST SOULS<br>GET HURT THE MOST", ["Pisces", "Cancer", "Libra", "Taurus"]),
                                     ("THE FREEST SPIRITS<br>GET ATTACHED THE DEEPEST", ["Sagittarius", "Aquarius", "Gemini", "Virgo"])]),
        {"bg": {"color": "#000"}, "html": bgi("smoke_0") + f"""<div style="position:absolute;inset:0;background:rgba(3,8,25,.55)"></div>
          <div style="position:absolute;left:80px;right:80px;top:680px;text-align:center;color:#fff;{SOFT}">
            <div style="font:800 70px/1.25 TT">which line<br>is you? 👇</div>
            <div style="font:700 58px/1.35 TT;margin-top:170px">{CTA_LINE}<br><span style="font:500 44px TT">for your free reading</span></div></div>"""}]},
      "TEST 15 · VİRAL FORMAT: 3'lü gruplar, duygusal/şiirsel ton (referans Vanesa derlemesindeki \"prettiest smiles hide the darkest secrets\" slaytı). Her slayt 12 burcu 3 gruba bölüyor, herkes her slaytta kendini buluyor. 3 slayt + CTA. Cümleler bizim.\n"
      "Görseller: Pixabay lisanslı koyu mavi duman.\n"
      "Ses: yavaş, hüzünlü trend parça.\n"
      "Sabit yorum: \"the second one on slide 2 is way too accurate… which one is yours?\"")

    # -------------------------------------------------------------- 12-19  "the signs when…" meme lists, each slide a different look (ref: YourZodiac)
    def white_list(title, lines):
        rows = "".join(f"""<div style="display:flex;gap:34px;margin-bottom:22px"><div style="width:330px;text-align:right;font:800 50px/1.15 TT;font-stretch:75%;letter-spacing:1px">{s.upper()}</div><div style="flex:1;font:500 44px/1.2 TT;font-stretch:85%">{t}</div></div>""" for s, t in zip(SIGNS, lines))
        return {"bg": {"color": "#fbfaf7"}, "html": f"""<div style="position:absolute;left:60px;right:60px;top:170px;color:#111">
          <div style="text-align:center;font:900 92px/1 TT;font-stretch:75%;margin-bottom:70px">{title}</div>{rows}</div>"""}
    def yellow_list(title, lines):
        rows = "".join(f"""<div style="display:flex;gap:30px;margin-bottom:20px"><div style="width:300px;font:700 46px/1.2 TT">{s}:</div><div style="flex:1;font:500 44px/1.2 TT">{t}</div></div>""" for s, t in zip(SIGNS, lines))
        return {"bg": {"color": "#f6d21c"}, "html": f"""<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 30%,rgba(255,255,255,.25),rgba(0,0,0,0) 60%)"></div>
          <div style="position:absolute;left:80px;right:70px;top:190px;color:#1a1608">
          <div style="text-align:center;font:900 84px/1.05 TT;font-stretch:80%;margin-bottom:70px">{title}</div>{rows}</div>"""}
    def night_list(img, title, lines, color):
        rows = "".join(f"<div>{s}: {t}</div>" for s, t in zip(SIGNS, lines))
        return {"bg": {"color": "#000"}, "html": bgi(img) + f"""<div style="position:absolute;inset:0;background:rgba(5,10,30,.6)"></div>
          <div style="position:absolute;left:90px;right:70px;top:210px;color:{color};{SOFT}">
          <div style="font:500 100px/1.05 Gar;margin-bottom:60px">{title}</div><div style="font:500 64px/1.28 Gar">{rows}</div></div>"""}
    P["2026-12-19"] = ({
      "caption": "tell me yours isn't accurate 😭\nDM me SUSSA for your free reading 🔮\n\n#zodiac #zodiacsigns #astrology #horoscope #relatable",
      "slides": [
        white_list("THE SIGNS WHEN THEY'RE BORED", [
          "starts an argument for fun", "naps. again.", "texts 14 people at once", "rewatches the same show", "takes 200 selfies", "reorganizes the whole room",
          "fills a cart, buys nothing", "deep dives someone's profile from 2016", "books a flight", "isn't bored. working.", "falls into a wikipedia hole", "daydreams a whole movie"]),
        yellow_list("WHEN SOMEONE IS RUDE TO THEIR FRIEND", [
          "already standing up", "stares until they apologize", "roasts them until they leave", "hugs the friend, glares at the person", "“excuse me??”",
          "lists every mistake that person made", "“let's all calm down” (furious)", "says nothing. remembers forever.", "laughs in their face",
          "ends them, professionally", "posts about it, no names", "cries for the friend"]),
        night_list("night_0", "Where to find<br>the signs at 3am", [
          "the gym", "the fridge", "your DMs", "their ex's profile", "the after party", "still cleaning", "a mirror", "your mind",
          "the airport", "the office", "the roof, stargazing", "a dream"], "#ffe27a"),
        night_list("smoke_11", "The signs as<br>December things ❄️", [
          "fireworks", "hot chocolate", "the NYE group chat", "family dinner", "the christmas lights", "a perfectly wrapped gift",
          "mistletoe", "a midnight kiss", "a snowy road trip", "the year-end review", "the first snow", "a christmas movie"], "#dfe8ff"),
        {"bg": {"color": "#fbfaf7"}, "html": f"""<div style="position:absolute;left:80px;right:80px;top:660px;text-align:center;color:#111">
            <div style="font:900 96px/1.05 TT;font-stretch:75%">WHICH ONE<br>IS TOO ACCURATE?</div><div style="font:600 48px/1.4 TT;margin-top:30px">comment your sign 👇</div>
            <div style="font:700 58px/1.35 TT;margin-top:150px">{CTA_LINE}<br><span style="font:500 44px TT">for your free reading</span></div></div>"""}]},
      "TEST 16 · VİRAL FORMAT: \"the signs when…\" klasik mizah listeleri derlemesi (referans YourZodiac 85K beğeni). Her slayt farklı görünüm: beyaz dar font, sarı, gece fotoğrafı + serif, aralık temalı. Cümleler bizim.\n"
      "Görseller: Pixabay lisanslı (yağmurlu gece sokağı, mavi duman) + düz renk zeminler.\n"
      "Ses: komik/hızlı trend parça.\n"
      "Sabit yorum: \"Capricorn 'isn't bored. working.' is the most accurate thing I've ever written\"")

    # -------------------------------------------------------------- 12-20  Capricorn girls (ref: horoscopeboss "Leo girls", 600K) — eve of Capricorn season
    def aura(img, pos, size, top, left, bright=True):
        ring = "rgba(255,246,226,.85)" if bright else "rgba(20,14,8,.85)"
        return f"""<div style="position:absolute;left:{left}px;top:{top}px;width:{size}px;height:{size}px;border-radius:50%;
          background:radial-gradient(circle,{ring} 0%,rgba(0,0,0,0) 70%)"></div>
          <div style="position:absolute;left:{left + size * .17}px;top:{top + size * .17}px;width:{size * .66}px;height:{size * .66}px;border-radius:50%;
          background:url({ASSET}{img}.jpg) {pos}/cover;-webkit-mask-image:radial-gradient(circle,#000 52%,transparent 71%)"></div>"""
    STONE = "background:linear-gradient(170deg,#c2ae92 0%,#a08a6d 45%,#6c5a46 100%)"
    def trait(x, y, t, align="center"):
        return f"""<div style="position:absolute;left:{x}px;top:{y}px;width:330px;text-align:{align};color:#1f1810;font:400 46px/1.2 Gar">{t}</div>"""
    def photo_list(img, pos, title, lines):
        rows = "".join(f"<div style='margin-bottom:26px'>{t}</div>" for t in lines)
        return {"bg": {"color": "#000"}, "html": bgi(img, pos, "filter:grayscale(.35)") + f"""<div style="position:absolute;inset:0;background:linear-gradient(rgba(0,0,0,.15),rgba(0,0,0,.72) 55%)"></div>
          <div style="position:absolute;left:90px;right:90px;bottom:220px;color:#fff;{SOFT}">
          <div style="font:400 90px/1.05 GarI;margin-bottom:56px">{title}</div><div style="font:500 52px/1.25 Gar">{rows}</div></div>"""}
    cover = "".join(f"""<div style="position:absolute;left:{x}px;top:{y}px;width:540px;height:960px;background:url({ASSET}{img}.jpg) {pos}/cover"></div>"""
                    for img, pos, x, y in [("cwoman_11", "50% 30%", 0, 0), ("peak_2", "50% 50%", 540, 0), ("goat_5", "62% 50%", 0, 960), ("lux_4", "50% 50%", 540, 960)])
    P["2026-12-20"] = ({
      "caption": "Capricorn season starts tomorrow 🐐 tag one\nDM me SUSSA for your free reading 🔮\n\n#capricorn #capricornseason #zodiac #astrology #horoscope",
      "slides": [
        {"bg": {"color": "#000"}, "html": cover + f"""<div style="position:absolute;inset:0;background:rgba(0,0,0,.18)"></div>
          <div style="position:absolute;left:0;right:0;top:880px;text-align:center;color:#fff;font:400 150px/1 Gar;{SH}">Capricorn girls</div>
          <div style="position:absolute;left:0;right:0;top:1060px;text-align:center;color:#fff;font:400 46px/1 GarI;{SH}">December 22 – January 19</div>"""},
        {"bg": {"color": "#000"}, "html": f"""<div style="position:absolute;inset:0;{STONE}"></div>
          <div style="position:absolute;left:0;right:0;top:170px;text-align:center;color:#17110a;font:500 170px/1 Gar">Capricorn</div>
          {aura("fog_2", "50% 60%", 760, 560, 160)}
          {trait(375, 470, "an old soul")}{trait(40, 640, "dry humour")}{trait(710, 640, "a 5-year plan")}
          {trait(20, 1010, "loyal for life")}{trait(730, 1010, "never late")}
          {trait(40, 1380, "soft with the<br>right person")}{trait(710, 1380, "secretly<br>sensitive")}{trait(375, 1600, "“I'm fine.”")}"""},
        {"bg": {"color": "#000"}, "html": f"""<div style="position:absolute;inset:0;{STONE}"></div>
          <div style="position:absolute;left:0;right:0;top:170px;text-align:center;color:#17110a;font:400 120px/1 GarI">Two sides of Capricorn</div>
          {aura("peak_9", "50% 50%", 540, 420, 0)}{aura("peak_8", "50% 50%", 540, 420, 540, False)}
          <div style="position:absolute;left:70px;top:1040px;width:440px;color:#2a1f13;font:500 48px/1.25 Gar">
            <div style="margin-bottom:34px">ambitious and steady</div><div style="margin-bottom:34px">protects her people</div><div style="margin-bottom:34px">funny once she trusts you</div><div>keeps every promise</div></div>
          <div style="position:absolute;left:600px;top:1040px;width:430px;color:#17110a;font:700 48px/1.25 Gar">
            <div style="margin-bottom:34px">cold when hurt</div><div style="margin-bottom:34px">workaholic</div><div style="margin-bottom:34px">never asks for help</div><div>holds a quiet grudge</div></div>"""},
        photo_list("cwoman_1", "50% 30%", "A Capricorn girl will never…", ["beg for attention", "forget who showed up for her", "cry in front of you first", "give you the same chance twice", "settle for less than she built"]),
        photo_list("cwoman_10", "50% 30%", "How to win<br>a Capricorn girl", ["show up on time", "have a plan", "mean what you say", "respect her goals", "make her laugh. she needs it more than she admits."]),
        photo_list("cwoman_0", "50% 40%", "Her love language", ["acts of service.", "she won't say “I love you” first.", "she'll remember what you need", "and handle it before you ask."]),
        {"bg": {"color": "#000"}, "html": bgi("peak_2", "50% 50%", "filter:blur(5px);transform:scale(1.05)") + f"""<div style="position:absolute;inset:0;background:rgba(0,0,0,.45)"></div>
          <div style="position:absolute;left:80px;right:80px;top:640px;text-align:center;color:#fff;{SOFT}">
            <div style="font:400 100px/1.1 GarI">tag a Capricorn girl 🐐</div><div style="font:500 48px/1.4 Gar;margin-top:40px">Capricorn season starts December 21</div>
            <div style="font:700 58px/1.35 TT;margin-top:150px">{CTA_LINE}<br><span style="font:500 44px TT">for your free reading</span></div></div>"""}]},
      "TEST 17 · VİRAL FORMAT: \"[burç] girls\" (referans horoscopeboss \"Leo girls\" 600K beğeni, 137K kayıt). Oğlak sezonu 21 Aralık'ta başlıyor, bu yüzden bir gün önce. Kapak moodboard (4 foto) → taş tonunda aura + özellikler → two sides → will never → how to win → love language → CTA.\n"
      "Görseller: Pixabay lisanslı (kış şehir kadın portreleri, dağ keçisi, Matterhorn, deri defter). Metinler bizim.\n"
      "Ses: kendinden emin, yavaş tempolu trend parça.\n"
      "Sabit yorum: \"Capricorn girls, which slide is the most you? 🐐\"")
    return P
