#!/usr/bin/env python3
"""build-guest-guide-mogshade.py — Guest Field Guide No. 04: Portugal, according to Mogshade. 19 December 2026.
SOURCE: Nicola Mulinaris's intake answers (research/guest-portugal-mogshade/answers.txt, from the Dec 15 email). His words
are kept word for word (his British spelling too), trimmed with ellipses; "genuinely" and two "worth" lines cut (house
banned words). The Tróia third-hole claim is trimmed out of his quote because no source has Jones saying it (we add what
sources do say). Facts checked 19 Dec 2026 (research/guest-portugal-mogshade/facts.md).
Photos: Nic's Drive folder. Skipped: Adobe generative-edit files, head-cropped and women-centred frames, and two shots
already on the site (My set, Monsaraz). Products: mogshadegolf.com, EUR with approximate USD at 1.08, 19 Dec 2026.
HELD: builds to held-guest-mogshade/ until Lenny and Nic approve. --live writes drops/.
Reuses the CSS and helpers of build-guest-guide-hinotori.py / sounder.py. No FAQ.
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
_src = (ROOT / "build-guest-guide-sounder.py").read_text(encoding="utf-8")
exec(_src.split("# ---------- WHERE WE PLAY ----------")[0].split('"""', 2)[2])
_hin = (ROOT / "build-guest-guide-hinotori.py").read_text(encoding="utf-8")
exec(_hin[_hin.index("CSS = CSS.replace("):_hin.index("# ---------- WHERE I PLAY ----------")])  # CSS + course()

CSS = CSS.replace("</style>", ".products-grid .product-desc{font-size:14px;text-rendering:geometricPrecision}.products-grid .product-name{text-rendering:geometricPrecision}div.gg-course.nophoto{grid-template-columns:minmax(0,1fr)!important}div.gg-course.nophoto>div:first-child{max-width:820px}.gg-rimgs[data-n=\"1\"] img{aspect-ratio:2/1!important}.gg-sub{margin:56px auto 0;max-width:1240px}.gg-sub:first-child{margin-top:28px}.gg-subh{display:flex;align-items:baseline;gap:16px;background:#2D4A2B;color:#F4F1EA;padding:16px 22px;margin-bottom:6px}.gg-subh .n{font-family:var(--serif);font-size:34px;line-height:1;opacity:.6}.gg-subh .k{font-family:var(--serif);font-size:clamp(28px,3vw,38px);font-weight:600;line-height:1}.gg-subh .s{font-family:var(--mono);font-size:11px;letter-spacing:.14em;text-transform:uppercase;opacity:.75;margin-left:auto}@media(max-width:600px){.gg-subh .s{display:none}}.products-grid[data-n=\"4\"]{max-width:820px;margin-left:auto;margin-right:auto}@media(min-width:821px){.products-grid[data-n=\"4\"]>.product-card{flex-basis:calc((100% - 24px)/2)}}</style>")
SLUG = "guest-field-guide-portugal-mogshade"
URL = f"https://thegrassyissue.com/drops/{SLUG}"
IMG = "/images/guest-portugal-mogshade"
TITLE = "Portugal, According to Mogshade: Pines, Dunes and Wool"
DESC = ("Guest Field Guide No. 04. Nicola Mulinaris of Mogshade on Portugal beyond the resorts: Lisbon Sports Club, "
        "Aroeira, Comporta, a mystery nine and Lisbon nights.")
H1 = "Portugal, According to Mogshade"
FR = json.loads((ROOT / "research/guest-portugal-mogshade/frames.json").read_text(encoding="utf-8"))
NM = "Nicola Mulinaris"
MG = "Mogshade"
VIA = "via Mogshade"

# ---------- WHERE I PLAY ----------
COURSES = [
 ("01", "Lisbon Sports Club", "Belas &middot; private club, visitors welcome &middot; 18 holes, par 69",
  [("The course", "In the Serra da Carregueira at Belas, about 20 km from both Lisbon and Cascais. The club traces its roots to the Lisbon Cricket Club of 1861, and the current Hawtree course has been here since 1964. It is member-owned with no houses on the course, and it measures only about 5,300 meters."),
   ("Nic&rsquo;s take", "&ldquo;A slightly quirky layout, an abundance of vegetation, a beautiful old clubhouse and a genuine sense of club life.&rdquo;"),
   ("The hole he loves", "&ldquo;#3.&rdquo;"),
   ("One tip", "&ldquo;Don&rsquo;t let the scorecard fool you. It&rsquo;s a short golf course, but you need to think your way around it. Irons off the tee are the smart play.&rdquo;")],
  "Rua do Golfe 17, Belas. No. 3 is a 176-meter par 3 the club calls one of the most beautiful in Portugal. Visitors book tee times online; 2026 green fees ran &euro;68&ndash;79 (about $73&ndash;85).",
  [("c-lsc-a.jpg", "The tree-lined first green with two bunkers at Lisbon Sports Club", "Hole 1, Lisbon Sports Club &middot; &copy; JGF.WORKS"),
   ("c-lsc-b.jpg", "A golfer tossing a ball under huge pine trees at Lisbon Sports Club", "Under the pines &middot; &copy; JGF.WORKS")]),
 ("02", "PGA Aroeira I", "Charneca da Caparica &middot; resort course &middot; 18 holes, par 72",
  [("The course", "Frank Pennink&rsquo;s course from the early 1970s, also called the Pines Classic, about 25 km south of Lisbon across the Tagus. It runs through protected umbrella-pine woodland and hosted the Portuguese Open in 1996 and 1997."),
   ("Nic&rsquo;s take", "&ldquo;It&rsquo;s a course I know particularly well, having spent quite a bit of time there teaching golf. At dawn, the interplay of light and shade is spectacular.&rdquo;"),
   ("The hole he loves", "&ldquo;#11.&rdquo;"),
   ("One tip", "&ldquo;Positioning off the tee matters more than distance. The overhanging pine canopies can make your approach tricky if you&rsquo;re on the wrong side of the fairway. In most holes, if in doubt, bail left rather than right.&rdquo;")],
  "Herdade da Aroeira, Charneca da Caparica. Open to visitors; tee times through booking sites.",
  [("c-aro-a.jpg", "A golfer seen from behind mid-swing on a fairway lined with tall pines at Aroeira", f"Aroeira &middot; {VIA}"),
   ("c-aro-b.jpg", "A golfer in a cap lining up a putt at Aroeira", f"On the green &middot; {VIA}")]),
 ("03", "The Mystery Nine", "Somewhere in Portugal &middot; 9 holes",
  [("The course", "Nic&rsquo;s third casual round is one he&rsquo;d rather keep to himself, so we&rsquo;ve left the name out too."),
   ("Nic&rsquo;s take", "&ldquo;Raw, windswept and full of architectural oddities, with maintenance standards that would horrify the average golfer. There&rsquo;s an abundance of wildlife, a wonderful sense of isolation and something strangely beautiful about its imperfections. It&rsquo;s a 9-hole adventure I find &hellip; inspiring.&rdquo;"),
   ("The hole he loves", "&ldquo;#4.&rdquo;"),
   ("One tip", "&ldquo;Leave your expectations and the scorecard at home. Embrace the imperfections and enjoy the golf course for what it is and what it could be. If you manage to find it!&rdquo;")],
  "Location withheld at Nic&rsquo;s request.",
  [("c-mys-a.jpg", "Black-and-white photo of a golfer chipping toward a flag in the dunes by the sea", "The mystery nine &middot; &copy; JGF.WORKS"),
   ("c-mys-b.jpg", "Black-and-white photo of a stone Hole No. 5 marker in long grass", "Hole No. 5 &middot; &copy; JGF.WORKS")]),
]
SPECIAL = [
 ("04", "Terras da Comporta: Dunas and Torre", "Comporta &middot; Alentejo coast &middot; two courses",
  [("The course", "Two courses on sandy pine-and-dune ground at Vanguard Properties&rsquo; resort near Comporta. Dunas, by David McLay Kidd, opened in 2023 and topped Top 100&rsquo;s 2026 Portugal ranking. Torre, Sergio Garc&iacute;a&rsquo;s first major design, opened in 2025. Both take visitors."),
   ("Nic&rsquo;s take", "&ldquo;Something quite unusual for Portugal. Two courses that make me want to play again immediately after finishing, where tee shots and approaches stimulate your brain.&rdquo;"),
   ("Insider knowledge", "&ldquo;The courses really mess with your depth perception, so trust the yardages rather than your eyes. And play them now, while the landscape remains largely untouched by the planned villa developments. Finish the day with food and drinks on Comporta beach.&rdquo;")],
  "Around 730 homes and four hotels are planned across the estate.",
  [("c-com-a.jpg", "A golfer on a ridge beside two umbrella pines at Terras da Comporta", "Terras da Comporta &middot; &copy; Juha Tuukkanen"),
   ("c-com-b.jpg", "A swirling sandy waste bunker with a lone tree, seen from above, at Terras da Comporta", "From above &middot; &copy; Juha Tuukkanen")]),
 ("05", "Tr&oacute;ia", "Tr&oacute;ia Peninsula &middot; Robert Trent Jones Sr., 1980 &middot; closed until March 2027",
  [("The course", "At the northern tip of the Tr&oacute;ia Peninsula, between the Atlantic and the Sado estuary, with the Arr&aacute;bida hills across the water. Robert Trent Jones Sr. laid it out in 1980, and it hosted the 1983 Portuguese Open. It is closed while RTJ II (Bruce Charlton and Mike Gorman) reworks it, with reopening set for March 2027."),
   ("Nic&rsquo;s take", "&ldquo;The original Robert Trent Jones Sr. layout was one of my favourite courses in Portugal. Sand, pine trees, the ocean and the Arr&aacute;bida mountains in the background. Following an extensive redesign, I&rsquo;m curious to see whether Tr&oacute;ia has retained its understated character, and particularly what&rsquo;s become of the iconic third hole &hellip;&rdquo;"),
   ("Insider knowledge", "&ldquo;Take the ferry from Set&uacute;bal. It&rsquo;s part of the experience.&rdquo;")],
  "The third is a 368-meter par 4 that Jones rated among the best holes he designed. From Set&uacute;bal, Atlantic Ferries runs a 25-minute car ferry and a 15-minute passenger catamaran.",
  [("c-troia-a.jpg", "Nicola Mulinaris, out of focus, mid-swing with yellow flags behind him at Tr&oacute;ia", "Nic at Tr&oacute;ia &middot; &copy; Juha Tuukkanen"),
   ("c-troia-b.jpg", "A golfer watching his ball run toward a yellow flag on a grassy green at Tr&oacute;ia", "Tr&oacute;ia &middot; &copy; Juha Tuukkanen")]),
]

# ---------- AFTER THE ROUND ----------
AFTER = [
 ("Eat", "Alfredo", "Rua Carvalho Ara&uacute;jo 24, Arroios &middot; tasca", "A great little contemporary neighbourhood tasca in Arroios. Order a few dishes to share.",
  "Open every evening, 6 p.m. to midnight. Known for a cozido croquette and a pork-cheek-and-chouri&ccedil;o rice for the table. Book online. Photos: Alfredo", [("r-alf-1.jpg", "A candlelit wooden table after dinner at Alfredo, plates and wine glasses"), ("r-alf-2.jpg", "A bifana sandwich set down on a metal plate at Alfredo")]),
 ("Eat", "A&rsquo;Paranza", "Rua Heliodoro Salgado 8, Penha de Fran&ccedil;a &middot; Neapolitan", "Proper southern Italian cooking. As an Italian living abroad, I&rsquo;m quite demanding when it comes to pasta. This place delivers. Don&rsquo;t miss the tiramis&ugrave;.",
  "Dinner Monday through Saturday; seafood from the Sesimbra and Peniche auctions, tiramis&ugrave; by the slice. Photos: A&rsquo;Paranza, via Mogshade",
  [("r-par-1.jpg", "A bowl of paccheri pasta with a glass of white wine at A'Paranza"), ("r-par-2.jpg", "A slice of tiramisu with an amaretti biscuit at A'Paranza")]),
 ("Eat", "Pizzin", "Pop-ups around Lisbon &middot; pizza", "Wherever Bruno happens to be cooking. Follow him on Instagram, track down his next pop-up and order whatever pizza he&rsquo;s making that day.",
  "Bruno Contin&rsquo;s roving pizza nights, like a one-off at Salta in November 2026. Follow <a href='https://www.instagram.com/pizzin.lx/' target='_blank' rel='noopener'>@pizzin.lx</a> for the next one. Photos: Pizzin, via Mogshade",
  [("r-piz-1.jpg", "A pizza with burrata and green pesto on a plate beside a glass of white wine"), ("r-piz-2.jpg", "A grinning cook in glasses holding up a pizza")]),
 ("Drink", "A Viagem das Horas", "Rua Actor Jos&eacute; Ricardo 1, Arroios &middot; natural wine", "Natural wines, vinyl records and good people. Very easy to lose track of time here.",
  "Across the street from Alfredo. It has opened weeknights only, so check before a weekend visit. Photos: Gabriell Vieira for Time Out Lisboa", [("r-via-1.jpg", "The corner terrace of A Viagem das Horas on a cobbled Arroios street"), ("r-via-2.jpg", "A bowl of raw marinated fish with spring onion and nori at A Viagem das Horas")]),
 ("Drink", "Bodega Chafa", "Rua dos Poiais de S&atilde;o Bento 106, S&atilde;o Bento &middot; mezcaleria", "A little mezcaleria in S&atilde;o Bento with ridiculously good tacos and an international crowd. Quite different from the typical Lisbon offers.",
  "About 110 mezcals and tequilas, margaritas and palomas on draft. Closed Mondays. Photos: Bodega Chafa, via Mogshade",
  [("r-chafa-1.jpg", "Shelves of mezcal bottles, a luchador figure and a small TV at Bodega Chafa"), ("r-chafa-2.jpg", "A michelada and a plate of avocado tacos on a wooden bar at Bodega Chafa")]),
 ("Drink", "Pra&ccedil;a das Flores", "Pr&iacute;ncipe Real &middot; a square of bars", "Particularly lovely on spring and summer evenings. Grab a drink at one of the many bars surrounding the square and enjoy the laid-back atmosphere of this little green corner of Lisbon.",
  "A kiosk and several bars line the square; you can carry a drink to the benches in the middle. Photos: Wikimedia Commons", [("r-flo-1.jpg", "A cobbled path through the garden of Pra&ccedil;a das Flores under big trees"), ("r-flo-2.jpg", "The fountain, lamppost and railings in the Pra&ccedil;a das Flores garden")]),
 ("Hang out", "ERITAGE", "Rua das Janelas Verdes 128 &middot; studio-gallery", "An independent art gallery run by Johnny, bringing together contemporary art, design and fashion.",
  "Across from the National Museum of Ancient Art; emerging international artists, residencies and talks. Tuesday to Saturday afternoons. Photo: ERITAGE, via Mogshade",
  [("r-erit-1.jpg", "A man in a cap taking a photo with a film camera on a Lisbon street of pink buildings")]),
 ("Hang out", "Coletivo Gira", "Marvila and around Lisbon &middot; roda de samba", "Find out where their next roda de samba is happening. A little taste of Brazil in Lisbon.",
  "A samba circle started in 2020 by Brazilian women in Lisbon. The roda moves around, so check @gira.coletivo for where the next one is; F&aacute;brica Bra&ccedil;o de Prata in Marvila is one of the places it has been held. Photo: F&aacute;brica Bra&ccedil;o de Prata by Vitor Oliveira, Wikimedia Commons", [("r-gira-1.jpg", "The old factory building of F&aacute;brica Bra&ccedil;o de Prata in Marvila, one of the places the roda has been held")]),
 ("Hang out", "Jardim do Torel", "Colina de Santana &middot; garden", "A little green oasis above the city, with beautiful views over Lisbon. Bring a book, grab a coffee and enjoy a quieter side of the city, away from the crowds.",
  "Up the Elevador do Lavra funicular or on foot up Rua do Telhal; it looks across Avenida da Liberdade to the river. Photos: GualdimG, Wikimedia Commons (CC BY-SA 4.0)", [("r-tor-1.jpg", "The lawn of Jardim do Torel under a plane tree, looking out over Lisbon"), ("r-tor-2.jpg", "A yellow villa above the Jardim do Torel garden")]),
 ("Visit", "Gulbenkian", "Lisbon &middot; museum and garden", "Go for the art, stay for the gardens. A wonderful escape from the city without actually leaving it.",
  "The museum reopened in July 2026 after a restoration; the garden is by Viana Barreto and Ribeiro Telles. Photo: Gulbenkian Foundation, via Mogshade",
  [("r-gulb-1.jpg", "Lit library windows seen through garden branches at the Gulbenkian")]),
 ("Visit", "Fabricaal", "Rua dos Mendes 79, Reguengos de Monsaraz &middot; weaving workshop", "Watch traditional Alentejo blankets being woven on &hellip; wooden looms. Particularly rewarding if you already own a Mogshade piece made from their fabrics.",
  "The old F&aacute;brica Alentejana de Lanif&iacute;cios, with roots in a 1930s workshop. Visitors can watch the weavers on weekdays, mornings and afternoons (mornings only in July and August). Photos: &copy; Miguel Santos, via Mogshade", [("r-fab-1.jpg", "A red and natural wool manta laid over whitewashed steps between stone columns"), ("r-fab-2.jpg", "An old typed history of the F&aacute;brica Alentejana de Lanif&iacute;cios beside raw wool and a wooden shuttle")]),
 ("Visit", "Serra da Arr&aacute;bida", "Between Set&uacute;bal, Sesimbra and Palmela &middot; natural park", "Easily one of my favourite landscapes in Portugal. Mountains, forests, ridiculously beautiful water and excellent seafood nearby.",
  "A natural park since 1976. It faces Tr&oacute;ia across the Sado, so the two fit into one trip. Photos: Pemanuelp and Diego Delso, Wikimedia Commons (CC BY-SA 4.0)", [("r-arr-1.jpg", "The turquoise cove of Portinho da Arr&aacute;bida below wooded hills"), ("r-arr-2.jpg", "Praia do Portinho beach under the steep green Arr&aacute;bida hills")]),
]


SUBS = [("Eat", "Three Plates"), ("Drink", "Three Rounds"), ("Hang out", "Three Afternoons"), ("Visit", "Three Day Trips")]


def after():
    out = []
    for i, (kind, sub) in enumerate(SUBS, 1):
        rows = []
        for k, n, w, t, cap, imgs in AFTER:
            if k != kind:
                continue
            g = "".join(f'<img src="{IMG}/{f}" alt="{a}" loading="lazy" />' for f, a in imgs)
            gal = f'<div class="gg-rimgs" data-n="{len(imgs)}">{g}</div>' if imgs else ""
            rows.append(f'<div class="gg-rest{"" if imgs else " noimg"}"><div class="gg-rt"><b>{n}</b><span class="w">{w}</span>'
                        f'<span class="t">&ldquo;{t}&rdquo;</span><span class="gg-cap">{cap}</span></div>{gal}</div>')
        out.append(f'<div class="gg-sub" id="after-{kind.lower().replace(" ", "-")}"><div class="gg-subh"><span class="n">0{i}</span><span class="k">{kind}</span><span class="s">{sub}</span></div>'
                   '<div class="gg-rests">' + "".join(rows) + "</div></div>")
    return "".join(out)


# ---------- INTERVIEW ----------
IV = [
 ("Mogshade", [
  ("What material are you most excited about right now?",
   ["Still Portuguese wool. Three years into Mogshade, I&rsquo;ve barely scratched the surface. I&rsquo;m particularly fascinated by native sheep breeds and the different characteristics of their wool. We&rsquo;re now exploring interior design products too. I never intended for Mogshade to spend its entire life inside a golf bag or on the course."], None),
  ("Is there a fabric, mill or technique you&rsquo;re trying to get your hands on next?",
   ["I&rsquo;d like to explore more of rural Portugal, where centuries of textile knowledge and techniques survive in small workshops. Developing our own fabrics alongside someone who&rsquo;s been weaving for decades excites me far more than browsing a fabric catalogue."], None),
  ("Every cover is a little different because the roll runs out. Is there a fabric you wish you&rsquo;d had more of?",
   ["Plenty. Usually, by the time I realise how good a fabric is, we&rsquo;re running out of it. But I love knowing that someone somewhere owns a Mogshade piece I couldn&rsquo;t reproduce even if I wanted to."], None),
  ("What is it like working with Fabricaal&rsquo;s hand-loomed merino from the Alentejo?",
   ["A good lesson in patience. No amount of business planning will make a century-old wooden loom work any faster. The traditional mantas alentejanas already have such a strong identity that I felt little need to interfere. We simply found another use for them."], None),
  ("Who is in the workshop, and what does a normal week look like?",
   ["Mogshade is a small network of artisans, textile producers and artists across Portugal, with our sewing team based in Lisbon. Some have been with me since day one. I can spend one morning discussing sheep breeds and the next designing a collection for a golf club overseas. Then there&rsquo;s my increasingly complicated relationship with couriers and customs authorities."], None),
  ("What&rsquo;s the piece you&rsquo;re proudest of?",
   ["The Fluffy Roll, without much hesitation. I&rsquo;ve always found golf training aids rather ugly, so I came up with the idea of a putting aid you&rsquo;d actually want in your living room. Together with FOFOS &ndash; Fluffy Bastards, we turned it into a hand-tufted piece of textile art. Practise your putting, then hang it on the wall. I&rsquo;m quite proud of that idea."], None),
 ]),
 ("The game and you", [
  ("How did you get hooked on golf?",
   ["I started in 1997 because my uncle and cousin were playing. I loved the individual nature of the game and being entirely responsible for the outcome. Growing up in northern Italy, I was always running up mountains, exploring forests, picking mushrooms with my dad and looking for wildlife. Golf fitted quite naturally into that childhood."], None),
  ("What&rsquo;s the round you still tell people about?",
   ["Let&rsquo;s rewind to a prestigious two-day amateur pairs tournament I played with my cousin Alessandro at Golf Club Biella &ndash; Le Betulle. On the final hole of the second round, I made a complete mess of my first three shots, picked up my ball and effectively became Alessandro&rsquo;s caddie.",
    "I still remember reading that final downhill putt together, the spectators on the bank and my uncle screaming when Alessandro holed it to win. Funny that one of my favourite memories in nearly thirty years of golf is a shot I didn&rsquo;t play."], None),
  ("Who&rsquo;s in your regular group?",
   ["Our little crew reflects how international Lisbon is. Cybersecurity experts, a golf course designer, golf media personalities and several regular Joes. Mostly mid-to-high handicappers who simply enjoy playing.",
    "We found each other through social media, mutual friends and chance encounters on golf courses. Most have become good companions outside golf too."], None),
  ("What&rsquo;s in the bag?",
   ["My golf bag is partly a museum. Some of my clubs have been with me since the late nineties and early 2000s. I&rsquo;m particularly attached to my Mizuno MX-20 irons and generally struggle to justify replacing something that still (at times) works well. Why I&rsquo;ve applied that same logic to my Ping Anser putter when I can&rsquo;t hole anything is beyond me."], None),
  ("The piece you keep reaching for?",
   ["My Nike Forged 56&deg; wedge. Grooveless. Definitely long overdue for retirement, but there&rsquo;s something reassuring about having a club in my hands that I&rsquo;ve played thousands of shots with."], None),
 ]),
 ("Portugal", [
  ("Most visitors know the Algarve resorts. What&rsquo;s the Portuguese golf they miss?",
   ["I&rsquo;ve always found much of Portugal&rsquo;s traditional resort golf fairly uninspiring, particularly compared to what&rsquo;s being done elsewhere in the world.",
    "Two Finnish friends, Kai and Juha, have fundamentally changed how I look at golf courses. I now pay much more attention to architecture, agronomy, mowing patterns and horizon lines. I&rsquo;m increasingly drawn to courses that fit naturally into their surroundings, work with the existing landscape and reflect the changing seasons.",
    "Places like Lisbon Sports Club, Estoril, Estela, with their eccentricities, natural imperfections and genuine club culture, are often overlooked by visitors. I&rsquo;d much rather play somewhere with a strong sense of place than another perfectly manicured, largely forgettable resort course with fast greens."], None),
  ("How does Portugal show up in what you make?",
   ["Many of our products originated from conversations with artisans in their workshops. Portugal is where most of our ideas come from. When a customer buys a headcover and ends up asking me about a Portuguese sheep breed, I feel we&rsquo;re doing something right."], None),
 ]),
]
WK = "A mill in the Serra da Estrela mountains &middot; Mogshade"
IVSIDE = {
 "Mogshade": [("s-warp.jpg", "Cream and blue warp threads fanning into a loom", WK),
              ("s-card.jpg", "A web of carded wool falling from an old mill machine", WK),
              ("s-skeins.jpg", "Skeins of colored yarn on a rack in front of a color-swatch wall", WK)],
 "The game and you": [("b-walk.jpg", "Nicola Mulinaris in a cream cap walking off a course with his bag and headcovers", f"{NM} &middot; &copy; Juha Tuukkanen")],
 "Portugal": [("s-blankets.jpg", "A stack of woven wool blankets tucked under giant granite boulders", f"Serra da Estrela &middot; {MG}"),
              ("s-pine.jpg", "A lone pine among granite boulders above a valley in the Serra da Estrela", f"Serra da Estrela &middot; {MG}")],
}
IVPQ = {
 "Mogshade": ("Practise your putting, then hang it on the wall.", "Nicola Mulinaris, on the Fluffy Roll"),
 "The game and you": ("Funny that one of my favourite memories in nearly thirty years of golf is a shot I didn&rsquo;t play.", NM),
}


def interview():
    out = []
    for grp, qs in IV:
        out.append(f"<h3>{grp}</h3>")
        qa = "".join(f'<div class="gg-q">{q}</div><div class="gg-a">' + "".join(f"<p>{p}</p>" for p in a) + "</div>" for q, a, who in qs)
        side = "".join(f'<figure><img src="{IMG}/{f}" alt="{al}" loading="lazy" /><figcaption>{c}</figcaption></figure>' for f, al, c in IVSIDE.get(grp, []))
        out.append(f'<div class="gg-ivg"><div class="gg-ivtext">{qa}</div><aside class="gg-ivside">{side}</aside></div>')
        if grp in IVPQ:
            out.append(pq(*IVPQ[grp]))
    return '<div class="gg-iv">' + "".join(out) + "</div>"


# ---------- FAVORITE PIECES ----------
PIECES = [
 ("case", "https://www.mogshadegolf.com/products/chiclete-glasses-case", "Chiclete Glasses Case (Fabricaal)", "&euro;46 (about $50)", False,
  "&ldquo;A piece of centuries-old Alentejo textile tradition.&rdquo; Hand-loomed merino wool from Fabricaal."),
 ("lobeira", "https://www.mogshadegolf.com/collections/churra", "Lobeira Headcover (churra wool)", "&euro;104&ndash;109 (about $112&ndash;118)", True,
  "&ldquo;The weight, texture and slightly rugged character of churra wool.&rdquo; Woven with Ra-Ro on a manual loom in Guarda. Sold out; the Churra Mono and Risca covers (from &euro;84, about $91) are in stock."),
 ("ccase", "https://www.mogshadegolf.com/products/only-human-course-case", "Only Human Course Case", "&euro;96 (about $104)", False,
  "&ldquo;A textile alternative to the conventional rangefinder case.&rdquo; Rescued Serra da Estrela wool, a marker pocket, tee loops and a carabiner."),
 ("waffle", "https://www.mogshadegolf.com/products/waffle-winter-headcover", "Waffle Winter Headcover (Re.Weave)", "&euro;75&ndash;83 (about $81&ndash;90)", False,
  "Cut from rescued rolls woven in the Serra da Estrela mills, so each run ends when the fabric does. &ldquo;Usually, by the time I realise how good a fabric is, we&rsquo;re running out of it.&rdquo;"),
 ("cap", "https://www.mogshadegolf.com/products/draw-x-mogshade-forest-cap", "Draw X Mogshade Forest Cap", "&euro;69 (about $75)", False,
  "A houndstooth wool cap (70% wool, 30% recycled polyester) made with Draw. Built for a windy walking round, which is how Nic plays."),
 ("fluffy", "https://www.mogshadegolf.com/products/fluffy-roll-putting-aid", "Fluffy Roll Putting Aid (with FOFOS)", "&euro;195&ndash;230 (about $211&ndash;248)", True,
  "The piece Nic is proudest of: a hand-tufted putting mat to hang on the wall, made with <a href='https://www.instagram.com/fluffy__bastards/' target='_blank' rel='noopener'>FOFOS</a>. Every design so far is sold out; watch the shop for the next run."),
]


def piece(k, url, name, price, sold, why):
    fr = FR[k]
    label = esc_attr(f"Mogshade {H.unescape(name)}")
    imgs = "".join(f'<div class="pg-frame"><img src="{f}" alt="{label} &middot; view {j+1} of {len(fr)}" loading="lazy" /></div>' for j, f in enumerate(fr))
    dots = "".join(f'<button class="pg-dot{" on" if j == 0 else ""}" data-i="{j}" aria-label="View image {j+1}"></button>' for j in range(len(fr)))
    nav = (f'<button class="pg-arw prev" aria-label="Previous image">&#8249;</button><button class="pg-arw next" aria-label="Next image">&#8250;</button>'
           f'<span class="pg-count">1/{len(fr)}</span><div class="pg-dots">{dots}</div>') if len(fr) > 1 else ""
    so = ' <span class="gg-sold">Sold out</span>' if sold else ""
    return (f'<div class="product-card" id="p-{k}" data-frames="{len(fr)}"><div class="product-gallery"><div class="pg-track">{imgs}</div>{nav}</div>'
            f'<div class="product-body"><div class="product-brand">Mogshade</div><div class="product-name">{name} &middot; {price}{so}</div>'
            f'<div class="product-desc">{why}</div><a href="{url}" target="_blank" rel="noopener" class="product-link">Shop &#8599;</a></div></div>')


HITS = [("Handicap", "2"), ("Walk or ride", "Walk"),
        ("Club I&rsquo;d keep", "Nike forged 56&deg; wedge"), ("Dream course", "&ldquo;The next one I am going to play.&rdquo;"),
        ("Post-round order", "Tosta mista"), ("One word for my swing", "Unpredictable"),
        ("On the speaker", "&ldquo;No music. Just the sounds of nature.&rdquo;"), ("Based in", "Lisbon")]

RELATED = [
 ("/drops/brand-to-know-mogshade", "Brand to Know: Mogshade", "What the name means and what the workshop makes."),
 ("/drops/guest-field-guide-minnesota-hinotori", "Guest Field Guide No. 03: Minnesota", "Hinotori on five rounds and a brisket."),
 ("/drops/guest-field-guide-london-sounder", "Guest Field Guide No. 02: London", "Sounder on heathland by train and the pubs after."),
]


def head_top():
    og = f"https://thegrassyissue.com{IMG}/og.jpg"
    blocks = [
        {"@context": "https://schema.org", "@type": "Article", "headline": TITLE, "description": DESC, "url": URL, "image": og,
         "datePublished": "2026-12-19", "dateModified": "2026-12-19",
         "author": [{"@type": "Person", "name": NM}],
         "editor": {"@type": "Person", "@id": "https://thegrassyissue.com/about#lenny", "name": "Lenny Harrington", "url": "https://thegrassyissue.com/about"},
         "publisher": {"@type": "Organization", "name": "The Grassy Issue", "url": "https://thegrassyissue.com/"},
         "about": {"@type": "Place", "name": "Portugal"},
         "mainEntityOfPage": {"@type": "WebPage", "@id": URL}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Feed", "item": "https://thegrassyissue.com/"},
            {"@type": "ListItem", "position": 2, "name": "Field Guide", "item": "https://thegrassyissue.com/field-guide"},
            {"@type": "ListItem", "position": 3, "name": "Guest Field Guide No. 04: Portugal", "item": URL}]},
    ]
    t, d = H.escape(TITLE, quote=True), H.escape(DESC, quote=True)
    ld = "".join(f'<script type="application/ld+json">\n{json.dumps(b, indent=1, ensure_ascii=False)}\n</script>\n' for b in blocks)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{t} | The Grassy Issue</title>
<meta name="description" content="{d}" />
<link rel="icon" href="/favicon.ico" />
<link rel="apple-touch-icon" href="/apple-touch-icon.png" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet" />
<meta property="og:type" content="article" />
<meta property="og:url" content="{URL}" />
<meta property="og:title" content="{t}" />
<meta property="og:description" content="{d}" />
<meta property="og:image" content="{og}" />
<meta property="og:site_name" content="The Grassy Issue" />
<meta name="twitter:card" content="summary_large_image" />
<link rel="canonical" href="{URL}" />
<link rel="preload" as="image" href="{IMG}/hero.jpg" />
{ld}"""


def main(live):
    d = DONOR.read_text(encoding="utf-8")
    head_rest = d[d.index("<style>"):d.index('<div class="breadcrumb">')]
    head_rest = re.sub(r'<script type="application/ld\+json"[^>]*>.*?</script>\s*', "", head_rest, flags=re.S)
    tail = d[d.index('<!-- TGI-ONE-FOOTER -->'):]
    rel = "".join(f'<li style="padding:10px 0;border-bottom:.5px solid rgba(20,20,20,.2)"><a href="{u}">{t}</a> &mdash; {d_}</li>' for u, t, d_ in RELATED)
    hits = "".join(f'<div class="gg-hit"><span class="k">{k}</span><span class="v">{v}</span></div>' for k, v in HITS)
    body = f"""<div class="breadcrumb">
  <a href="/">Feed</a><span>/</span>
  <a href="/field-guide">Field Guide</a><span>/</span>
  Guest Field Guide No. 04</div>

<header class="drop-header">
  <div class="gg-kick">Guest Field Guide No. 04 &middot; Portugal</div>
  <h1>{H1}</h1>
  <p class="gg-dek">&ldquo;A country with a much more interesting golfing identity than its international reputation as a resort golf destination might suggest.&rdquo; Nicola Mulinaris of Mogshade on the courses, tascas and looms of his Portugal.</p>
<!--TGI-BY--><p class="tgi-byline">By <a href="/about" rel="author">Lenny Harrington</a> &middot; Updated December 19, 2026</p><!--/TGI-BY-->
  <div class="drop-meta">
    <span>5 courses</span><span class="dot"></span><span>12 stops</span><span class="dot"></span><span>6 pieces</span><span class="dot"></span><span>1 interview</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/hero.jpg" alt="A golfer swinging on a granite ridge above misty forested hills, his bag propped against a boulder" fetchpriority="high" /></div></div>

<section class="products gg-top" style="margin-top:8px;">
  <div class="gg-idea">
    <div class="drop-tag grass">The Idea</div>
    <p><strong>We hand our Field Guide to the people who make the clothes.</strong> Each Guest Field Guide is a place told by an independent golf brand: the courses they play, where they eat after, what they make, and an interview about the game. They write it; we edit, check the facts and lay it out. No one paid for this.</p>
    <p><strong>No. 04 is Portugal, by Mogshade.</strong> Nicola Mulinaris makes headcovers, cases and wall pieces in Lisbon from Portuguese wool: rescued rolls from the Serra da Estrela mills, churra from a protected mountain sheep, and hand-loomed merino from the Alentejo. We wrote about it in <a href="/drops/brand-to-know-mogshade">our Brand to Know</a>.</p>
  </div>
  <div class="gg-guide2">
    <figure><img src="{IMG}/guide-a.jpg" alt="Nicola Mulinaris in a dark cap and black layers swinging under the pines" loading="lazy" /><figcaption>{NM} &middot; {MG}</figcaption></figure>
    <figure><img src="{IMG}/guide-b.jpg" alt="Nicola Mulinaris walking in the dunes carrying a red bag with Mogshade headcovers" loading="lazy" /><figcaption>On the course &middot; {MG}</figcaption></figure>
    <div class="gg-gtext">
      <div class="drop-tag grass">Your Guide</div>
      <h3>{NM}, Mogshade</h3>
      <p class="gg-gq">&ldquo;An Italian factotum living in Portugal, with a lifelong obsession with golf and a growing fascination with traditional craftsmanship.&rdquo;</p>
      <p class="gg-gb">Nic grew up in northern Italy, started playing in 1997 and has taught the game. He plays off 2, walks, and calls his swing unpredictable.</p>
      <p class="gg-gl"><a href="https://www.instagram.com/mogshade_golf/" target="_blank" rel="noopener">@mogshade_golf</a> &middot; <a href="https://www.mogshadegolf.com" target="_blank" rel="noopener">mogshadegolf.com</a></p>
    </div>
  </div>
</section>
"""
    body += pq("I&rsquo;d much rather play somewhere with a strong sense of place than another perfectly manicured, largely forgettable resort course with fast greens.", NM)
    body += section("Quick Hits", "Nic, in One Line Each", "quick-hits", f'<div class="gg-hits">{hits}</div>')
    body += section("Where I Play", "Three Casual Rounds", "every-week",
                    '<div class="gg-wrap">' + "".join(course(*c) for c in COURSES) + "</div>",
                    "<strong>Around Lisbon, plus one he won&rsquo;t name.</strong> Notes in mono are ours, checked December 19, 2026.")
    body += ('<section class="products" style="padding-top:0!important;border-top:none">' + band([
        ("b-brush.jpg", "A golfer in black brushing off an iron over his bag and headcovers", MG),
        ("b-dune.jpg", "A golfer swinging out of tall dune grass", MG),
        ("b-swing.jpg", "A golfer in black at the top of his backswing with headcovers on the grass in front", MG)]) + '</section>')
    body += section("Where I Play", "Two Days Down the Coast", "special-days",
                    '<div class="gg-wrap">' + "".join(course(*c) for c in SPECIAL) + "</div>",
                    "<strong>Special days.</strong> Down the coast to Comporta and across the Sado to Tr&oacute;ia.")
    body += ('<section class="products" style="padding-top:0!important;border-top:none">' + band([
        ("b-comp3.jpg", "A golfer putting, framed by a pine trunk, at Terras da Comporta", "Terras da Comporta &middot; &copy; Juha Tuukkanen"),
        ("b-mys3.jpg", "Black-and-white view down a dune links hole toward the ocean", "The mystery nine &middot; &copy; JGF.WORKS"),
        ("b-fringe.jpg", "The fringed edge of a woven wool blanket on a lichen-covered rock", MG)]) + '</section>')
    body += section("After the Round", "Tascas, Mezcal and Samba", "after", after(),
                    "<strong>Twelve stops, mostly in Lisbon.</strong> Nic&rsquo;s words in quotes; the notes are ours.")
    body += ('<section class="products" style="padding-top:0!important;border-top:none">' + band([
        ("b-mill.jpg", "A yellow herringbone Mogshade headcover hung on the rail of an old mill machine", WK),
        ("b-loom.jpg", "Yarn cones, ear defenders and shuttles on a loom", WK)]).replace('class="gg-band"', 'class="gg-band" style="grid-template-columns:repeat(2,minmax(0,1fr))"', 1) + '</section>')
    body += section("In Your Words", "Wool, Wedges and the Shot He Didn&rsquo;t Play", "interview", interview(), "<strong>Answers from Nic.</strong>")
    body += section("Favorite Pieces", "Pack This", "pieces",
                    '<div class="products-grid" data-n="6">' + "\n".join(piece(*p) for p in PIECES) + "</div>",
                    "<strong>Nic&rsquo;s picks.</strong> Prices in euros from mogshadegolf.com with approximate dollars, checked December 19, 2026. His fourth favorite, the Loomed Rounds wool posters (&euro;340, about $367), is in <a href=\"/drops/independent-golf-brands-best-art-direction\">our art-direction roundup</a>.")
    body += f"""
<section class="products" style="padding-top:44px">
  <div class="writeup-body" style="max-width:720px;margin:0 auto">
    <div class="drop-tag grass">Come Play</div>
    <h2 class="products-hdr" id="come-play">Start Under the Pines</h2>
    <p>Play Lisbon Sports Club with irons off the tee, catch Aroeira at dawn, then eat at Alfredo and cross the street for a glass at A Viagem das Horas. Save a day for Comporta, and wait for spring to see what&rsquo;s become of Tr&oacute;ia. Follow <a href="https://www.instagram.com/mogshade_golf/" target="_blank" rel="noopener">@mogshade_golf</a> for the next Fluffy Roll.</p>
    <p>If you run a small golf brand and want to write a guide to your place, <a href="/work-with-us">tell us</a>. If we got a detail wrong, tell us that too.</p>
    <p class="gg-facts" style="margin-top:18px">Photos: Nicola Mulinaris and Mogshade; course photos &copy; JGF.WORKS and &copy; Juha Tuukkanen; Fabricaal photos &copy; Miguel Santos; venue photos supplied by A&rsquo;Paranza, Pizzin, Bodega Chafa, ERITAGE and the Gulbenkian Foundation via Mogshade; Alfredo; Gabriell Vieira for Time Out Lisboa; Wikimedia Commons contributors GualdimG, Pemanuelp, Diego Delso and Vitor Oliveira; product photos from mogshadegolf.com.</p>
    <div class="drop-tag grass" style="margin-top:34px">More Like This</div>
    <ul style="list-style:none;padding:0;margin:10px 0 0;font-size:17px">{rel}</ul>
  </div>
</section>
"""
    out = head_top() + head_rest.replace("</head>", CSS + "</head>", 1) + body + tail
    o = ROOT / (f"drops/{SLUG}.html" if live else f"held-guest-mogshade/{SLUG}.html")
    o.parent.mkdir(exist_ok=True)
    o.write_text(out, encoding="utf-8")
    fin = o.read_text(encoding="utf-8")
    above = re.sub(r"<style\b.*?</style>|<!--.*?-->", "", fin[:fin.index('<!-- TGI-ONE-FOOTER -->')], flags=re.S)
    txt = re.sub(r"<[^>]+>", " ", above)
    bad = []
    for w in ("worth", "genuinely", "honestly", "straightforward", "selling out"):
        if re.search(rf"\b{re.escape(w)}\b", txt, re.I): bad.append("word " + w)
    for f in set(re.findall(r'src="(/images/[^"]+)"', fin)):
        if not (ROOT / f.lstrip("/")).is_file(): bad.append("missing " + f)
    for href in set(re.findall(r'href="(/(?:drops|guides)/[^"#]+)"', above)):
        if not (ROOT / (href.lstrip("/") + ".html")).is_file(): bad.append("dead link " + href)
    if bad: sys.exit("! check failed: " + "; ".join(bad))
    print(f"  wrote {o.relative_to(ROOT)}")


if __name__ == "__main__":
    main("--live" in sys.argv)
