#!/usr/bin/env python3
"""build-standout-brands.py — "What Makes a Small Golf Brand Stand Out". 29 November 2026. Code cloned from build-wanted-to-wear.py.
Workshopped with Lenny on 28 Nov: four tests (World-building; Craft & Material; Voice & Story; Growing Toward the Audience,
which he defined as "how a brand might change direction as it grows closer to the audience it serves", not selling more),
one brand per section only, Sentinel in Craft, Parmore not Lazyface ("kinda hollow"), Manors not Water When Dry,
Agronomy Workshop for its less-is-more voice, Random Golf Club + Casualist + Public Drip for the last test.
v2 (29 Nov, Lenny: "Needs more of a write up on each idea and how the products/brands fit into that world. A little less
product focus and more about the ideas"): each test now opens with a longer essay, each brand gets its own three-paragraph
write-up with a founder or brand quote, and picks drop from three per brand to two (36 -> 24).
Sugarloaf (now owned by Pro Shop Inc., Golf Galaxy launch) and Siegelman (counterpoint too thin) left out; Woodgrain kept
and framed on cut and detail, since its site names no maker.
FACTS: research/standout-brands/*.json (each brand's own site, read 28 Nov 2026; founder quotes with sources; other
golf publications used as sources only, never named). Prices are full prices on each brand's site shown to US visitors;
Casualist is GBP with approx USD at 1.35. No FAQ. Never "worth".
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
DONOR = ROOT / "drops/brand-to-know-mackem-golf.html"

TITLE = "What Makes a Small Golf Brand Stand Out: Four Tests and the 12 Brands That Pass Them"
DESC = ("Anyone can start a golf brand now. The ones you remember build a world, make real decisions about craft and material, "
        "sound like a person and change as they get closer to their people. Four ideas, twelve brands and how each one does it.")
H1 = "What Makes a Small Golf Brand Stand Out"
BC = "What Makes a Small Golf Brand Stand Out"
SLUG = "what-makes-a-small-golf-brand-stand-out"
IMG = "/images/standout-brands"
G, PA, M = "Gumtree Golf &amp; Nature Club", "Par&eacute; Golf", "Manors Golf"
SE, SL, WG = "Sentinel Golf", "SLOAT", "Woodgrain Golf"
KF, PM, AW = "Kingfisher Golf", "Parmore Golf", "Agronomy Workshop"
RG, CA, PD = "Random Golf Club", "Casualist", "Public Drip"
P = {
 "W1-p6": (G, "Garden Stake Divot Tool", "$35", "https://www.gumtreegolfandnature.com/shop/p/dte-garden-divot-tool",
   "A prop from the Down To Earth chapter: a plant marker with a vegetable&rsquo;s name and growing notes, and a reminder on the back to leave the earth better than you found it."),
 "W1-p5": (G, "Nature Club Catskills Trout Hat", "$60", "https://www.gumtreegolfandnature.com/shop/p/nature-club-catskills-trout-hat",
   "A trout for the Catskills, birthplace of American dry-fly fishing and home of Field Trip 003. The hat and the trip are the same idea."),
 "W2-p4": (PA, "Adobo Mockneck Shirt", "$70", "https://pare.golf/products/pare-adobo-mockneck-shirt",
   "Adobo Brown, named for the dish. The product copy asks one question: chicken or pork?"),
 "W2-p8": (PA, "Par&eacute; &times; Minted Greens Mahjong Set", "$350", "https://pare.golf/products/pare-x-minted-greens-mahjong-set",
   "The world past the golf course: 144 tiles, a green mat and a leather case, for the founder&rsquo;s late Uncle Wally."),
 "W3-p2": (M, "Stableford Trousers, Vintage Indigo", "$184", "https://manorsgolf.com/products/work-trousers",
   "Named for a scoring format, with turned-up hems Manors labels &ldquo;To honour Ben Hogan.&rdquo; Golf history stitched into the trouser."),
 "W3-p6": (M, "Gentleman Jack &times; Manors Merino Crewneck", "$282", "https://manorsgolf.com/products/gentleman-jack-x-manors-merino-crewneck-mens",
   "The flagship of the capsule built on rewriting golf&rsquo;s unwritten rules, with a Tennessee artwork knitted into the chest."),
 "C1-p1": (SE, "Basecamp Walker, Black Dyneema", "$890", "https://www.sentinelgolf.us/shop/p/ultracomp-walker-mf43f-9nnps-8y9n3-rsxwj",
   "Made with MacKenzie in Beaverton, Oregon, in bio-based Dyneema with full-grain leather trim. Two pounds, made to order in eight to ten weeks."),
 "C1-p6": (SE, "Cotton/Hemp Field Sock", "$30", "https://www.sentinelgolf.us/shop/p/mwqw2hk7jsxug69d9fa1t1gk7kdu6e-jg7sw-kz2dg-ftpet-ajk8r-myp3l-hzctp-arh9m",
   "Knitted by KNITWIN, a Japanese mill that started in 1950 with one hand-operated machine. The cheapest way into the lab."),
 "C2-p1": (SL, "Organic Ventile Jacket", "$595", "https://sloat.cc/products/mens-ventile-windbreaker",
   "Ventile woven in Switzerland and sewn in Portugal, no membrane or coating, with a lifetime repair guarantee."),
 "C2-p3": (SL, "Merino Polo", "$215", "https://sloat.cc/products/mens-merino-wool-golf-polo",
   "200gsm certified merino, sewn in Portugal. The polo behind the founders&rsquo; essay on why wool already did what polyester was engineered to do."),
 "C3-p1": (WG, "Legacy Double Pleated Trouser, Cream", "$180", "https://woodgrain.golf/products/relaxed-double-pleated-trouser",
   "The trouser the brand is built around: 100% cotton, a wide leg and two deep pleats a side."),
 "C3-p3": (WG, "Peak Polo, Brown", "$110", "https://woodgrain.golf/products/peak-polo-brown",
   "Cut to 1990s proportions: boxy, with extended sleeves, a contrast collar and custom buttons."),
 "V1-p2": (KF, "Getting Worse Tee", "$40", "https://kingfisher-golf.com/products/getting-worse-tee",
   "Out Here Getting Worse across the back, for the days things don&rsquo;t quite go right. Printed in Old East Dallas."),
 "V1-p3": (KF, "Dad Cap", "$36", "https://kingfisher-golf.com/products/dad-cap",
   "Perfect, Kingfisher says, for weddings, funerals, art museums and your dad&rsquo;s retirement party."),
 "V2-p2": (PM, "Camo Quarter-Zip", "$110", "https://parmoregolf.com/products/camo-1-4-zip-rebrand",
   "The loud end: in Parmore&rsquo;s words, camo print, arched wordmark, no subtlety."),
 "V2-p7": (PM, "Minimal Tee", "$60", "https://parmoregolf.com/products/parm-038",
   "The quiet end: a single small script, so it works wherever you&rsquo;re headed. The same voice, turned down."),
 "V3-p6": (AW, "L/S Heavyweight Work Shirt, Earth", "$172", "https://agronomywork.shop/store/work-shirt",
   "The answer to the five questions: hand-dyed and hand-sewn in Los Angeles, with a hidden holder for three tees in the chest pocket."),
 "V3-p1": (AW, "Spiritual Approach Towel, Blueprint", "$56", "https://agronomywork.shop/store/spiritual-approach-towel-1",
   "Three plain facts and a disclaimer: &ldquo;Alignment&rdquo; consultations do not guarantee success."),
 "G1-p1": (RG, "Scotland Adventure: East Lothian, 8 Days", "$6,495", "https://randomgolfclub.com/adventures/scotland",
   "What RGC leads with now: a week in Scotland with 23 other golfers, September 26 to October 3, 2027, from $6,495 shared."),
 "G1-p4": (RG, "Member Polo, Retro Blue", "$80", "https://randomgolfclub.com/products/palms-polo-retro-blue",
   "The member&rsquo;s polo with the flagstick mark, from the days when merch was the way in."),
 "G2-p1": (CA, "Casual Pro Snapback, Leisure Hats OG", "&pound;38 (about $51)", "https://casualist.com/products/leisure-hats",
   "The then: the old name, still on sale because customers kept buying it. Still the best seller."),
 "G2-p3": (CA, "The Full Round Kit", "&pound;255 (about $344)", "https://casualist.com/products/the-full-round",
   "The now: polo, pleated organic cotton trousers made in Portugal and a cap, sold together the way people wear them."),
 "G3-p1": (PD, "Akashi-Kama &times; Public Drip Swing Vest", "$140", "https://publicdrip.com/products/swing-vest-patchwork",
   "Then and now in one piece: the swing vest from the first collection, rebuilt in Japanese patchwork with Akashi-Kama."),
 "G3-p4": (PD, "Triborough Waffle Knit Polo, Black", "$110", "https://publicdrip.com/products/triborough-waffle-knit-polo-black",
   "Named for the bridge that joins three boroughs, and one of the pieces now on pro-shop shelves."),
}

# Each test: (h2, anchor, tag, kicker, question, why, look_for[], not_line, brands)
# Each brand: (name, angle, more_slug, more_label, lead, points[(bold, text)], (quote, who), [pick ids])
TESTS = [
 ("World-Building", "world", "Test 01", "Gumtree &middot; Par&eacute; &middot; Manors",
  "Could you step into it?",
  "The brands you remember have a place behind the clothes: a setting, a cast and a language, so every new piece feels like it came from somewhere.",
  ["A setting with its own rules", "A character or type of golfer who keeps turning up", "Words the brand invents and customers start using", "A life off the website: trips, events, objects"],
  "A mood board with a logo on it.",
  [
   (G, "A club you join, not a label you buy", "brand-to-know-gumtree-golf-and-nature-club", "Gumtree Brand to Know",
    "Gumtree calls itself &ldquo;the golf club for nature enthusiasts,&rdquo; and it runs like one. Founder Karsten Jurkschat organizes the shop like a club&rsquo;s chapters rather than seasons, and each chapter has its own setting. The clothes read like props from the club, not merch for it.",
    [("Chapters, not seasons.", "The Nature Club, an Italian Club di Golf e Natura, and now Down To Earth, set in the vegetable garden."),
     ("It leaves the website.", "Numbered field trips to Zion, the Catskills and San Luis Obispo, bird walks and its own coffee."),
     ("The products are props.", "A divot tool shaped like a plant marker. A trout hat for the Catskills trip.")],
    ("We make every decision with the brand based on the best piece of storytelling we can do in a product that furthers the purpose of the brand.", "Karsten Jurkschat, founder"),
    ["W1-p6", "W1-p5"]),
   (PA, "A family, a character and a language", "brand-to-know-pare-golf", "Par&eacute; Brand to Know",
    "Founder Matt Sakdalan built Par&eacute; out of his own Filipino-American family. The name is Tagalog slang for friend, and the brand says it started &ldquo;to create something in golf that represented us.&rdquo; Its world has a main character, a language and in-jokes you either get or learn.",
    [("A character.", "The Par&eacute; Boy logo is Sakdalan as a kid, putting at Pebble Beach with his dad."),
     ("A vocabulary.", "Colorways named for food (Adobo, Ube, Kanin) and a members&rsquo; area called Kapamilya, family."),
     ("Past the course.", "A mahjong set for its third year, dedicated to his late Uncle Wally.")],
    ("That&rsquo;s me. Never thought in a million years a logo of me as a kid would be one of the main factors of building this brand and community.", "Matt Sakdalan, founder"),
    ["W2-p4", "W2-p8"]),
   (M, "A British golf world with its own rules", "brand-to-know-manors", "Manors Brand to Know",
    "Manors treats golf as territory, not a scorecard, and has mapped it right down to the returns policy. Since its 2023 relaunch as A Change of Course, every collection has been built on one idea, and its Journal takes you to the places those ideas live.",
    [("Its own language.", "Returns are Free Mulligans, stockists are clubhouses, trousers are the Greenskeeper and the Stableford."),
     ("One idea per collection.", "The foulweather golfer, a members&rsquo; club you earn your way into, a rewrite of golf&rsquo;s unwritten rules."),
     ("A journal to explore it.", "A volcano course in Iceland, Royal Dornoch, Japan.")],
    ("We wanted to create a collection for the real ones, who are here when the sun is gone.", "Luke Davies, creative director"),
    ["W3-p2", "W3-p6"]),
  ]),
 ("Craft &amp; Material", "craft", "Test 02", "Sentinel &middot; SLOAT &middot; Woodgrain",
  "Can you feel the decisions?",
  "Every golf brand says premium. These ones show their working: who made it, from what, and why.",
  ["A maker or mill named on the product page", "A fabric weight and a reason for the fiber", "Small runs, made to order, repair guarantees", "Details you notice after a season, not in the photo"],
  "&ldquo;Premium&rdquo; on a page that names nothing.",
  [
   (SE, "A design lab that names its makers", "brand-to-know-sentinel-golf", "Sentinel Brand to Know",
    "Sentinel is a Minneapolis design lab whose motto is &ldquo;Might as well make it.&rdquo; Founder John Mooty doesn&rsquo;t run a factory; he runs a network of makers, and almost every product page tells you who they are. The pieces are made in small pre-order runs.",
    [("Named makers.", "MacKenzie in Oregon, a Danish tannery, 1733 in Chicago, a Japanese sock mill founded in 1950."),
     ("Materials from outside golf.", "Dyneema, salt-bath Japanese nylon, Cordura, white oak."),
     ("Made to order.", "Small pre-order runs, so there are no leftovers to discount.")],
    ("What is important to me at this point is finding the people who care the most about what they make, use the best inputs they can find, and do things the right way at all phases of the process.", "John Mooty, founder"),
    ["C1-p1", "C1-p6"]),
   (SL, "One rule, and every fiber explained", "brand-to-know-sloat", "SLOAT Brand to Know",
    "SLOAT&rsquo;s one rule is no synthetic fabrics. The co-founders say the limit pushes them to make better things, and they show their working on every page: the fiber, the weight, the factory and what the fabric won&rsquo;t do.",
    [("Every weight listed.", "From 170gsm organic jersey to 480gsm organic fleece."),
     ("Honest about limits.", "Its Ventile jacket is water-resistant, not waterproof, and the page says so."),
     ("Every factory named.", "Three in Portugal, plus Winner Caps in Queens for the hats.")],
    ("Reconciling those two ambitions gives us a pretty interesting mandate to work within, and I think it ultimately pushes us to make better things.", "Dan Fibiger, co-founder"),
    ["C2-p1", "C2-p3"]),
   (WG, "Craft in the cut", "brand-to-know-woodgrain-golf", "Woodgrain Brand to Know",
    "Christian and Em started Woodgrain in New York by taking 1990s golf clothes apart to learn why they fit the way they did. The brand doesn&rsquo;t name a mill, so its craft is in the pattern: proportions, pleats and pockets you notice once you&rsquo;re wearing them.",
    [("Details you feel.", "Double pleats, an overlap waistband, a custom tee pocket."),
     ("Proportions, not costume.", "Boxy polos with extended sleeves and custom metal buttons."),
     ("Small drops.", "Limited runs, from founders who say they are still learning as they go.")],
    ("The proportions, the fabrics, the weight, the details, we didn&rsquo;t want to just make something that looked vintage.", "Christian &amp; Em, co-founders"),
    ["C3-p1", "C3-p3"]),
  ]),
 ("Voice &amp; Story", "voice", "Test 03", "Kingfisher &middot; Parmore &middot; Agronomy Workshop",
  "Does it sound like a person?",
  "Most golf product copy is written by no one. These brands you could pick out of a lineup.",
  ["Product names you would repeat out loud", "A joke or a conviction, then plain facts", "An origin you can still feel in the product", "The same voice on every page"],
  "Volume. Funny, loud and nearly silent all count.",
  [
   (KF, "One funny person from East Dallas", "brand-to-know-kingfisher-golf", "Kingfisher Brand to Know",
    "Fiona Cohen started Kingfisher at her kitchen counter in East Dallas, with a sewing machine and a pile of thrift-store scraps. The brand still sounds like her: funny, local and openly on the side of golfers who aren&rsquo;t very good.",
    [("A bad-golf origin.", "Its breakout was a contest to find the Worst Golfer in Dallas."),
     ("Copy with jokes in it.", "A dad cap listed as perfect for weddings, funerals and your dad&rsquo;s retirement party."),
     ("Local.", "Tees printed at the neighborhood print shop in Old East Dallas.")],
    ("You can have the most humbling, humiliating day on the course or at the range and still go back for more.", "Fiona Cohen, founder"),
    ["V1-p2", "V1-p3"]),
   (PM, "Loud first, then practical", "brand-to-know-parmore-golf", "Parmore Brand to Know",
    "Founded in England in 2024, Parmore talks like a mate who is fed up with the clubhouse. It names skateboarding and Supreme as the model for what it wants to do for golf. It gets loud about it, then tells you plainly what each thing is for.",
    [("One line.", "No Membership Required: &ldquo;not a tagline. It&rsquo;s a position.&rdquo;"),
     ("House Rules.", "Ten of them, from No Gatekeeping to Don&rsquo;t Be a Dick."),
     ("Then practical.", "Every blurb follows the jab with what the thing is actually for.")],
    ("If a rule doesn&rsquo;t make sense, push back. If the dress code is stupid, dress your way.", "Parmore Golf, House Rules"),
    ["V2-p2", "V2-p7"]),
   (AW, "Less is the voice", "agronomy-workshop-a-golf-shirt-with-a-hidden-tee-slot-and-no", "Agronomy Workshop profile",
    "Agronomy Workshop is the golf project of Rob Junge, a San Francisco creative director, launched in October 2025. It says almost nothing, and every line it does say sounds like one dry, specific person. Less is the voice.",
    [("Questions, not claims.", "The homepage is five questions asked before designing a golf shirt."),
     ("Deadpan copy.", "A towel that is &ldquo;Extra absorbent. Won&rsquo;t improve your lies.&rdquo;"),
     ("Quiet clothes.", "A work shirt hand-sewn in Los Angeles, with a hidden holder for three tees.")],
    ("There&rsquo;s something nice about a few tees fitting perfectly in your front pocket.", "Agronomy Workshop"),
    ["V3-p6", "V3-p1"]),
  ]),
 ("Growing Toward the Audience", "growing", "Test 04", "Random Golf Club &middot; Casualist &middot; Public Drip",
  "Does it change to get closer to its people?",
  "Not selling more. Changing direction as it learns who it serves, and staying itself while it does.",
  ["A clear then and a now", "Something kept because customers wouldn&rsquo;t let it go", "A move toward where its people are: the trip, the clubhouse, the muni pro shop"],
  "Scale for its own sake. More on that in <a href=\"/drops/how-big-can-an-independent-golf-brand-get\">How Big Can an Independent Golf Brand Get?</a>",
  [
   (RG, "From merch to strangers on a trip", "brand-to-know-random-golf-club", "Random Golf Club Brand to Know",
    "Random Golf Club started in 2018 as filmmaker Erik Anders Lang with a camera and some handmade merch. Its members kept pulling it toward what they showed up for, playing with people they didn&rsquo;t know, and in 2026 the brand rebuilt itself around that.",
    [("Then.", "Volunteer chapters in 35 cities, fifty people on one card, four hundred on one hole."),
     ("Now.", "The site leads with week-long trips for 24 golfers. &ldquo;Most people come solo.&rdquo;"),
     ("The shift.", "Most of the shop is 40% off. Ireland 2027 is already full.")],
    ("Adventure was always the point.", "Random Golf Club, from its timeline"),
    ["G1-p1", "G1-p4"]),
   (CA, "Melbourne to London, Casual Pro to Casualist", "brand-revisited-casualist", "Casualist revisit",
    "Casual Pro was a jokey leisure-golf label from Melbourne. In 2024 it moved to London, into a golf culture where &ldquo;tradition still holds sway,&rdquo; and changed to suit those golfers without losing the joke.",
    [("New name.", "&ldquo;The name needed to grow up a little.&rdquo;"),
     ("New clothes.", "Organic pique, merino and pleated trousers that pass a clubhouse dress code."),
     ("Kept what people wanted.", "The old Casual Pro snapback is still its best seller.")],
    ("Casualist is for the enthusiasts. The ones who play for the joy of it.", "Elie Reboul, founder"),
    ["G2-p1", "G2-p3"]),
   (PD, "From a Bronx muni to the pro shop", "brand-revisited-public-drip", "Public Drip revisit",
    "Neil Tan started Public Drip in 2020 after getting back into golf at Van Cortlandt Park, the Bronx muni. As it grew, it went where public-course golfers actually shop, the pro shop, and kept everything else public.",
    [("Then.", "Lookbooks shot in the Van Cortlandt locker room, sold online."),
     ("Now.", "Wholesale since January, and on the shelves of Corica Park&rsquo;s public-course pro shop."),
     ("Unchanged.", "Public events, and the swing vest from its first collection, now rebuilt.")],
    ("We started Public Drip because public spaces made us.", "Public Drip"),
    ["G3-p1", "G3-p4"]),
  ]),
]
MORE = {'world': ['A world gives a brand something to say between drops, and it gives you a way in that has nothing to do with price. It also lets a brand make things that would look random anywhere else. A golf brand selling coffee, a mahjong set or a bird walk sounds odd on paper. Inside a world, each one reads as the next chapter.', 'The best worlds don&rsquo;t stay on the website. They turn into trips, dinners and objects you can hold, and the clothes become what you wear there. Try this: line up three things a brand made a year apart, cover the logos, and see whether they still look like they came from the same place.'], 'craft': ['A small brand can&rsquo;t win on price or reach. What it can do is make choices a big brand won&rsquo;t: a tiny run with a specialist maker, a fiber that is harder to work with, a pattern that takes six samples to get right. Those choices are the brand.', 'Naming them is also a kind of respect, for the maker and for the customer being asked to pay for the work. And craft isn&rsquo;t only fabric. It can live in the cut, which is why Woodgrain sits next to a bag lab and a no-synthetics label.'], 'voice': ['Voice is the cheapest thing a small brand has and the hardest thing for a big one to fake. It turns a newsletter into something you open, and it tells you who a brand is for without a mission statement.', 'A real voice also gives a brand permission to make a joke product, to say no to things, or to talk about bad golf. Read two product descriptions out loud. If you could swap them with another brand&rsquo;s, the voice isn&rsquo;t there yet.'], 'growing': ['Growth in golf usually means more: more stockists, more product, a bigger retail partner. That is not what this test is about. Every small brand launches with a guess about who it is for, and the good ones keep listening after launch.', 'Sometimes that means customers won&rsquo;t let an old product go and the brand keeps making it. Sometimes it means moving the whole business, or admitting the community was the point all along and the merch was a side effect.']}
SECTIONS = [(t[0], t[1], [k for b in t[8] for k in b[7]], t[3]) for t in TESTS]
N = 24
PQ = {
 "world": ("Forget distance gained and strokes saved. Where golf takes you and who you&rsquo;re going with is much more interesting.", "Manors Golf"),
 "craft": ("Our responsibility is to choose materials carefully, make products that justify their existence, and design them to be worn for years rather than replaced after a season.", "Dan Fibiger &amp; Teague Moriarty, SLOAT co-founders"),
 "voice": ("Does everything need to be so obvious?", "Agronomy Workshop, question four on its homepage"),
 "growing": ("A lot of brands talk about community, or host events, most often to sell a product, which is totally fine. But for us, community is what we do. It&rsquo;s all we do.", "Random Golf Club, from its founder&rsquo;s note"),
}
BANDS = {
 "world": ("The Worlds", "Three places to step into.",
   [("band-w1", "An illustrated invitation poster for Gumtree&rsquo;s Field Trip 003 in the Catskill Mountains", "Gumtree, Field Trip 003"),
    ("band-w2", "The black-lava golf course on Heimaey, Iceland, from Manors&rsquo; journal", "Manors, the Volcano Open"),
    ("band-w3", "A golfer in Par&eacute;&rsquo;s pink-striped &rsquo;94 AM Sensation mockneck on a field at golden hour", "Par&eacute;, the &rsquo;94 AM Sensation")]),
 "craft": ("The Making", "Where the decisions come from.",
   [("band-c1", "Four golfers walking across a field with Sentinel walking bags", "Sentinel, Expedition One"),
    ("band-c2", "A merino sheep from SLOAT&rsquo;s essay on wool", "SLOAT, from the sheep&rsquo;s back"),
    ("band-c3", "A golfer in Woodgrain cream pleated trousers and a striped polo on a green", "Woodgrain")]),
 "voice": ("The Voices", "Three ways of talking.",
   [("band-v1", "The back of a Kingfisher Dallas Original tee with a red pegasus", "Kingfisher, Dallas Original"),
    ("band-v2", "A Parmore ad of a toilet with the line It&rsquo;s not about how good at golf you are", "Parmore, the ad"),
    ("band-v3", "Golf tees in the chest pocket of an Agronomy Workshop shirt", "Agronomy Workshop, the pocket")]),
 "growing": ("Then", "Where these three started.",
   [("band-g1", "A crowd of golfers cheering on a green at Random Golf Club&rsquo;s first Mad Scramble", "Random Golf Club, 2021"),
    ("band-g2", "Two golfers on a course, one in a navy Casual Pro coach jacket", "Casual Pro, before Casualist"),
    ("band-g3", "A man in Public Drip sitting on a stool in the Van Cortlandt Park locker room", "Public Drip, Van Cortlandt")]),
}
SB_CSS = ('<style>/*TGI-SB*/'
  '.sb-test{padding:40px 20px 8px!important;border-top:1px solid var(--ink,#141414);text-align:center}'
  '.sb-test .sb-num{font-family:var(--mono);font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--grass);margin:0 0 8px}'
  'section.products.sb-test h2.sb-h2{font-family:var(--serif);font-weight:600;font-size:clamp(40px,6.4vw,84px)!important;line-height:.98;letter-spacing:-.01em;margin:0 auto 8px!important;max-width:1000px}'
  '.sb-test .sb-brands{font-family:var(--mono);font-size:11px;letter-spacing:.16em;text-transform:uppercase;opacity:.65;margin:0 0 18px}'
  '.sb-test .sb-qn{font-family:var(--serif);font-size:clamp(24px,2.8vw,34px);line-height:1.2;color:var(--grass);margin:0 auto 6px;max-width:760px}'
  '.sb-test .sb-why{font-family:var(--serif);font-size:19px;line-height:1.45;max-width:660px;margin:0 auto 12px}'
  '.sb-test .sb-more-p{font-family:var(--serif);font-size:16px;line-height:1.6;max-width:660px;margin:0 auto 10px;text-align:left}'
  '.sb-test .sb-look-h{margin-top:18px}'
  '.sb-look{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;max-width:1000px;margin:0 auto 10px;padding:0;list-style:none}'
  '.sb-look li{font-family:var(--serif);font-size:15px;line-height:1.35;border:1px solid var(--ink,#141414);padding:8px 12px;max-width:240px;text-align:left}'
  '.sb-look-h,.sb-not b{font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;font-weight:500}'
  '.sb-look-h{margin:0 0 8px;opacity:.65}.sb-not{font-family:var(--serif);font-size:15px;margin:6px 0 0;opacity:.85}.sb-not b{margin-right:8px;opacity:.7}'
  '.sb-brand{padding:28px 20px!important;border-top:.5px solid rgba(20,20,20,.18)}'
  '.sb-row{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:36px;max-width:1180px;margin:0 auto;align-items:start;text-align:left}'
  '.sb-text{position:sticky;top:96px}'
  '.sb-count{font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;opacity:.55;margin:0 0 8px}'
  'section.products .sb-row h3.sb-name{font-family:var(--serif);font-weight:600;font-size:clamp(26px,2.8vw,34px);line-height:1.1;margin:0 0 6px;text-align:left!important}'
  '.sb-line{font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:var(--grass);margin:0 0 12px}'
  '.sb-lead{font-family:var(--serif);font-size:17px;line-height:1.55;margin:0 0 12px}'
  '.sb-pts{list-style:none;margin:0 0 14px;padding:0}.sb-pts li{font-family:var(--serif);font-size:16px;line-height:1.45;padding:7px 0;border-top:.5px solid rgba(20,20,20,.18)}.sb-pts li:last-child{border-bottom:.5px solid rgba(20,20,20,.18)}'
  '.sb-q{font-family:var(--serif);color:var(--grass);font-size:18px;line-height:1.45;border-left:2px solid var(--grass);padding:2px 0 2px 16px;margin:0 0 10px}'
  '.sb-q span{display:block;font-family:var(--mono);font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:var(--ink,#141414);opacity:.6;margin-top:8px}'
  '.sb-more{font-family:var(--mono);font-size:10px;letter-spacing:.12em;text-transform:uppercase;margin:0}'
  '.sb-row.sb-row .products-grid.products-grid[data-n]{display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr))!important;justify-content:stretch!important;gap:20px;margin:0;width:100%}'
  '.sb-row .products-grid[data-n]>.product-card{flex:none!important;width:auto!important;max-width:none!important;min-width:0}'
  '.sb-band .ig-grid{margin-bottom:20px}.sb-band .cat-kicker{margin-bottom:12px}.pull-quote .pull-quote-inner{padding:14px 0!important;font-size:clamp(21px,2.3vw,28px)!important;line-height:1.3!important}'
  '.sb-tiles-sec{padding:36px 20px 28px!important;border-top:none!important}'
  '.sb-tiles{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:16px;max-width:1240px;margin:0 auto}'
  '.sb-tile{display:flex;flex-direction:column;text-decoration:none!important;border-bottom:none!important;color:inherit}'
  '.sb-tile img{width:100%;aspect-ratio:4/5;object-fit:cover;display:block;border:.5px solid var(--ink,#141414);margin-bottom:8px;transition:opacity .2s}.sb-tile:hover img{opacity:.85}'
  '.sb-tile-tag{font-family:var(--mono);font-size:9px;letter-spacing:.14em;text-transform:uppercase;color:var(--grass);margin-bottom:3px}'
  '.sb-tile-name{font-family:var(--serif);font-weight:600;font-size:16px;line-height:1.2;margin-bottom:3px}'
  '.sb-tile-proof{font-family:var(--serif);font-size:14px;line-height:1.35;opacity:.8}'
  '@media(max-width:980px){.sb-tiles{grid-template-columns:repeat(3,minmax(0,1fr))}}'
  '@media(max-width:480px){.sb-tiles{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.sb-tile-proof{font-size:13px}}'
  '@media(max-width:860px){.sb-row{grid-template-columns:1fr;gap:28px}.sb-text{position:static}}'
  '@media(max-width:480px){.sb-row.sb-row .products-grid.products-grid[data-n]{gap:12px}.sb-row .product-desc{display:none}.sb-look li{max-width:none;width:100%}}'
  '</style>\n')
TILES = [  # (key, brand, test label, proof)
 ("gumtree", G, "01 &middot; World", "A club with chapters, field trips and a seed-marker divot tool"),
 ("pare", PA, "01 &middot; World", "The Par&eacute; Boy and a Tagalog vocabulary"),
 ("manors", M, "01 &middot; World", "Free Mulligans, the MANORS Club, the United Kingdom of Golf"),
 ("sentinel", SE, "02 &middot; Craft", "The maker named on almost every product"),
 ("sloat", SL, "02 &middot; Craft", "No synthetics, every fiber explained"),
 ("woodgrain", WG, "02 &middot; Craft", "1990s patterns rebuilt detail by detail"),
 ("kingfisher", KF, "03 &middot; Voice", "The Worst Golfer in Dallas"),
 ("parmore", PM, "03 &middot; Voice", "No Membership Required, and the House Rules"),
 ("agronomy", AW, "03 &middot; Voice", "Five questions and a deadpan line"),
 ("rgc", RG, "04 &middot; Growing", "From merch and meetups to trips with strangers"),
 ("casualist", CA, "04 &middot; Growing", "Melbourne to London, Casual Pro to Casualist"),
 ("publicdrip", PD, "04 &middot; Growing", "From a Bronx muni to public-course pro shops"),
]
TILE_ALT = {"gumtree": "A golfer in a small boat on a pond beside a course, from Gumtree&rsquo;s fishing campaign",
 "pare": "A crowd gathered around a Par&eacute; mahjong table at an outdoor event", "manors": "A golfer in the Gentleman Jack &times; Manors crewneck on a course",
 "sentinel": "A golfer taking a divot on Sentinel&rsquo;s Expedition One trip", "sloat": "A man in SLOAT&rsquo;s black Ventile jacket and khaki trousers",
 "woodgrain": "A man in Woodgrain&rsquo;s brown striped Peak Polo and cream trousers", "kingfisher": "Kingfisher&rsquo;s Getting Worse tee laid flat",
 "parmore": "A man in Parmore&rsquo;s white Minimal Tee and black trousers", "agronomy": "Agronomy Workshop&rsquo;s brown heavyweight work shirt",
 "rgc": "Golfers walking a links course in East Lothian, Scotland", "casualist": "A golfer swinging in a Casualist polo and blue cap",
 "publicdrip": "A man in Public Drip&rsquo;s patchwork swing vest and P cap"}
BRAND_KEY = {t[1]: t[0] for t in TILES}
TABLE = ("<section class=\"products sb-tiles-sec\" id=\"the-tests\" style=\"margin-top:0\">\n"
         "  <h2 class=\"products-hdr\">Twelve brands, four tests</h2>\n"
         "  <p class=\"cat-kicker\">Where each one shows it most clearly. Pick one to jump to its section.</p>\n"
         "  <div class=\"sb-tiles\">\n"
         + "\n".join(f'    <a class="sb-tile" href="#b-{k}"><img src="{IMG}/t-{k}.jpg" alt="{TILE_ALT[k]}" loading="lazy" />'
                     f'<span class="sb-tile-tag">Test {lab}</span><span class="sb-tile-name">{b}</span><span class="sb-tile-proof">{pr}</span></a>'
                     for k, b, lab, pr in TILES)
         + "\n  </div>\n</section>\n")
CODA = """
<section class="products" data-btk="coda" style="margin-top:8px;padding-bottom:48px">
  <div class="drop-tag grass">Use It</div>
  <h2 class="products-hdr" id="four-questions">Four Questions for the Next Brand You Find</h2>
  <div class="writeup-body">
    <p><strong>Could I step into it?</strong> Cover the logo and look at the lookbook, the product names and whatever happens off the website. Is there a place there, or just clothes?</p>
    <p><strong>Who made it, and from what?</strong> Look for a maker, a mill, a fabric weight or a reason. If the page only says premium, it probably isn&rsquo;t telling you much.</p>
    <p><strong>Does it sound like anyone?</strong> Read two product descriptions out loud. If you could swap them with any other brand&rsquo;s, the brand has not found its voice yet.</p>
    <p><strong>Has it changed for its people?</strong> Look for a then and a now. The best brands get closer to the golfers who wear them and stay recognizably themselves while they do it.</p>
    <p>Most brands pass one of these. The ones on this page pass at least one clearly, and the ones you remember for years usually pass all four. For more, see <a href="/drops/independent-golf-brands-best-art-direction">the brands with the best art direction</a> and <a href="/drops/golf-brands-clothes-they-wanted-to-wear">the golf clothes they wanted to wear</a>.</p>
  </div>
</section>
"""
TAKE = """
<section class="products" data-btk="take">
  <div class="writeup-body">
    <div class="drop-tag grass">The TGI Take</div>
    <p>Starting a golf brand has never been easier. A logo, an online store and a polo from a good factory, and you are in business. So most new brands look and sound alike, and the ones that stay with you are doing something else.</p>
    <p>We think it comes down to four ideas. <strong>World-building:</strong> is there a place behind the clothes? <strong>Craft and material:</strong> can you feel the decisions? <strong>Voice and story:</strong> does it sound like a person? And <strong>growing toward the audience:</strong> does the brand change direction to get closer to the people it serves, rather than just selling more to them?</p>
    <p>Below, each idea gets a quick explainer and three independent brands that show it, with two pieces from each. No brand appears twice. Every claim comes from the brand&rsquo;s own site or its founders, checked on November 28.</p>
  </div>
  <aside class="sidebar">
    <div class="sidebar-card">
      <div class="sidebar-label">The Four Tests</div>
      <div class="sidebar-detail"><span class="l">1. World</span><span>Gumtree, Par&eacute;, Manors</span></div>
      <div class="sidebar-detail"><span class="l">2. Craft</span><span>Sentinel, SLOAT, Woodgrain</span></div>
      <div class="sidebar-detail"><span class="l">3. Voice</span><span>Kingfisher, Parmore, Agronomy</span></div>
      <div class="sidebar-detail"><span class="l">4. Growing</span><span>RGC, Casualist, Public Drip</span></div>
      <div class="sidebar-detail"><span class="l">Picks</span><span>24, $30&ndash;$6,495</span></div>
      <div class="hashtags">
        <span class="hashtag">#IndieGolf</span>
        <span class="hashtag">#GolfBrands</span>
        <span class="hashtag">#TheGrassyIssue</span>
      </div>
    </div>
  <div class="aff-disclosure" style="font-family:var(--mono);font-size:9px;letter-spacing:.08em;text-transform:uppercase;opacity:.5;margin-top:14px;line-height:1.6;">Some links may earn TGI a commission &mdash; <a href="/disclosure" style="border-bottom:1px solid currentColor;">details</a></div>
  </aside>
</section>
"""


def test_open(t):
    h2, anchor, tag, kicker, qn, why, look, nots, brands = t
    lis = "".join(f"<li>{x}</li>" for x in look)
    return (f'\n<section class="products sb-test" data-sb="idea" style="margin-top:0">\n'
            f'  <p class="sb-num">{tag}</p>\n  <h2 class="sb-h2" id="{anchor}">{h2}</h2>\n'
            f'  <p class="sb-brands">{kicker}</p>\n  <p class="sb-qn">{qn}</p>\n  <p class="sb-why">{why}</p>\n'
            + ''.join(f'  <p class="sb-more-p">{x}</p>\n' for x in MORE[anchor]) +
            f''
            f'  <p class="sb-look-h">Look for</p>\n  <ul class="sb-look">{lis}</ul>\n'
            f'  <p class="sb-not"><b>Not</b>{nots}</p>\n</section>\n')


def brand_block(b, i, n0):
    name, line, slug, label, lead, pts, quote, ids = b
    cards = "\n".join(card(k, n0 + j) for j, k in enumerate(ids))
    li = "".join(f"<li><strong>{x}</strong> {y}</li>" for x, y in pts)
    return (f'\n<section class="products sb-brand" data-sb="brand" id="b-{BRAND_KEY[name]}" style="margin-top:0">\n  <div class="sb-row">\n'
            f'    <div class="sb-text">\n      <p class="sb-count">{i} of 3</p>\n'
            f'      <h3 class="sb-name">{name}</h3>\n      <p class="sb-line">{line}</p>\n'
            f'      <p class="sb-lead">{lead}</p>\n      <ul class="sb-pts">{li}</ul>\n'
            f'      <blockquote class="sb-q">&ldquo;{quote[0]}&rdquo;<span>{quote[1]}</span></blockquote>\n'
            f'      <p class="sb-more">More in <a href="/drops/{slug}">our {label}</a></p>\n    </div>\n'
            f'    <div class="products-grid" data-n="{len(ids)}">\n{cards}\n    </div>\n  </div>\n</section>\n'), n0 + len(ids)


HERO_ALT = "A golfer in a cream Manors jacket swinging on a clifftop course above the sea at Heimaey, Iceland"
FRN = json.loads((ROOT / "research/standout-brands/frames.json").read_text())


OUT = ROOT / f"drops/{SLUG}.html"
URL = f"https://thegrassyissue.com/drops/{SLUG}"
GRID_CSS = ('<style>/*TGI-WTW-GRID*/.products-grid[data-n]{display:flex;flex-wrap:wrap;justify-content:center;gap:24px}.products-grid[data-n]>.product-card{flex:0 0 calc((100% - 48px)/3);min-width:0}@media(max-width:820px){.products-grid[data-n]>.product-card{flex-basis:calc((100% - 24px)/2)}}@media(max-width:480px){.products-grid[data-n]>.product-card{flex-basis:100%}}</style>\n')
def card(k, idx):
    brand, item, price, handle, copy = P[k]
    url = handle
    fr = FRN[k]
    label = H.unescape(f"{brand} {item}").replace('"', "")
    imgs = "".join(f'<div class="pg-frame"><img src="{f}" alt="{H.escape(label)} &middot; view {j+1} of {len(fr)}" loading="lazy" /></div>'
                   for j, f in enumerate(fr))
    dots = "".join(f'<button class="pg-dot{" on" if j == 0 else ""}" data-i="{j}" aria-label="View image {j+1}"></button>'
                   for j in range(len(fr)))
    return (f'<div class="product-card" id="p-{idx}" data-frames="{len(fr)}"><div class="product-gallery">'
            f'<div class="pg-track">{imgs}</div>'
            f'<button class="pg-arw prev" aria-label="Previous image">&#8249;</button>'
            f'<button class="pg-arw next" aria-label="Next image">&#8250;</button>'
            f'<span class="pg-count">1/{len(fr)}</span><div class="pg-dots">{dots}</div></div>'
            f'<div class="product-body"><div class="product-brand">{brand}</div>'
            f'<div class="product-name">{item} &middot; {price}</div>'
            f'<div class="product-desc">{copy}</div>'
            f'<a href="{url}" target="_blank" rel="noopener" class="product-link">Shop &#8599;</a></div></div>')


def faq_html():
    rows = "\n".join(f'    <details open class="faq-q"><summary>{H.escape(q)}</summary><p>{H.escape(a)}</p></details>'
                     for q, a in FAQ)
    return (f'\n<section class="products" style="border-top:none;padding-top:48px">\n'
            f'  <h2 class="products-hdr" id="faq">The Questions</h2>\n  <div class="faq">\n{rows}\n  </div>\n</section>\n\n')




def head_top():
    og = f"https://thegrassyissue.com{IMG}/og.jpg"
    items, pos = [], 1
    for sec in SECTIONS:
        for h in sec[2]:
            items.append({"@type": "ListItem", "position": pos, "url": P[h][3], "name": H.unescape(f"{P[h][0]} {P[h][1]}")})
            pos += 1
    blocks = [
        {"@context": "https://schema.org", "@type": "Article", "headline": TITLE, "description": DESC,
         "url": URL, "image": og, "datePublished": "2026-11-29", "dateModified": "2026-11-29",
         "author": {"@type": "Person", "@id": "https://thegrassyissue.com/about#lenny", "name": "Lenny Harrington",
                    "url": "https://thegrassyissue.com/about", "sameAs": ["https://instagram.com/thegrassyissue"]},
         "publisher": {"@type": "Organization", "name": "The Grassy Issue", "url": "https://thegrassyissue.com/"},
         "mainEntityOfPage": {"@type": "WebPage", "@id": URL}},
        {"@context": "https://schema.org", "@type": "ItemList", "name": TITLE, "itemListElement": items},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Feed", "item": "https://thegrassyissue.com/"},
            {"@type": "ListItem", "position": 2, "name": "Drops & Brands", "item": "https://thegrassyissue.com/#feed"},
            {"@type": "ListItem", "position": 3, "name": BC, "item": URL}]},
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
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet" />
<meta property="og:type" content="article" />
<meta property="og:url" content="{URL}" />
<meta property="og:title" content="{t}" />
<meta property="og:description" content="{d}" />
<meta property="og:image" content="{og}" />
<meta property="og:site_name" content="The Grassy Issue" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="{t}" />
<meta name="twitter:description" content="{d}" />
<link rel="canonical" href="{URL}" />
<link rel="preload" as="image" href="{IMG}/hero.jpg" />
{ld}"""



def pq(k):
    q, who = PQ[k]
    return (f'\n<div class="pull-quote" style="margin:12px auto 4px">\n  <div class="pull-quote-inner">'
            f'&ldquo;{q}&rdquo;<span class="pull-quote-attr">&mdash; {who}</span></div>\n</div>\n')


def band(k):
    kick, line, items = BANDS[k]
    figs = "\n".join(f'  <figure><img src="{IMG}/{f}.jpg" alt="{alt}" loading="lazy" /><figcaption class="ig-cap">{cap}</figcaption></figure>' for f, alt, cap in items)
    return (f'\n<section class="products sb-band" style="margin-top:0;padding-top:24px">\n  <p class="cat-kicker"><strong>{kick}</strong>{line}</p>\n'
            f'  <div class="ig-grid">\n{figs}\n</div>\n</section>\n')


def section(sec, n0):
    h2, anchor, ids, kicker = sec
    cards = "\n".join(card(k, n0 + j) for j, k in enumerate(ids))
    return (f'\n<section class="products" style="margin-top:8px;">\n'
            f'  <div class="drop-tag grass">{len(ids)} picks</div>\n'
            f'  <h2 class="products-hdr" id="{anchor}">{h2}</h2>\n'
            f'  <p class="cat-kicker">{kicker}</p>\n'
            f'    <div class="products-grid" data-n="{len(ids)}">\n{cards}\n    </div>\n</section>\n'), n0 + len(ids)


def main(apply_):
    ids = [k for s in SECTIONS for k in s[2]]
    assert len(ids) == N == len(set(ids)) and set(ids) == set(P), (len(ids), set(P) ^ set(ids))
    for k in ids:
        assert FRN[k] and all((ROOT / f.lstrip("/")).is_file() for f in FRN[k]), k
    d = DONOR.read_text(encoding="utf-8")
    head_rest = d[d.index("<style>"):d.index('<div class="breadcrumb">')]
    tail = d[d.index('<!-- TGI-ONE-FOOTER -->'):]
    body = f"""<div class="breadcrumb">
  <a href="/">Feed</a><span>/</span>
  <a href="/#feed">Drops &amp; Brands</a><span>/</span>
  {BC}</div>

<header class="drop-header">
  <h1>{H1}</h1>
  <div class="drop-meta">
    <span>Four tests &middot; twelve brands</span><span class="dot"></span>
    <span>24 picks &middot; prices checked November 28, 2026</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/hero.jpg" alt="{HERO_ALT}" fetchpriority="high" /></div></div>
"""
    body += TAKE
    n = 1
    for t in TESTS:
        body += test_open(t)
        if t[1] in PQ: body += pq(t[1])
        for i, b in enumerate(t[8], 1):
            o, n = brand_block(b, i, n); body += o
        if t[1] in BANDS: body += band(t[1])
    body += TABLE + CODA
    out = head_top() + head_rest.replace("</head>", GRID_CSS + SB_CSS + "</head>", 1) + body + tail
    print(f"  {n-1} cards")
    if not apply_:
        print("  dry run — pass --apply"); return
    OUT.write_text(out, encoding="utf-8")
    fin = OUT.read_text(encoding="utf-8")
    above = re.sub(r"<style\b.*?</style>|<!--.*?-->", "", fin[:fin.index('<!-- TGI-ONE-FOOTER -->')], flags=re.S)
    bad = []
    for leak in ("Mackem", "Kalamunda", "No Dirt", "Lehi", "Rookline", "Hudson", "LBB", "GolfPass", "Tarraing", "Hypebeast", "Old Ghosts"):
        if leak in above: bad.append("leak " + leak)
    if fin.count('class="product-card"') != N: bad.append("card count")
    for w in ("worth", "genuinely", "honestly", "straightforward"):
        if re.search(rf"\b{w}\b", re.sub(r"<[^>]+>", " ", above), re.I): bad.append("banned word " + w)
    for f in set(re.findall(rf'src="({IMG}/[^"]+)"', fin)):
        if not (ROOT / f.lstrip("/")).is_file(): bad.append("missing " + f)
    for href in set(re.findall(r'href="(/(?:drops|guides)/[^"#]+)"', above)):
        if not (ROOT / (href.lstrip("/") + ".html")).is_file(): bad.append("dead link " + href)
    if bad: sys.exit("! check failed: " + "; ".join(bad))
    print(f"  wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main("--apply" in sys.argv)
