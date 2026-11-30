# Week 2 (2026-12-01 .. 12-07): 14 hand-written posts, rendered locally with v3, no paid API.
# Real sky (app ephemeris, growth/sky-loader.mjs): venus enters scorpio 2026-12-04 ~09:00 utc and stays until 2027-01-07;
# mercury enters sagittarius 12-06; new moon in sagittarius 12-09 ~01:00 utc. Series continues at part 5 (the emperor).
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
MOON = ["moon/NHQ202110190008.jpg", "moon/MAF_20210525_NOLAMoonrise1.jpg", "moon/MAF_20210822_MoonOverNOLA.jpg",
        "moon/NHQ202501130002.jpg", "moon/NHQ202110190011.jpg"]
SC = 7  # scorpio
HOUSE = ['1st', '2nd', '3rd', '4th', '5th', '6th', '7th', '8th', '9th', '10th', '11th', '12th']
venus_signs = [  # indexed by sun sign (aries..pisces)
    ("intimacy & shared money", "closeness gets deeper and more honest. a good month to talk about the thing you both avoid."),
    ("partners", "relationships take center stage. someone wants more commitment, or you finally ask for it."),
    ("daily life & health", "love shows up in small routines: coffee made for you, a walk together. take care of your body too."),
    ("romance & fun", "your flirty month. say yes to the date, the party, the creative thing you love."),
    ("home & family", "you want your nest cozy. host people, fix up your space, make peace with family if you can."),
    ("messages & conversations", "sweet words come easy. the message you're nervous to send lands better than you think."),
    ("money & self-worth", "you know your value now. treat yourself once, then put some money aside. both count."),
    ("you", "venus in your sign until january 7: you're magnetic. new haircut, new look, new confidence."),
    ("rest & secrets", "feelings run quiet and deep. a secret crush or a private healing month. journal it."),
    ("friends & community", "your circle feels warm. a friend could become more, or a group event brings someone new."),
    ("career & reputation", "people like working with you right now. charm opens doors at work. ask for the thing."),
    ("travel & big ideas", "you want something new: a trip, a class, someone from far away. let curiosity lead."),
]

posts = {
 "2026-12-01_1": ({
  "format": "pick", "tex": "quatrefoil", "seed": 101, "light": [180, 250],
  "hook": "december starts today.<br>pick a pile: what this month wants you to stop doing",
  "piles": [
   {"title": "saying yes when you mean no", "cards": [57, 31, 14],
    "text": "you keep agreeing to things that drain you. this month, one honest no gives you back a whole weekend."},
   {"title": "waiting for the perfect moment", "cards": [23, 22, 7],
    "text": "the plan is ready, you're just scared. start it badly in december instead of perfectly in march."},
   {"title": "replaying the old story", "cards": [41, 58, 17],
    "text": "you keep going back to how it used to be. that chapter is done. december has a better one waiting."}
  ],
  "outro": "which pile<br>was yours?",
  "cta": "comment 1, 2 or 3<br>and what you're done with ❄️",
  "caption": "pick a pile: what december wants you to stop doing ❄️ #tarot #pickapile #tarotreading #december #tarottok"
 }, "Aralık başı: deste seç, bu ay neyi bırakmalısın"),

 "2026-12-01_2": ({
  "format": "series", "card": 4, "part": 5, "seed": 25, "tex": "rosewood",
  "lead": "part 5. the card people misread the most.",
  "revNote": "reversed, it can mean control turning into stubbornness, or a boss who rules by fear.",
  "next": "the hierophant: tradition, teachers and the rules you were raised with. follow so you don't miss it.",
  "yn": ["upright: yes, with a plan", "reversed: not like this"],
  "caption": "the emperor tarot card meaning: upright, reversed, love and yes or no 👑 part 5 of 78 #tarot #theemperor #tarotmeaning #learntarot #tarotcards"
 }, "78 kart serisi, bölüm 5: İmparator"),

 "2026-12-02_1": ({
  "format": "rank", "tex": "cherry", "seed": 112, "cards": [38, 60],
  "hook": "zodiac signs ranked by how they act in the group chat",
  "sub": "#1 is the reason it has 999+ messages",
  "items": [
   {"sign": 9, "text": "reads everything. replies once a week with 'lol'."},
   {"sign": 7, "text": "never types. screenshots everything."},
   {"sign": 3, "text": "remembers everyone's birthday. sends the cake emoji first."},
   {"sign": 1, "text": "only shows up when someone mentions food."},
   {"sign": 5, "text": "fixes the plan nobody could organize. then gets ignored."},
   {"sign": 11, "text": "sends one song with no context. it's a cry for help."},
   {"sign": 6, "text": "keeps the peace when two people start fighting."},
   {"sign": 10, "text": "changes the group name at 3am."},
   {"sign": 0, "text": "starts the fight. leaves the chat. comes back in an hour."},
   {"sign": 8, "text": "sends 14 memes in a row while everyone is asleep."},
   {"sign": 4, "text": "voice notes. 6 minutes each. you will listen."},
   {"sign": 2, "text": "the group chat IS gemini. 40% of all messages."}
  ],
  "outro": "where did<br>yours land?",
  "cta": "comment your sign 👇<br>and tag your group chat",
  "caption": "zodiac signs ranked by how they act in the group chat 📱 tag yours #zodiacsigns #astrology #zodiac #astrologymemes #groupchat"
 }, "Burç sıralaması: grup sohbetinde nasıllar"),

 "2026-12-02_2": ({
  "format": "pick", "single": True, "tex": "wood", "seed": 121, "light": [880, 260],
  "hook": "pick a card.<br>the message you'll get this week",
  "sub": "don't overthink it",
  "piles": [
   {"title": "an apology you stopped waiting for", "cards": [20],
    "text": "judgement: someone finally owns what they did. you don't have to reply right away. take your time."},
   {"title": "good news about money or work", "cards": [64],
    "text": "the ace of pentacles is a new start with real value. an offer, a payment or a yes you were waiting on."},
   {"title": "someone who misses you", "cards": [46],
    "text": "the page of cups sends a soft message. a 'thinking of you', a song, an old photo. it's sincere."}
  ],
  "outro": "which card<br>did you get?",
  "cta": "comment 1, 2 or 3<br>and come back when it happens",
  "caption": "pick a card: the message you'll get this week 💌 #tarot #pickacard #tarotreading #tarottok #messagefromtheuniverse"
 }, '"Kart seç": bu hafta gelecek mesaj'),

 "2026-12-03_1": ({
  "format": "pick", "tex": "jacquard", "seed": 131, "light": [880, 240],
  "hook": "pick a pile.<br>what they think when your name pops up",
  "piles": [
   {"title": "they smile before they open it", "cards": [37, 19, 47],
    "text": "your name is the good part of their day. they reread your messages more than you'd guess."},
   {"title": "they wish they'd handled it better", "cards": [40, 12, 36],
    "text": "there's regret there. they want to fix it but don't know how to start. pride is in the way, not lack of feeling."},
   {"title": "they're scared of how much they care", "cards": [51, 18, 48],
    "text": "they act cool on purpose. you get to them, and that makes them careful. give it time or ask them straight."}
  ],
  "outro": "which pile<br>was yours?",
  "cta": "comment 1, 2 or 3<br>(their initial if you're brave)",
  "caption": "pick a pile: what they think when your name pops up 📲 #tarot #pickapile #lovereading #tarotreading #tarottok"
 }, '"Deste seç": adın ekranda çıkınca ne düşünüyor'),

 "2026-12-03_2": ({
  "format": "series", "card": 5, "part": 6, "seed": 26, "tex": "jacquard",
  "lead": "part 6. the teacher card: rules, rituals and where you belong.",
  "revNote": "reversed, it often means breaking away from a rule that never fit you.",
  "next": "the lovers: and no, it's not only about romance. follow so you don't miss it.",
  "yn": ["upright: yes, the usual way", "reversed: do it your own way"],
  "caption": "the hierophant tarot card meaning: upright, reversed, love and yes or no 🗝️ part 6 of 78 #tarot #thehierophant #tarotmeaning #learntarot #tarotcards"
 }, "78 kart serisi, bölüm 6: Aziz"),

 "2026-12-04_1": ({
  "format": "sky", "kicker": "friday · dec 4 · venus enters scorpio", "hookTop": 940,
  "hook": "venus moves into scorpio today. here's what it does to your love life",
  "wheelNote": "real position: venus enters scorpio on dec 4 and stays until jan 7, so this covers the whole holiday season",
  "photos": [{"photo": "moon/venus_PIA23791.jpg", "contain": True, "cw": 760, "cy": 470}] +
            [{"photo": MOON[i % 4], "dim": 0.45} for i in range(4)] + [{"photo": MOON[4], "dim": 0.5, "blur": 3}],
  "signs": [{"sign": s, "house": f"your {HOUSE[(SC - s) % 12]} house · {t}", "text": x} for s, (t, x) in enumerate(venus_signs)],
  "outro": "save this<br>for the holidays 💋",
  "cta": "this is for your sun sign. read your rising too: it often fits even better.<br>comment your sun + rising 👇",
  "caption": "venus enters scorpio today: what it means for your love life 💋 #astrology #venusinscorpio #horoscope #zodiacsigns #astrologytiktok"
 }, "Venüs bugün Akrep'e geçiyor (4 Ara, 7 Ocak'a kadar): bugün paylaş"),

 "2026-12-04_2": ({
  "format": "rank", "tex": "rosewood", "seed": 142, "cards": [15, 52],
  "hook": "zodiac signs ranked by how jealous they get",
  "sub": "venus in scorpio edition. #1 knows your ex's dog's name",
  "items": [
   {"sign": 10, "text": "jealous? they forgot you were dating."},
   {"sign": 8, "text": "'do whatever you want'. means it. mostly."},
   {"sign": 2, "text": "jealous for 5 minutes, then distracted by a meme."},
   {"sign": 6, "text": "pretends to be fine. asks one very specific question."},
   {"sign": 11, "text": "says nothing. writes a sad poem about it."},
   {"sign": 5, "text": "made a spreadsheet of who liked your post."},
   {"sign": 1, "text": "quiet. very quiet. holds your hand a bit tighter."},
   {"sign": 9, "text": "acts unbothered, quietly becomes more successful."},
   {"sign": 0, "text": "says it out loud, in front of everyone."},
   {"sign": 3, "text": "cries, then makes you dinner, then brings it up again."},
   {"sign": 4, "text": "needs to be the most interesting person in every room you're in."},
   {"sign": 7, "text": "already checked. already knows. already planned the comeback."}
  ],
  "outro": "where did<br>yours land?",
  "cta": "comment your sign 👇<br>(your venus sign matters even more)",
  "caption": "zodiac signs ranked by how jealous they get 👀 venus in scorpio edition #zodiacsigns #astrology #venusinscorpio #astrologymemes #zodiac"
 }, "Burç sıralaması: ne kadar kıskançlar (Venüs Akrep'te)"),

 "2026-12-05_1": ({
  "format": "pick", "single": True, "tex": "fleece", "seed": 151, "light": [200, 280],
  "hook": "pick a card.<br>your weekend in one card",
  "sub": "the first one you looked at",
  "piles": [
   {"title": "a cozy reset", "cards": [53],
    "text": "the four of swords says rest is the plan. sleep in, blanket, a movie. you'll feel brand new by monday."},
   {"title": "a fun surprise", "cards": [38],
    "text": "three of cups: friends, laughing, a night you'll talk about later. say yes to the last-minute plan."},
   {"title": "a heart-to-heart", "cards": [37],
    "text": "two of cups: a real conversation with someone who matters. it brings you closer than you expected."}
  ],
  "outro": "which card<br>did you pick?",
  "cta": "comment 1, 2 or 3<br>and tell me monday if it was right",
  "caption": "pick a card: your weekend in one card ✨ #tarot #pickacard #tarotreading #weekendvibes #tarottok"
 }, '"Kart seç": hafta sonun tek kartta'),

 "2026-12-05_2": ({
  "format": "series", "card": 6, "part": 7, "seed": 27, "tex": "wood",
  "lead": "part 7. it's a love card, but it's really about a choice.",
  "revNote": "reversed, it can mean a mismatch in values, or choosing with your head when your heart said no.",
  "next": "the chariot: willpower and winning the hard way. follow so you don't miss it.",
  "yn": ["upright: yes", "reversed: not until you're honest"],
  "caption": "the lovers tarot card meaning: upright, reversed, love and yes or no 💞 part 7 of 78 #tarot #thelovers #tarotmeaning #learntarot #tarotcards"
 }, "78 kart serisi, bölüm 7: Âşıklar"),

 "2026-12-06_1": ({
  "format": "pick", "tex": "cherry", "seed": 161, "light": [880, 250],
  "hook": "pick a pile.<br>who's thinking about you right now",
  "piles": [
   {"title": "someone you helped once", "cards": [69, 45, 3],
    "text": "you were there for them when it mattered. they still remember, and they're grateful. expect a kind message."},
   {"title": "someone who almost said it", "cards": [47, 6, 56],
    "text": "they had the words ready and backed out. they're still thinking about what would have happened."},
   {"title": "someone who admires you from a distance", "cards": [34, 72, 32],
    "text": "they watch how you handle things and quietly look up to you. you're someone's 'goals' and don't know it."}
  ],
  "outro": "which pile<br>was yours?",
  "cta": "comment 1, 2 or 3<br>and who came to mind",
  "caption": "pick a pile: who's thinking about you right now 💭 #tarot #pickapile #tarotreading #lovereading #tarottok"
 }, '"Deste seç": şu an seni kim düşünüyor'),

 "2026-12-06_2": ({
  "format": "rank", "tex": "jacquard", "seed": 172, "cards": [45, 31],
  "hook": "zodiac signs ranked by how they survive the holidays with family",
  "sub": "#1 hides in the kitchen",
  "items": [
   {"sign": 8, "text": "books a trip abroad 'for work'."},
   {"sign": 10, "text": "argues with an uncle about the future of humanity."},
   {"sign": 0, "text": "wins the board game. ruins the board game."},
   {"sign": 2, "text": "tells everyone's secrets by dessert."},
   {"sign": 4, "text": "wants a speech. gives a speech."},
   {"sign": 7, "text": "silently judges the seating plan."},
   {"sign": 9, "text": "answers every 'so how's work' with a 20-minute report."},
   {"sign": 6, "text": "keeps everyone from fighting. exhausted by 6pm."},
   {"sign": 11, "text": "cries at the old photo albums. twice."},
   {"sign": 5, "text": "redoes the table setting because it's 'off'."},
   {"sign": 1, "text": "came for the food. stays for the food."},
   {"sign": 3, "text": "cooked for 3 days. hides in the kitchen to avoid questions."}
  ],
  "outro": "where did<br>yours land?",
  "cta": "comment your sign 👇<br>and send this to your family",
  "caption": "zodiac signs ranked by how they survive the holidays with family 🎄 #zodiacsigns #astrology #zodiac #astrologymemes #holidays"
 }, "Burç sıralaması: aile ile tatilde nasıl hayatta kalırlar"),

 "2026-12-07_1": ({
  "format": "pick", "tex": "floor", "seed": 181, "light": [180, 260],
  "hook": "new moon in sagittarius on wednesday.<br>pick a pile: what to start this week",
  "piles": [
   {"title": "a plan to get away", "cards": [23, 29, 61],
    "text": "the trip, the move, the change of scenery. the sagittarius new moon loves a fresh start away from routine. book it or start saving."},
   {"title": "learning the thing you keep putting off", "cards": [74, 66, 71],
    "text": "a course, a language, a skill. start with 10 minutes a day. by spring you'll be proud of yourself."},
   {"title": "saying what you really believe", "cards": [27, 11, 50],
    "text": "stop softening your opinions to keep everyone comfortable. the people who matter will respect it."}
  ],
  "outro": "which pile<br>was yours?",
  "cta": "comment 1, 2 or 3<br>and set your intention 🌑",
  "caption": "new moon in sagittarius this week 🌑 pick a pile: what to start #newmoon #pickapile #tarot #newmoonintentions #tarottok"
 }, "Yeniay Yay'da (9 Ara): deste seç, bu hafta neye başlamalı"),

 "2026-12-07_2": ({
  "format": "series", "card": 7, "part": 8, "seed": 28, "tex": "rosewood",
  "lead": "part 8. the card for when you win by not giving up.",
  "revNote": "reversed, it can mean pushing so hard you lose direction, or feeling stuck between two goals.",
  "next": "strength: and it's not the kind of strength you think. follow so you don't miss it.",
  "yn": ["upright: yes, if you push", "reversed: not yet, pick a direction"],
  "caption": "the chariot tarot card meaning: upright, reversed, love and yes or no 🏆 part 8 of 78 #tarot #thechariot #tarotmeaning #learntarot #tarotcards"
 }, "78 kart serisi, bölüm 8: Savaş Arabası"),
}

for key, (spec, label) in posts.items():
    json.dump(spec, open(os.path.join(HERE, key + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(os.path.join(HERE, key + ".label"), "w", encoding="utf-8").write(label + "\n")
print(len(posts), "specs")
